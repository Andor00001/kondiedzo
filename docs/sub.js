/* Kondiedző – előfizetés, próbaidő, kuponok.
   A fizetést a Stripe intézi a saját oldalán; itt az állapot, a kupon és a zár él.
   Kapcsolók a config.js "sub" részében:
     lock      – true: a próbaidő után zár (előfizetés vagy kupon kell); false: minden ingyenes
     lockFrom  – a zár bekapcsolásának napja (ÉÉÉÉ-HH-NN); a próbaidő legkorábban innen számít
     pay       – true: látszanak a fizetés gombjai (csak ha a links ki van töltve)
     trialDays – a próbaidő hossza napban
     free      – a mindig ingyenes fülek
     links     – a két Stripe fizetőlink: { havi, felev };  portal – a lemondó/kezelő oldal címe
   Kipróbálás éles zár nélkül: az oldal címe után ?zar=1 (vissza: ?zar=0). */
(function () {
  var CFG = window.__KB_CFG || {}, C = CFG.sub || {};
  var TRIAL = C.trialDays == null ? 7 : +C.trialDays;
  var FREE = C.free || ['cikkek', 'gepek', 'utmutato'];
  var PR = C.prices || { havi: 1999, felev: 9000 };
  var K_T0 = 'kondiedzo.t0', K_ACC = 'kondiedzo.acc', K_ZAR = 'kondiedzo.zar', K_CODE = 'kondiedzo.kupon', K_TWA = 'kondiedzo.twa';
  var st = { open: false, acc: null, busy: false, msg: '', good: false, code: '', paid: false, open0: false, adm: null, mine: null, admMsg: '', f: { code: '', gym: '', days: '', until: '', max: '', note: '' } };
  var uid = '', el = null, wall = null, wallKey = '', lastFocus = null, pollN = 0, reopen = false;
  var KSub = window.KSub = {};

  function store(S, k, v) { try { if (v === undefined) return S.getItem(k); if (v === null) S.removeItem(k); else S.setItem(k, v); } catch (e) {} return null; }
  function ls(k, v) { return store(window.localStorage, k, v); }
  function ss(k, v) { return store(window.sessionStorage, k, v); }
  function app() { return window.__kd; }
  function cli() { return window.KB && KB.client; }
  function h(t) { return String(t == null ? '' : t).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }
  function ft(n) { return String(n).replace(/\B(?=(\d{3})+(?!\d))/g, '\u00a0') + '\u00a0Ft'; }
  function day(v) { var d = new Date(v); return isNaN(d) ? '' : d.toLocaleDateString('hu-HU', { year: 'numeric', month: 'long', day: 'numeric' }).replace(/\.$/, ''); }
  function gyms() { var D = window.__DATA || {}, a = app(); return Object.assign({}, D.gyms || {}, (a && a.state.rg) || {}); }
  function gymName(k) { var g = gyms()[k]; return g ? g.n : 'a kuponhoz tartozó terem'; }
  function clean(c) { return String(c || '').toUpperCase().replace(/\s/g, '').replace(/[^A-Z0-9-]/g, '').slice(0, 32); }

  /* ---- címsor-paraméterek: ?kupon=KÓD  ?fizetve=1  ?elofizetes=1  ?zar=1 ---- */
  (function () {
    var q, t = false;
    try { q = new URLSearchParams(location.search); } catch (e) { return; }
    if (q.has('zar')) { ss(K_ZAR, q.get('zar') === '0' ? null : '1'); q.delete('zar'); t = true; }
    if (q.has('kupon')) { st.code = clean(q.get('kupon')); ss(K_CODE, st.code || null); q.delete('kupon'); t = st.open0 = true; }
    if (q.has('fizetve')) { st.paid = true; q.delete('fizetve'); t = st.open0 = true; }
    if (q.has('elofizetes')) { q.delete('elofizetes'); t = st.open0 = true; }
    if (t) { var r = q.toString(); history.replaceState(null, '', location.pathname + (r ? '?' + r : '') + location.hash); }
    if (!st.code) st.code = ss(K_CODE) || '';
    if (String(document.referrer).indexOf('android-app://') === 0) ss(K_TWA, '1');
    if (!+ls(K_T0)) ls(K_T0, String(Date.now()));
  })();

  /* ---- mihez van hozzáférés ---- */
  function lockOn() { return !!C.lock || ss(K_ZAR) === '1'; }
  function preview() { return !C.lock && ss(K_ZAR) === '1'; }
  function payOn() { return !!C.pay && !!C.links && !!C.links.havi && !!C.links.felev && ss(K_TWA) !== '1'; }
  function t0() {
    var v = +ls(K_T0) || Date.now(), a = st.acc, s = a && a.t0 ? Date.parse(a.t0) : 0, from = C.lockFrom ? Date.parse(C.lockFrom) : 0;
    if (s && s < v) v = s;
    return Math.max(v, from || 0);
  }
  function trialLeft() { return preview() ? 0 : Math.max(0, Math.ceil((t0() + TRIAL * 864e5 - Date.now()) / 864e5)); }
  function live(c) { return !c.expires_at || Date.parse(c.expires_at) > Date.now(); }
  function ent(s) {
    var a = st.acc, cs = ((a && a.coupons) || []).filter(live), i, d;
    if (a && a.sub && a.sub.active) return { ok: true, why: 'sub', sub: a.sub };
    for (i = 0; i < cs.length; i++) if (!cs[i].gym_key) return { ok: true, why: 'kupon', c: cs[i] };
    for (i = 0; i < cs.length; i++) if (cs[i].gym_key === s.gym) return { ok: true, why: 'terem', c: cs[i] };
    if (!lockOn()) return { ok: true, why: cs.length ? 'masterem' : 'nyitva', c: cs[0] };
    d = trialLeft();
    if (d > 0) return { ok: true, why: 'proba', days: d, c: cs[0] };
    return { ok: false, why: cs.length ? 'masterem' : 'lejart', c: cs[0] };
  }
  function cached(u) { try { var c = JSON.parse(ls(K_ACC) || 'null'); return c && c.uid === u ? c.d : null; } catch (e) { return null; } }
  function load() {
    var c = cli(), u = uid;
    if (!c || !u) return Promise.resolve();
    return c.rpc('my_access', { p_t0: new Date(+ls(K_T0) || Date.now()).toISOString() }).then(function (r) {
      if (u !== uid || r.error || !r.data || !r.data.auth) return;
      st.acc = r.data; ls(K_ACC, JSON.stringify({ uid: u, d: r.data }));
      refresh();
    }, function () {});
  }
  function refresh() { var a = app(); if (a) a.setState({}); draw(); }

  /* ---- a fejléc gombja és a zár ---- */
  KSub.visible = function () { return C.show !== false || lockOn(); };
  KSub.label = function (s) {
    var e = ent(s);
    if (e.why === 'sub') return 'Előfizető';
    if (e.why === 'kupon' || e.why === 'terem') return 'Kupon él';
    if (e.why === 'proba') return 'Próba: ' + e.days + ' nap';
    return 'Előfizetés';
  };
  KSub.sync = function (s) {
    var u = (s.user && s.user.id) || '';
    if (u !== uid) {
      uid = u; st.acc = u ? cached(u) : null; st.adm = null; st.mine = null;
      if (u) { load(); if (reopen || ss(K_CODE)) { reopen = false; ss(K_CODE, null); setTimeout(function () { KSub.open(true); }, 60); } }
      else if (st.open) draw();
    }
    if (st.open0) { st.open0 = false; setTimeout(function () { KSub.open(); }, 0); }
    var e = ent(s), locked = lockOn() && FREE.indexOf(s.screen) < 0 && !e.ok;
    var key = locked ? e.why + '|' + (e.c ? e.c.gym_key : '') : '';
    Promise.resolve().then(function () { apply(locked, e, key); });
  };
  function apply(locked, e, key) {
    document.body.classList.toggle('kd-lock', locked);
    var r = document.getElementById('app'), w = r && r.firstElementChild, i, c;
    if (w && locked) for (i = 0; i < w.children.length; i++) { c = w.children[i]; if (c.tagName !== 'HEADER') c.setAttribute('inert', ''); }
    if (!locked) { if (wall) { wall.remove(); wall = null; wallKey = ''; } return; }
    if (!wall) { wall = document.createElement('div'); wall.id = 'kd-wall'; wall.setAttribute('role', 'region'); wall.setAttribute('aria-label', 'Előfizetés'); wall.addEventListener('click', onAct); document.body.appendChild(wall); }
    if (key !== wallKey) { wallKey = key; wall.innerHTML = wallHtml(e); }
  }
  function wallHtml(e) {
    var from = 'Előfizetek · ' + ft(PR.havi) + '/hó-tól';
    if (e.why === 'masterem') return '<div><p class="kds-k">Teremkupon</p><h2>A kuponod másik teremre szól</h2><p>Itt érvényes: <strong>' + h(gymName(e.c.gym_key)) + '</strong>. Ott minden funkció ingyenes. Máshol előfizetéssel használhatod.</p>' +
      '<div class="kds-btns">' + (gyms()[e.c.gym_key] ? '<button type="button" class="kds-b kds-p" data-a="gym">Váltás: ' + h(gymName(e.c.gym_key)) + '</button>' : '') + '<button type="button" class="kds-b" data-a="open">' + from + '</button></div></div>';
    return '<div><p class="kds-k">Előfizetés</p><h2>A ' + TRIAL + ' napos próba lejárt</h2><p>Az edzésterv, a naptár, a mérések és az összefoglalók előfizetéssel vagy a termed kuponjával használhatók. A cikkek, a gépek és az útmutató továbbra is ingyenesek.</p>' +
      '<div class="kds-btns"><button type="button" class="kds-b kds-p" data-a="open">' + from + '</button><button type="button" class="kds-b" data-a="opencode">Van kuponom</button></div></div>';
  }

  /* ---- az Előfizetés lap ---- */
  function statusOf(e, s) {
    var sub = e.sub, plan, c = e.c, exp = c && c.expires_at ? ' Érvényes eddig: ' + day(c.expires_at) + '.' : '';
    if (e.why === 'sub') {
      plan = sub.plan === 'felev' ? '6 hónapos csomag' : 'Havi csomag';
      if (sub.status === 'past_due') return ['A fizetés nem sikerült', plan + '. A legutóbbi terhelés nem ment át. Frissítsd a kártyádat lent, az előfizetés kezelésénél.'];
      return ['Előfizetésed él', plan + '. ' + (sub.cancel ? 'Lemondtad; eddig használhatod: ' : 'Következő fizetés: ') + (day(sub.period_end) || '–') + '.'];
    }
    if (e.why === 'kupon') return ['Kuponod él', 'Minden funkció ingyenes, bárhol edzel.' + exp];
    if (e.why === 'terem') return ['Teremkuponod él', 'Itt minden funkció ingyenes: ' + gymName(c.gym_key) + '.' + exp];
    if (e.why === 'masterem') return ['A kuponod másik teremre szól', 'Itt érvényes: ' + gymName(c.gym_key) + '.' + exp + (lockOn() ? ' Máshol előfizetéssel használhatod.' : ' Most a bevezető időszak miatt máshol is minden ingyenes.')];
    if (e.why === 'proba') return ['Ingyenes próba: még ' + e.days + ' nap', 'Utána előfizetéssel vagy a termed kuponjával folytathatod. A cikkek, a gépek és az útmutató mindig ingyenesek.'];
    if (e.why === 'lejart') return ['A ' + TRIAL + ' napos próba lejárt', 'Előfizetéssel vagy a termed kuponjával minden funkció újra megnyílik.'];
    return ['Most minden ingyenes', 'Bevezető időszak: minden funkciót díj nélkül használhatsz. Ha a termed adott kuponkódot, már most beválthatod.'];
  }
  function html() {
    var a = app(), s = a ? a.state : {}, u = s.user, e = ent(s), stt = statusOf(e, s), acc = st.acc, H = [], twa = ss(K_TWA) === '1';
    var cs = ((acc && acc.coupons) || []).filter(live), hasSub = !!(acc && acc.sub), pay = payOn(), six = Math.round(PR.felev / 6), off = Math.round((1 - PR.felev / (PR.havi * 6)) * 100);
    H.push('<div class="kds-sheet" role="dialog" aria-modal="true" aria-labelledby="kds-t">');
    H.push('<div class="kds-top"><h2 id="kds-t">Előfizetés</h2><button type="button" class="kds-x" data-a="close">Bezárás</button></div>');
    if (preview()) H.push('<p class="kds-note">Előnézet: így néz ki, amikor a zár be van kapcsolva. A látogatók ezt még nem látják. Kilépés az előnézetből: <a href="?zar=0">ide kattints</a>.</p>');
    if (st.paid) H.push('<p class="kds-note" role="status">' + (e.why === 'sub' ? 'Köszönjük, a fizetés megérkezett. Az előfizetésed él.' : 'Köszönjük! A fizetés visszaigazolása néhány másodperc. Ez a lap magától frissül.') + '</p>');
    H.push('<div class="kds-status"><p class="kds-k">Most</p><p class="kds-big">' + h(stt[0]) + '</p><p>' + h(stt[1]) + '</p>' +
      (e.why === 'masterem' && gyms()[e.c.gym_key] ? '<button type="button" class="kds-b kds-p" data-a="gym">Váltás: ' + h(gymName(e.c.gym_key)) + '</button>' : '') + '</div>');

    if (e.why !== 'sub' && !twa) {
      H.push('<h3>Csomagok</h3><div class="kds-plans">');
      H.push('<div class="kds-plan"><p class="kds-k">Havi</p><p class="kds-price">' + ft(PR.havi) + '<span> / hó</span></p><p>Havonta fizeted. Bármikor lemondhatod.</p><button type="button" class="kds-b kds-p" data-a="pay:havi"' + (pay ? '' : ' disabled') + '>' + (pay ? 'Havit kérek' : 'Hamarosan') + '</button></div>');
      H.push('<div class="kds-plan kds-best"><p class="kds-k">6 hónap · ' + off + '% kedvezmény</p><p class="kds-price">' + ft(PR.felev) + '<span> / 6 hó</span></p><p>Havi ' + ft(six) + '-ra jön ki. Félévente fizeted.</p><button type="button" class="kds-b kds-p" data-a="pay:felev"' + (pay ? '' : ' disabled') + '>' + (pay ? '6 hónapot kérek' : 'Hamarosan') + '</button></div>');
      H.push('</div>');
      H.push(pay ? '<p class="kds-small">Bankkártyával fizetsz, a Stripe biztonságos oldalán. Az árak az áfát tartalmazzák. Az előfizetés magától megújul, amíg le nem mondod. <a href="/elofizetes.html">Előfizetési feltételek</a></p>'
        : '<p class="kds-small">A bankkártyás fizetés hamarosan indul. Az árak az áfát tartalmazzák.</p>');
    }

    H.push('<h3>Kuponkód</h3><p>Ha a termed adott kódot, azzal abban a teremben ingyen használod a Kondiedzőt.</p>');
    H.push('<div class="kds-row"><input type="text" id="kds-code" data-f="code" value="' + h(st.code) + '" placeholder="A kód, pl. OXYGEN-2026" maxlength="32" autocomplete="off" autocapitalize="characters" spellcheck="false" aria-label="Kuponkód"><button type="button" class="kds-b kds-d" data-a="redeem"' + (st.busy ? ' disabled' : '') + '>Beváltom</button></div>');
    if (!u) H.push('<p class="kds-small">A kupon a fiókodhoz kötődik, ezért előbb lépj be. <button type="button" class="kds-l" data-a="login">Belépés</button></p>');
    H.push('<p class="kds-msg' + (st.good ? ' kds-ok' : '') + '" role="status" aria-live="polite">' + h(st.busy ? 'Egy pillanat…' : st.msg) + '</p>');
    if (cs.length) H.push('<ul class="kds-list">' + cs.map(function (c) { return '<li><strong>' + h(c.code) + '</strong> – ' + h(c.gym_key ? gymName(c.gym_key) : 'mindenhol érvényes') + (c.expires_at ? ' · eddig: ' + h(day(c.expires_at)) : '') + '</li>'; }).join('') + '</ul>');

    if (hasSub) {
      H.push('<h3>Kezelés</h3>');
      H.push(C.portal ? '<p>Kártyacsere, számlák, lemondás: a Stripe kezelőoldalán, az e-mail-címeddel lépsz be.</p><button type="button" class="kds-b kds-d" data-a="portal">Előfizetés kezelése és lemondás</button>'
        : '<p>Lemondáshoz vagy kártyacseréhez írj az <a href="mailto:info@ori.hu">info@ori.hu</a> címre.</p>');
    }

    if (st.mine && st.mine.length) {
      H.push('<h3>A termed kuponja</h3><p>Ezt a kódot add oda a tagjaidnak. Aki beváltja, nálatok ingyen használja a Kondiedzőt.</p><ul class="kds-list">');
      st.mine.forEach(function (c) { H.push('<li><strong>' + h(c.code) + '</strong> – ' + (c.active ? 'él' : 'kikapcsolva') + ' · eddig ' + c.used + ' beváltás' + (c.max_uses ? ' (' + c.max_uses + '-ból)' : '') + '<br><span class="kds-small">Link a tagoknak: kondiedzo.hu/?kupon=' + h(c.code) + '</span></li>'); });
      H.push('</ul>');
    }

    if (s.admin) {
      var G = gyms(), f = st.f;
      H.push('<h3>Kuponok kezelése</h3><p class="kds-small">Csak te látod, üzemeltetőként.</p><div class="kds-form">');
      H.push('<label>Terem<select data-f="f.gym"><option value="">Mindenhol érvényes</option>' + Object.keys(G).map(function (k) { return '<option value="' + h(k) + '"' + (f.gym === k ? ' selected' : '') + '>' + h(G[k].n) + '</option>'; }).join('') + '</select></label>');
      H.push('<label>Kód<span class="kds-row"><input type="text" data-f="f.code" value="' + h(f.code) + '" maxlength="32" autocomplete="off" spellcheck="false" placeholder="pl. OXYGEN-2026"><button type="button" class="kds-b" data-a="adm-gen">Adj egyet</button></span></label>');
      H.push('<label>Hány napig ad hozzáférést a beváltástól<input type="number" min="1" max="3660" data-f="f.days" value="' + h(f.days) + '" placeholder="üres: amíg a kupon él"></label>');
      H.push('<label>A kupon utolsó napja<input type="date" data-f="f.until" value="' + h(f.until) + '"></label>');
      H.push('<label>Legfeljebb hányan válthatják be<input type="number" min="1" data-f="f.max" value="' + h(f.max) + '" placeholder="üres: nincs korlát"></label>');
      H.push('<label>Megjegyzés magadnak<input type="text" maxlength="200" data-f="f.note" value="' + h(f.note) + '"></label>');
      H.push('<button type="button" class="kds-b kds-d" data-a="adm-new">Kupon létrehozása</button><p class="kds-msg' + (/^Kész/.test(st.admMsg) ? ' kds-ok' : '') + '" role="status">' + h(st.admMsg) + '</p></div>');
      if (st.adm && st.adm.length) {
        H.push('<ul class="kds-list">');
        st.adm.forEach(function (c) {
          H.push('<li><strong>' + h(c.code) + '</strong> – ' + h(c.gym_key ? gymName(c.gym_key) : 'mindenhol') + ' · ' + c.used + (c.max_uses ? '/' + c.max_uses : '') + ' beváltás' + (c.days ? ' · ' + c.days + ' nap' : '') + (c.valid_until ? ' · eddig: ' + h(day(c.valid_until)) : '') + (c.note ? '<br><span class="kds-small">' + h(c.note) + '</span>' : '') +
            '<br><button type="button" class="kds-l" data-a="adm-tog:' + h(c.code) + '">' + (c.active ? 'Kikapcsolom' : 'Visszakapcsolom') + '</button>' + (c.active ? '' : ' <span class="kds-small">(most nem váltható be, és akik beváltották, azoknak sem él)</span>') + '</li>');
        });
        H.push('</ul>');
      } else if (st.adm) H.push('<p class="kds-small">Még nincs kupon.</p>');
    }
    H.push('<p class="kds-small kds-foot">Kérdésed van? Írj az <a href="mailto:info@ori.hu">info@ori.hu</a> címre.</p></div>');
    return H.join('');
  }
  function draw() {
    if (!st.open || !el) return;
    var act = document.activeElement, key = act && el.contains(act) ? (act.getAttribute('data-f') || act.getAttribute('data-a')) : '', top = el.scrollTop;
    el.innerHTML = html(); el.scrollTop = top;
    if (key) { var n = el.querySelector('[data-f="' + key + '"],[data-a="' + key + '"]'); if (n) n.focus({ preventScroll: true }); }
  }
  function say(m, good) { st.msg = m || ''; st.good = !!good; st.busy = false; draw(); }

  KSub.open = function (toCode) {
    if (!el) {
      el = document.createElement('div'); el.id = 'kd-sub';
      el.addEventListener('click', function (ev) { if (ev.target === el) KSub.close(); else onAct(ev); });
      el.addEventListener('input', function (ev) { var k = ev.target.getAttribute('data-f'); if (!k) return; if (k === 'code') st.code = ev.target.value; else st.f[k.slice(2)] = ev.target.value; });
      el.addEventListener('keydown', function (ev) { if (ev.key === 'Escape') KSub.close(); else if (ev.key === 'Enter' && ev.target.getAttribute('data-f') === 'code') redeem(); });
      document.body.appendChild(el);
    }
    var a = app(); if (a && (a.state.loginOpen || a.state.gymOpen)) a.setState({ loginOpen: false, gymOpen: false });
    if (!st.open) { lastFocus = document.activeElement; st.msg = ''; st.good = false; st.admMsg = ''; }
    st.open = true; el.hidden = false; document.documentElement.style.overflow = 'hidden';
    draw(); el.scrollTop = 0;
    var first = toCode ? el.querySelector('#kds-code') : el.querySelector('.kds-x'); if (first) first.focus();
    if (uid) { load(); extra(); }
    if (st.paid) poll();
  };
  KSub.close = function () {
    if (!st.open) return;
    st.open = false; st.paid = false; if (el) { el.hidden = true; el.innerHTML = ''; }
    document.documentElement.style.overflow = '';
    if (lastFocus && document.contains(lastFocus)) lastFocus.focus(); else { var b = document.querySelector('#app header button'); if (b) b.focus(); }
  };
  function poll() {
    pollN = 0;
    (function step() {
      if (!st.open || !st.paid) return;
      if (st.acc && st.acc.sub && st.acc.sub.active) { draw(); return; }
      if (pollN++ > 25) return;
      load().then(function () { setTimeout(step, 3000); });
    })();
  }
  function needLogin(m) {
    reopen = true; KSub.close();
    var a = app(); if (a) a.setState({ loginOpen: true, authMsg: m, gymOpen: false });
    window.scrollTo(0, 0);
  }

  /* ---- műveletek ---- */
  var ERR = { auth: 'A kuponhoz előbb lépj be.', rate: 'Túl sok próbálkozás. Próbáld újra egy óra múlva.', nocode: 'Ez a kód nem érvényes. Nézd meg, jól írtad-e be.', expired: 'Ez a kupon már lejárt.', full: 'Ezt a kupont már a megengedett számú tag beváltotta.' };
  function redeem() {
    var code = clean(st.code), c = cli(), a = app();
    if (st.busy) return;
    if (!code) return say('Írd be a kuponkódot.');
    if (!c) return say('A kuponbeváltás most nem érhető el. Próbáld meg később.');
    if (!uid) { ss(K_CODE, code); return needLogin('Lépj be, és a kupont a fiókodhoz kötjük.'); }
    st.busy = true; st.msg = ''; draw();
    c.rpc('redeem_coupon', { p_code: code }).then(function (r) {
      var d = r.data;
      if (r.error || !d) return say('Most nem sikerült. Próbáld újra.');
      if (!d.ok) return say(ERR[d.err] || 'Most nem sikerült. Próbáld újra.');
      st.code = ''; ss(K_CODE, null);
      var k = d.gym_key, known = k && gyms()[k];
      if (known && a && a.state.gym !== k) a.setState({ gym: k, done: {}, finished: false, gymTouched: true, catOpen: '', pend: '' });
      say(d.again ? 'Ezt a kupont már beváltottad, él.' : k ? 'Sikerült. Itt mostantól ingyenes: ' + gymName(k) + '.' + (known ? ' Át is állítottuk erre a teremre.' : '') : 'Sikerült. Minden funkció ingyenes' + (d.days ? ' ' + d.days + ' napig.' : '.'), true);
      load();
    }, function () { say('Nincs kapcsolat. Próbáld újra.'); });
  }
  function pay(plan) {
    var a = app(), u = a && a.state.user, link = C.links && C.links[plan];
    if (!payOn() || !link) return;
    if (!u) return needLogin('Az előfizetéshez lépj be, hogy a fiókodhoz tudjuk kötni.');
    location.href = link + (link.indexOf('?') < 0 ? '?' : '&') + 'client_reference_id=' + encodeURIComponent(u.id) + (u.email ? '&prefilled_email=' + encodeURIComponent(u.email) : '') + '&locale=hu';
  }
  function extra() {
    var c = cli(), a = app(), s = a ? a.state : {};
    if (!c || !uid) return;
    if (s.admin) c.from('coupons').select('code,gym_key,days,valid_until,max_uses,used,active,note').order('created_at', { ascending: false }).limit(300).then(function (r) { if (!r.error) { st.adm = r.data || []; draw(); } });
    else if (s.mine && s.mine.id) c.from('coupons').select('code,used,max_uses,active').eq('gym_key', 'g:' + s.mine.id).then(function (r) { if (!r.error) { st.mine = r.data || []; draw(); } });
  }
  function slug(n) { return String(n || 'KUPON').normalize('NFD').replace(/[\u0300-\u036f]/g, '').toUpperCase().replace(/[^A-Z0-9]+/g, ' ').trim().split(' ')[0].slice(0, 12) || 'KUPON'; }
  function admGen() {
    var A = 'ABCDEFGHJKMNPQRSTUVWXYZ23456789', r = '', b = new Uint8Array(4), i; crypto.getRandomValues(b);
    for (i = 0; i < 4; i++) r += A[b[i] % A.length];
    st.f.code = slug(st.f.gym ? gymName(st.f.gym) : 'KONDI') + '-' + r; draw();
  }
  function admNew() {
    var f = st.f, c = cli(), code = clean(f.code), n = function (v) { v = parseInt(v, 10); return v > 0 ? v : null; };
    if (!/^[A-Z0-9][A-Z0-9-]{3,31}$/.test(code)) { st.admMsg = 'A kód 4–32 karakter legyen: nagybetű, szám, kötőjel.'; return draw(); }
    st.admMsg = 'Mentés…'; draw();
    c.from('coupons').insert({ code: code, gym_key: f.gym || null, days: n(f.days), valid_until: f.until || null, max_uses: n(f.max), note: String(f.note || '').slice(0, 200) }).then(function (r) {
      if (r.error) { st.admMsg = /duplicate|unique/i.test(r.error.message || '') ? 'Ilyen kód már van. Válassz másikat.' : 'Nem sikerült menteni.'; return draw(); }
      st.admMsg = 'Kész. Link a tagoknak: kondiedzo.hu/?kupon=' + code; st.f = { code: '', gym: f.gym, days: '', until: '', max: '', note: '' }; extra();
    });
  }
  function admTog(code) {
    var c = cli(), it = (st.adm || []).filter(function (x) { return x.code === code; })[0]; if (!it) return;
    c.from('coupons').update({ active: !it.active }).eq('code', code).then(function () { extra(); });
  }
  function onAct(ev) {
    var b = ev.target.closest ? ev.target.closest('[data-a]') : null; if (!b || b.disabled) return;
    var act = b.getAttribute('data-a'), a = app(), e;
    if (act === 'close') KSub.close();
    else if (act === 'open') KSub.open();
    else if (act === 'opencode') KSub.open(true);
    else if (act === 'redeem') redeem();
    else if (act === 'login') needLogin('');
    else if (act === 'portal') window.open(C.portal + (a && a.state.user && a.state.user.email ? (C.portal.indexOf('?') < 0 ? '?' : '&') + 'prefilled_email=' + encodeURIComponent(a.state.user.email) : ''), '_blank', 'noopener');
    else if (act === 'gym') { e = ent(a.state); if (e.c && e.c.gym_key) { KSub.close(); a.setState({ gym: e.c.gym_key, done: {}, finished: false, gymTouched: true, catOpen: '', pend: '' }); } }
    else if (act.indexOf('pay:') === 0) pay(act.slice(4));
    else if (act === 'adm-gen') admGen();
    else if (act === 'adm-new') admNew();
    else if (act.indexOf('adm-tog:') === 0) admTog(act.slice(8));
  }
  document.addEventListener('visibilitychange', function () { if (document.visibilityState === 'visible' && uid) load(); });

  var css = document.createElement('style');
  css.textContent = [
    'body.kd-lock #app>div>*:not(header){filter:blur(7px);pointer-events:none;user-select:none}',
    '#kd-sub-tab{display:none}@media(max-width:760px){#kd-sub-btn{display:none!important}#kd-sub-tab{display:inline-block}}',
    '@media (min-width:761px){#app header>div{column-gap:10px!important}nav[aria-label="Fő"] button{padding:0 6px!important;letter-spacing:.04em!important}#kd-sub-btn{padding:0 10px!important;letter-spacing:.04em!important}#kd-sub-btn+div>button{padding:0 14px!important}}',
    'body.kd-lock #kd-inst{display:none!important}',
    '#kd-wall{position:fixed;left:0;right:0;bottom:0;z-index:45;box-sizing:border-box;background:#0E0D0C;color:#ECE7DE;border-top:4px solid #C4532D;padding:20px 24px calc(20px + env(safe-area-inset-bottom));font-family:"Archivo",system-ui,sans-serif;box-shadow:0 -16px 48px rgba(0,0,0,.4)}',
    '#kd-wall>div{max-width:760px;margin:0 auto}#kd-wall h2{margin:0 0 8px;font-size:26px;line-height:1.1;font-weight:800;font-stretch:78%;text-transform:uppercase;letter-spacing:.01em}#kd-wall p{margin:0 0 14px;font-size:16px;line-height:1.5;max-width:64ch}#kd-wall .kds-k{color:#E08A63;margin:0 0 6px}',
    '.kds-k{margin:0 0 6px;font-family:"Archivo Narrow","Archivo",sans-serif;font-size:13px;font-weight:600;letter-spacing:.14em;text-transform:uppercase;color:#5F5850}',
    '.kds-btns{display:flex;flex-wrap:wrap;gap:10px}',
    '.kds-b{box-sizing:border-box;min-height:48px;padding:0 20px;display:inline-flex;align-items:center;justify-content:center;font:inherit;font-weight:700;font-size:14px;letter-spacing:.08em;text-transform:uppercase;cursor:pointer;background:transparent;color:inherit;border:1.5px solid currentColor;border-radius:0}',
    '.kds-b.kds-p{background:#C4532D;color:#fff;border-color:#C4532D}.kds-b.kds-d{background:#151311;color:#F3EFE8;border-color:#151311}.kds-b[disabled]{background:#D8D1C5;border-color:#D8D1C5;color:#5F5850;cursor:default}',
    '.kds-b:focus-visible,.kds-l:focus-visible,.kds-x:focus-visible,#kd-sub input:focus-visible,#kd-sub select:focus-visible{outline:3px solid #C4532D;outline-offset:2px}',
    '#kd-sub{position:fixed;inset:0;z-index:70;background:rgba(14,13,12,.74);display:flex;justify-content:center;align-items:flex-start;overflow:auto;-webkit-overflow-scrolling:touch;font-family:"Archivo",system-ui,sans-serif;color:#151311;font-size:16px;line-height:1.5}#kd-sub[hidden]{display:none}',
    '.kds-sheet{box-sizing:border-box;width:100%;max-width:640px;min-height:100%;background:#F3EFE8;padding:0 20px calc(28px + env(safe-area-inset-bottom))}',
    '@media(min-width:700px){#kd-sub{padding:32px 16px}.kds-sheet{min-height:0;padding:0 28px 28px;border:1.5px solid #151311}}',
    '.kds-top{position:sticky;top:0;z-index:1;display:flex;align-items:center;justify-content:space-between;gap:12px;background:#F3EFE8;padding:14px 0 10px;border-bottom:1.5px solid #151311}',
    '.kds-top h2{margin:0;font-size:28px;line-height:1;font-weight:800;font-stretch:78%;text-transform:uppercase}',
    '.kds-x{min-height:44px;padding:0 4px;background:transparent;border:0;font:inherit;font-size:15px;text-decoration:underline;color:#151311;cursor:pointer}',
    '.kds-sheet h3{margin:28px 0 8px;font-size:20px;line-height:1.15;font-weight:800;font-stretch:78%;text-transform:uppercase}.kds-sheet p{margin:0 0 10px}.kds-sheet a{color:#9C3F20}',
    '.kds-status{margin:18px 0 0;background:#0E0D0C;color:#ECE7DE;padding:18px 20px}.kds-status .kds-k{color:#E08A63}.kds-status p{margin:0}.kds-status .kds-big{font-size:24px;line-height:1.15;font-weight:800;font-stretch:78%;text-transform:uppercase;margin:0 0 6px}.kds-status .kds-b{margin-top:14px}',
    '.kds-note{margin:14px 0 0!important;padding:10px 14px;background:#E9E3D8;border-left:4px solid #C4532D;font-size:15px}',
    '.kds-plans{display:grid;grid-template-columns:1fr 1fr;gap:12px}@media(max-width:520px){.kds-plans{grid-template-columns:1fr}}',
    '.kds-plan{display:flex;flex-direction:column;gap:6px;border:1.5px solid #151311;padding:16px;background:#F3EFE8}.kds-plan.kds-best{background:#E9E3D8;border-width:3px}.kds-plan p{margin:0;font-size:15px}.kds-plan .kds-b{margin-top:auto;width:100%}.kds-plan p:nth-of-type(3){margin-bottom:10px}',
    '.kds-price{font-size:30px!important;line-height:1.1;font-weight:800;font-stretch:78%}.kds-price span{font-size:15px;font-weight:500;font-stretch:100%;color:#5F5850}',
    '.kds-small{font-size:14px;color:#5F5850}.kds-plans+.kds-small{margin-top:10px}.kds-foot{margin-top:28px!important;padding-top:14px;border-top:1px solid #C9C1B4}',
    '.kds-row{display:flex;gap:8px;align-items:stretch}.kds-row input{flex:1 1 auto;min-width:0}.kds-row .kds-b{white-space:nowrap;flex:none}',
    '#kd-sub input,#kd-sub select{box-sizing:border-box;min-height:48px;padding:0 12px;border:1.5px solid #151311;border-radius:0;background:#fff;color:#151311;font:inherit;font-size:16px;width:100%}#kds-code{text-transform:uppercase;letter-spacing:.06em;font-weight:600}#kds-code::placeholder{text-transform:none;letter-spacing:0;font-weight:400}',
    '.kds-msg{min-height:24px;margin:8px 0 0!important;font-weight:600;color:#9C2B12}.kds-msg.kds-ok{color:#1F6B3A}',
    '.kds-l{min-height:44px;padding:0;background:transparent;border:0;font:inherit;font-size:inherit;text-decoration:underline;color:#151311;cursor:pointer;font-weight:600}',
    '.kds-list{margin:8px 0 0;padding:0;list-style:none}.kds-list li{padding:10px 0;border-top:1px solid #C9C1B4;overflow-wrap:anywhere}',
    '.kds-form{display:flex;flex-direction:column;gap:12px}.kds-form label{display:flex;flex-direction:column;gap:4px;font-size:14px;font-weight:600}.kds-form .kds-b{align-self:flex-start}'
  ].join('\n');
  document.head.appendChild(css);
})();
