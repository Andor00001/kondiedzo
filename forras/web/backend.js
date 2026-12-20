/* Kondiedző – kapcsolat a háttérrel: fiók, mentés, termek, fotók. Beállítás nélkül az app helyben működik. */
(function () {
  var CFG = window.__KB_CFG || null, sb = null, uid = '', pushT = null, lastPush = '', busyPh = false;
  var KB = window.KB = { on: !!(CFG && CFG.url && CFG.key && window.supabase), google: !!(CFG && CFG.google && CFG.googleClient), requireLogin: !!(CFG && CFG.requireLogin) };
  var SYNC = ['gym', 'sel', 'goal', 'days', 'dur', 'flags', 'm', 'sex', 'age', 'body', 'own', 'places', 'ph', 'name', 'note', 'log', 'wlog', 'sugNo', 'sugOk', 'ft', 'ftSkip', 'prog', 'chatEx', 'mHist'];
  function app() { return window.__kd; }
  function set(o) { var a = app(); if (a) a.setState(o); }
  function hu(e) {
    var m = (e && (e.message || e.error_description || e.msg)) || String(e || '');
    if (/rate|429|too many|security purposes/i.test(m)) return 'Túl sok próbálkozás. Várj egy percet, és próbáld újra.';
    if (/expired|invalid|otp/i.test(m)) return 'A kód lejárt vagy nem jó. Kérj újat.';
    if (/network|fetch|load failed/i.test(m)) return 'Nincs kapcsolat. Próbáld újra.';
    if (/duplicate|unique/i.test(m)) return 'Ehhez a fiókhoz már tartozik terem.';
    return 'Nem sikerült. Próbáld újra.';
  }
  function blobOf(dataUrl) { var p = dataUrl.split(','), bin = atob(p[1]), a = new Uint8Array(bin.length); for (var i = 0; i < bin.length; i++) a[i] = bin.charCodeAt(i); return new Blob([a], { type: 'image/jpeg' }); }
  function safe(s) { return String(s).replace(/[^a-zA-Z0-9_-]/g, '_').slice(0, 60); }

  KB.upload = function (dataUrl, name) {
    if (!uid) return Promise.reject(new Error('auth'));
    var path = uid + '/' + safe(name) + '-' + Date.now().toString(36) + '.jpg';
    return sb.storage.from('photos').upload(path, blobOf(dataUrl), { contentType: 'image/jpeg', cacheControl: '31536000' }).then(function (r) {
      if (r.error) throw r.error; return sb.storage.from('photos').getPublicUrl(path).data.publicUrl;
    });
  };

  /* ---- belépés ---- */
  KB.sendCode = function (email) {
    email = String(email || '').trim().toLowerCase();
    if (!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email)) { set({ authMsg: 'Írd be az e-mail-címed.' }); return; }
    set({ authBusy: true, authMsg: '' });
    sb.auth.signInWithOtp({ email: email, options: { shouldCreateUser: true, emailRedirectTo: location.origin + '/' } }).then(function (r) {
      if (r.error) set({ authBusy: false, authMsg: hu(r.error) });
      else set({ authBusy: false, authStep: 'code', code: '', email: email, resendAt: Date.now() + 60000, authMsg: 'Elküldtük a belépő levelet. Kattints a benne lévő linkre, vagy írd be ide a kódot. Nézd meg a spam mappát is.' });
    });
  };
  KB.verify = function (email, code) {
    code = String(code || '').replace(/\D/g, '');
    if (code.length < 6) { set({ authMsg: 'Írd be a 6 jegyű kódot az e-mailből.' }); return; }
    set({ authBusy: true, authMsg: '' });
    sb.auth.verifyOtp({ email: String(email).trim().toLowerCase(), token: code, type: 'email' }).then(function (r) {
      if (r.error) set({ authBusy: false, authMsg: hu(r.error) }); else set({ authBusy: false, authStep: '', code: '', authMsg: '', loginOpen: false });
    });
  };
  /* Google: a Google saját belépőoldala ad egy igazolást (id_token), azt váltjuk be fiókra. Titkos kulcs nem kell. */
  var GKEY = 'kondiedzo.g', gBack = null;
  (function () {
    var h = location.hash;
    if (h.indexOf('id_token=') < 0 && h.indexOf('error=') < 0) return;
    var q = {}; h.slice(1).split('&').forEach(function (kv) { var i = kv.indexOf('='); if (i > 0) q[kv.slice(0, i)] = decodeURIComponent(kv.slice(i + 1)); });
    var st = {}; try { st = JSON.parse(sessionStorage.getItem(GKEY) || '{}'); sessionStorage.removeItem(GKEY); } catch (e) {}
    history.replaceState(null, '', location.pathname + location.search + (st.screen ? '#' + st.screen : ''));
    gBack = q.id_token && q.state && q.state === st.state ? { token: q.id_token, nonce: st.nonce } : { err: q.error || 'state' };
  })();
  function rnd() { var a = new Uint8Array(16); crypto.getRandomValues(a); return Array.prototype.map.call(a, function (b) { return ('0' + b.toString(16)).slice(-2); }).join(''); }
  KB.googleIn = function () {
    if (!CFG.googleClient) return;
    var nonce = rnd(), state = rnd(), a = app();
    set({ authBusy: true, authMsg: '' });
    crypto.subtle.digest('SHA-256', new TextEncoder().encode(nonce)).then(function (d) {
      var hashed = Array.prototype.map.call(new Uint8Array(d), function (b) { return ('0' + b.toString(16)).slice(-2); }).join('');
      try { sessionStorage.setItem(GKEY, JSON.stringify({ nonce: nonce, state: state, screen: a ? a.state.screen : '' })); } catch (e) {}
      location.href = 'https://accounts.google.com/o/oauth2/v2/auth?' + [
        ['client_id', CFG.googleClient], ['redirect_uri', location.origin + '/'], ['response_type', 'id_token'],
        ['scope', 'openid email profile'], ['nonce', hashed], ['state', state], ['prompt', 'select_account']
      ].map(function (p) { return p[0] + '=' + encodeURIComponent(p[1]); }).join('&');
    });
  };
  function finishGoogle() {
    if (!gBack) return; var g = gBack; gBack = null;
    if (!g.token) { if (g.err !== 'access_denied') set({ loginOpen: true, authMsg: 'A Google-belépés nem sikerült. Próbáld újra.' }); return; }
    set({ loginOpen: true, authBusy: true, authMsg: '' });
    sb.auth.signInWithIdToken({ provider: 'google', token: g.token, nonce: g.nonce }).then(function (r) {
      if (r.error) set({ authBusy: false, authMsg: 'A Google-belépés nem sikerült. Próbáld újra.' });
      else set({ authBusy: false, authMsg: '', loginOpen: false });
    });
  }
  KB.out = function () {
    var done = function () { sb.auth.signOut().then(function () { set({ loginOpen: false, remOn: false, progPics: [] }); }); };
    if (!KB.pushOk() || !uid) { done(); return; }
    navigator.serviceWorker.ready.then(function (reg) { return reg.pushManager.getSubscription(); }).then(function (sub) {
      if (!sub) return; return sb.from('push_subs').delete().eq('endpoint', sub.endpoint).then(function () { return sub.unsubscribe(); });
    }).then(done, done);
  };

  /* ---- saját adatok mentése a fiókba ---- */
  function pack(s) { var o = {}; SYNC.forEach(function (k) { o[k] = s[k]; }); var ph = {}; Object.keys(s.ph || {}).forEach(function (k) { if (String(s.ph[k]).indexOf('data:') !== 0) ph[k] = s.ph[k]; }); o.ph = ph; return o; }
  KB.push = function (s) {
    if (!uid) return;
    var j = JSON.stringify(pack(s)); if (j === lastPush) return;
    clearTimeout(pushT);
    pushT = setTimeout(function () {
      lastPush = j;
      sb.from('user_state').upsert({ user_id: uid, data: JSON.parse(j), updated_at: new Date().toISOString() }).then(function (r) { if (r.error) lastPush = ''; });
    }, 2500);
    movePhotos(s);
  };
  function movePhotos(s) {
    if (busyPh || !uid) return;
    var k = Object.keys(s.ph || {}).filter(function (x) { return String(s.ph[x]).indexOf('data:') === 0; })[0];
    if (!k) return;
    busyPh = true;
    KB.upload(s.ph[k], k).then(function (url) { var ph = Object.assign({}, app().state.ph); if (ph[k]) ph[k] = url; busyPh = false; set({ ph: ph }); }, function () { busyPh = false; });
  }
  function pull() {
    return sb.from('user_state').select('data').eq('user_id', uid).maybeSingle().then(function (r) {
      var a = app(); if (!a) return;
      if (r.error || !r.data) { KB.push(a.state); return; }
      var d = r.data.data || {}, s = a.state, o = {};
      ['sel', 'goal', 'days', 'dur', 'flags', 'm', 'sex', 'age', 'body', 'own', 'name', 'note', 'ft', 'ftSkip', 'prog'].forEach(function (k) { if (d[k] != null) o[k] = d[k]; });
      o.log = Object.assign({}, d.log || {}, s.log || {});
      var wl = {}; [d.wlog || {}, s.wlog || {}].forEach(function (src) { Object.keys(src).forEach(function (id) { var m = {}; (wl[id] || []).concat(src[id] || []).forEach(function (e) { if (e && e.d) m[e.d] = e; }); wl[id] = Object.keys(m).map(function (k) { return m[k]; }).sort(function (a, b) { var p = function (x) { var q = x.d.split('-'); return +q[0] * 10000 + +q[1] * 100 + +q[2]; }; return p(a) - p(b); }).slice(-30); }); });
      o.mHist = Object.assign({}, d.mHist || {}, s.mHist || {}); o.chatEx = Object.assign({}, d.chatEx || {}, s.chatEx || {}); o.wlog = wl; o.sugNo = Object.assign({}, d.sugNo || {}, s.sugNo || {}); o.sugOk = Object.assign({}, d.sugOk || {}, s.sugOk || {});
      var ids = {}; o.places = (d.places || []).concat(s.places || []).filter(function (p) { if (!p || ids[p.id]) return false; ids[p.id] = 1; return true; });
      o.ph = Object.assign({}, d.ph || {}, s.ph || {});
      if (d.gym && !s.gymTouched) o.gym = d.gym;
      o.profOpen = false;
      set(o);
    });
  }

  /* ---- edzésnapi emlékeztető ---- */
  function b64u(t) { var p = '='.repeat((4 - t.length % 4) % 4), b = atob((t + p).replace(/-/g, '+').replace(/_/g, '/')), a = new Uint8Array(b.length); for (var i = 0; i < b.length; i++) a[i] = b.charCodeAt(i); return a; }
  KB.pushOk = function () { return 'serviceWorker' in navigator && 'PushManager' in window && 'Notification' in window; };
  KB.pushState = function () {
    if (!uid || !KB.pushOk()) return;
    navigator.serviceWorker.ready.then(function (r) { return r.pushManager.getSubscription(); }).then(function (sub) {
      if (!sub) { set({ remOn: false }); return; }
      sb.from('push_subs').select('days,hour,enabled').eq('endpoint', sub.endpoint).maybeSingle().then(function (r) {
        if (r.data && r.data.enabled) set({ remOn: true, remDays: r.data.days, remHour: r.data.hour }); else set({ remOn: false });
      });
    }).catch(function () {});
  };
  KB.pushOn = function (days, hour) {
    if (!uid) { set({ remMsg: 'Lépj be, és a fiókodhoz kötjük az emlékeztetőt.' }); return; }
    if (!KB.pushOk()) { set({ remMsg: 'Ez a böngésző nem tud értesítést küldeni. iPhone-on előbb tedd ki az appot a kezdőképernyőre (Megosztás → Főképernyőhöz adás).' }); return; }
    if (!days || !days.length) { set({ remMsg: 'Jelölj ki legalább egy napot.' }); return; }
    set({ remBusy: true, remMsg: '' });
    Notification.requestPermission().then(function (perm) {
      if (perm !== 'granted') { set({ remBusy: false, remMsg: 'Az értesítést a böngészőben kell engedélyezni. A címsor melletti lakat ikonnál bekapcsolhatod.' }); return; }
      return fetch(CFG.url + '/functions/v1/push-reminders', { headers: { apikey: CFG.key } }).then(function (r) { return r.json(); }).then(function (j) {
        return navigator.serviceWorker.ready.then(function (reg) { return reg.pushManager.getSubscription().then(function (s0) { return s0 || reg.pushManager.subscribe({ userVisibleOnly: true, applicationServerKey: b64u(j.key) }); }); });
      }).then(function (sub) {
        var k = sub.toJSON();
        return sb.from('push_subs').upsert({ user_id: uid, endpoint: sub.endpoint, p256dh: k.keys.p256dh, auth: k.keys.auth, days: days, hour: hour, enabled: true }, { onConflict: 'endpoint' });
      }).then(function (r) {
        if (r && r.error) throw r.error;
        set({ remBusy: false, remOn: true, remMsg: 'Bekapcsolva. A kijelölt napokon ' + hour + ' óra körül jön egy rövid értesítés.' });
      });
    }).catch(function () { set({ remBusy: false, remMsg: 'Nem sikerült bekapcsolni. Próbáld újra.' }); });
  };
  KB.pushOffNow = function () {
    set({ remBusy: true, remMsg: '' });
    navigator.serviceWorker.ready.then(function (reg) { return reg.pushManager.getSubscription(); }).then(function (sub) {
      if (!sub) return;
      return sb.from('push_subs').delete().eq('endpoint', sub.endpoint).then(function () { return sub.unsubscribe(); });
    }).then(function () { set({ remBusy: false, remOn: false, remMsg: 'Kikapcsolva. Bármikor visszakapcsolhatod.' }); }, function () { set({ remBusy: false, remMsg: 'Nem sikerült kikapcsolni. Próbáld újra.' }); });
  };

  /* ---- privát fejlődési fotók ---- */
  KB.progLoad = function () {
    if (!uid) { set({ progPics: [] }); return; }
    sb.storage.from('progress').list(uid, { limit: 200, sortBy: { column: 'name', order: 'desc' } }).then(function (r) {
      var fs = (r.data || []).filter(function (f) { return /\.jpe?g$/i.test(f.name); });
      if (!fs.length) { set({ progPics: [] }); return; }
      var paths = fs.map(function (f) { return uid + '/' + f.name; });
      return sb.storage.from('progress').createSignedUrls(paths, 3600).then(function (q) {
        set({ progPics: (q.data || []).filter(function (x) { return x.signedUrl; }).map(function (x) { return { path: x.path, url: x.signedUrl, d: x.path.split('/')[1].slice(0, 10) }; }) });
      });
    }).catch(function () { set({ progMsg: 'A fotókat most nem sikerült betölteni.' }); });
  };
  setInterval(function () { if (uid && document.visibilityState === 'visible' && (app() && (app().state.progPics || []).length)) KB.progLoad(); }, 50 * 60 * 1000);
  KB.progUp = function (dataUrl) {
    if (!uid) { set({ progMsg: 'Lépj be, és a fotók a privát tárhelyedre kerülnek.' }); return; }
    var d = new Date(), day = d.getFullYear() + '-' + ('0' + (d.getMonth() + 1)).slice(-2) + '-' + ('0' + d.getDate()).slice(-2);
    var path = uid + '/' + day + '-' + Date.now().toString(36) + '.jpg';
    set({ progBusy: true, progMsg: '' });
    sb.storage.from('progress').upload(path, blobOf(dataUrl), { contentType: 'image/jpeg' }).then(function (r) {
      set({ progBusy: false, progMsg: r.error ? 'Nem sikerült feltölteni. Próbáld újra.' : 'Elmentve. Csak te látod.' }); if (!r.error) KB.progLoad();
    });
  };
  KB.progDel = function (path) {
    if (!uid || String(path).indexOf(uid + '/') !== 0) return;
    sb.storage.from('progress').remove([path]).then(function (r) { set({ progMsg: r.error ? 'Nem sikerült törölni.' : 'Törölve.', progAsk: '' }); KB.progLoad(); });
  };

  /* ---- termek ---- */
  function shape(g) {
    var eq = [], ph = {}; (g.gym_equipment || []).forEach(function (e) { eq.push(e.eq_type); if (e.photo_url) ph[e.eq_type] = e.photo_url; });
    return { id: g.id, n: g.name, c: g.city || 'Csatlakozott terem', web: g.website || '', status: g.status, note: g.check_note || '', img: g.cover_url || ph[eq.filter(function (t) { return ph[t]; })[0]] || '', eq: eq, ph: ph, remote: true };
  }
  KB.loadGyms = function () {
    return sb.from('gyms').select('id,name,city,website,status,check_note,cover_url,gym_equipment(eq_type,photo_url)').eq('status', 'approved').order('name').then(function (r) {
      if (r.error) return; var rg = {}; (r.data || []).forEach(function (g) { rg['g:' + g.id] = shape(g); }); set({ rg: rg });
    });
  };
  KB.loadMine = function () {
    if (!uid) return Promise.resolve();
    return sb.from('gyms').select('id,name,city,website,status,check_note,cover_url,gym_equipment(eq_type,photo_url)').eq('owner', uid).maybeSingle().then(function (r) {
      if (!r.error) set({ mine: r.data ? shape(r.data) : null });
    });
  };
  KB.regGym = function (f) {
    var name = String(f.name || '').trim(), web = String(f.web || '').trim();
    if (name.length < 2 || web.length < 4) { set({ gymMsg: 'Add meg a terem nevét és a honlapját.' }); return; }
    set({ gymBusy: true, gymMsg: '' });
    sb.from('gyms').insert({ name: name, city: String(f.city || '').trim(), website: web }).select('id').single().then(function (r) {
      if (r.error) { set({ gymBusy: false, gymMsg: hu(r.error) }); return; }
      var id = r.data.id;
      return sb.from('gym_contacts').insert({ gym_id: id, contact: String(f.contact || '').trim() }).then(function () { return check(id); });
    });
  };
  function check(id) {
    return sb.functions.invoke('gym-check', { body: { gym_id: id } }).then(function (r) {
      var d = r.data || {};
      set({ gymBusy: false, gymMsg: d.status === 'approved' ? 'Rendben, a terem elfogadva. Töltsd fel a gépeket.' : (d.note || 'A jelentkezés megérkezett. Kézi jóváhagyásra vár.') });
      return Promise.all([KB.loadMine(), KB.loadGyms()]);
    });
  }
  KB.recheck = function () { var m = app().state.mine; if (m) { set({ gymBusy: true, gymMsg: '' }); check(m.id); } };
  KB.addEq = function (type, dataUrl) {
    var m = app().state.mine; if (!m) return;
    var go = function (url) { return sb.from('gym_equipment').upsert({ gym_id: m.id, eq_type: type, photo_url: url || '' }, { onConflict: 'gym_id,eq_type' }).then(function (r) { if (r.error) set({ gymMsg: hu(r.error) }); return Promise.all([KB.loadMine(), KB.loadGyms()]); }); };
    return !dataUrl ? go('') : /^https?:/.test(dataUrl) ? go(dataUrl) : KB.upload(dataUrl, 'terem-' + type).then(go, function () { return go(''); });
  };
  KB.delEq = function (type) {
    var m = app().state.mine; if (!m) return;
    return sb.from('gym_equipment').delete().eq('gym_id', m.id).eq('eq_type', type).then(function () { return Promise.all([KB.loadMine(), KB.loadGyms()]); });
  };

  /* ---- kérdés az üzemeltetőnek ---- */
  KB.ask = function (dataUrl, place) {
    if (!uid) { set({ askMsg: 'Lépj be, és megkérdezzük helyetted.' }); return; }
    if (!dataUrl) { set({ askMsg: 'Előbb fotózd le, amit nem ismersz.' }); return; }
    set({ askMsg: 'Küldjük…' });
    KB.upload(dataUrl, 'kerdes').then(function (url) { return sb.from('asks').insert({ photo_url: url, place: String(place || '').slice(0, 160) }); }).then(function (r) {
      set({ askMsg: r && r.error ? hu(r.error) : 'Elküldtük. Itt jelenik meg a válasz, amint megvan.', pend: r && r.error ? app().state.pend : '' }); KB.loadAsks();
    }, function (e) { set({ askMsg: hu(e) }); });
  };
  KB.loadAsks = function () {
    if (!uid) return;
    sb.from('asks').select('id,photo_url,place,status,answer_eq,created_at').eq('user_id', uid).order('created_at', { ascending: false }).limit(20).then(function (r) { if (!r.error) set({ asks: r.data || [] }); });
  };
  KB.dropAsk = function (id) { sb.from('asks').delete().eq('id', id).then(KB.loadAsks); };

  /* ---- üzemeltető ---- */
  KB.loadAdmin = function () {
    return Promise.all([
      sb.from('gyms').select('id,name,city,website,status,check_note,created_at,gym_contacts(email,contact)').eq('status', 'pending').order('created_at'),
      sb.from('asks').select('id,photo_url,place,created_at').eq('status', 'open').order('created_at').limit(50)
    ]).then(function (rs) { set({ adm: { gyms: (rs[0].data || []), asks: (rs[1].data || []) } }); });
  };
  KB.adminGym = function (id, ok) { sb.from('gyms').update({ status: ok ? 'approved' : 'rejected' }).eq('id', id).then(function () { KB.loadAdmin(); KB.loadGyms(); }); };
  KB.adminAsk = function (id, type) { sb.from('asks').update({ status: 'answered', answer_eq: type }).eq('id', id).then(KB.loadAdmin); };

  function onUser(user) {
    var id = user ? user.id : '';
    if (id === uid) return;
    uid = id; lastPush = '';
    if (!user) { set({ user: null, admin: false, mine: null, adm: null, asks: [], progPics: [] }); return; }
    set({ user: { id: user.id, email: user.email || '' }, authStep: '', authMsg: '', code: '' });
    pull(); KB.loadMine(); KB.loadAsks(); KB.pushState(); KB.progLoad();
    sb.rpc('is_admin').then(function (r) { if (r.data === true) { set({ admin: true }); KB.loadAdmin(); } });
  }
  KB.start = function () {
    if (!KB.on) return;
    sb = window.supabase.createClient(CFG.url, CFG.key, { auth: { flowType: 'pkce', persistSession: true, detectSessionInUrl: true } });
    KB.client = sb;
    sb.auth.onAuthStateChange(function (ev, session) { setTimeout(function () { onUser(session && session.user); }, 0); });
    KB.loadGyms();
    finishGoogle();
  };
})();
