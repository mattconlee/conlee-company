/* The Conlee Company: site behavior. One file, features enabled by data attributes.
   Concept site: forms never transmit. Some progress is kept in localStorage so it can resume. */
(function () {
  'use strict';
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;

  var store = {
    get: function (k, d) { try { var v = localStorage.getItem(k); return v === null ? d : JSON.parse(v); } catch (e) { return d; } },
    set: function (k, v) { try { localStorage.setItem(k, JSON.stringify(v)); return true; } catch (e) { return false; } },
    del: function (k) { try { localStorage.removeItem(k); } catch (e) {} }
  };
  function jsonData(id) { var el = document.getElementById(id); if (!el) return null; try { return JSON.parse(el.textContent); } catch (e) { return null; } }
  function el(tag, attrs, text) {
    var n = document.createElement(tag);
    if (attrs) Object.keys(attrs).forEach(function (k) { if (k === 'cls') n.className = attrs[k]; else n.setAttribute(k, attrs[k]); });
    if (text != null) n.textContent = text;
    return n;
  }
  function icon(id) {
    var s = document.createElementNS('http://www.w3.org/2000/svg', 'svg');
    s.setAttribute('class', 'ico'); s.setAttribute('aria-hidden', 'true');
    var u = document.createElementNS('http://www.w3.org/2000/svg', 'use');
    u.setAttribute('href', '#' + id); s.appendChild(u); return s;
  }

  /* toast + clipboard */
  var toastT;
  function toast(msg) {
    var t = $('[data-toast]'); if (!t) return;
    $('span', t).textContent = msg; t.hidden = false;
    clearTimeout(toastT); toastT = setTimeout(function () { t.hidden = true; }, 3200);
  }
  function copyText(text, done) {
    function fallback() {
      var ta = el('textarea'); ta.value = text; ta.setAttribute('readonly', ''); ta.style.position = 'fixed'; ta.style.opacity = '0';
      document.body.appendChild(ta); ta.select();
      var ok = false; try { ok = document.execCommand('copy'); } catch (e) {}
      document.body.removeChild(ta); done(ok);
    }
    try {
      if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(text).then(function () { done(true); }, fallback);
      else fallback();
    } catch (e) { fallback(); }
  }
  $$('[data-copy]').forEach(function (b) {
    b.addEventListener('click', function () { var v = b.getAttribute('data-copy'); copyText(v, function (ok) { toast(ok ? 'Copied ' + v : 'Select and copy ' + v); }); });
  });

  /* privacy page: clear data saved on this device */
  $$('[data-clear-local]').forEach(function (b) {
    b.addEventListener('click', function () {
      var n = 0, out = $('[data-clear-status]');
      try { Object.keys(localStorage).forEach(function (k) { if (k.indexOf('cnl-') === 0) { localStorage.removeItem(k); n++; } }); } catch (e) {}
      if (out) out.textContent = n ? 'Removed ' + n + ' saved item' + (n === 1 ? '' : 's') + ' from this device.' : 'Nothing was saved on this device.';
    });
  });

  /* hash params (plain #key=value&key=value) */
  function readHash() {
    var o = {}; var h = location.hash.replace(/^#/, '');
    if (!h || h.indexOf('=') < 0) return o;
    h.split('&').forEach(function (p) { var kv = p.split('='); if (kv[0]) o[decodeURIComponent(kv[0])] = decodeURIComponent(kv[1] || ''); });
    return o;
  }
  function writeHash(o) {
    var s = Object.keys(o).filter(function (k) { return o[k] && o[k] !== 'all'; }).map(function (k) { return encodeURIComponent(k) + '=' + encodeURIComponent(o[k]); }).join('&');
    var url = location.pathname + location.search + (s ? '#' + s : '');
    try { history.replaceState(null, '', url); } catch (e) { if (s) location.hash = s; }
  }

  /* number formatting */
  function num(v) { if (v == null) return NaN; var n = parseFloat(String(v).replace(/[^0-9.\-]/g, '')); return isNaN(n) ? NaN : n; }
  function money(n) {
    if (isNaN(n)) return '–';
    if (n >= 1e9) return '$' + (n / 1e9).toFixed(n >= 1e10 ? 0 : 1).replace(/\.0$/, '') + 'B';
    if (n >= 1e6) return '$' + (n / 1e6).toFixed(n >= 1e7 ? 0 : 1).replace(/\.0$/, '') + 'M';
    if (n >= 1e3) return '$' + Math.round(n / 1e3) + 'K';
    return '$' + Math.round(n);
  }
  function commas(n) { return isNaN(n) ? '' : Math.round(n).toLocaleString('en-US'); }

  /* ---------- dates: bid dates are sample data anchored to Dec 11, 2026.
     If the site is viewed later, shift every date by whole weeks so the board stays current. */
  var BASE = Date.UTC(2026, 11, 11);
  var WEEK = 7 * 864e5;
  var SHIFT = Math.max(0, Math.floor((Date.now() - BASE) / WEEK)) * WEEK;
  var TZOFF = { ET: 5, CT: 6, MST: 7, MT: 7 };
  function parseLocal(iso) { var m = /^(\d{4})-(\d{2})-(\d{2})(?:T(\d{2}):(\d{2}))?/.exec(iso || ''); if (!m) return null; return Date.UTC(+m[1], +m[2] - 1, +m[3], +(m[4] || 0), +(m[5] || 0)) + SHIFT; }
  var DAYS = ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'];
  var MONS = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'];
  function fmtLocal(iso, withTime) {
    var t = parseLocal(iso); if (t == null) return iso; var d = new Date(t);
    var s = DAYS[d.getUTCDay()] + ', ' + MONS[d.getUTCMonth()] + ' ' + d.getUTCDate();
    if (withTime && /T/.test(iso)) { var h = d.getUTCHours(); s += ', ' + (h % 12 || 12) + ':' + String(d.getUTCMinutes()).padStart(2, '0') + ' ' + (h < 12 ? 'a.m.' : 'p.m.'); }
    return s;
  }
  function utcOf(iso, tz) { var t = parseLocal(iso); return t == null ? null : t + (TZOFF[tz] || 5) * 36e5; }
  function countdown(iso, tz) {
    var diff = utcOf(iso, tz) - Date.now();
    if (diff <= 0) return { t: 'Closed', soon: false, closed: true };
    var d = Math.floor(diff / 864e5), h = Math.floor(diff % 864e5 / 36e5), m = Math.floor(diff % 36e5 / 6e4);
    var t = d >= 2 ? 'Due in ' + d + ' days' : d === 1 ? 'Due in 1 day, ' + h + ' h' : 'Due in ' + h + ' h ' + m + ' min';
    return { t: t, soon: diff < 7 * 864e5 };
  }
  function runDates() {
    $$('[data-shift]').forEach(function (n) { n.textContent = fmtLocal(n.getAttribute('data-shift'), n.getAttribute('data-fmt') === 'dt'); });
    $$('[data-countdown]').forEach(function (n) {
      var c = countdown(n.getAttribute('data-countdown'), n.getAttribute('data-tz'));
      n.textContent = c.t; n.classList.toggle('cd-soon', !!c.soon);
    });
  }
  runDates(); setInterval(runDates, 60000);

  /* ---------- demo banner */
  var demo = $('[data-demo]');
  if (demo) {
    try { if (sessionStorage.getItem('cnl-demo-x')) demo.hidden = true; } catch (e) {}
    $('[data-demo-x]', demo).addEventListener('click', function () { demo.hidden = true; try { sessionStorage.setItem('cnl-demo-x', '1'); } catch (e) {} });
  }

  /* ---------- header */
  var hdr = $('[data-hdr]');
  if (hdr) {
    var onScroll = function () { hdr.classList.toggle('stuck', window.scrollY > 40); };
    window.addEventListener('scroll', onScroll, { passive: true }); onScroll();
  }
  var megas = $$('[data-mega]');
  function closeMegas(except) { megas.forEach(function (b) { if (b !== except) { b.setAttribute('aria-expanded', 'false'); b.parentNode.classList.remove('open'); } }); }
  megas.forEach(function (b) {
    var li = b.parentNode, t;
    function open() { closeMegas(b); b.setAttribute('aria-expanded', 'true'); li.classList.add('open'); }
    function close() { b.setAttribute('aria-expanded', 'false'); li.classList.remove('open'); }
    b.addEventListener('click', function () { if (li.classList.contains('open')) close(); else open(); });
    if (matchMedia('(hover: hover) and (pointer: fine)').matches) {
      li.addEventListener('mouseenter', function () { clearTimeout(t); t = setTimeout(open, 90); });
      li.addEventListener('mouseleave', function () { clearTimeout(t); t = setTimeout(close, 160); });
    }
    li.addEventListener('focusout', function (e) { if (!li.contains(e.relatedTarget)) close(); });
    li.addEventListener('keydown', function (e) { if (e.key === 'Escape' && li.classList.contains('open')) { close(); b.focus(); } });
  });
  document.addEventListener('click', function (e) { if (!e.target.closest('.nav')) closeMegas(); });

  var burger = $('[data-burger]'), mnav = $('#mnav');
  if (burger && mnav) {
    var closeM = function () { mnav.hidden = true; burger.setAttribute('aria-expanded', 'false'); document.body.style.overflow = ''; burger.focus(); };
    burger.addEventListener('click', function () { mnav.hidden = false; burger.setAttribute('aria-expanded', 'true'); document.body.style.overflow = 'hidden'; $('[data-mnav-x]').focus(); });
    $('[data-mnav-x]').addEventListener('click', closeM);
    mnav.addEventListener('keydown', function (e) { if (e.key === 'Escape') closeM(); });
    $$('a', mnav).forEach(function (a) { a.addEventListener('click', function () { document.body.style.overflow = ''; }); });
  }

  /* ---------- dialogs */
  function openDlg(d) { if (!d) return; if (typeof d.showModal === 'function') { if (!d.open) d.showModal(); } else d.setAttribute('open', ''); }
  function closeDlg(d) { if (!d) return; if (typeof d.close === 'function') d.close(); else d.removeAttribute('open'); }
  $$('dialog.dlg').forEach(function (d) {
    d.addEventListener('click', function (e) { if (e.target === d) closeDlg(d); });
  });

  /* ---------- form validation */
  var EMAIL = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;
  function setErr(input, msg) {
    var id = input.id || ('pq-' + input.name);
    var e = document.getElementById(id + '-e');
    if (msg) { input.setAttribute('aria-invalid', 'true'); if (e) { e.textContent = msg; input.setAttribute('aria-describedby', e.id); } }
    else { input.removeAttribute('aria-invalid'); if (e) e.textContent = ''; }
  }
  function checkField(input) {
    var v = (input.value || '').trim(), label = input.getAttribute('data-req') || (input.labels && input.labels[0] ? input.labels[0].textContent.replace('*', '').trim() : 'This field');
    if (input.required && !v) return 'Enter ' + label.charAt(0).toLowerCase() + label.slice(1) + '.';
    if (v && input.type === 'email' && !EMAIL.test(v)) return 'Enter a valid email address, like name@company.com.';
    if (v && input.type === 'url' && !/^https?:\/\/[^\s.]+\.[^\s]+$/.test(v)) return 'Enter a full web address starting with https://';
    if (v && input.hasAttribute('data-fein') && !/^\d{2}-?\d{7}$/.test(v)) return 'Use the format 12-3456789.';
    if (v && input.autocomplete === 'postal-code' && !/^\d{5}(-?\d{4})?$/.test(v)) return 'Enter a five-digit ZIP code.';
    if (v && input.type === 'tel' && v.replace(/\D/g, '').length < 10) return 'Enter a 10-digit phone number.';
    if (v && input.hasAttribute('data-year') && !(+v >= 1850 && +v <= 2026)) return 'Enter a four-digit year.';
    return '';
  }
  function validateForm(form) {
    var first = null;
    $$('input[required], select[required], textarea[required]', form).forEach(function (i) {
      if (i.type === 'radio') return;
      var m = checkField(i); setErr(i, m); if (m && !first) first = i;
    });
    $$('input[type=radio][required]', form).forEach(function (r) {
      var grp = $$('input[name="' + r.name + '"]', form), ok = grp.some(function (x) { return x.checked; });
      var e = document.getElementById(form.getAttribute('data-errp') + r.name + '-e') || (r.closest('fieldset') && $('.err', r.closest('fieldset')));
      if (e) e.textContent = ok ? '' : 'Choose one option.';
      if (!ok && !first) first = r;
    });
    $$('input[type=email]:not([required])', form).forEach(function (i) { var m = checkField(i); setErr(i, m); if (m && !first) first = i; });
    if (first) first.focus();
    return !first;
  }
  document.addEventListener('input', function (e) { var t = e.target; if (t.getAttribute && t.getAttribute('aria-invalid') === 'true') setErr(t, checkField(t)); });

  /* ---------- file drop zones (kept in memory only) */
  var FILES = {};
  function sizeLabel(b) { return b > 1048576 ? (b / 1048576).toFixed(1) + ' MB' : Math.max(1, Math.round(b / 1024)) + ' KB'; }
  function renderFiles(key, onChange) {
    var list = $('[data-files="' + key + '"]'); if (!list) return;
    list.textContent = '';
    (FILES[key] || []).forEach(function (f, i) {
      var li = el('li'); li.appendChild(icon('i-doc'));
      li.appendChild(el('span', null, f.name)); li.appendChild(el('small', null, f.size ? sizeLabel(f.size) : 'Remembered'));
      var x = el('button', { type: 'button', 'aria-label': 'Remove ' + f.name }); x.appendChild(icon('i-close'));
      x.addEventListener('click', function () { FILES[key].splice(i, 1); renderFiles(key, onChange); if (onChange) onChange(); });
      li.appendChild(x); list.appendChild(li);
    });
  }
  function initDrops(onChange) {
    $$('[data-drop]').forEach(function (zone) {
      var input = $('input[type=file]', zone), key = input.getAttribute('data-file');
      function add(files) {
        FILES[key] = input.multiple ? (FILES[key] || []) : [];
        Array.prototype.forEach.call(files, function (f) { FILES[key].push({ name: f.name, size: f.size }); });
        renderFiles(key, onChange);
        var e = document.getElementById('pq-file-' + key + '-e') || document.getElementById('ap-' + key + '-e'); if (e) e.textContent = '';
        if (onChange) onChange();
      }
      input.addEventListener('change', function () { add(input.files); input.value = ''; });
      ['dragenter', 'dragover'].forEach(function (ev) { zone.addEventListener(ev, function (e) { e.preventDefault(); zone.classList.add('over'); }); });
      ['dragleave', 'drop'].forEach(function (ev) { zone.addEventListener(ev, function (e) { e.preventDefault(); zone.classList.remove('over'); }); });
      zone.addEventListener('drop', function (e) { if (e.dataTransfer && e.dataTransfer.files.length) add(e.dataTransfer.files); });
    });
  }

  /* ---------- tooltips for maps and charts */
  function placeTip(tip, box, target, title, sub) {
    tip.textContent = ''; tip.appendChild(el('strong', null, title)); if (sub) tip.appendChild(el('small', null, sub));
    var b = box.getBoundingClientRect(), r = target.getBoundingClientRect();
    tip.hidden = false;
    var x = r.left + r.width / 2 - b.left, y = r.top - b.top;
    var w = tip.offsetWidth / 2;
    x = Math.max(w + 4, Math.min(b.width - w - 4, x));
    tip.style.left = x + 'px'; tip.style.top = y + 'px';
  }
  $$('.map-box').forEach(function (box) {
    var tip = $('[data-tip-el]', box); if (!tip) return;
    $$('[data-tip]', box).forEach(function (n) {
      var show = function () { placeTip(tip, box, n, n.getAttribute('data-tip'), n.getAttribute('data-sub')); };
      n.addEventListener('mouseenter', show); n.addEventListener('focus', show);
      n.addEventListener('mouseleave', function () { tip.hidden = true; }); n.addEventListener('blur', function () { tip.hidden = true; });
    });
  });
  $$('[data-chartwrap]').forEach(function (fig) {
    var tip = $('.chart-tip', fig); if (!tip) return;
    $$('.bar', fig).forEach(function (g) {
      var path = $('i', g) || g;
      var show = function () { placeTip(tip, fig, path, g.getAttribute('data-val'), g.getAttribute('data-tip')); };
      g.addEventListener('mouseenter', show); g.addEventListener('focus', show);
      g.addEventListener('mouseleave', function () { tip.hidden = true; }); g.addEventListener('blur', function () { tip.hidden = true; });
    });
  });

  /* map market filter (home) */
  $$('[data-mapwrap]').forEach(function (w) {
    var chips = $$('[data-mf]', w);
    chips.forEach(function (c) {
      c.addEventListener('click', function () {
        var v = c.getAttribute('data-mf');
        chips.forEach(function (x) { var on = x === c; x.classList.toggle('on', on); x.setAttribute('aria-pressed', on ? 'true' : 'false'); });
        $$('[data-m]', w).forEach(function (n) { n.classList.toggle('faded', v !== 'all' && n.getAttribute('data-m') !== v); });
      });
    });
  });

  /* ---------- projects explorer */
  var xp = $('[data-explorer]');
  if (xp) {
    var st = { market: 'all', delivery: 'all', region: 'all', status: 'all', view: 'grid' };
    var h0 = readHash(); Object.keys(st).forEach(function (k) { if (h0[k]) st[k] = h0[k]; });
    var cards = $$('.pcard', xp), feats = $$('[data-xmap] .m-feat a', xp), dots = $$('[data-xmap] .dot', xp);
    var apply = function () {
      $$('[data-xf="market"]').forEach(function (c) { var on = c.getAttribute('data-v') === st.market; c.classList.toggle('on', on); c.setAttribute('aria-pressed', on ? 'true' : 'false'); });
      $$('[data-xsel]').forEach(function (s) { s.value = st[s.getAttribute('data-xsel')]; if (!s.value) { s.value = 'all'; st[s.getAttribute('data-xsel')] = 'all'; } });
      var n = 0, match = {};
      cards.forEach(function (c) {
        var ok = ['market', 'delivery', 'region', 'status'].every(function (k) { return st[k] === 'all' || c.getAttribute('data-' + k) === st[k]; });
        c.hidden = !ok; if (ok) { n++; match[$('a', c).getAttribute('href')] = 1; }
      });
      feats.forEach(function (a) { a.classList.toggle('faded', !match[a.getAttribute('href')]); });
      dots.forEach(function (d) { d.classList.toggle('faded', st.market !== 'all' && d.getAttribute('data-m') !== st.market); });
      $('[data-xn]').textContent = n; $('[data-xl]').textContent = n === 1 ? 'project' : 'projects';
      var filtered = ['market', 'delivery', 'region', 'status'].some(function (k) { return st[k] !== 'all'; });
      $$('[data-xreset]').forEach(function (b) { b.hidden = !filtered; });
      $('[data-xempty]').hidden = n > 0;
      $$('[data-view]').forEach(function (b) { b.setAttribute('aria-pressed', b.getAttribute('data-view') === st.view ? 'true' : 'false'); });
      $('[data-xgrid]').hidden = st.view !== 'grid';
      $('[data-xmap]').hidden = st.view !== 'map';
      writeHash(st.view === 'grid' ? Object.assign({}, st, { view: '' }) : st);
    };
    $$('[data-xf="market"]').forEach(function (c) { c.addEventListener('click', function () { st.market = c.getAttribute('data-v'); apply(); }); });
    $$('[data-xsel]').forEach(function (s) { s.addEventListener('change', function () { st[s.getAttribute('data-xsel')] = s.value; apply(); }); });
    $$('[data-view]').forEach(function (b) { b.addEventListener('click', function () { st.view = b.getAttribute('data-view'); apply(); }); });
    $$('[data-xreset]').forEach(function (b) { b.addEventListener('click', function () { st.market = st.delivery = st.region = st.status = 'all'; apply(); }); });
    apply();
  }

  /* expose helpers to part two */
  window.CNL = { $: $, $$: $$, el: el, icon: icon, store: store, jsonData: jsonData, toast: toast, copyText: copyText, readHash: readHash, writeHash: writeHash,
    num: num, money: money, commas: commas, fmtLocal: fmtLocal, parseLocal: parseLocal, utcOf: utcOf, countdown: countdown, openDlg: openDlg, closeDlg: closeDlg,
    setErr: setErr, checkField: checkField, validateForm: validateForm, FILES: FILES, renderFiles: renderFiles, initDrops: initDrops, reduce: reduce, SHIFT: SHIFT, TZOFF: TZOFF };
})();

/* ===== Part two: page tools ===== */
(function () {
  'use strict';
  var C = window.CNL; if (!C) return;
  var $ = C.$, $$ = C.$$, el = C.el;

  /* ---------- Qualifications Room */
  var qnav = $('[data-qnav]');
  if (qnav) {
    var links = $$('a[href^="#"]', qnav), map = {};
    links.forEach(function (a) { map[a.getAttribute('href').slice(1)] = a; });
    var secs = Object.keys(map).map(function (id) { return document.getElementById(id); }).filter(Boolean);
    var spy = function () {
      var line = window.innerHeight * 0.35, cur = secs[0];
      secs.forEach(function (s) { if (s.getBoundingClientRect().top <= line) cur = s; });
      if ((window.innerHeight + window.scrollY) >= document.documentElement.scrollHeight - 4) cur = secs[secs.length - 1];
      links.forEach(function (a) { var on = a === map[cur.id]; a.classList.toggle('on', on); if (on) a.setAttribute('aria-current', 'location'); else a.removeAttribute('aria-current'); });
    };
    var ticking = false;
    window.addEventListener('scroll', function () { if (!ticking) { ticking = true; requestAnimationFrame(function () { ticking = false; spy(); }); } }, { passive: true });
    spy();
  }
  var qx = $('[data-qx]');
  if (qx) {
    var rows = $$('[data-qxt] tbody tr'), soqBtn = $('[data-qx-soq]');
    var setQ = function (v) {
      $$('.chip', qx).forEach(function (c) { var on = c.getAttribute('data-v') === v; c.classList.toggle('on', on); c.setAttribute('aria-pressed', on ? 'true' : 'false'); });
      var picks = [];
      rows.forEach(function (r) { var ok = v === 'all' || r.getAttribute('data-m') === v; r.hidden = !ok; if (ok) picks.push($('a', r).getAttribute('href').replace('projects/', '').replace('.html', '')); });
      soqBtn.setAttribute('href', 'soq.html#market=' + v + '&p=' + picks.slice(0, 6).join(','));
    };
    $$('.chip', qx).forEach(function (c) { c.addEventListener('click', function () { setQ(c.getAttribute('data-v')); }); });
    setQ('all');
  }
  var docdlg = $('#docdlg');
  if (docdlg) {
    var docform = $('[data-docform]', docdlg);
    $$('[data-docreq]').forEach(function (b) {
      b.addEventListener('click', function () {
        var v = b.getAttribute('data-docreq');
        $$('input[name=doc]', docform).forEach(function (i) { i.checked = i.value === v; });
        C.openDlg(docdlg);
      });
    });
    docform.addEventListener('submit', function (e) {
      e.preventDefault();
      if (!C.validateForm(docform)) return;
      var n = $$('input[name=doc]:checked', docform).length;
      C.closeDlg(docdlg); docform.reset();
      C.toast('Request received for ' + (n || 'your') + ' document' + (n === 1 ? '' : 's') + '. Concept site: nothing was sent.');
    });
  }

  /* ---------- SOQ builder */
  var tools = $('[data-soq-tools]');
  if (tools) {
    var FEATURED = ['st-adrian-north-tower', 'harmon-ridge-hs', 'volta-cell-module', 'hyperscale-dc-b2'];
    var chips = $$('[data-p]', tools), mkt = $('[data-soq="market"]'), forIn = $('[data-soq="for"]');
    var h = C.readHash();
    var sel = h.p ? h.p.split(',').filter(Boolean) : null;
    mkt.value = h.market && $('option[value="' + h.market + '"]', mkt) ? h.market : 'all';
    if (h['for']) forIn.value = h['for'];
    var marketPicks = function (m) {
      if (m === 'all') return FEATURED.slice();
      return chips.filter(function (c) { return c.getAttribute('data-m') === m; }).map(function (c) { return c.getAttribute('data-p'); });
    };
    if (!sel) sel = marketPicks(mkt.value);
    var titles = { all: 'National general contractor and construction manager' };
    $$('option', mkt).forEach(function (o) { if (o.value !== 'all') titles[o.value] = o.textContent + ' construction qualifications'; });
    var render = function () {
      var m = mkt.value;
      $('[data-soq-title]').textContent = titles[m];
      var who = forIn.value.trim(), fo = $('[data-soq-for-out]');
      fo.hidden = !who; fo.textContent = who ? 'Prepared for ' + who : '';
      $('[data-soq-lead]').hidden = m !== 'all';
      $$('[data-soq-mlead]').forEach(function (p) { p.hidden = p.getAttribute('data-soq-mlead') !== m; });
      chips.forEach(function (c) { var on = sel.indexOf(c.getAttribute('data-p')) > -1; c.classList.toggle('on', on); c.setAttribute('aria-pressed', on ? 'true' : 'false'); });
      var doc = $('.doc'), any = false;
      sel.forEach(function (s) { var d = $('[data-soq-p="' + s + '"]'); if (d) { d.hidden = false; d.parentNode.appendChild(d); any = true; } });
      $$('[data-soq-p]').forEach(function (d) { if (sel.indexOf(d.getAttribute('data-soq-p')) < 0) d.hidden = true; });
      var contact = $$('.doc-sec', doc).pop(); if (contact) doc.appendChild(contact);
      $('[data-soq-none]').hidden = any;
      C.writeHash({ market: m, p: sel.join(','), 'for': who });
    };
    chips.forEach(function (c) { c.addEventListener('click', function () { var p = c.getAttribute('data-p'), i = sel.indexOf(p); if (i > -1) sel.splice(i, 1); else sel.push(p); render(); }); });
    mkt.addEventListener('change', function () { sel = marketPicks(mkt.value); render(); });
    forIn.addEventListener('input', render);
    $('[data-soq-print]').addEventListener('click', function () {
      try { window.print(); } catch (e) {}
      var hint = $('[data-soq-hint]'); if (hint) { hint.classList.remove('muted'); hint.style.color = 'var(--ink)'; }
    });
    $('[data-soq-link]').addEventListener('click', function () { C.copyText(location.href, function (ok) { C.toast(ok ? 'Link copied. It opens this exact statement.' : 'Copy the address from your browser bar.'); }); });
    render();
  }

  /* ---------- Delivery Method Advisor */
  var adv = $('[data-advisor]'), AD = C.jsonData('adv-data');
  if (adv && AD) {
    var form = $('[data-adv-form]', adv), list = $('[data-adv-list]', adv);
    var hh = C.readHash();
    Object.keys(AD.w).forEach(function (q) { if (hh[q]) { var r = $('input[name="' + q + '"][value="' + hh[q] + '"]', form); if (r) r.checked = true; } });
    var answers = function () { var a = {}; Object.keys(AD.w).forEach(function (q) { var r = $('input[name="' + q + '"]:checked', form); if (r) a[q] = r.value; }); return a; };
    var ranked = [];
    var score = function () {
      var a = answers(), qs = Object.keys(a), max = qs.length * 3;
      var s = AD.order.map(function (k, i) {
        var t = 0, pros = [], cons = [];
        qs.forEach(function (q) { var w = AD.w[q][a[q]][i]; t += w; if (w >= 3) pros.push(AD.why[q][a[q]]); else if (w === 0) cons.push(AD.why[q][a[q]]); });
        if (a.proc === 'lowbid' && k !== 'dbb') t = t * 0.55;
        return { k: k, pct: max ? Math.round(t / max * 100) : 0, pros: pros, cons: cons };
      }).sort(function (x, y) { return y.pct - x.pct; });
      ranked = s;
      s.forEach(function (r, idx) {
        var li = $('[data-k="' + r.k + '"]', list); list.appendChild(li);
        li.classList.toggle('top', idx === 0);
        $('[data-sc]', li).textContent = r.pct + '%';
        $('.meter i', li).style.width = r.pct + '%';
        var why = $('[data-why]', li);
        if (idx < 2 && r.pros.length) why.textContent = 'Fits because ' + r.pros.slice(0, 2).join(', and ') + '.';
        else if (r.cons.length) why.textContent = 'Less suited because ' + r.cons[0] + (r.cons.length > 1 ? ', and ' + r.cons[1] : '') + '.';
        else why.textContent = 'A workable option for your answers.';
      });
      $('[data-adv-gate]').hidden = a.proc !== 'lowbid';
      $('[data-adv-cta]').setAttribute('href', 'contact.html#delivery=' + s[0].k);
      C.writeHash(a);
    };
    form.addEventListener('change', score);
    $('[data-adv-copy]').addEventListener('click', function () {
      var a = answers(), lines = ['Delivery Method Advisor summary (The Conlee Company)', ''];
      Object.keys(a).forEach(function (q) { lines.push(AD.qs[q] + ' ' + AD.labels[q][a[q]]); });
      lines.push(''); ranked.forEach(function (r, i) { lines.push((i + 1) + '. ' + AD.names[r.k] + ': ' + r.pct + '% fit'); });
      lines.push('', location.href);
      C.copyText(lines.join('\n'), function (ok) { C.toast(ok ? 'Summary copied to your clipboard.' : 'Copy was blocked by your browser.'); });
    });
    score();
  }

  /* ---------- Bid board */
  var board = $('[data-bidboard]'), BIDS = C.jsonData('bid-data');
  if (board && BIDS) {
    var BY = {}; BIDS.forEach(function (b) { BY[b.id] = b; });
    var rowsEl = $('[data-brows]', board), brows = $$('.bb-r', board), f = { q: '', market: 'all', div: 'all', st: 'all', status: 'all' };
    var sortK = 'due', sortDir = 1;
    var intents = C.store.get('cnl-intents', []);
    var pqid = C.store.get('cnl-pq-id', ''), pqco = C.store.get('cnl-pq-co', '');
    if (pqid) {
      var ps = $('[data-pq-status]'); ps.className = 'note note-ok'; ps.textContent = '';
      ps.appendChild(C.icon('i-check')); ps.appendChild(el('span', null, 'Prequalified on this device as ' + (pqco || 'your firm') + ', ID ' + pqid + '. Your ID is filled in when you submit an intent to bid.'));
    }
    var markIntents = function () {
      brows.forEach(function (r) {
        var has = intents.indexOf(r.getAttribute('data-id')) > -1, t = $('.tag-intent', r);
        if (has && !t) { t = el('span', { cls: 'tag tag-ok tag-intent', style: 'margin-top:6px' }, 'Intent submitted'); $('.bb-due', r).appendChild(t); }
      });
    };
    var applyB = function () {
      var n = 0;
      brows.forEach(function (r) {
        var ok = (!f.q || r.getAttribute('data-q').indexOf(f.q) > -1) && ['market', 'div', 'st', 'status'].every(function (k) { return f[k] === 'all' || (f[k] === 'mine' ? intents.indexOf(r.getAttribute('data-id')) > -1 : r.getAttribute('data-' + k) === f[k]); });
        r.hidden = !ok; if (ok) n++;
      });
      brows.slice().sort(function (a, b) { var x = a.getAttribute('data-' + sortK), y = b.getAttribute('data-' + sortK); return x < y ? -sortDir : x > y ? sortDir : 0; }).forEach(function (r) { rowsEl.appendChild(r); });
      $$('[data-sort]', board).forEach(function (sb) { var h = sb.parentNode, on = sb.getAttribute('data-sort') === sortK; if (on) h.setAttribute('aria-sort', sortDir > 0 ? 'ascending' : 'descending'); else h.removeAttribute('aria-sort'); });
      $('[data-bn]').textContent = n;
      $('[data-bempty]').hidden = n > 0;
      var any = f.q || ['market', 'div', 'st', 'status'].some(function (k) { return f[k] !== 'all'; });
      $$('[data-breset]').forEach(function (b) { b.hidden = !any; });
    };
    $$('[data-bf]', board).forEach(function (i) {
      i.addEventListener(i.tagName === 'INPUT' ? 'input' : 'change', function () { var k = i.getAttribute('data-bf'); f[k] = k === 'q' ? i.value.trim().toLowerCase() : i.value; applyB(); });
    });
    $$('[data-breset]').forEach(function (b) { b.addEventListener('click', function () { f = { q: '', market: 'all', div: 'all', st: 'all', status: 'all' }; $$('[data-bf]', board).forEach(function (i) { i.value = i.tagName === 'INPUT' ? '' : 'all'; }); applyB(); }); });
    $$('[data-sort]', board).forEach(function (b) {
      b.addEventListener('click', function () { var k = b.getAttribute('data-sort'); if (sortK === k) sortDir = -sortDir; else { sortK = k; sortDir = 1; } applyB(); C.toast('Sorted by ' + (k === 'due' ? 'due date' : 'package') + (sortDir > 0 ? ', ascending' : ', descending')); });
    });

    var dlg = $('#biddlg'), cur = null;
    var ics = function (b, kind) {
      var iso = kind === 'due' ? b.due : b.prebid, start = C.utcOf(iso, b.tz), dur = kind === 'due' ? 30 : 60;
      var fmt = function (t) { return new Date(t).toISOString().replace(/[-:]/g, '').replace(/\.\d{3}/, ''); };
      var esc = function (s) { return String(s).replace(/\\/g, '\\\\').replace(/([,;])/g, '\\$1').replace(/\n/g, '\\n'); };
      var title = (kind === 'due' ? 'Bids due: ' : 'Pre-bid meeting: ') + b.pkg + ' (' + b.project + ')';
      return ['BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//The Conlee Company//Bid Board//EN', 'CALSCALE:GREGORIAN', 'METHOD:PUBLISH', 'BEGIN:VEVENT',
        'UID:' + b.id + '-' + kind + '@conleeco.example', 'DTSTAMP:' + fmt(Date.now()), 'DTSTART:' + fmt(start), 'DTEND:' + fmt(start + dur * 6e4),
        'SUMMARY:' + esc(title), 'LOCATION:' + esc(kind === 'due' ? 'Submit through the Conlee plan room' : b.prebid_loc),
        'DESCRIPTION:' + esc(b.id + ' · ' + b.project + ', ' + b.city + ', ' + b.st + '\n' + b.scope + '\nConcept site sample event.'),
        'BEGIN:VALARM', 'TRIGGER:-P1D', 'ACTION:DISPLAY', 'DESCRIPTION:' + esc(title), 'END:VALARM', 'END:VEVENT', 'END:VCALENDAR'].join('\r\n');
    };
    var lastUrl;
    $$('[data-cal]', dlg).forEach(function (btn) {
      btn.addEventListener('click', function () {
        if (!cur) return;
        var kind = btn.getAttribute('data-cal'), text = ics(cur, kind), box = $('[data-calbox]', dlg);
        $('[data-ics]', box).value = text; box.hidden = false;
        var a = $('[data-icsdl]', box);
        try { if (lastUrl) URL.revokeObjectURL(lastUrl); lastUrl = URL.createObjectURL(new Blob([text], { type: 'text/calendar' })); a.href = lastUrl; }
        catch (e) { a.href = 'data:text/calendar;charset=utf-8,' + encodeURIComponent(text); }
        a.setAttribute('download', cur.id + '-' + (kind === 'due' ? 'bid-due' : 'pre-bid') + '.ics');
        try { a.click(); } catch (e) {}
      });
    });
    $('[data-copy-ics]', dlg).addEventListener('click', function () { C.copyText($('[data-ics]', dlg).value, function (ok) { C.toast(ok ? 'Calendar event copied.' : 'Select the text and copy it.'); }); });
    var openBid = function (id) {
      var b = BY[id]; if (!b) return; cur = b;
      var set = function (k, v) { var n = $('[data-bd="' + k + '"]', dlg); if (n) n.textContent = v; };
      ['id', 'pkg', 'scope', 'owner', 'delivery', 'prebid_loc', 'range', 'bond', 'wage', 'goals'].forEach(function (k) { set(k, b[k]); });
      set('id', b.id + ' · CSI ' + b.csi + ' · ' + b.status);
      set('project', b.project + ', ' + b.city + ', ' + b.st);
      var cd = C.countdown(b.due, b.tz);
      set('due', C.fmtLocal(b.due, true) + ' ' + b.tz + ' (' + cd.t.toLowerCase() + ')');
      set('prebid', C.fmtLocal(b.prebid, true) + ' ' + b.tz);
      set('rfi', C.fmtLocal(b.rfi, false));
      var docs = $('[data-bd="docs"]', dlg); docs.textContent = '';
      b.docs.forEach(function (d) { var li = el('li'); li.appendChild(C.icon(/NDA/.test(d) ? 'i-lock' : 'i-doc')); li.appendChild(el('span', null, d)); li.appendChild(el('small', null, b.status === 'Invitation only' ? 'By invitation' : 'Plan room')); docs.appendChild(li); });
      $('[data-calbox]', dlg).hidden = true;
      var done = intents.indexOf(b.id) > -1;
      $('[data-intent-wrap]', dlg).hidden = done;
      $('[data-intent-done]', dlg).hidden = !done;
      if (done) $('[data-intent-msg]', dlg).textContent = 'You submitted an intent to bid on this package. The project team will send addenda to you directly.';
      var fm = $('[data-intent]', dlg); fm.reset(); if (pqid) $('#ib-id').value = pqid;
      $$('.err', fm).forEach(function (e) { e.textContent = ''; }); $$('[aria-invalid]', fm).forEach(function (i) { i.removeAttribute('aria-invalid'); });
      C.openDlg(dlg);
    };
    $$('[data-bid]', board).forEach(function (b) { b.addEventListener('click', function () { openBid(b.getAttribute('data-bid')); }); });
    $('[data-intent]', dlg).addEventListener('submit', function (e) {
      e.preventDefault();
      var fm = e.target, idIn = $('#ib-id'), v = idIn.value.trim().toUpperCase();
      var ok = C.validateForm(fm);
      if (v && !/^CNL-\d{2}-\d{5}$/.test(v)) { C.setErr(idIn, 'Use the format CNL-26-12345. Find your ID in your prequalification confirmation.'); idIn.focus(); ok = false; }
      if (!ok) return;
      intents.push(cur.id); C.store.set('cnl-intents', intents);
      $('[data-intent-wrap]', dlg).hidden = true;
      $('[data-intent-done]', dlg).hidden = false;
      $('[data-intent-msg]', dlg).textContent = 'Intent to bid recorded for ' + cur.pkg + '. Bid documents and addenda will go to ' + $('#ib-email').value.trim() + '. Concept site: nothing was sent.';
      markIntents();
    });
    var adlg = $('#alertdlg'), af = $('[data-alertform]');
    $('[data-alerts-open]').addEventListener('click', function () { C.openDlg(adlg); });
    af.addEventListener('submit', function (e) { e.preventDefault(); if (!C.validateForm(af)) return; var n = $$('input[name=trade]:checked', af).length; C.closeDlg(adlg); af.reset(); C.toast('Bid alerts set up' + (n ? ' for ' + n + ' trade' + (n === 1 ? '' : 's') : '') + '. Concept site: nothing was sent.'); });
    markIntents(); applyB();
    var fromHash = function () {
      var hid = decodeURIComponent(location.hash.slice(1)).replace(/^bid=/, '');
      if (!BY[hid] || dlg.open) return;
      var r = document.getElementById(hid); if (r) r.classList.add('flash');
      setTimeout(function () { openBid(hid); }, 350);
    };
    fromHash(); window.addEventListener('hashchange', fromHash);
  }

  /* ---------- Careers */
  var jf = $('[data-jobfilter]');
  if (jf) {
    var jobs = $$('.job'), jst = { q: '', d: 'all', l: 'all' };
    var applyJ = function () {
      var n = 0;
      jobs.forEach(function (j) { var ok = (!jst.q || j.getAttribute('data-q').indexOf(jst.q) > -1) && (jst.d === 'all' || j.getAttribute('data-d') === jst.d) && (jst.l === 'all' || j.getAttribute('data-l') === jst.l); j.hidden = !ok; if (ok) n++; });
      $('[data-jn]').textContent = n; $('[data-jempty]').hidden = n > 0;
    };
    $$('[data-jf]', jf).forEach(function (i) { i.addEventListener(i.tagName === 'INPUT' ? 'input' : 'change', function () { var k = i.getAttribute('data-jf'); jst[k] = k === 'q' ? i.value.trim().toLowerCase() : i.value; applyJ(); }); });
    var apd = $('#applydlg'), apf = $('[data-applyform]');
    C.initDrops();
    $$('[data-apply]').forEach(function (b) { b.addEventListener('click', function () { $('[data-apply-role]', apd).textContent = b.getAttribute('data-apply'); C.openDlg(apd); }); });
    apf.addEventListener('submit', function (e) {
      e.preventDefault();
      var ok = C.validateForm(apf);
      var hasR = (C.FILES.resume || []).length > 0;
      $('#ap-resume-e').textContent = hasR ? '' : 'Attach your résumé.';
      if (!ok || !hasR) return;
      C.closeDlg(apd); apf.reset(); C.FILES.resume = []; C.renderFiles('resume');
      C.toast('Application received. Concept site: nothing was sent.');
    });
  }

  /* ---------- Contact: nearest-office routing */
  var cf = $('[data-contact]'), OR = C.jsonData('office-data');
  if (cf && OR) {
    var stSel = $('[data-route-st]', cf), card = $('[data-route]');
    var route = function () {
      var s = stSel.value, mk = ($('input[name=market]:checked', cf) || {}).value;
      $$('.usmap path.st-sel', card).forEach(function (p) { p.classList.remove('st-sel'); });
      $$('.usmap .off', card).forEach(function (g) { g.classList.remove('sel'); });
      if (!s) return null;
      var id = mk === 'federal' ? 'dca' : OR.st[s], o = OR.offices[id];
      $('[data-route-name]', card).textContent = o.label + ' office';
      $('[data-route-addr]', card).textContent = o.addr + ', ' + o.zip;
      var meta = 'Led by ' + o.lead + ' · ' + o.phone;
      if (mk === 'federal') meta = 'Federal projects are led by our Federal Group. ' + meta;
      if (OR.unlicensed.indexOf(s) > -1) meta += '. We are not yet licensed in ' + OR.names[s] + '; our team will discuss licensing for your project.';
      $('[data-route-meta]', card).textContent = meta;
      var p = $('.usmap path[data-st="' + s + '"]', card); if (p) p.classList.add('st-sel');
      var g = $('.usmap [data-o="' + id + '"]', card); if (g) g.classList.add('sel');
      return o;
    };
    stSel.addEventListener('change', route);
    $$('input[name=market]', cf).forEach(function (r) { r.addEventListener('change', route); });
    var fromHash2 = function () {
    var h2 = C.readHash();
    if (h2.market) { var r0 = $('input[name=market][value="' + h2.market + '"]', cf); if (r0) r0.checked = true; }
    if (h2.delivery) { var d0 = $('#ct-del'); if ($('option[value="' + h2.delivery + '"]', d0)) d0.value = h2.delivery; }
    if (h2.office && OR.offices[h2.office]) { stSel.value = OR.offices[h2.office].st; }
    if (h2.topic === 'academy') $('#ct-msg').value = 'I would like an application for the Conlee Builders Academy.';
    route();
    };
    fromHash2(); window.addEventListener('hashchange', fromHash2);
    cf.addEventListener('submit', function (e) {
      e.preventDefault();
      if (!C.validateForm(cf)) return;
      var o = route();
      cf.hidden = true;
      var done = $('[data-contact-done]');
      $('[data-contact-msg]', done).textContent = 'A preconstruction executive from our ' + (o ? o.label : 'nearest') + ' office will contact you within one business day. Concept site: nothing was sent.';
      done.hidden = false; done.focus();
      window.scrollTo({ top: done.getBoundingClientRect().top + window.scrollY - 120, behavior: C.reduce ? 'auto' : 'smooth' });
    });
  }
})();

/* ===== Part three: prequalification wizard ===== */
(function () {
  'use strict';
  var C = window.CNL; if (!C) return;
  var $ = C.$, $$ = C.$$, el = C.el;
  var root = $('[data-pq]'); if (!root) return;
  var form = $('[data-pq-form]', root), panels = $$('[data-step]', form), stepBtns = $$('[data-goto]', root);
  var KEY = 'cnl-pq', cur = 0, reached = 0, last = panels.length - 1, saveT;
  var SAMPLE = C.jsonData('pq-sample') || {};
  var STEP_NAMES = stepBtns.map(function (b) { return $('.lbl', b).textContent; });

  /* serialize / fill */
  function values() {
    var v = {};
    $$('input, select, textarea', form).forEach(function (i) {
      if (!i.name || i.type === 'file') return;
      if (i.type === 'checkbox') { if (i.name === 'certify') return; v[i.name] = v[i.name] || []; if (i.checked) v[i.name].push(i.value); }
      else if (i.type === 'radio') { if (i.checked) v[i.name] = i.value; }
      else v[i.name] = i.value;
    });
    return v;
  }
  function fill(v) {
    $$('input, select, textarea', form).forEach(function (i) {
      if (!i.name || i.type === 'file' || !(i.name in v)) return;
      if (i.type === 'checkbox') i.checked = [].concat(v[i.name]).indexOf(i.value) > -1;
      else if (i.type === 'radio') i.checked = v[i.name] === i.value;
      else i.value = v[i.name];
    });
    $$('[data-money]', form).forEach(fmtMoney);
  }
  function fileNames() { var o = {}; Object.keys(C.FILES).forEach(function (k) { o[k] = C.FILES[k].map(function (f) { return f.name; }); }); return o; }
  function hasData(v, files) {
    var any = Object.keys(v || {}).some(function (k) { var x = v[k]; return Array.isArray(x) ? x.length > 0 : String(x || '').trim() !== ''; });
    return any || Object.keys(files || {}).some(function (k) { return (files[k] || []).length > 0; });
  }
  function save(quiet) {
    var v = values(), f = fileNames();
    if (!hasData(v, f)) return;
    var ok = C.store.set(KEY, { v: v, files: f, step: cur, reached: reached, t: Date.now() });
    var s = $('[data-pq-saved]');
    if (ok) { s.textContent = ''; s.appendChild(C.icon('i-check')); s.appendChild(document.createTextNode('Saved on this device at ' + clock(new Date()))); }
    else if (!quiet) s.textContent = 'Saving is unavailable in this browser.';
  }
  function clock(d) { var h = d.getHours(); return (h % 12 || 12) + ':' + String(d.getMinutes()).padStart(2, '0') + ' ' + (h < 12 ? 'a.m.' : 'p.m.'); }
  function queueSave() { clearTimeout(saveT); saveT = setTimeout(save, 500); }

  /* money inputs */
  function fmtMoney(i) { var n = C.num(i.value); i.value = isNaN(n) ? '' : C.commas(n); }
  $$('[data-money]', form).forEach(function (i) { i.addEventListener('blur', function () { fmtMoney(i); }); });

  /* validation */
  function stepErrors(i, show) {
    var p = panels[i], errs = [];
    $$('[required]', p).forEach(function (inp) {
      if (inp.type === 'checkbox') return;
      var m = C.checkField(inp); if (show) C.setErr(inp, m); if (m) errs.push({ el: inp, label: inp.getAttribute('data-req') || inp.name });
    });
    $$('input[type=email]:not([required]), input[type=url]', p).forEach(function (inp) { var m = C.checkField(inp); if (show) C.setErr(inp, m); if (m) errs.push({ el: inp, label: inp.name }); });
    $$('[data-group-req]', p).forEach(function (fs) {
      var n = fs.getAttribute('data-group-req'), ok = $$('input[name="' + n + '"]:checked', fs).length > 0, e = $('#pq-' + n + '-e');
      if (show && e) e.textContent = ok ? '' : 'Choose ' + fs.getAttribute('data-req-label').toLowerCase() + '.';
      if (!ok) errs.push({ el: $('input', fs), label: fs.getAttribute('data-req-label') });
    });
    $$('[data-req-file]', p).forEach(function (inp) {
      var k = inp.getAttribute('data-file'), ok = (C.FILES[k] || []).length > 0, e = $('#pq-file-' + k + '-e');
      if (show && e) e.textContent = ok ? '' : 'Attach your ' + inp.getAttribute('data-req-file').replace(/^./, function (c) { return c.toLowerCase(); }) + '.';
      if (!ok) errs.push({ el: inp.closest('.drop'), label: inp.getAttribute('data-req-file') });
    });
    if (i === last) {
      var c = $('[data-certify]'), ok2 = c.checked; if (show) $('#pq-certify-e').textContent = ok2 ? '' : 'Confirm the certification to submit.';
      if (!ok2) errs.push({ el: c, label: 'Certification' });
    }
    return errs;
  }

  /* calculations */
  function safety() {
    var v = values(), yrs = ['23', '24', '25'], emrs = [], hrs = 0, rec = 0, dart = 0;
    yrs.forEach(function (y) {
      var e = C.num(v['emr' + y]); if (!isNaN(e) && e > 0) emrs.push(e);
      var h = C.num(v['hrs' + y]), r = C.num(v['rec' + y]), d = C.num(v['dart' + y]);
      if (!isNaN(h) && h > 0) { hrs += h; rec += isNaN(r) ? 0 : r; dart += isNaN(d) ? 0 : d; }
    });
    var emr = emrs.length ? emrs.reduce(function (a, b) { return a + b; }, 0) / emrs.length : NaN;
    return { emr: emr, trir: hrs ? rec * 200000 / hrs : NaN, dart: hrs ? dart * 200000 / hrs : NaN, hrs: hrs };
  }
  function flag(k, x) {
    if (isNaN(x)) return ['', ''];
    if (k === 'emr') return x <= 1 ? ['ok', 'Meets Conlee threshold of 1.0'] : x <= 1.25 ? ['warn', 'Above 1.0: improvement plan required'] : ['bad', 'Well above 1.0: safety review required'];
    if (k === 'trir') return x < 2.3 ? ['ok', 'Below the industry rate of about 2.3'] : x < 4 ? ['warn', 'Above the industry rate'] : ['bad', 'High: safety review required'];
    return x <= 1 ? ['ok', 'Within Conlee guideline'] : x <= 2 ? ['warn', 'Above Conlee guideline'] : ['bad', 'High: safety review required'];
  }
  function limit() {
    var v = values(), revs = ['rev23', 'rev24', 'rev25'].map(function (k) { return C.num(v[k]); }).filter(function (n) { return !isNaN(n) && n > 0; });
    var wc = C.num(v.wc), bs = C.num(v.bsingle);
    if (!revs.length || isNaN(wc) || wc <= 0) return NaN;
    var avg = revs.reduce(function (a, b) { return a + b; }, 0) / revs.length;
    var lim = Math.min(avg * 0.2, wc * 10);
    if (!isNaN(bs) && bs > 0) lim = Math.max(lim, Math.min(bs, avg * 0.35));
    return Math.round(lim / 50000) * 50000;
  }
  var MINS = [['gl_occ', 1e6, 'General liability, $1M per occurrence'], ['gl_agg', 2e6, 'General liability, $2M aggregate'], ['umb', 5e6, 'Umbrella, $5M'], ['auto', 1e6, 'Automobile, $1M'], ['el', 1e6, "Employer's liability, $1M"]];
  function recalc() {
    var s = safety();
    [['emr', s.emr, 2], ['trir', s.trir, 2], ['dart', s.dart, 2]].forEach(function (r) {
      var dd = $('[data-c="' + r[0] + '"]'), fl = $('[data-cf="' + r[0] + '"]'); if (!dd) return;
      dd.textContent = isNaN(r[1]) ? '–' : r[1].toFixed(r[2]);
      var f = flag(r[0], r[1]); fl.className = 'flag ' + f[0]; fl.textContent = f[1];
    });
    var L = limit(), ln = $('[data-limit]');
    if (ln) ln.textContent = isNaN(L) ? 'Enter revenue and working capital to see an indicative single-subcontract limit.' : 'Indicative single-subcontract limit: ' + C.money(L) + '. Larger subcontracts may need bonds or an additional financial review.';
    var ul = $('[data-ins]');
    if (ul) {
      var v = values(); ul.textContent = '';
      MINS.forEach(function (m) {
        var n = C.num(v[m[0]]); if (isNaN(n)) return;
        var ok = n >= m[1], li = el('li'); li.appendChild(C.icon(ok ? 'i-check' : 'i-alert'));
        li.appendChild(el('span', null, (ok ? 'Meets minimum: ' : 'Below minimum: ') + m[2] + (ok ? '' : ' (you entered ' + C.money(n) + ')')));
        if (!ok) li.style.color = 'var(--warn)'; ul.appendChild(li);
      });
      if (v.exp) {
        var days = (Date.parse(v.exp) - Date.now()) / 864e5, li2 = el('li'), ok3 = days > 30;
        li2.appendChild(C.icon(ok3 ? 'i-check' : 'i-alert')); li2.appendChild(el('span', null, ok3 ? 'Policies current for at least 30 days' : 'Policies expire within 30 days; send a renewed certificate'));
        if (!ok3) li2.style.color = 'var(--warn)'; ul.appendChild(li2);
      }
    }
    progress();
  }

  /* navigation */
  function progress() {
    var done = 0;
    stepBtns.forEach(function (b, i) {
      var ok = i < last && i < reached && stepErrors(i, false).length === 0;
      if (ok) done++;
      b.classList.toggle('done', ok && i !== cur); b.classList.toggle('cur', i === cur);
      b.setAttribute('aria-current', i === cur ? 'step' : 'false');
      $('.dotn', b).textContent = ok && i !== cur ? '✓' : i + 1;
    });
    var pct = Math.round(done / last * 100);
    $('[data-pq-pct]').textContent = pct + '%'; $('[data-pq-bar]').style.width = pct + '%';
  }
  function go(i, focus) {
    cur = Math.max(0, Math.min(last, i)); reached = Math.max(reached, cur);
    panels.forEach(function (p, j) { p.hidden = j !== cur; });
    $('[data-pq-back]').disabled = cur === 0;
    var nx = $('[data-pq-next]'); nx.textContent = '';
    nx.appendChild(document.createTextNode(cur === last ? 'Submit application' : 'Continue to ' + STEP_NAMES[cur + 1].toLowerCase()));
    if (cur !== last) nx.appendChild(C.icon('i-arrow'));
    if (cur === last) review();
    progress();
    if (focus !== false) {
      var h = $('h2', panels[cur]); if (h) h.focus({ preventScroll: true });
      var top = root.getBoundingClientRect().top + window.scrollY - 110;
      if (window.scrollY > top) window.scrollTo({ top: top, behavior: C.reduce ? 'auto' : 'smooth' });
      save(true);
    }
  }
  stepBtns.forEach(function (b) { b.addEventListener('click', function () { go(+b.getAttribute('data-goto')); }); });
  $('[data-pq-back]').addEventListener('click', function () { go(cur - 1); });
  $('[data-pq-next]').addEventListener('click', function () {
    var errs = stepErrors(cur, true);
    if (cur < last) {
      if (errs.length) { errs[0].el.focus(); C.toast('Complete the highlighted fields to continue.'); return; }
      go(cur + 1); return;
    }
    // submit: check every step
    for (var i = 0; i < last; i++) { if (stepErrors(i, false).length) { go(i); stepErrors(i, true); C.toast('Some required information is missing in ' + STEP_NAMES[i].toLowerCase() + '.'); return; } }
    if (errs.length) { errs[0].el.focus(); return; }
    submit();
  });

  /* review */
  var REV = [
    [['legal', 'Legal name'], ['dba', 'Doing business as'], ['fein', 'FEIN'], ['founded', 'Founded'], ['entity', 'Entity type'], ['addr', 'Address', function (v) { return [v.addr, v.city, v.state, v.zip].filter(Boolean).join(', '); }], ['cname', 'Primary contact', function (v) { return [v.cname, v.ctitle].filter(Boolean).join(', '); }], ['cemail', 'Email'], ['cphone', 'Phone'], ['labor', 'Labor affiliation']],
    [['trades', 'Trades'], ['regions', 'Regions'], ['largest', 'Largest contract', 'm'], ['typical', 'Typical contract'], ['selfpct', 'Self-performed', function (v) { return v.selfpct ? v.selfpct + '%' : ''; }], ['licenses', 'Licenses']],
    [['emr25', 'EMR, 3-year average', function () { var s = safety(); return isNaN(s.emr) ? '' : s.emr.toFixed(2); }], ['rec25', 'TRIR, 3-year', function () { var s = safety(); return isNaN(s.trir) ? '' : s.trir.toFixed(2); }], ['dart25', 'DART, 3-year', function () { var s = safety(); return isNaN(s.dart) ? '' : s.dart.toFixed(2); }], ['fatal', 'Fatalities'], ['cites', 'Serious or willful citations'], ['program', 'Safety program']],
    [['rev25', 'Revenue, 2025', 'm'], ['backlog', 'Backlog', 'm'], ['wc', 'Working capital', 'm'], ['stmt', 'Statements'], ['bsingle', 'Bonding, single', 'm'], ['wc', 'Indicative limit', function () { var L = limit(); return isNaN(L) ? '' : C.money(L); }]],
    [['gl_occ', 'GL each occurrence', 'm'], ['gl_agg', 'GL aggregate', 'm'], ['umb', 'Umbrella', 'm'], ['auto', 'Auto', 'm'], ['el', "Employer's liability", 'm'], ['exp', 'Expiration']],
    [['certs', 'Certifications'], ['agency', 'Certifying agency'], ['appr', 'Apprenticeship'], ['qa', 'Quality program']],
    [['r1proj', 'Reference 1', function (v) { return [v.r1proj, v.r1gc, v.r1contact].filter(Boolean).join(' · '); }], ['r2proj', 'Reference 2', function (v) { return [v.r2proj, v.r2gc, v.r2contact].filter(Boolean).join(' · '); }], ['_files', 'Documents', function () { var n = 0; Object.keys(C.FILES).forEach(function (k) { n += C.FILES[k].length; }); return n ? n + ' file' + (n === 1 ? '' : 's') + ' attached' : ''; }]]
  ];
  function review() {
    var box = $('[data-review]'), v = values(); box.textContent = '';
    REV.forEach(function (rows, i) {
      var missing = stepErrors(i, false);
      var sec = el('section', { cls: 'rv' }), hd = el('div', { cls: 'rv-h' });
      hd.appendChild(el('h3', null, (i + 1) + '. ' + STEP_NAMES[i]));
      var eb = el('button', { type: 'button', cls: 'btn btn-quiet btn-sm' }, 'Edit'); eb.addEventListener('click', function () { go(i); });
      hd.appendChild(eb); sec.appendChild(hd);
      var dl = el('dl');
      rows.forEach(function (r) {
        var val = typeof r[2] === 'function' ? r[2](v) : r[2] === 'm' ? (v[r[0]] ? C.money(C.num(v[r[0]])) : '') : Array.isArray(v[r[0]]) ? v[r[0]].join(', ') : (v[r[0]] || '');
        dl.appendChild(el('dt', null, r[1]));
        dl.appendChild(el('dd', null, val || '–'));
      });
      if (missing.length) { dl.appendChild(el('dt', { cls: 'miss' }, 'Missing')); dl.appendChild(el('dd', { cls: 'miss' }, missing.map(function (m) { return m.label; }).join(', '))); }
      sec.appendChild(dl); box.appendChild(sec);
    });
  }

  /* submit */
  function submit() {
    var id = 'CNL-26-' + String(Math.floor(10000 + Math.random() * 89999));
    var v = values(), s = safety(), L = limit();
    C.store.set('cnl-pq-id', id); C.store.set('cnl-pq-co', v.legal || '');
    C.store.set(KEY, { v: v, files: fileNames(), step: last, t: Date.now(), done: id });
    showDone(id, v, s, L);
  }
  function showDone(id, v, s, L) {
    form.hidden = true; $('[data-pq-foot]').hidden = true;
    var d = $('[data-pq-done]'); d.hidden = false;
    $('[data-pq-id]', d).textContent = id;
    var cp = $('[data-pq-copy]', d); if (cp) cp.onclick = function () { C.copyText(id, function (ok) { C.toast(ok ? 'Copied ' + id : 'Select and copy ' + id); }); };
    var sum = $('[data-pq-summary]', d); sum.textContent = '';
    [['Three-year EMR', isNaN(s.emr) ? '–' : s.emr.toFixed(2), flag('emr', s.emr)[1]], ['Three-year TRIR', isNaN(s.trir) ? '–' : s.trir.toFixed(2), flag('trir', s.trir)[1]], ['Indicative subcontract limit', isNaN(L) ? '–' : C.money(L), 'Subject to financial review']].forEach(function (r) {
      var q = el('div', { cls: 'qcard' }); q.appendChild(el('span', { cls: 'v tnum' }, r[1])); q.appendChild(el('h3', null, r[0])); q.appendChild(el('p', null, r[2])); sum.appendChild(q);
    });
    stepBtns.forEach(function (b) { b.classList.add('done'); b.classList.remove('cur'); $('.dotn', b).textContent = '✓'; });
    $('[data-pq-pct]').textContent = '100%'; $('[data-pq-bar]').style.width = '100%';
    var h = $('h2', d); if (h) h.focus();
  }
  function reset() {
    C.store.del(KEY); reached = 0; form.reset(); Object.keys(C.FILES).forEach(function (k) { C.FILES[k] = []; C.renderFiles(k, onFiles); });
    $$('.err', form).forEach(function (e) { e.textContent = ''; }); $$('[aria-invalid]', form).forEach(function (i) { i.removeAttribute('aria-invalid'); });
    form.hidden = false; $('[data-pq-foot]').hidden = false; $('[data-pq-done]').hidden = true; $('[data-pq-resume]').hidden = true;
    recalc(); go(0);
  }
  $('[data-pq-new]').addEventListener('click', reset);
  $('[data-pq-restart]').addEventListener('click', reset);
  $('[data-pq-continue]').addEventListener('click', function () { $('[data-pq-resume]').hidden = true; });

  /* sample company */
  $('[data-pq-sample]').addEventListener('click', function () {
    var v = {}; Object.keys(SAMPLE).forEach(function (k) { if (k !== 'files') v[k] = SAMPLE[k]; });
    fill(v);
    Object.keys(SAMPLE.files || {}).forEach(function (k) { C.FILES[k] = SAMPLE.files[k].map(function (n) { return { name: n, size: 0 }; }); C.renderFiles(k, onFiles); });
    $$('.err', form).forEach(function (e) { e.textContent = ''; }); $$('[aria-invalid]', form).forEach(function (i) { i.removeAttribute('aria-invalid'); });
    reached = last; recalc(); go(cur, false); save();
    C.toast('Sample company loaded. Step through each section, then submit.');
  });

  function onFiles() { progress(); queueSave(); }
  C.initDrops(onFiles);
  form.addEventListener('input', function (e) { if (e.target.hasAttribute('data-safety') || e.target.hasAttribute('data-money') || /^(gl_|umb|auto|el|exp)/.test(e.target.name)) recalc(); else progress(); queueSave(); });
  form.addEventListener('change', function () { recalc(); queueSave(); });
  form.addEventListener('submit', function (e) { e.preventDefault(); });

  /* restore */
  var saved = C.store.get(KEY, null);
  if (saved && saved.v && hasData(saved.v, saved.files)) {
    reached = saved.done ? last : Math.max(saved.reached || 0, saved.step || 0);
    fill(saved.v);
    Object.keys(saved.files || {}).forEach(function (k) { C.FILES[k] = (saved.files[k] || []).map(function (n) { return { name: n, size: 0 }; }); C.renderFiles(k, onFiles); });
    recalc();
    if (saved.done) { go(last, false); showDone(saved.done, saved.v, safety(), limit()); }
    else {
      var note = $('[data-pq-resume]'); note.hidden = false;
      $('[data-pq-resume-t]').textContent = 'Welcome back. We restored the application' + (saved.v.legal ? ' for ' + saved.v.legal : '') + ' that you saved on ' + new Date(saved.t).toLocaleDateString('en-US', { month: 'long', day: 'numeric' }) + ' at ' + clock(new Date(saved.t)) + (Object.keys(saved.files || {}).some(function (k) { return (saved.files[k] || []).length; }) ? ' File names you attached are remembered.' : '');
      go(saved.step || 0, false);
    }
  } else { recalc(); go(0, false); }
})();
