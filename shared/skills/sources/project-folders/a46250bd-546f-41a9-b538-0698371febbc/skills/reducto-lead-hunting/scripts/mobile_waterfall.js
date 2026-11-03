#!/usr/bin/env node
/**
 * Mobile + Email Waterfall: Lead Magic → Prospeo
 *
 * Runs an enrichment waterfall on a CSV of contacts. For each contact, tries
 * Lead Magic first; falls through to Prospeo on misses. Designed to fill gaps
 * left by an earlier enrichment pass. Legacy direct-provider helper; the skill defaults to connected Deepline tooling.
 *
 * REQUIREMENTS:
 *   - Node.js (any modern version, no npm packages needed — uses built-in https/fs)
 *   - This script must run on a machine with internet access (Claude Code on
 *     local Mac/Linux/Windows). It will NOT work in Cowork sandbox sessions
 *     because external API hosts are not on the allowlist.
 *
 * USAGE:
 *   node mobile_waterfall.js <input.csv> <mode> [output.csv]
 *
 * ARGUMENTS:
 *   input.csv  - path to a CSV with columns: Name, LinkedIn URL, Email
 *                (any extra columns are preserved in the output)
 *   mode       - "email", "mobile", or "both"
 *   output.csv - optional output path (default: input.csv with "_waterfalled"
 *                inserted before the extension)
 *
 * INPUT CSV REQUIREMENTS:
 *   Must have at minimum a header row containing these column names (case-
 *   insensitive, can be in any order): Name (or "Full Name"), LinkedIn URL,
 *   Email. Extra columns are preserved as-is.
 *
 * OUTPUT:
 *   Writes a CSV with all original columns plus:
 *     - Waterfall Email (enriched email, blank if not found)
 *     - Waterfall Email Source ("LeadMagic", "Prospeo", or blank)
 *     - Waterfall Mobile (enriched mobile, blank if not found)
 *     - Waterfall Mobile Source ("LeadMagic", "Prospeo", or blank)
 *   Also prints a summary table to stdout.
 *
 * EXIT CODES:
 *   0 - success (some or all enrichments may have returned null, that's OK)
 *   1 - configuration error (bad API key, missing args, can't read input)
 *   2 - all API calls failed (network issue or both keys invalid)
 */

'use strict';

const https = require('https');
const fs = require('fs');
const path = require('path');

// Load API keys from sibling config.js
let config;
try {
  config = require('./config.js');
} catch (err) {
  console.error('ERROR: could not load config.js. It must be in the same directory as this script.');
  console.error('Details:', err.message);
  process.exit(1);
}
const { LEADMAGIC_API_KEY, PROSPEO_API_KEY } = config;

if (!LEADMAGIC_API_KEY || LEADMAGIC_API_KEY === 'REPLACE_ME') {
  console.error('ERROR: LEADMAGIC_API_KEY is not set in config.js.');
  process.exit(1);
}
if (!PROSPEO_API_KEY || PROSPEO_API_KEY === 'REPLACE_ME') {
  console.error('ERROR: PROSPEO_API_KEY is not set in config.js.');
  process.exit(1);
}

// ---- CLI args ----
const args = process.argv.slice(2);
if (args.length < 2) {
  console.error('Usage: node mobile_waterfall.js <input.csv> <mode> [output.csv]');
  console.error('  mode: "email", "mobile", or "both"');
  process.exit(1);
}
const inputPath = args[0];
const mode = args[1].toLowerCase();
const outputPath = args[2] || (() => {
  const ext = path.extname(inputPath);
  const base = inputPath.slice(0, -ext.length);
  return `${base}_waterfalled${ext || '.csv'}`;
})();

if (!['email', 'mobile', 'both'].includes(mode)) {
  console.error(`ERROR: mode must be "email", "mobile", or "both" (got "${mode}")`);
  process.exit(1);
}
const wantEmail = mode === 'email' || mode === 'both';
const wantMobile = mode === 'mobile' || mode === 'both';

// ---- CSV parsing (minimal, handles quoted fields with commas/newlines) ----
function parseCSV(text) {
  const rows = [];
  let row = [];
  let field = '';
  let inQuotes = false;
  for (let i = 0; i < text.length; i++) {
    const c = text[i];
    if (inQuotes) {
      if (c === '"' && text[i + 1] === '"') {
        field += '"'; i++;
      } else if (c === '"') {
        inQuotes = false;
      } else {
        field += c;
      }
    } else {
      if (c === '"') {
        inQuotes = true;
      } else if (c === ',') {
        row.push(field); field = '';
      } else if (c === '\n' || c === '\r') {
        if (c === '\r' && text[i + 1] === '\n') i++;
        row.push(field); field = '';
        if (row.length > 1 || row[0] !== '') rows.push(row);
        row = [];
      } else {
        field += c;
      }
    }
  }
  if (field !== '' || row.length > 0) {
    row.push(field);
    if (row.length > 1 || row[0] !== '') rows.push(row);
  }
  return rows;
}

function csvEscape(value) {
  if (value === null || value === undefined) return '';
  const s = String(value);
  if (s.includes(',') || s.includes('"') || s.includes('\n') || s.includes('\r')) {
    return `"${s.replace(/"/g, '""')}"`;
  }
  return s;
}

function rowsToCSV(headers, rows) {
  const lines = [headers.map(csvEscape).join(',')];
  for (const row of rows) {
    lines.push(headers.map(h => csvEscape(row[h] ?? '')).join(','));
  }
  return lines.join('\n') + '\n';
}

// ---- HTTP helper using built-in https ----
function postJSON(urlStr, headers, body) {
  return new Promise((resolve, reject) => {
    const url = new URL(urlStr);
    const data = JSON.stringify(body);
    const options = {
      hostname: url.hostname,
      port: url.port || 443,
      path: url.pathname + url.search,
      method: 'POST',
      headers: Object.assign({}, headers, {
        'Content-Type': 'application/json',
        'Content-Length': Buffer.byteLength(data),
      }),
    };
    const req = https.request(options, (res) => {
      let chunks = [];
      res.on('data', (chunk) => chunks.push(chunk));
      res.on('end', () => {
        const raw = Buffer.concat(chunks).toString('utf8');
        let parsed = null;
        try { parsed = JSON.parse(raw); } catch (e) { /* not JSON */ }
        resolve({ statusCode: res.statusCode, raw, json: parsed });
      });
    });
    req.on('error', reject);
    req.setTimeout(30000, () => {
      req.destroy(new Error('Request timed out after 30s'));
    });
    req.write(data);
    req.end();
  });
}

// ---- Provider calls ----
async function leadmagicMobile(linkedinUrl, email) {
  const body = {};
  if (linkedinUrl) body.profile_url = linkedinUrl;
  if (email) body.work_email = email;
  if (Object.keys(body).length === 0) return { mobile: null, status: 'no_input' };
  try {
    const res = await postJSON('https://api.leadmagic.io/mobile-finder', { 'X-API-Key': LEADMAGIC_API_KEY }, body);
    if (res.statusCode >= 200 && res.statusCode < 300 && res.json) {
      // Lead Magic field names per their API: mobile_number, sometimes nested
      const mobile = res.json.mobile_number || res.json.mobile || res.json.phone || null;
      return { mobile, status: mobile ? 'hit' : 'no_match' };
    }
    return { mobile: null, status: `http_${res.statusCode}`, raw: res.raw.slice(0, 200) };
  } catch (err) {
    return { mobile: null, status: 'error', raw: err.message };
  }
}

async function leadmagicEmail(name, linkedinUrl, domain) {
  // Lead Magic email finder typically wants first/last + domain or LinkedIn URL
  const body = {};
  if (linkedinUrl) body.profile_url = linkedinUrl;
  if (name) {
    const parts = name.trim().split(/\s+/);
    if (parts.length >= 2) {
      body.first_name = parts[0];
      body.last_name = parts.slice(1).join(' ');
    } else {
      body.first_name = name;
    }
  }
  if (domain) body.domain = domain;
  if (Object.keys(body).length === 0) return { email: null, status: 'no_input' };
  try {
    const res = await postJSON('https://api.leadmagic.io/email-finder', { 'X-API-Key': LEADMAGIC_API_KEY }, body);
    if (res.statusCode >= 200 && res.statusCode < 300 && res.json) {
      const email = res.json.email || res.json.work_email || null;
      return { email, status: email ? 'hit' : 'no_match' };
    }
    return { email: null, status: `http_${res.statusCode}`, raw: res.raw.slice(0, 200) };
  } catch (err) {
    return { email: null, status: 'error', raw: err.message };
  }
}

async function prospeoEnrich(name, linkedinUrl, email, domain, wantMobile) {
  // Prospeo /enrich-person — single endpoint that returns both email and mobile
  const data = {};
  if (linkedinUrl) data.linkedin_url = linkedinUrl;
  else if (email) data.email = email;
  else if (name) {
    data.full_name = name;
    if (domain) data.company_website = domain;
  }
  if (Object.keys(data).length === 0) return { email: null, mobile: null, status: 'no_input' };

  const body = { data };
  if (wantMobile) body.enrich_mobile = true;

  try {
    const res = await postJSON('https://api.prospeo.io/enrich-person', { 'X-KEY': PROSPEO_API_KEY }, body);
    if (res.json && res.json.error) {
      return { email: null, mobile: null, status: res.json.error_code || 'error', raw: res.raw.slice(0, 200) };
    }
    if (res.statusCode >= 200 && res.statusCode < 300 && res.json) {
      const person = res.json.person || {};
      const emailObj = person.email || {};
      const mobileObj = person.mobile || {};
      const enrichedEmail = (emailObj.revealed && emailObj.email) ? emailObj.email : null;
      const enrichedMobile = (mobileObj.revealed && (mobileObj.mobile_international || mobileObj.mobile)) || null;
      return {
        email: enrichedEmail,
        mobile: enrichedMobile,
        status: 'ok',
      };
    }
    return { email: null, mobile: null, status: `http_${res.statusCode}`, raw: res.raw.slice(0, 200) };
  } catch (err) {
    return { email: null, mobile: null, status: 'error', raw: err.message };
  }
}

// ---- Main waterfall logic ----
async function waterfallContact(contact) {
  const linkedinUrl = contact.linkedin_url || '';
  const existingEmail = contact.email || '';
  const name = contact.name || '';
  const domain = contact.domain || (() => {
    if (existingEmail.includes('@')) return existingEmail.split('@')[1];
    return '';
  })();

  let resultEmail = '';
  let resultEmailSource = '';
  let resultMobile = '';
  let resultMobileSource = '';

  // Step 1: Lead Magic for whichever fields are wanted and missing
  if (wantMobile) {
    const lm = await leadmagicMobile(linkedinUrl, existingEmail);
    if (lm.mobile) {
      resultMobile = lm.mobile;
      resultMobileSource = 'LeadMagic';
    }
  }
  if (wantEmail && !existingEmail) {
    const lm = await leadmagicEmail(name, linkedinUrl, domain);
    if (lm.email) {
      resultEmail = lm.email;
      resultEmailSource = 'LeadMagic';
    }
  }

  // Step 2: Prospeo for anything still missing — single call returns both
  const stillNeedMobile = wantMobile && !resultMobile;
  const stillNeedEmail = wantEmail && !existingEmail && !resultEmail;
  if (stillNeedMobile || stillNeedEmail) {
    const ps = await prospeoEnrich(name, linkedinUrl, existingEmail, domain, stillNeedMobile);
    if (stillNeedMobile && ps.mobile) {
      resultMobile = ps.mobile;
      resultMobileSource = 'Prospeo';
    }
    if (stillNeedEmail && ps.email) {
      resultEmail = ps.email;
      resultEmailSource = 'Prospeo';
    }
  }

  return {
    'Waterfall Email': resultEmail,
    'Waterfall Email Source': resultEmailSource,
    'Waterfall Mobile': resultMobile,
    'Waterfall Mobile Source': resultMobileSource,
  };
}

// ---- Entrypoint ----
async function main() {
  // Read input CSV
  let rawCsv;
  try {
    rawCsv = fs.readFileSync(inputPath, 'utf8');
  } catch (err) {
    console.error(`ERROR: cannot read input file ${inputPath}: ${err.message}`);
    process.exit(1);
  }
  const rows = parseCSV(rawCsv);
  if (rows.length < 2) {
    console.error('ERROR: input CSV has no data rows');
    process.exit(1);
  }
  const headers = rows[0];
  const records = rows.slice(1).map(row => {
    const obj = {};
    headers.forEach((h, i) => { obj[h] = row[i] || ''; });
    return obj;
  });

  // Find columns by case-insensitive match
  const findCol = (...candidates) => {
    for (const cand of candidates) {
      const found = headers.find(h => h && h.toLowerCase().trim() === cand.toLowerCase().trim());
      if (found) return found;
    }
    return null;
  };
  const nameCol = findCol('Name', 'Full Name', 'Contact Name');
  const linkedinCol = findCol('LinkedIn URL', 'LinkedIn', 'linkedin_url', 'Profile URL');
  const emailCol = findCol('Email', 'Work Email', 'email');

  if (!nameCol && !linkedinCol && !emailCol) {
    console.error('ERROR: input CSV must have at least one of: Name, LinkedIn URL, or Email column');
    process.exit(1);
  }

  console.log(`\nWaterfall: ${records.length} contacts | mode=${mode} | Lead Magic → Prospeo`);
  console.log(`Output: ${outputPath}\n`);

  // Add new columns to header (if not already present)
  const newCols = ['Waterfall Email', 'Waterfall Email Source', 'Waterfall Mobile', 'Waterfall Mobile Source'];
  for (const col of newCols) {
    if (!headers.includes(col)) headers.push(col);
  }

  // Run waterfall on each contact (sequential to be polite to APIs)
  const enriched = [];
  let lmEmailHits = 0, prospeoEmailHits = 0;
  let lmMobileHits = 0, prospeoMobileHits = 0;
  let totalApiAttempts = 0;
  let totalApiFails = 0;

  for (let i = 0; i < records.length; i++) {
    const r = records[i];
    const contact = {
      name: nameCol ? r[nameCol] : '',
      linkedin_url: linkedinCol ? r[linkedinCol] : '',
      email: emailCol ? r[emailCol] : '',
    };
    process.stdout.write(`[${i + 1}/${records.length}] ${contact.name || contact.email || contact.linkedin_url}... `);

    let result;
    try {
      result = await waterfallContact(contact);
      totalApiAttempts++;
    } catch (err) {
      console.log(`ERROR: ${err.message}`);
      result = { 'Waterfall Email': '', 'Waterfall Email Source': '', 'Waterfall Mobile': '', 'Waterfall Mobile Source': '' };
      totalApiFails++;
    }

    // Track sources for summary
    if (result['Waterfall Email Source'] === 'LeadMagic') lmEmailHits++;
    if (result['Waterfall Email Source'] === 'Prospeo') prospeoEmailHits++;
    if (result['Waterfall Mobile Source'] === 'LeadMagic') lmMobileHits++;
    if (result['Waterfall Mobile Source'] === 'Prospeo') prospeoMobileHits++;

    const summary = [];
    if (wantEmail && result['Waterfall Email']) summary.push(`email:${result['Waterfall Email Source']}`);
    if (wantMobile && result['Waterfall Mobile']) summary.push(`mobile:${result['Waterfall Mobile Source']}`);
    console.log(summary.length ? summary.join(' ') : '(no hits)');

    enriched.push(Object.assign({}, r, result));
  }

  // Write output CSV
  const csvOut = rowsToCSV(headers, enriched);
  fs.writeFileSync(outputPath, csvOut, 'utf8');

  // Summary
  const total = records.length;
  console.log(`\n${'='.repeat(60)}`);
  console.log(`Done. Wrote ${outputPath}`);
  if (wantEmail) {
    const totalEmailHits = lmEmailHits + prospeoEmailHits;
    console.log(`  Email waterfall: ${totalEmailHits}/${total} hits (LM: ${lmEmailHits}, Prospeo: ${prospeoEmailHits})`);
  }
  if (wantMobile) {
    const totalMobileHits = lmMobileHits + prospeoMobileHits;
    console.log(`  Mobile waterfall: ${totalMobileHits}/${total} hits (LM: ${lmMobileHits}, Prospeo: ${prospeoMobileHits})`);
  }
  if (totalApiFails > 0) {
    console.log(`  API failures: ${totalApiFails}/${total} (network or auth issues)`);
  }
  console.log(`${'='.repeat(60)}\n`);

  // Exit code: 0 if anything worked, 2 if all API calls failed
  if (totalApiFails === total) process.exit(2);
  process.exit(0);
}

main().catch(err => {
  console.error('FATAL:', err);
  process.exit(1);
});
