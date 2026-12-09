window.addEventListener('load', () => document.fonts.ready.then(() => {
  const sec = document.querySelector('section');
  const out = {items: [], notes: (sec.querySelector('aside')||{}).textContent || ''};
  const px = v => parseFloat(v) || 0;
  const visible = c => c && c !== 'transparent' && !/rgba\(.*,\s*0\)$/.test(c);
  const INLINE = new Set(['B','SPAN','BR','STRONG','EM','I','A']);
  function runs(el) {
    const r = [];
    (function walk(n, st) {
      for (const c of n.childNodes) {
        if (c.nodeType === 3) { if (c.textContent.length) r.push({t: c.textContent.replace(/\s+/g,' '), ff: st.fontFamily, fs: px(st.fontSize), color: st.color}); }
        else if (c.nodeName === 'BR') r.push({t: '\n'});
        else if (c.nodeType === 1 && INLINE.has(c.nodeName)) walk(c, getComputedStyle(c));
      }
    })(el, getComputedStyle(el));
    if (r.length) { r[0].t = r[0].t.replace(/^\s+/,''); r[r.length-1].t = r[r.length-1].t.replace(/\s+$/,''); }
    return r.filter(x => x.t !== '');
  }
  function rect(el) { const b = el.getBoundingClientRect(); return [b.left, b.top, b.width, b.height]; }
  function visit(el) {
    if (el.nodeName === 'ASIDE') return;
    const st = getComputedStyle(el);
    if (st.display === 'none') return;
    const R = rect(el);
    if (el.nodeName === 'IMG') { out.items.push({k:'img', r:R}); return; }
    if (el.nodeName === 'X-SHAPE') { out.items.push({k:'arrow', r:R, bg: el.style.background || st.backgroundColor}); return; }
    if (el !== sec && el.nodeName !== 'TABLE' && el.nodeName !== 'TBODY') {
      const bw = ['Top','Right','Bottom','Left'].map(s => px(st['border'+s+'Width']));
      const bc = ['Top','Right','Bottom','Left'].map(s => st['border'+s+'Color']);
      if (visible(st.backgroundColor) || bw.some(w => w > 0))
        out.items.push({k:'box', r:R, bg: visible(st.backgroundColor) ? st.backgroundColor : null, bw, bc, rad: px(st.borderTopLeftRadius)});
    }
    const hasText = [...el.childNodes].some(c => c.nodeType === 3 && c.textContent.trim());
    if (el.classList.contains('pg')) {
      const idx = [...document.querySelectorAll('.pg')].indexOf(el);
      out.items.push({k:'text', r:R, pad:[0,0,0,0], align:'right', lh: px(st.lineHeight)||px(st.fontSize)*1.2, nowrap:true, li:false, valign: 'middle',
        runs:[{t:'__PG__', ff: st.fontFamily, fs: px(st.fontSize), color: st.color}]});
    } else if (hasText) {
      const pad = ['Top','Right','Bottom','Left'].map(s => px(st['padding'+s]) + px(st['border'+s+'Width']));
      const lh = st.lineHeight === 'normal' ? px(st.fontSize)*1.2 : px(st.lineHeight);
      const li = el.nodeName === 'LI';
      const ulpad = li ? px(getComputedStyle(el.parentElement).paddingLeft) : 0;
      out.items.push({k:'text', r:R, pad, align: st.textAlign, lh, nowrap: st.whiteSpace === 'nowrap', li, ulpad,
        valign: (el.nodeName==='TD'||el.nodeName==='TH') ? 'middle' : 'top', runs: runs(el)});
    }
    for (const c of el.children) if (!INLINE.has(c.nodeName) || c.nodeName === 'IMG') visit(c);
  }
  out.bg = getComputedStyle(sec).backgroundColor;
  visit(sec);
  const pre = document.createElement('pre'); pre.id = 'OUT'; pre.textContent = JSON.stringify(out);
  document.body.appendChild(pre);
}));
