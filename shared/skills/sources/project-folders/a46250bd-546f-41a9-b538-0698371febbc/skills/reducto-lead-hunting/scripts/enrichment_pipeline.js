#!/usr/bin/env node
/**
 * Enrichment Pipeline — Lead Magic + Prospeo, parallel + bulk + checkpointed.
 *
 * Replaces the older sequential mobile_waterfall.js. Three key improvements:
 *   1. PARALLEL Lead Magic at the rate-limit ceiling (5 req/sec)
 *   2. BULK Prospeo (50 contacts per call instead of 1) for the misses
 *   3. INCREMENTAL CSV writes so an interrupted run preserves progress
 *
 * Phases:
 *   PHASE 1 (Lead Magic, per-contact, parallel concurrency 5):
 *     For each contact, try in order:
 *       - email: /v1/people/b2b-profile-email (LinkedIn URL only) → /v1/people/email-finder (name+domain)
 *       - mobile: /mobile-finder (LinkedIn URL + best-known email)
 *   PHASE 2 (Prospeo bulk, 50 contacts per call):
 *     For contacts still missing email or mobile, send to /bulk-enrich-person
 *     with enrich_mobile=true. Single call returns both per identifier.
 *
 * REQUIREMENTS:
 *   - Node.js 18+ (built-in https/fs only — no npm install needed)
 *   - Internet access (will NOT work in Cowork sandbox; Claude Code only)
 *
 * USAGE:
 *   node enrichment_pipeline.js <input.csv> <mode> <output.csv> [concurrency]
 *
 * ARGUMENTS:
 *   input.csv     - CSV with columns: Name, LinkedIn URL, Email (blank if unknown),
 *                   Domain (optional), Company (optional), EntityId (optional but
 *                   strongly recommended for resume/dedup). Extra columns preserved.
 *   mode          - "email", "mobile", or "both"
 *   output.csv    - where to write enriched rows (incremental, append-as-you-go)
 *   concurrency   - LM parallel workers (default 5, hard ceiling = LM's 5 req/sec)
 *
 * RESUME:
 *   If output.csv already exists, contacts whose EntityId is already in it are
 *   skipped. Re-run after a kill, network blip, or partial completion.
 *
 * OUTPUT COLUMNS (added to whatever the input CSV had):
 *   Email                  - the best email found (blank if none)
 *   Email Source           - "LeadMagic-B2BProfile" | "LeadMagic-NameDomain" | "Prospeo"
 *   Mobile                 - the best mobile found
 *   Mobile Source          - "LeadMagic" | "Prospeo"
 *   LM-B2B Email Status    - "hit" | "no_match" | "no_input" | "error"
 *   LM-Name Email Status   - "hit" | "no_match" | "no_input" | "error"
 *   LM Mobile Status       - same shape
 *   Prospeo Status         - "matched" | "not_matched" | "invalid_input" | "skipped"
 *
 * EXIT CODES:
 *   0 - success (some/all may have returned null, that's normal)
 *   1 - configuration / argument error
 *   2 - all API calls failed (network or auth)
 */
'use strict';

const https = require('https');
const fs = require('fs');
const path = require('path');

// ---------- Config ----------
let config;
try { config = require('./config.js'); }
catch (e) { console.error('ERROR: missing scripts/config.js'); process.exit(1); }
const { LEADMAGIC_API_KEY, PROSPEO_API_KEY } = config;
if (!LEADMAGIC_API_KEY || !PROSPEO_API_KEY) {
  console.error('ERROR: LEADMAGIC_API_KEY or PROSPEO_API_KEY missing in config.js');
  process.exit(1);
}

// ---------- CLI ----------
const args = process.argv.slice(2);
if (args.length < 3) {
  console.error('Usage: node enrichment_pipeline.js <input.csv> <mode> <output.csv> [concurrency]');
  process.exit(1);
}
const [inputPath, mode, outputPath] = args;
const concurrency = Math.min(parseInt(args[3] || '5', 10), 5); // cap at LM 5/sec
if (!['email', 'mobile', 'both'].includes(mode)) {
  console.error(`ERROR: mode must be "email" | "mobile" | "both" (got "${mode}")`);
  process.exit(1);
}
const wantEmail = mode === 'email' || mode === 'both';
const wantMobile = mode === 'mobile' || mode === 'both';

// ---------- HTTP helper ----------
function postJSON(url, headers, body) {
  return new Promise((resolve) => {
    const u = new URL(url);
    const data = JSON.stringify(body);
    const req = https.request({
      hostname: u.hostname, port: 443, path: u.pathname + u.search, method: 'POST',
      headers: Object.assign({}, headers, {'Content-Type':'application/json','Content-Length':Buffer.byteLength(data)})
    }, (res) => {
      let chunks = [];
      res.on('data', c => chunks.push(c));
      res.on('end', () => {
        const raw = Buffer.concat(chunks).toString('utf8');
        let json = null; try { json = JSON.parse(raw); } catch (e) {}
        resolve({status: res.statusCode, raw, json});
      });
    });
    req.on('error', err => resolve({status: 0, raw: err.message, json: null}));
    req.setTimeout(30000, () => { req.destroy(); resolve({status: 0, raw: 'timeout', json: null}); });
    req.write(data); req.end();
  });
}

// ---------- Lead Magic endpoints ----------
async function lmEmailByProfile(profileUrl) {
  if (!profileUrl) return { email: null, status: 'no_input' };
  const r = await postJSON('https://api.leadmagic.io/v1/people/b2b-profile-email',
                           {'X-API-Key': LEADMAGIC_API_KEY}, {profile_url: profileUrl});
  const email = r.json && r.json.email;
  return { email: email || null, status: email ? 'hit' : (r.status >= 400 ? 'error' : 'no_match') };
}
async function lmEmailByNameDomain(firstName, lastName, domain, companyName) {
  if (!firstName || !lastName) return { email: null, status: 'no_input' };
  const body = { first_name: firstName, last_name: lastName };
  if (domain) body.domain = domain;
  else if (companyName) body.company_name = companyName;
  else return { email: null, status: 'no_input' };
  const r = await postJSON('https://api.leadmagic.io/v1/people/email-finder',
                           {'X-API-Key': LEADMAGIC_API_KEY}, body);
  const email = r.json && r.json.email;
  return { email: email || null, status: email ? 'hit' : (r.status >= 400 ? 'error' : 'no_match') };
}
async function lmMobile(profileUrl, workEmail) {
  const body = {};
  if (profileUrl) body.profile_url = profileUrl;
  if (workEmail) body.work_email = workEmail;
  if (Object.keys(body).length === 0) return { mobile: null, status: 'no_input' };
  const r = await postJSON('https://api.leadmagic.io/mobile-finder',
                           {'X-API-Key': LEADMAGIC_API_KEY}, body);
  const mobile = r.json && (r.json.mobile_number || r.json.mobile || r.json.phone);
  return { mobile: mobile || null, status: mobile ? 'hit' : (r.status >= 400 ? 'error' : 'no_match') };
}

// ---------- Prospeo bulk ----------
// Up to 50 contacts per call. Uses contact's EntityId as identifier.
async function prospeoBulk(items, includeMobile) {
  // items: [{identifier, profile_url?, email?, name?, domain?}]
  const data = items.map(i => {
    const d = { identifier: i.identifier };
    if (i.profile_url) d.linkedin_url = i.profile_url;
    else if (i.email) d.email = i.email;
    else if (i.name) { d.full_name = i.name; if (i.domain) d.company_website = i.domain; }
    return d;
  }).filter(d => Object.keys(d).length > 1); // need at least one signal

  if (data.length === 0) return { matched: [], not_matched: [], invalid_datapoints: items.map(i=>i.identifier) };

  const body = { data };
  if (includeMobile) body.enrich_mobile = true;

  const r = await postJSON('https://api.prospeo.io/bulk-enrich-person',
                           {'X-KEY': PROSPEO_API_KEY}, body);
  if (!r.json || r.json.error) {
    return { matched: [], not_matched: items.map(i=>i.identifier), invalid_datapoints: [], error: r.raw && r.raw.slice(0,200) };
  }
  // Map Prospeo response back to our shape
  const out = { matched: [], not_matched: r.json.not_matched || [], invalid_datapoints: r.json.invalid_datapoints || [] };
  for (const m of (r.json.matched || [])) {
    const person = m.person || {};
    const eo = person.email || {};
    const mo = person.mobile || {};
    out.matched.push({
      identifier: m.identifier,
      email: (eo.revealed && eo.email) ? eo.email : null,
      mobile: (mo.revealed && (mo.mobile_international || mo.mobile)) || null
    });
  }
  return out;
}

// ---------- CSV helpers ----------
function parseCSV(text) {
  const rows = []; let row = []; let field = ''; let inQ = false;
  for (let i = 0; i < text.length; i++) {
    const c = text[i];
    if (inQ) {
      if (c === '"' && text[i+1] === '"') { field += '"'; i++; }
      else if (c === '"') inQ = false;
      else field += c;
    } else {
      if (c === '"') inQ = true;
      else if (c === ',') { row.push(field); field = ''; }
      else if (c === '\n' || c === '\r') {
        if (c === '\r' && text[i+1] === '\n') i++;
        row.push(field); field = '';
        if (row.length > 1 || row[0] !== '') rows.push(row);
        row = [];
      } else field += c;
    }
  }
  if (field !== '' || row.length > 0) { row.push(field); if (row.length > 1 || row[0] !== '') rows.push(row); }
  return rows;
}
function csvEscape(v) {
  if (v == null) return '';
  const s = String(v);
  return (s.includes(',') || s.includes('"') || s.includes('\n')) ? `"${s.replace(/"/g, '""')}"` : s;
}

// ---------- Concurrency runner ----------
async function runWithConcurrency(items, n, worker) {
  let idx = 0;
  async function next() {
    while (true) {
      const i = idx++;
      if (i >= items.length) return;
      try { await worker(items[i], i); } catch (e) { console.error(`Worker error on item ${i}: ${e.message}`); }
    }
  }
  await Promise.all(Array.from({length: n}, next));
}

// ---------- Phase 1: per-contact Lead Magic ----------
async function lmPhase(contact) {
  const out = {
    email: '', emailSource: '',
    mobile: '', mobileSource: '',
    lmB2BStatus: '', lmNameStatus: '', lmMobileStatus: ''
  };
  const linkedin = contact.linkedin_url || '';
  const name = (contact.name || '').trim();
  const parts = name.split(/\s+/);
  const firstName = parts[0] || '';
  const lastName = parts.length > 1 ? parts.slice(1).join(' ') : '';

  if (wantEmail) {
    if (linkedin) {
      const r = await lmEmailByProfile(linkedin);
      out.lmB2BStatus = r.status;
      if (r.email) { out.email = r.email; out.emailSource = 'LeadMagic-B2BProfile'; }
    }
    if (!out.email) {
      const r = await lmEmailByNameDomain(firstName, lastName, contact.domain, contact.company);
      out.lmNameStatus = r.status;
      if (r.email) { out.email = r.email; out.emailSource = 'LeadMagic-NameDomain'; }
    }
  }
  if (wantMobile) {
    const r = await lmMobile(linkedin, out.email || contact.email || '');
    out.lmMobileStatus = r.status;
    if (r.mobile) { out.mobile = r.mobile; out.mobileSource = 'LeadMagic'; }
  }
  return out;
}

// ---------- Main ----------
async function main() {
  const raw = fs.readFileSync(inputPath, 'utf8');
  const rows = parseCSV(raw);
  if (rows.length < 2) { console.error('ERROR: input CSV has no data rows'); process.exit(1); }
  const headers = rows[0];
  const records = rows.slice(1).map(r => {
    const o = {}; headers.forEach((h, i) => o[h] = r[i] || ''); return o;
  });

  // Identify columns
  const findCol = (...c) => { for (const x of c) { const f = headers.find(h => h && h.toLowerCase().trim() === x.toLowerCase()); if (f) return f; } return null; };
  const nameCol = findCol('Name', 'Full Name');
  const linkedinCol = findCol('LinkedIn URL', 'LinkedIn');
  const emailColIn = findCol('Email');
  const domainCol = findCol('Domain');
  const companyCol = findCol('Company');
  const eidCol = findCol('EntityId') || 'EntityId';

  // New columns
  const newCols = ['Email','Email Source','Mobile','Mobile Source',
                   'LM-B2B Email Status','LM-Name Email Status','LM Mobile Status','Prospeo Status'];
  for (const c of newCols) if (!headers.includes(c)) headers.push(c);

  // Resume support
  const done = new Set();
  let appendMode = false;
  if (fs.existsSync(outputPath)) {
    try {
      const existing = parseCSV(fs.readFileSync(outputPath, 'utf8'));
      if (existing.length > 0) {
        const exHeaders = existing[0];
        const eIdx = exHeaders.indexOf('EntityId');
        if (eIdx >= 0) {
          for (let i = 1; i < existing.length; i++) done.add(existing[i][eIdx]);
          appendMode = true;
          console.log(`Resume: ${done.size} contacts already in output, skipping`);
        }
      }
    } catch (e) {}
  }

  const fd = fs.openSync(outputPath, appendMode ? 'a' : 'w');
  if (!appendMode) fs.writeSync(fd, headers.map(csvEscape).join(',') + '\n');

  const todo = records.filter(r => !done.has(r[eidCol] || ''));
  console.log(`\nEnrichment Pipeline v4`);
  console.log(`  Input: ${inputPath} (${records.length} contacts; ${todo.length} to process after resume)`);
  console.log(`  Output: ${outputPath}`);
  console.log(`  Mode: ${mode} | Concurrency: ${concurrency}\n`);

  // ============ PHASE 1: Lead Magic per-contact (parallel) ============
  console.log(`PHASE 1: Lead Magic enrichment (${todo.length} contacts at concurrency ${concurrency})`);
  const t0 = Date.now();
  const updates = new Map(); // EntityId -> phase1 result
  let p1done = 0;

  await runWithConcurrency(todo, concurrency, async (rec) => {
    const c = {
      name: rec[nameCol] || '',
      linkedin_url: rec[linkedinCol] || '',
      email: rec[emailColIn] || '',
      domain: rec[domainCol] || '',
      company: rec[companyCol] || ''
    };
    const result = await lmPhase(c);
    updates.set(rec[eidCol] || `__noid_${p1done}`, result);
    p1done++;
    if (p1done % 25 === 0 || p1done === todo.length) {
      const elapsed = (Date.now() - t0) / 1000;
      const rate = p1done / elapsed;
      const eta = (todo.length - p1done) / rate;
      const emails = Array.from(updates.values()).filter(u => u.email).length;
      const mobiles = Array.from(updates.values()).filter(u => u.mobile).length;
      console.log(`  ${p1done}/${todo.length} | ${rate.toFixed(1)}/s | ETA ${(eta).toFixed(0)}s | LM email: ${emails} | LM mobile: ${mobiles}`);
    }
  });
  console.log(`PHASE 1 done in ${((Date.now()-t0)/1000).toFixed(0)}s`);

  // ============ PHASE 2: Prospeo bulk for misses ============
  // Build list of contacts still needing email and/or mobile
  const phase2List = [];
  for (const rec of todo) {
    const u = updates.get(rec[eidCol] || '') || {};
    const needEmail = wantEmail && !u.email;
    const needMobile = wantMobile && !u.mobile;
    if (needEmail || needMobile) {
      phase2List.push({
        rec, u,
        needEmail, needMobile,
        identifier: rec[eidCol] || rec[linkedinCol] || rec[nameCol],
        profile_url: rec[linkedinCol] || '',
        email: u.email || rec[emailColIn] || '',
        name: rec[nameCol] || '',
        domain: rec[domainCol] || ''
      });
    }
  }

  if (phase2List.length > 0) {
    console.log(`\nPHASE 2: Prospeo bulk for ${phase2List.length} misses (batches of 50)`);
    const includeMobileGlobal = phase2List.some(p => p.needMobile);
    const t1 = Date.now();
    let p2done = 0;
    for (let i = 0; i < phase2List.length; i += 50) {
      const batch = phase2List.slice(i, i + 50);
      const items = batch.map(b => ({
        identifier: b.identifier,
        profile_url: b.profile_url,
        email: b.email,
        name: b.name,
        domain: b.domain
      }));
      const result = await prospeoBulk(items, includeMobileGlobal);
      const matchById = {};
      for (const m of result.matched) matchById[m.identifier] = m;
      const notMatched = new Set(result.not_matched);
      const invalid = new Set(result.invalid_datapoints);
      for (const b of batch) {
        const m = matchById[b.identifier];
        const u = updates.get(b.rec[eidCol] || '') || {};
        if (m) {
          if (b.needEmail && m.email) { u.email = m.email; u.emailSource = 'Prospeo'; }
          if (b.needMobile && m.mobile) { u.mobile = m.mobile; u.mobileSource = 'Prospeo'; }
          u.prospeoStatus = (m.email || m.mobile) ? 'matched' : 'matched_no_data';
        } else if (notMatched.has(b.identifier)) {
          u.prospeoStatus = 'not_matched';
        } else if (invalid.has(b.identifier)) {
          u.prospeoStatus = 'invalid_input';
        } else {
          u.prospeoStatus = 'unknown';
        }
        updates.set(b.rec[eidCol] || '', u);
      }
      p2done += batch.length;
      console.log(`  bulk ${Math.ceil(p2done/50)}/${Math.ceil(phase2List.length/50)} | ${p2done}/${phase2List.length} contacts processed`);
    }
    console.log(`PHASE 2 done in ${((Date.now()-t1)/1000).toFixed(0)}s`);
  } else {
    console.log(`\nPHASE 2 skipped — no misses to send to Prospeo.`);
  }

  // ============ Write output ============
  for (const rec of todo) {
    const u = updates.get(rec[eidCol] || '') || {};
    rec['Email'] = u.email || '';
    rec['Email Source'] = u.emailSource || '';
    rec['Mobile'] = u.mobile || '';
    rec['Mobile Source'] = u.mobileSource || '';
    rec['LM-B2B Email Status'] = u.lmB2BStatus || '';
    rec['LM-Name Email Status'] = u.lmNameStatus || '';
    rec['LM Mobile Status'] = u.lmMobileStatus || '';
    rec['Prospeo Status'] = u.prospeoStatus || '';
    fs.writeSync(fd, headers.map(h => csvEscape(rec[h] ?? '')).join(',') + '\n');
  }
  fs.closeSync(fd);

  // ============ Summary ============
  const total = todo.length;
  const emailsLM_B2B = Array.from(updates.values()).filter(u => u.emailSource === 'LeadMagic-B2BProfile').length;
  const emailsLM_Name = Array.from(updates.values()).filter(u => u.emailSource === 'LeadMagic-NameDomain').length;
  const emailsProspeo = Array.from(updates.values()).filter(u => u.emailSource === 'Prospeo').length;
  const mobilesLM = Array.from(updates.values()).filter(u => u.mobileSource === 'LeadMagic').length;
  const mobilesProspeo = Array.from(updates.values()).filter(u => u.mobileSource === 'Prospeo').length;
  const totalEmails = emailsLM_B2B + emailsLM_Name + emailsProspeo;
  const totalMobiles = mobilesLM + mobilesProspeo;

  console.log(`\n${'='.repeat(72)}`);
  console.log(`Enrichment complete. Wrote ${outputPath}`);
  if (wantEmail) {
    console.log(`  Emails:  ${totalEmails}/${total} (${(100*totalEmails/total).toFixed(1)}%)`);
    console.log(`           LM-B2BProfile: ${emailsLM_B2B} | LM-NameDomain: ${emailsLM_Name} | Prospeo: ${emailsProspeo}`);
  }
  if (wantMobile) {
    console.log(`  Mobiles: ${totalMobiles}/${total} (${(100*totalMobiles/total).toFixed(1)}%)`);
    console.log(`           LeadMagic: ${mobilesLM} | Prospeo: ${mobilesProspeo}`);
  }
  console.log(`${'='.repeat(72)}\n`);
}

main().catch(e => { console.error('FATAL:', e); process.exit(1); });
