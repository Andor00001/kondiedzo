# app/logic.js (a tervezővászon változata) -> web/logic.js (az élő oldal változata). Újrafuttatható.
R = '/home/claude/izom/'
s = open(R + 'app/logic.js').read()
def rep(old, new, n=1):
    global s
    assert s.count(old) == n, (s.count(old), old[:90])
    s = s.replace(old, new)

rep("gymRegName: '', gymRegWeb: '', gymPhotos: 0, gymReg: 0 };",
    "gymRegName: '', gymRegWeb: '', gymRegCity: '', gymRegContact: '', gymMsg: '', gymBusy: false, places: [], ph: {}, newPlace: '', pend: '', sumPer: 'het', name: '', note: '', shareMsg: '',\n      user: null, admin: false, mine: null, adm: null, asks: [], rg: {}, authStep: '', authMsg: '', authBusy: false, code: '', resendAt: 0, askMsg: '', gymTouched: false, catOpen: '' };")

rep("const gym = D.gyms[s.gym], has = id => gym.eq.indexOf(id) >= 0 || !!s.own[id];", """const KB = window.KB || { on: false }, isIn = KB.on && !!s.user, GY = Object.assign({}, D.gyms, s.rg || {}), places = s.places || [];
    const ownPl = GY[s.gym] ? null : (places.find(p => p.id === s.gym) || null);
    const gym = GY[s.gym] || (ownPl ? { n: ownPl.n, c: 'Saját hely', eq: ownPl.eq } : D.gyms.oxy);
    const gymKey = GY[s.gym] || ownPl ? s.gym : 'oxy';
    const mineKey = s.mine ? 'g:' + s.mine.id : '', isMine = isIn && !!s.mine && s.mine.status === 'approved' && gymKey === mineKey;
    const canEdit = !!ownPl || isMine, eqOk = id => !!D.eq[id];
    const edEq = isMine ? s.mine.eq : ownPl ? ownPl.eq : [];
    const gymEq = (isMine ? s.mine.eq : gym.eq).filter(eqOk);
    const has = id => gymEq.indexOf(id) >= 0 || !!s.own[id];
    const eqImg = id => (ownPl ? (s.ph || {})[ownPl.id + '/' + id] : ((isMine ? s.mine.ph : gym.ph) || {})[id]) || D.eq[id].img;
    const pickGym = k => () => this.setState({ gym: k, done: {}, finished: false, gymOpen: false, gymTouched: true, pend: '', askMsg: '', catOpen: '' });""")

rep("['naptar', 'Naptár'], ['meres', 'Mérés']", "['naptar', 'Naptár'], ['osszefoglalo', 'Összefoglaló'], ['meres', 'Mérés']")
rep("const gymMenu = Object.keys(D.gyms).map(k => ({ n: D.gyms[k].n, pick: set({ gym: k, done: {}, finished: false, gymOpen: false }), bg: s.gym === k ? INK : 'transparent', fg: s.gym === k ? CREAM : INK }));",
    "const gymMenu = Object.keys(GY).map(k => [k, GY[k].n]).concat(places.map(p => [p.id, p.n + ' · saját'])).map(([k, n]) => ({ n, pick: pickGym(k), bg: gymKey === k ? INK : 'transparent', fg: gymKey === k ? CREAM : INK }));")

rep("const mins = x => x.min || dose.min;", """const mins = x => x.min || dose.min;
    const repsOf = x => x.reps || dose.reps;
    const tot = (n, r) => { const m = /^(\\d+)(?:–(\\d+))?\\s*(.*)$/.exec(r); return m ? (m[2] ? n * m[1] + '–' + n * m[2] : String(n * m[1])) + ' ' + (m[3] || 'db') : n + ' × ' + r; };
    const repsTxt = r => /^\\d+(–\\d+)?$/.test(r) ? r + ' ismétlés' : r;
    const doseTxt = x => x.time ? x.time + ', ' + x.pace + ' tempó' : dose.sets + ' × ' + repsOf(x) + ' · pihenő ' + dose.rest;""")
rep("img: e.img, pic: showAn ? an : e.img,", "img: eqImg(x.eq), pic: showAn ? an : eqImg(x.eq),")
rep("""stats: x.time ? [{ l: 'Hányszor', v: '1 alkalom' }, { l: 'Tempó', v: x.pace }, { l: 'Mennyi ideig', v: x.time }]
          : [{ l: 'Hányszor', v: dose.sets + ' × ' + dose.reps }, { l: 'Pihenő', v: dose.rest }, { l: 'Mennyi ideig', v: 'kb. ' + dose.min + ' perc' }],
        dose: x.time ? x.time : dose.sets + ' × ' + dose.reps + ' · pihenő ' + dose.rest,""",
"""stats: x.time ? [{ l: 'Alkalom', v: '1' }, { l: 'Tempó', v: x.pace }, { l: 'Idő', v: x.time }]
          : [{ l: 'Sorozat', v: dose.sets }, { l: 'Ismétlés', v: repsOf(x) }, { l: 'Összesen', v: tot(dose.setsN, repsOf(x)) }, { l: 'Pihenő', v: dose.rest }, { l: 'Idő', v: 'kb. ' + dose.min + ' perc' }],
        dose: doseTxt(x), clock: '',""")
rep("const todayRaw = listFor(TD), today = todayRaw.map(view);",
    "const todayRaw = listFor(TD); let acc = 0; const today = todayRaw.map((x, i) => { acc += mins(x); return Object.assign(view(x, i), { clock: 'Ezzel együtt ' + acc + ' perc telt el a ' + s.dur + ' percből.' }); });")
rep("const nextTxt = ", "const planTxt = !nAll ? '' : s.dur + ' percre: ' + str.length + ' gyakorlat, ' + str.length * dose.setsN + ' sorozat' + (nAll > str.length ? ', bemelegítéssel' : '') + '.';\n    const nextTxt = ")

# gépek: termek, saját helyek, katalógus
i = s.index("    const gyms = Object.keys(D.gyms).map("); j = s.index("    /* ---- összesítés: kalória, izomtérkép ---- */")
s = s[:i] + """    const shrink = (f, cb) => { const r = new FileReader(); r.onload = () => { const im = new Image(); im.onload = () => { const k = Math.min(1, 1100 / Math.max(im.width, im.height)), c = document.createElement('canvas');
      c.width = Math.round(im.width * k); c.height = Math.round(im.height * k); c.getContext('2d').drawImage(im, 0, 0, c.width, c.height); cb(c.toDataURL('image/jpeg', 0.74)); }; im.src = String(r.result); }; r.readAsDataURL(f); };
    const putEq = (id, photo) => { const st = this.state;
      if (isMine) { if (!photo && s.mine.eq.indexOf(id) >= 0) KB.delEq(id); else KB.addEq(id, photo); this.setState({ pend: '', askMsg: '' }); return; }
      if (!ownPl) return;
      const k = ownPl.id + '/' + id, ph = Object.assign({}, st.ph), had = ownPl.eq.indexOf(id) >= 0, drop = had && !photo;
      if (photo) ph[k] = photo; if (drop) delete ph[k];
      this.setState({ places: (st.places || []).map(p => p.id !== ownPl.id ? p : Object.assign({}, p, { eq: drop ? p.eq.filter(q => q !== id) : had ? p.eq : p.eq.concat([id]) })), ph, pend: '', askMsg: '' }); };
    const togEq = id => () => putEq(id, this.state.pend || '');
    const delPlace = k => () => { const st = this.state, ph = Object.assign({}, st.ph); Object.keys(ph).forEach(q => { if (q.indexOf(k + '/') === 0) delete ph[q]; }); this.setState({ places: (st.places || []).filter(p => p.id !== k), ph, gym: st.gym === k ? 'oxy' : st.gym, done: st.gym === k ? {} : st.done }); };
    const plCard = (k, n, c, img, cnt, own) => { const on = gymKey === k; return { n, c, img, alt: n, cnt: cnt + ' gép és eszköz', btn: on ? 'Itt edzel' : 'Ide váltok', pick: pickGym(k), pressed: on ? 'true' : 'false', bbg: on ? INK : 'transparent', bfg: on ? CREAM : INK, own, del: delPlace(k) }; };
    const gyms = Object.keys(GY).map(k => plCard(k, GY[k].n, GY[k].c, GY[k].img || D.gyms.oxy.img, GY[k].eq.filter(eqOk).length, false))
      .concat(places.map(p => { const f = p.eq.filter(eqOk), first = f.map(id => (s.ph || {})[p.id + '/' + id]).filter(Boolean)[0]; return plCard(p.id, p.n, 'Saját hely', first || D.eq[f[0] || 'talaj'].img, f.length, true); }));
    const wc = D.warm.concat([D.cardio]);
    const tools = gymEq.map(id => { const e = D.eq[id], xs = D.ex.filter(x => x.eq === id), w = wc.filter(x => x.eq === id), ms = {}; xs.forEach(x => [x.pri].concat(x.sec).forEach(m => { ms[m] = 1; }));
      return { n: e.n, kind: e.kind, img: eqImg(id), musc: M.filter(x => ms[x[0]]).map(x => x[1]).join(', ') || 'Bemelegítés, kardió',
        rec: xs.length ? dose.sets + ' sorozat, ' + repsTxt(repsOf(xs[0])) : (w[0] ? w[0].time : ''), rec2: xs.length ? 'Pihenő ' + dose.rest + ' · gyakorlatonként kb. ' + dose.min + ' perc' : (w[0] ? w[0].pace + ' tempó' : ''),
        exs: xs.concat(w).map(x => x.n).join(' · '), canDel: canEdit, del: () => { if (isMine) KB.delEq(id); else putEq(id, ''); } }; });
    const defCat = isMine ? 'Teremgépek' : D.catalog[0][0], curCat = s.catOpen || defCat;
    const catalog = D.catalog.map(([g, ids]) => ({ g, open: curCat === g, exp: curCat === g ? 'true' : 'false', tog: set({ catOpen: curCat === g ? '-' : g }), cnt: ids.filter(id => edEq.indexOf(id) >= 0).length + ' / ' + ids.length,
      items: ids.map(id => { const on = edEq.indexOf(id) >= 0, n = D.ex.filter(x => x.eq === id).length; return { n: D.eq[id].n, img: D.eq[id].img, pick: togEq(id), pressed: on ? 'true' : 'false',
        lab: on ? (s.pend ? 'Erre cserélem a fotót' : 'Hozzáadva · törlöm') : 'Ez az', sub: n ? n + ' gyakorlat' : 'Bemelegítés', bbg: on ? INK : ACC, bd: on ? INK : 'transparent' }; }) }));
    const onPlacePhoto = e => { const f = e.target.files && e.target.files[0]; if (f) shrink(f, d => this.setState({ pend: d, askMsg: '' })); };
    const needLogin = KB.on && !!KB.requireLogin && !isIn;
    const addPlace = () => { const st = this.state, n = (st.newPlace || '').trim(); if (!n) return; const id = 'p' + Date.now().toString(36);
      this.setState({ places: (st.places || []).concat([{ id, n: n.slice(0, 60), eq: ['talaj'] }]), newPlace: '', gym: id, done: {}, finished: false, gymTouched: true, catOpen: '', pend: '' }); window.scrollTo(0, 0); };
    const myAsks = (s.asks || []).map(a => { const ok = a.status === 'answered' && eqOk(a.answer_eq); return { img: a.photo_url, st: ok ? 'Megvan: ' + D.eq[a.answer_eq].n : 'Válaszra vár', canAdd: ok && canEdit && edEq.indexOf(a.answer_eq) < 0, add: () => putEq(a.answer_eq, a.photo_url), del: () => KB.dropAsk(a.id) }; });

""" + s[j:]

rep("const onPhoto = e => { const f = e.target.files && e.target.files[0]; if (!f) return; const r = new FileReader(); r.onload = () => this.setState({ myPhoto: String(r.result), photoName: f.name, ownAsk: false }); r.readAsDataURL(f); };",
    "const onPhoto = e => { const f = e.target.files && e.target.files[0]; if (f) shrink(f, d => this.setState({ myPhoto: d, photoName: f.name, askMsg: '' })); };")

# összefoglaló + terem-regisztráció + üzemeltető
i = s.index("    const GS = ["); j = s.index("    const sc = s.screen;")
s = s[:i] + """    const rec = () => ({ p: gym.n, g: s.goal, min: minDone, kcal, sets: strDone.length * dose.setsN, n: nDone, all: nAll, sc: score,
      items: todayRaw.map(x => ({ n: x.n, e: D.eq[x.eq].n, d: x.time ? x.time : dose.sets + ' × ' + repsOf(x), ok: isDone(x) ? 1 : 0 })) });
    const GN = { izom: 'izomépítés', fogy: 'fogyás', ero: 'erő', forma: 'formában maradás' };
    const t0 = new Date(YY, MO, TD), pk = k => { const a = k.split('-').map(Number); return new Date(a[0], a[1] - 1, a[2]); };
    const inPer = d => { const df = Math.round((t0 - d) / 864e5); return s.sumPer === 'nap' ? df === 0 : s.sumPer === 'het' ? df >= 0 && df < 7 : s.sumPer === 'ho' ? d.getFullYear() === YY && d.getMonth() === MO : true; };
    const EMPTY = { p: '', min: 0, kcal: 0, sets: 0, n: 0, all: 0, sc: {}, items: [] };
    const recs = Object.keys(s.log || {}).filter(k => s.log[k]).map(k => ({ d: pk(k), r: typeof s.log[k] === 'object' ? Object.assign({}, EMPTY, s.log[k]) : EMPTY })).filter(o => inPer(o.d)).sort((a, b) => b.d - a.d);
    const sm = recs.reduce((a, o) => { a.min += o.r.min || 0; a.kcal += o.r.kcal || 0; a.sets += o.r.sets || 0; Object.keys(o.r.sc || {}).forEach(m => { a.sc[m] = (a.sc[m] || 0) + o.r.sc[m]; }); return a; }, { min: 0, kcal: 0, sets: 0, sc: {} });
    const scMax = Math.max.apply(null, Object.keys(sm.sc).map(k => sm.sc[k]).concat([1]));
    const sumMusc = M.filter(m => sm.sc[m[0]]).map(m => ({ n: m[1], v: sm.sc[m[0]], s: hu(sm.sc[m[0]], 0) + ' sorozat', w: (sm.sc[m[0]] / scMax * 100) + '%' })).sort((a, b) => b.v - a.v);
    const dFull = d => (d.getFullYear() !== YY ? d.getFullYear() + '. ' : '') + MAB[d.getMonth()] + ' ' + d.getDate() + '., ' + DN[(d.getDay() + 6) % 7].toLowerCase();
    const sumDays = recs.map(o => ({ date: dFull(o.d), place: o.r.p || '', line: o.r.items.length ? o.r.n + ' / ' + o.r.all + ' gyakorlat · ' + o.r.min + ' perc · kb. ' + o.r.kcal + ' kcal' : 'Lezárt edzés, részletek nélkül',
      items: o.r.items.map(it => ({ n: it.n, d: it.d, e: it.e, mark: it.ok ? '✓' : '–', st: it.ok ? 'Kész' : 'Kimaradt', op: it.ok ? '1' : '0.6' })) }));
    const perN = { nap: 'ma', het: 'az elmúlt 7 nap', ho: MNS[MO], mind: 'minden edzés' }[s.sumPer];
    const profLine = (s.sex === 'no' ? 'Nő' : 'Férfi') + ' · ' + ageN + ' év · cél: ' + GN[s.goal] + (kg ? ' · ' + s.m.suly + ' kg' : '');
    const sumLine = 'Edzés: ' + recs.length + ' · Idő: ' + sm.min + ' perc · Sorozat: ' + sm.sets + ' · kb. ' + sm.kcal + ' kcal';
    const sumText = () => { const L = ['Kondiedző – edzésösszefoglaló (' + perN + ')']; if (s.name) L.push('Név: ' + s.name); L.push(profLine); L.push(sumLine);
      if (sumMusc.length) L.push('Legtöbbet dolgozott: ' + sumMusc.slice(0, 5).map(m => m.n).join(', '));
      recs.forEach(o => { L.push(''); L.push(dFull(o.d) + (o.r.p ? ' – ' + o.r.p : '')); o.r.items.forEach(it => L.push((it.ok ? '✓ ' : '– ') + it.n + ' – ' + it.d + (it.ok ? '' : ' (kimaradt)'))); });
      if (s.note) { L.push(''); L.push('Megjegyzés: ' + s.note); } return L.join('\\n'); };
    const share = () => { const t = sumText(), say = m => this.setState({ shareMsg: m });
      if (navigator.share) navigator.share({ title: 'Kondiedző – edzésösszefoglaló', text: t }).catch(() => {});
      else if (navigator.clipboard) navigator.clipboard.writeText(t).then(() => say('Vágólapra másolva. Illeszd be üzenetbe vagy e-mailbe.'), () => say('Nem sikerült másolni. Használd a nyomtatást.'));
      else say('Ezen az eszközön nem megy a megosztás. Használd a nyomtatást.'); };
    const mst = s.mine ? s.mine.status : '', nMine = s.mine ? s.mine.eq.length : 0;
    const regAt = !isIn ? 0 : !s.mine ? 1 : mst !== 'approved' ? 2 : nMine ? 4 : 3;
    const GS = [['Belépsz a terem e-mail-címével', 'Azzal a címmel, amelyik a honlapotokon is szerepel. A kódot oda küldjük, így biztos, hogy ti vagytok.'], ['Megadod a terem adatait', 'Név, város, honlap, kapcsolattartó.'],
      ['Ellenőrzés', 'Megnézzük, hogy a cím a terem honlapjához tartozik-e. Ha nem egyértelmű, az üzemeltető hagyja jóvá.'], ['Feltöltöd a gépeket', 'Lefotózod a gépeket és eszközöket, és kiválasztod, melyik micsoda. A terem megjelenik az alkalmazásban.']];
    const gymSteps = GS.map(([n, t], i) => { const done = i < regAt, cur = i === regAt; return { n, t, mark: done ? '✓' : String(i + 1), bg: done ? '#ECE7DE' : 'transparent', bd: cur || done ? '#ECE7DE' : '#6B645C' }; });
    const adm = s.adm || { gyms: [], asks: [] }, one = v => Array.isArray(v) ? (v[0] || {}) : (v || {});
    const admGyms = adm.gyms.map(g => ({ n: g.name, c: g.city || '–', web: g.website, href: /^https?:\\/\\//i.test(g.website) ? g.website : 'https://' + g.website, mail: one(g.gym_contacts).email || '–', contact: one(g.gym_contacts).contact || '–', note: g.check_note || 'Ellenőrzés folyamatban.',
      when: String(g.created_at || '').slice(0, 10), ok: () => KB.adminGym(g.id, true), no: () => KB.adminGym(g.id, false) }));
    const eqAll = Object.keys(D.eq).map(id => [id, D.eq[id].n]).sort((a, b) => a[1].localeCompare(b[1], 'hu'));
    const admAsks = adm.asks.map(a => ({ img: a.photo_url, place: a.place || '–', opts: eqAll.map(([id, n]) => ({ n, pick: () => KB.adminAsk(a.id, id) })) }));
""" + s[j:]

rep("isEdzes: sc === 'edzes', isNaptar: sc === 'naptar',", "isEdzes: sc === 'edzes', isNaptar: sc === 'naptar', isOsszef: sc === 'osszefoglalo', goEdzes: go('edzes'),\n      goOsszef: () => this.setState({ screen: 'osszefoglalo', sumPer: 'nap', art: '', gymOpen: false, loginOpen: false }),")
rep("askUnknown: set({ ownAsk: true }), ownAsk: s.ownAsk,", "askUnknown: () => KB.on ? KB.ask(this.state.myPhoto, gym.n) : this.setState({ askMsg: 'Ehhez be kell lépni. A belépés beállítás alatt áll.' }), ownAsk: s.ownAsk,")
i = s.index("      gymSteps, gymRegName: s.gymRegName,"); j = s.index("      tabs, gymName: gym.n,")
s = s[:i] + """      gymSteps, gymRegName: s.gymRegName, gymRegWeb: s.gymRegWeb, gymRegCity: s.gymRegCity, gymRegContact: s.gymRegContact,
      onGymRegName: e => this.setState({ gymRegName: e.target.value }), onGymRegWeb: e => this.setState({ gymRegWeb: e.target.value }), onGymRegCity: e => this.setState({ gymRegCity: e.target.value }), onGymRegContact: e => this.setState({ gymRegContact: e.target.value }),
      gymRegSend: () => { const st = this.state; if (!st.gymBusy) KB.regGym({ name: st.gymRegName, web: st.gymRegWeb, city: st.gymRegCity, contact: st.gymRegContact }); },
      gymMsg: s.gymBusy ? 'Ellenőrizzük…' : s.gymMsg, hasGymMsg: s.gymBusy || !!s.gymMsg, regLogin: !isIn, regForm: isIn && !s.mine, hasMine: isIn && !!s.mine,
      mineName: s.mine ? s.mine.n : '', mineSt: { pending: 'Jóváhagyásra vár', approved: 'Elfogadva', rejected: 'Elutasítva' }[mst] || '', mineNote: s.mine ? s.mine.note : '', mineOk: isIn && mst === 'approved', minePending: isIn && mst === 'pending',
      goMine: () => { this.setState({ gym: mineKey, done: {}, finished: false, gymTouched: true, screen: 'gepek', catOpen: '' }); window.scrollTo(0, 0); }, recheck: () => KB.recheck(),
      isAdmin: isIn && !!s.admin, admGyms, admAsks, admEmpty: !admGyms.length && !admAsks.length,
      kbOn: KB.on, kbOff: !KB.on, authCode: s.authStep === 'code', authMail: s.authStep !== 'code', code: s.code, onCode: e => this.setState({ code: e.target.value }),
      sendCode: () => { if (!this.state.authBusy) KB.sendCode(this.state.email); }, verify: () => { if (!this.state.authBusy) KB.verify(this.state.email, this.state.code); }, authBack: set({ authStep: '', authMsg: '', code: '' }),
      authMsg: s.authBusy ? 'Egy pillanat…' : s.authMsg, hasAuthMsg: s.authBusy || !!s.authMsg, hasGoogle: !!KB.google, googleIn: () => KB.googleIn(), userMail: s.user ? s.user.email : '',
      placeLab: ownPl ? 'Hely:' : 'Terem:', planTxt, canEdit, notEdit: !canEdit, noTools: !tools.length, catalog, onPlacePhoto, hasPend: !!s.pend, pend: s.pend,
      askPlace: () => KB.on ? KB.ask(this.state.pend, gym.n) : this.setState({ askMsg: 'Ehhez be kell lépni. A belépés beállítás alatt áll.' }), askMsg: s.askMsg, hasAskMsg: !!s.askMsg,
      editTitle: isMine ? 'A termed gépei' : 'Mi van ezen a helyen?', newPlace: s.newPlace, onNewPlace: e => this.setState({ newPlace: e.target.value }), addPlace, needLogin, canPlace: !needLogin,
      openLogin: () => { this.setState({ loginOpen: true, gymOpen: false }); window.scrollTo(0, 0); }, myAsks, hasAsks: myAsks.length > 0,
      pers: opts([['nap', 'Ma'], ['het', '7 nap'], ['ho', 'Hónap'], ['mind', 'Minden']], 'sumPer'), sumTiles: [{ l: 'Edzés', v: String(recs.length) }, { l: 'Idő', v: sm.min + ' perc' }, { l: 'Sorozat', v: String(sm.sets) }, { l: 'Plusz kalória', v: 'kb. ' + sm.kcal + ' kcal' }],
      sumMusc, hasSumMusc: sumMusc.length > 0, sumDays, noSum: !recs.length, sumPerTxt: perN, sumHead: recs.length ? recs.length + ' edzés, ' + sm.min + ' perc' : 'Még nincs edzés', sumWho: (s.name ? s.name + ' · ' : '') + profLine,
      sumEmpty: s.sumPer === 'nap' ? 'A mai edzés még nincs lezárva. Pipáld ki a gyakorlatokat, és zárd le.' : 'Ebben az időszakban még nincs lezárt edzés.',
      name: s.name, onName: e => this.setState({ name: e.target.value }), note: s.note, hasNote: !!s.note, onNote: e => this.setState({ note: e.target.value }), share, printIt: () => window.print(),
      mailHref: 'mailto:?subject=' + encodeURIComponent('Edzésösszefoglaló' + (s.name ? ' – ' + s.name : '')) + '&body=' + encodeURIComponent(sumText()), shareMsg: s.shareMsg, hasShareMsg: !!s.shareMsg,
""" + s[j:]
rep("gymExp: s.gymOpen ? 'true' : 'false', goGepek: go('gepek'),", "gymExp: s.gymOpen ? 'true' : 'false', goGepek: go('gepek'),")
rep("logged: s.logged, notLogged: !s.logged,", "logged: isIn, notLogged: !isIn,")
rep("login: set({ logged: true, loginOpen: false, profOpen: false }), logout: set({ logged: false, loginOpen: false }),", "logout: () => { if (KB.on) KB.out(); },")
rep("finish: () => this.setState({ finished: true, day: TD, log: Object.assign({}, this.state.log, { [dKey(TD)]: 1 }) }),", "finish: () => this.setState({ finished: true, day: TD, log: Object.assign({}, this.state.log, { [dKey(TD)]: rec() }) }),")
rep("gyms, tools, toolCount: gym.eq.length + ' gép és eszköz',", "gyms, tools, toolCount: gymEq.length + ' gép és eszköz',")
# 2026-12-18: sorozatonkénti jelölés + pihenőidőzítő
rep("    const view = (x, i) => {\n", """    const restSec = t => { const m = /(\\d+)(?:–(\\d+))?\\s*(mp|perc)/.exec(t || ''); if (!m) return 60; const v = m[2] ? (+m[1] + +m[2]) / 2 : +m[1]; return Math.round(m[3] === 'perc' ? v * 60 : v); };
    const setsOf = (dn, x) => dn['s:' + x.id] || (dn[x.id] ? dose.setsN : 0);
    const nextEx = x => { const l = listFor(TD), i = l.findIndex(y => y.id === x.id), dn = this.state.done, r = i < 0 ? null : l.slice(i + 1).find(y => !dn[y.id]); return r ? r.n : ''; };
    const WSTEP = { mellgep: [5, 20], pillango: [5, 15], lehuzo: [5, 25], evezo: [5, 25], vallgep: [5, 15], labtolo: [10, 60], labnyujto: [5, 20], labhajlito: [5, 15], csipotolo: [5, 30], hasgep: [5, 15], vadligep: [5, 25], kabel: [2.5, 10], sulyzo: [2, 6], kettlebell: [4, 8] };
    const topOf = r => { const m = /^(\\d+)(?:–(\\d+))?(\\s*mp)?/.exec(r || ''); return !m || m[3] ? 0 : +(m[2] || m[1]); };
    const TK = dKey(TD), wlog = s.wlog || {};
    const lastOf = x => { const h = (wlog[x.id] || []).filter(e => e.d !== TK); return h.length ? h[h.length - 1] : null; };
    const draftOf = (st, x) => { const dn = st.done['w:' + x.id] || [], wd = (st.wd || {})[x.id], L = lastOf(x), W = WSTEP[x.eq], top = topOf(repsOf(x));
      if (wd) return wd; if (dn.length) return dn[dn.length - 1]; if (L && L.s && L.s.length) { const z = L.s[L.s.length - 1]; return { w: z.w, r: top || z.r }; } return { w: W ? W[1] : 0, r: top }; };
    const fmtW = w => (Math.round(w * 10) / 10 + '').replace('.', ',') + ' kg';
    const sugOf = x => { const W = WSTEP[x.eq], top = topOf(repsOf(x)); if (!W || !top) return null;
      const h = (wlog[x.id] || []).filter(e => e.d !== TK).slice(-2); if (h.length < 2) return null;
      const wOf = e => Math.min.apply(null, e.s.map(z => z.w)), ok = e => e.s.length >= dose.setsN && e.s.every(z => z.r >= top);
      if (!h.every(ok) || wOf(h[0]) !== wOf(h[1])) return null;
      const w = wOf(h[1]), key = TK + '|' + w; return { w, nw: w + W[0], key, top }; };
    const stepD = (x, f, dv) => () => { const st = this.state, d = Object.assign({}, draftOf(st, x)), W = WSTEP[x.eq];
      if (f === 'w') d.w = Math.max(0, Math.round((d.w + dv * (W ? W[0] : 1)) * 10) / 10); else d.r = Math.max(1, Math.min(99, d.r + dv));
      this.setState({ wd: Object.assign({}, st.wd, { [x.id]: d }) }); };
    const tickSet = (x, k) => () => { const st = this.state, dn = Object.assign({}, st.done), cur = setsOf(dn, x), n = k <= cur ? k - 1 : k, top = topOf(repsOf(x)), W = WSTEP[x.eq];
      let rows = (dn['w:' + x.id] || []).slice(0, n);
      if (top && n > cur) { const dr = draftOf(st, x); while (rows.length < n) rows.push({ w: W ? dr.w : 0, r: dr.r }); }
      if (n > 0) dn['s:' + x.id] = n; else delete dn['s:' + x.id];
      if (n >= dose.setsN) dn[x.id] = true; else delete dn[x.id];
      const o = { done: dn };
      if (top) { if (rows.length) dn['w:' + x.id] = rows; else delete dn['w:' + x.id];
        const wl = Object.assign({}, st.wlog), h = (wl[x.id] || []).filter(e => e.d !== TK);
        if (rows.length) h.push({ d: TK, s: rows, n: dose.setsN, top }); wl[x.id] = h.slice(-30); o.wlog = wl; }
      this.setState(o);
      const T = window.KDTimer; if (!T) return;
      if (n > cur) { const last = n >= dose.setsN, nx = last ? nextEx(x) : ''; if (!last) T.start(restSec(dose.rest), x.n + ' · jön a ' + (n + 1) + '. sorozat'); else if (nx) T.start(restSec(dose.rest), 'jön: ' + nx); else T.stop(); } else T.stop(); };
    const wPanel = x => { const top = topOf(repsOf(x)); if (x.time || !top) return null;
      const W = WSTEP[x.eq], d = draftOf(s, x), L = lastOf(x), sg = sugOf(x), dn = s.done['w:' + x.id] || [];
      const no = (s.sugNo || {})[x.id] === (sg && sg.key), acc = (s.sugOk || {})[x.id] === (sg && sg.key), showSug = !!sg && !no && !acc && !dn.length;
      const mmL = e => { const m = /^(\\d+)-(\\d+)-(\\d+)$/.exec(e.d); return m ? MNS[+m[2] - 1].slice(0, 3) + '. ' + m[3] + '.' : ''; };
      return { isW: !!W, wTxt: W ? fmtW(d.w) : '', rTxt: String(d.r), wMinus: stepD(x, 'w', -1), wPlus: stepD(x, 'w', 1), rMinus: stepD(x, 'r', -1), rPlus: stepD(x, 'r', 1),
        stepTxt: W ? '±' + fmtW(W[0]) : '',
        last: L ? 'Előző alkalom (' + mmL(L) + '): ' + L.s.map(z => (W ? (z.w + '').replace('.', ',') + ' kg × ' : '') + z.r).join(', ') : (W ? 'Első alkalom: állítsd be a súlyt, amivel ' + top + ' ismétlés még jó formában megy.' : ''),
        today: dn.length ? 'Ma: ' + dn.map(z => (W ? (z.w + '').replace('.', ',') + ' kg × ' : '') + z.r).join(', ') : '',
        showSug, sugTxt: sg ? 'Az utóbbi két edzésen minden sorozat megvolt ' + sg.top + ' ismétléssel ' + fmtW(sg.w) + '-mal. Ma próbáld ' + fmtW(sg.nw) + '-mal.' : '',
        sugYes: () => { const st = this.state; this.setState({ wd: Object.assign({}, st.wd, { [x.id]: { w: sg.nw, r: Math.max(1, (topOf(repsOf(x)) || 10) - 2) } }), sugOk: Object.assign({}, st.sugOk, { [x.id]: sg.key }) }); },
        sugNoF: () => { const st = this.state; this.setState({ sugNo: Object.assign({}, st.sugNo, { [x.id]: sg.key }) }); },
        sugNoTxt: sg ? 'Maradok ' + fmtW(sg.w) + '-nál' : '', accTxt: acc && sg ? 'Mai cél: ' + fmtW(sg.nw) + '. Ha a forma romlik, menj vissza ' + fmtW(sg.w) + '-ra.' : '', hasAcc: acc && !!sg };
    };
    const setRow = x => { const c = setsOf(s.done, x); return Array.from({ length: dose.setsN }, (_, i) => { const on = i < c; return { t: String(i + 1), pick: tickSet(x, i + 1), pressed: on ? 'true' : 'false', bg: on ? INK : 'transparent', fg: on ? CREAM : INK, lab: (i + 1) + '. sorozat' + (on ? ', kész' : '') }; }); };
    const togDone = x => () => { const dn = Object.assign({}, this.state.done); if (dn[x.id]) { delete dn[x.id]; delete dn['s:' + x.id]; } else { dn[x.id] = true; dn['s:' + x.id] = dose.setsN; } this.setState({ done: dn }); if (window.KDTimer) window.KDTimer.stop(); };
    const view = (x, i) => {
""")
rep("pick: togIn('done', x.id), pressed: on ? 'true' : 'false', btn: on ? 'Megvan' : 'Kész',", "pick: togDone(x), pressed: on ? 'true' : 'false', btn: on ? 'Megvan' : 'Kész', hasSets: !x.time, setRow: x.time ? [] : setRow(x), wp: wPanel(x) || {}, hasWp: !!wPanel(x), setHint: x.time ? '' : (wPanel(x) ? 'Állítsd be, mennyit csináltál, és koppints a sorozat számára. Utána indul a pihenő (' + dose.rest + ').' : 'Koppints a sorozat számára, amint megvan. Utána indul a pihenő (' + dose.rest + ').'),")
# 2026-12-18: heti cél, sorozat, emlékeztető
rep("    const wPanel = x => {", """    const pdK = k => { const m = /^(\\d+)-(\\d+)-(\\d+)$/.exec(k); return m ? new Date(+m[1], +m[2] - 1, +m[3]) : null; };
    const wkOf = dt => { const x = new Date(dt.getFullYear(), dt.getMonth(), dt.getDate()); x.setDate(x.getDate() - (x.getDay() + 6) % 7); return x; };
    const keyOf = dt => dt.getFullYear() + '-' + (dt.getMonth() + 1) + '-' + dt.getDate();
    const LOG = s.log || {}, wkC = {}; Object.keys(LOG).forEach(k => { const d = pdK(k); if (d) { const w = keyOf(wkOf(d)); wkC[w] = (wkC[w] || 0) + 1; } });
    const thisW = wkOf(new Date()), goalN = s.days, curN = wkC[keyOf(thisW)] || 0, totalN = Object.keys(LOG).length;
    let streak = 0; { const w = new Date(thisW); w.setDate(w.getDate() - 7); while ((wkC[keyOf(w)] || 0) >= goalN) { streak++; w.setDate(w.getDate() - 7); } } if (curN >= goalN) streak++;
    const DSH = ['H', 'K', 'Sze', 'Cs', 'P', 'Szo', 'V'], nowD = new Date();
    const weekDots = DSH.map((n, i) => { const d = new Date(thisW); d.setDate(d.getDate() + i); const on = !!LOG[keyOf(d)], isT = keyOf(d) === keyOf(nowD);
      return { n, bg: on ? '#C4532D' : 'transparent', fg: on ? '#FFFFFF' : (isT ? '#ECE7DE' : '#8E877E'), bd: on ? '#C4532D' : (isT ? '#ECE7DE' : '#4A443E'), lab: n + (on ? ': edzés megvolt' : '') }; });
    const remDef = { 2: [2, 4], 3: [1, 3, 5], 4: [1, 2, 4, 5] }[s.days] || [1, 3, 5];
    const remDays = s.remDays || remDef, remHour = s.remHour || 10, rOn = !!s.remOn;
    const remSave = (d, h) => { this.setState({ remDays: d, remHour: h }); if (this.state.remOn && KB.pushOn) KB.pushOn(d, h); };
    const remDayChips = DSH.map((n, i) => { const on = remDays.indexOf(i + 1) >= 0; return { n, pressed: on ? 'true' : 'false', bg: on ? '#ECE7DE' : 'transparent', fg: on ? '#151311' : '#ECE7DE',
      pick: () => { const cur = this.state.remDays || remDef, nd = on ? cur.filter(x => x !== i + 1) : cur.concat([i + 1]).sort((a, b) => a - b); remSave(nd, this.state.remHour || 10); } }; });
    const remHourChips = [7, 10, 17, 19].map(h => { const on = remHour === h; return { n: h + ':00', pressed: on ? 'true' : 'false', bg: on ? '#ECE7DE' : 'transparent', fg: on ? '#151311' : '#ECE7DE', pick: () => remSave(this.state.remDays || remDef, h) }; });
    const streakVals = { stBig: streak > 0 ? String(streak) : '0', stUnit: 'hét', stTxt: streak > 0 ? (streak === 1 ? 'Megvan a heti cél.' : streak + ' hete sorozatban megvan a heti cél.') : 'Ha ezen a héten megvan a ' + goalN + ' edzés, itt indul a sorozatod.',
      weekTxt: curN >= goalN ? 'Ezen a héten: ' + curN + ' / ' + goalN + ', a heti cél megvan.' : 'Ezen a héten: ' + curN + ' / ' + goalN + ' edzés.', weekDots, totalTxt: totalN ? 'Eddig összesen ' + totalN + ' edzés.' : '',
      remOpen: !!s.remOpen, remOpenTog: () => this.setState({ remOpen: !this.state.remOpen, remMsg: '' }), remOpenBtn: rOn ? 'Emlékeztető: be' : 'Emlékeztető', remExp: s.remOpen ? 'true' : 'false',
      remDayChips, remHourChips, remOnNow: rOn, remOffNow: !rOn, remCanTry: isIn, remNeedLogin: !isIn,
      remTurnOn: () => KB.pushOn && KB.pushOn(this.state.remDays || remDef, this.state.remHour || 10), remTurnOff: () => KB.pushOffNow && KB.pushOffNow(),
      remMsg: s.remBusy ? 'Egy pillanat…' : (s.remMsg || ''), hasRemMsg: !!s.remBusy || !!s.remMsg };
    const wPanel = x => {""")
rep("logged: isIn, notLogged: !isIn,", "logged: isIn, notLogged: !isIn, ...streakVals,")
# 2026-12-18: szintfelmérés és kezdősúlyok
rep("return { w: W ? W[1] : 0, r: top }; };", "return { w: W ? (ftStart(x) || W[1]) : 0, r: top }; };")
rep("    const pdK = k => {", """    const FTR = { mellgep: [0.5, 'u'], pillango: [0.3, 'u'], lehuzo: [0.55, 'u'], evezo: [0.5, 'u'], vallgep: [0.3, 'u'], labtolo: [1.2, 'l'], labnyujto: [0.35, 'l'], labhajlito: [0.25, 'l'], csipotolo: [0.6, 'l'], hasgep: [0.25, 'c'], vadligep: [0.4, 'u'], kabel: [0.12, 'u'], sulyzo: [0.12, 'u'], kettlebell: [0.15, 'l'] };
    const ft = s.ft || {}, bwDef = s.sex === 'no' ? 65 : 80;
    const ftF = (() => { if (!ft.done) return null; const e = { uj: 0.55, fel: 0.8, tobb: 1 }[ft.exp] || 0.6, ag = s.age === '60' ? 0.8 : s.age === '45' ? 0.9 : 1;
      const up = ([0.75, 0.9, 1.05, 1.2][ft.push] || 0.9) * ([0.9, 1, 1.1, 1.2][ft.pull] || 1), lo = [0.75, 0.9, 1.05, 1.2][ft.squat] || 0.9;
      return { u: e * up * (s.sex === 'no' ? 0.8 : 1) * ag, l: e * lo * (s.sex === 'no' ? 0.9 : 1) * ag, c: e * ag }; })();
    const ftStart = x => { const r = FTR[x.eq], W = WSTEP[x.eq]; if (!ftF || !r || !W) return 0; let f = ftF[r[1]]; const bw = ft.bw || bwDef;
      if (ft.chest && r[1] === 'u') { const pred = bw * 0.5 * ftF.u; if (pred > 0) f = f * Math.min(1.6, Math.max(0.6, ft.chest / pred)); }
      return Math.max(W[0], Math.floor(bw * r[0] * f / W[0]) * W[0]); };
    const ftSet = o => this.setState({ ft: Object.assign({}, this.state.ft, o) });
    const ftNext = o => () => { ftSet(o); this.setState({ ftStep: (this.state.ftStep || 0) + 1 }); };
    const FTQ = [
      { q: 'Mióta edzel rendszeresen?', k: 'exp', o: [['uj', 'Most kezdem'], ['fel', 'Fél–két éve'], ['tobb', 'Több mint két éve']] },
      { q: 'Mennyi a testsúlyod?', k: 'bw', num: true },
      { q: 'Hány fekvőtámaszt csinálsz meg egyben, jó formában?', h: 'Ha csak térdelve megy, a kisebbet válaszd.', k: 'push', o: [[0, '0–4'], [1, '5–14'], [2, '15–29'], [3, '30 vagy több']] },
      { q: 'Hány guggolást csinálsz meg egyben, súly nélkül?', k: 'squat', o: [[0, '10 alatt'], [1, '10–24'], [2, '25–49'], [3, '50 vagy több']] },
      { q: 'Hány húzódzkodás megy egyben?', k: 'pull', o: [[0, 'Egy sem'], [1, '1–4'], [2, '5–9'], [3, '10 vagy több']] },
      { q: 'Tudod, mekkora súllyal nyomsz ki 10-et a mellnyomó gépen?', h: 'Ha nem tudod, nyugodtan hagyd ki. Enélkül is kapsz javaslatot.', k: 'chest', num2: true }];
    const fStep = Math.min(s.ftStep || 0, FTQ.length), fq = FTQ[fStep] || null, fOpen = !!s.ftOpen;
    const ftExs = D.ex.filter(x => has(x.eq) && FTR[x.eq] && WSTEP[x.eq] && !x.time).filter((x, i, a) => a.findIndex(y => y.eq === x.eq) === i).slice(0, 8);
    const ftVals = {
      ftIntro: !fOpen && !ft.done && !s.ftSkip, ftLine: !fOpen && (ft.done || !!s.ftSkip), ftOpen: fOpen && !!fq, ftRes: fOpen && !fq,
      ftLineTxt: ft.done ? 'A kezdősúlyokat a szintfelmérésed alapján javasoljuk.' : 'A szintfelmérést kihagytad, ezért általános kezdősúlyokat javasolunk.',
      ftLineBtn: ft.done ? 'Újra kitöltöm' : 'Kitöltöm',
      ftStart: () => this.setState({ ftOpen: true, ftStep: 0, ft: Object.assign({ bw: bwDef, chestTmp: 30 }, this.state.ft, { done: false }) }),
      ftSkipF: () => this.setState({ ftSkip: true, ftOpen: false }),
      ftProg: fq ? (fStep + 1) + ' / ' + FTQ.length : '', ftQ: fq ? fq.q : '', ftH: fq && fq.h ? fq.h : '', hasFtH: !!(fq && fq.h),
      ftOpts: fq && fq.o ? fq.o.map(([v, n]) => ({ n, pick: ftNext({ [fq.k]: v }), pressed: ft[fq.k] === v ? 'true' : 'false', bg: ft[fq.k] === v ? '#151311' : 'transparent', fg: ft[fq.k] === v ? '#ECE7DE' : '#151311' })) : [],
      ftIsNum: !!(fq && fq.num), ftIsNum2: !!(fq && fq.num2), ftHasOpts: !!(fq && fq.o),
      ftBw: (ft.bw || bwDef) + ' kg', ftBwM5: () => ftSet({ bw: Math.max(35, (this.state.ft.bw || bwDef) - 5) }), ftBwM1: () => ftSet({ bw: Math.max(35, (this.state.ft.bw || bwDef) - 1) }),
      ftBwP1: () => ftSet({ bw: Math.min(200, (this.state.ft.bw || bwDef) + 1) }), ftBwP5: () => ftSet({ bw: Math.min(200, (this.state.ft.bw || bwDef) + 5) }), ftBwOk: ftNext({}),
      ftCh: (ft.chestTmp || 30) + ' kg', ftChM: () => ftSet({ chestTmp: Math.max(5, (this.state.ft.chestTmp || 30) - 5) }), ftChP: () => ftSet({ chestTmp: Math.min(200, (this.state.ft.chestTmp || 30) + 5) }),
      ftChOk: () => { ftSet({ chest: this.state.ft.chestTmp || 30, done: true }); this.setState({ ftStep: FTQ.length, ftSkip: false }); },
      ftChNo: () => { ftSet({ chest: 0, done: true }); this.setState({ ftStep: FTQ.length, ftSkip: false }); },
      ftBack: () => this.setState({ ftStep: Math.max(0, (this.state.ftStep || 0) - 1) }), ftCanBack: fStep > 0,
      ftQuit: () => this.setState({ ftOpen: false, ftSkip: !this.state.ft || !this.state.ft.done ? true : this.state.ftSkip }),
      ftList: ftExs.map(x => ({ n: x.n, eq: D.eq[x.eq].n, w: fmtW(ftStart(x)) + (x.eq === 'sulyzo' ? ' / kéz' : '') })), hasFtList: ftExs.length > 0,
      ftClose: () => this.setState({ ftOpen: false }) };
    const pdK = k => {""")
rep("logged: isIn, notLogged: !isIn, ...streakVals,", "logged: isIn, notLogged: !isIn, ...streakVals, ...ftVals,")
rep("last: L ? 'Előző alkalom (' + mmL(L) + '): ' + L.s.map(z => (W ? (z.w + '').replace('.', ',') + ' kg × ' : '') + z.r).join(', ') : (W ? 'Első alkalom: állítsd be a súlyt, amivel ' + top + ' ismétlés még jó formában megy.' : ''),",
    "last: L ? 'Előző alkalom (' + mmL(L) + '): ' + L.s.map(z => (W ? (z.w + '').replace('.', ',') + ' kg × ' : '') + z.r).join(', ') : (W ? (ftStart(x) ? 'Kezdősúly a szintfelmérésed alapján. Ha ' + top + ' ismétlés túl könnyű vagy túl nehéz, állíts rajta.' : 'Első alkalom: állítsd be a súlyt, amivel ' + top + ' ismétlés még jó formában megy.') : ''),")
# 2026-12-18: erőpontszám
rep("    const pdK = k => {", """    const SKEY = k => { const q = k.split('-'); return +q[0] * 10000 + +q[1] * 100 + +q[2]; };
    const EXI = {}; D.ex.forEach(x => { EXI[x.id] = x; });
    const lvlOf = v => v >= 65 ? 'Haladó' : v >= 40 ? 'Középhaladó' : 'Kezdő';
    const ptsOf = (x, e) => { const r = FTR[x.eq], W = WSTEP[x.eq], bw = ft.bw || bwDef; if (!e || !e.s || !e.s.length) return 0;
      if (W && r) { const best = Math.max.apply(null, e.s.map(z => z.w * (1 + z.r / 30))), sx = s.sex === 'no' ? (r[1] === 'u' ? 0.8 : r[1] === 'l' ? 0.9 : 1) : 1;
        return Math.min(100, Math.round(best / (bw * r[0] * (1 + 10 / 30) * sx) * 50)); }
      return Math.min(100, Math.round(Math.max.apply(null, e.s.map(z => z.r)) / ((e.top || 12) * 1.25) * 50)); };
    const scoreAt = lim => { const mus = {}; Object.keys(wlog).forEach(id => { const x = EXI[id]; if (!x) return; const h = (wlog[id] || []).filter(e => !lim || SKEY(e.d) <= lim); if (!h.length) return;
        const v = ptsOf(x, h[h.length - 1]); if (v > (mus[x.pri] || 0)) mus[x.pri] = v; });
      const ks = Object.keys(mus); return { mus, tot: ks.length ? Math.round(ks.reduce((a, k) => a + mus[k], 0) / ks.length) : 0 }; };
    const sDates = Array.from(new Set([].concat.apply([], Object.keys(wlog).map(id => (wlog[id] || []).map(e => e.d))))).sort((a, b) => SKEY(a) - SKEY(b));
    const strOk = sDates.length >= 3, sNow = strOk ? scoreAt(0) : { mus: {}, tot: 0 };
    const sHist = sDates.slice(-12).map(d => ({ d, v: scoreAt(SKEY(d)).tot }));
    const spx = i => sHist.length < 2 ? 616 : Math.round(48 + i * (568 / (sHist.length - 1))), spy = v => Math.round(210 - v / 100 * 190);
    const sDl = d => { const q = d.split('-'); return MNS[+q[1] - 1].slice(0, 3) + '. ' + q[2] + '.'; };
    const strVals = { strOk, strWait: !strOk, strWaitTxt: 'Az erőpontszám 3 naplózott edzés után jelenik meg. Eddig: ' + sDates.length + '. Elég, ha a gépeknél beírod a súlyt és az ismétlést.',
      strTot: String(sNow.tot), strLvl: lvlOf(sNow.tot),
      strRows: Object.keys(sNow.mus).sort((a, b) => sNow.mus[b] - sNow.mus[a]).map(k => { const v = sNow.mus[k]; return { n: mName(k), v: v + ' pont · ' + lvlOf(v), w: Math.max(4, v) + '%', bg: v >= 65 ? '#151311' : v >= 40 ? '#5F5850' : '#B5AC9F' }; }),
      strPts: sHist.map((p, i) => spx(i) + ',' + spy(p.v)).join(' '), strLastX: spx(sHist.length - 1), strLastY: sHist.length ? spy(sHist[sHist.length - 1].v) : 210,
      strLastLY: sHist.length ? Math.max(spy(sHist[sHist.length - 1].v) - 14, 14) : 14, strFirst: sHist.length ? sDl(sHist[0].d) : '', strLast: sHist.length ? sDl(sHist[sHist.length - 1].d) : '',
      strY40: spy(40), strY65: spy(65), strY40t: spy(40) - 6, strY65t: spy(65) - 6,
      strNote: 'A pontszám a legjobb sorozataidból becsült erőt veti össze a testsúlyoddal. Tájékoztató szám, nem orvosi vagy edzői minősítés.' };
    const pdK = k => {""")
rep("logged: isIn, notLogged: !isIn, ...streakVals, ...ftVals,", "logged: isIn, notLogged: !isIn, ...streakVals, ...ftVals, ...strVals,")
# 2026-12-18: 12 hetes programív
rep("    const base = old60 ? Object.assign({}, base0, { rest: D.restUp[base0.rest] || base0.rest, min: base0.min + 1 }) : base0;",
"""    const base1 = old60 ? Object.assign({}, base0, { rest: D.restUp[base0.rest] || base0.rest, min: base0.min + 1 }) : base0;
    const PG = s.prog || {}, pgOn = !PG.off && !!PG.start;
    const pgStart = (() => { const m = /^(\\d+)-(\\d+)-(\\d+)$/.exec(PG.start || ''); const d = m ? new Date(+m[1], +m[2] - 1, +m[3]) : new Date(); d.setHours(0, 0, 0, 0); return d; })();
    const pgDay0 = (() => { const d = new Date(); d.setHours(0, 0, 0, 0); return d; })();
    const pgWeekAbs = Math.max(0, Math.floor(Math.round((pgDay0 - pgStart) / 864e5) / 7));
    const pgWeek = pgWeekAbs % 12 + 1, pgRound = Math.floor(pgWeekAbs / 12) + 1;
    const PH = w => w <= 4 ? ['alap', 'Alapozás', '#3B3530'] : w <= 7 ? ['nov', 'Terhelésnövelés', '#6B645C'] : w === 8 ? ['konny', 'Könnyített hét', '#E9A184'] : w <= 11 ? ['eros', 'Erősebb szakasz', '#ECE7DE'] : ['konny', 'Könnyített hét, újramérés', '#E9A184'];
    const pgPh = PH(pgWeek);
    const shiftR = (r, d) => { const m = /^(\\d+)–(\\d+)$/.exec(r || ''); if (!m) return r; const a = Math.max(3, +m[1] - d), b = Math.max(a + 2, +m[2] - d); return a + '–' + b; };
    const base = !pgOn ? base1 : pgPh[0] === 'nov' ? Object.assign({}, base1, { setsN: base1.setsN + 1, sets: String(base1.setsN + 1), reps: shiftR(base1.reps, 2), min: Math.round(base1.min * (base1.setsN + 1) / base1.setsN) })
      : pgPh[0] === 'eros' ? Object.assign({}, base1, { setsN: base1.setsN + 1, sets: String(base1.setsN + 1), reps: shiftR(base1.reps, 4), rest: D.restUp[base1.rest] || base1.rest, min: Math.round(base1.min * (base1.setsN + 1) / base1.setsN) + 1 })
      : pgPh[0] === 'konny' ? Object.assign({}, base1, { setsN: Math.max(1, Math.ceil(base1.setsN / 2)), sets: String(Math.max(1, Math.ceil(base1.setsN / 2))) })
      : base1;""")
rep("    const planTxt = !nAll ? '' : s.dur + ' percre: '", "    const planTxt = !nAll ? '' : (pgOn ? pgWeek + '. hét, ' + pgPh[1].toLowerCase() + '. ' : '') + s.dur + ' percre: '")
rep("    const pdK = k => {", """    const pgDL = d => MNS[d.getMonth()].slice(0, 3) + '. ' + d.getDate() + '.';
    const pgMove = dd => () => { const d = new Date(pgStart); d.setDate(d.getDate() + dd); this.setState({ prog: Object.assign({}, this.state.prog, { start: d.getFullYear() + '-' + (d.getMonth() + 1) + '-' + d.getDate() }) }); };
    const pgVals = { pgOn, pgOff: !pgOn, pgTitle: pgOn ? pgWeek + '. hét a 12-ből' : 'A programív ki van kapcsolva', pgPhase: pgOn ? pgPh[1] + (pgRound > 1 ? ' · ' + pgRound + '. kör' : '') : 'Minden héten ugyanaz a terhelés.',
      pgWeeks: Array.from({ length: 12 }, (_, i) => { const w = i + 1, p = PH(w), cur = pgOn && w === pgWeek, past = pgOn && w < pgWeek, ws = new Date(pgStart); ws.setDate(ws.getDate() + (pgRound - 1) * 84 + i * 7);
        return { n: String(w), bg: p[2], op: past ? '0.45' : '1', bd: cur ? '#C4532D' : 'transparent', fg: p[2] === '#E9A184' || p[2] === '#ECE7DE' ? '#151311' : '#ECE7DE', lab: w + '. hét, ' + p[1] + ', ' + pgDL(ws) + (cur ? ', most' : ''), cur: cur ? 'most' : '' }; }),
      pgDesc: pgPh[0] === 'alap' ? 'Ezeken a heteken megszokod a gépeket és a mozgást. Több ismétlés, közepes súly.' : pgPh[0] === 'nov' ? 'Eggyel több sorozat, kevesebb ismétlés. Ha minden sorozat megy, emelj súlyt.' : pgPh[0] === 'eros' ? 'A legnehezebb szakasz: több sorozat, kevesebb ismétlés, hosszabb pihenő.' : 'Fele annyi sorozat, hogy a tested utolérje magát. Ez is a fejlődés része.',
      pgStartTxt: 'Az ív kezdete: ' + pgDL(pgStart) + (pgRound > 1 ? ' (most a ' + pgRound + '. kör fut)' : ''),
      pgRestart: () => { const d = new Date(); this.setState({ prog: { start: d.getFullYear() + '-' + (d.getMonth() + 1) + '-' + d.getDate() } }); },
      pgBack: pgMove(-7), pgFwd: pgMove(7), pgToggle: () => this.setState({ prog: Object.assign({}, this.state.prog, { off: !(this.state.prog || {}).off }) }), pgToggleTxt: pgOn ? 'Kikapcsolom' : 'Bekapcsolom' };
    const pdK = k => {""")
rep("...strVals,", "...strVals, ...pgVals,")
# 2026-12-18: bemelegítő sor a napi izmokhoz
rep("    const warm = warm0 && warmMin ? Object.assign({}, warm0, { time: warmMin + ' perc', min: warmMin }) : warm0;",
"""    const WM = { felso: [['Karkörzés előre, majd hátra', 30], ['Vállkörzés, lassan', 20], ['Fekvőtámasz falnak dőlve, 10 lassú', 35]],
      hat: [['Lapockazárás: karok előre, lapockák össze-szét', 30], ['Úszómozdulat állva, karok hátra-előre', 30], ['Csuklókörzés mindkét irányba', 20]],
      nyak: [['Fej lassú döntése jobbra-balra, rántás nélkül', 20]],
      also: [['Guggolás saját súllyal, 10 lassú', 40], ['Lábelőrelendítés kapaszkodva, lábanként 10', 40], ['Kitörés helyben, váltott lábbal, 8', 35]],
      vadli: [['Bokakörzés, majd 15 lábujjra emelés', 30]],
      torzs: [['Csípőkörzés mindkét irányba', 20], ['Macska-tehén négykézláb: hát domborítása-homorítása', 30], ['Törzscsavarás állva, lassan', 20]] };
    const WG = { mell: 'felso', vall: 'felso', tricepsz: 'felso', hat: 'hat', bicepsz: 'hat', csuklya: 'hat', alkar: 'hat', nyak: 'nyak', comb: 'also', farizom: 'also', hcomb: 'also', kozelito: 'also', tavolito: 'also', vadli: 'vadli', has: 'torzs', ferde: 'torzs', alsohas: 'torzs', derek: 'torzs' };
    const wbCardio = old60 || s.age === '45' ? 120 : 60;
    const warmFor = list => { if (!warm0) return null; const gs = []; (list || []).forEach(m => { const g = WG[m]; if (g && gs.indexOf(g) < 0) gs.push(g); }); if (!gs.length) gs.push('also', 'felso');
      const moves = []; for (let r = 0; r < 3 && moves.length < 4; r++) gs.forEach(g => { const mv = WM[g][r]; if (mv && moves.length < 4) moves.push(mv); });
      const eqN = D.eq[warm0.eq] ? D.eq[warm0.eq].n : '', cardT = warm0.eq === 'talaj' ? 'Helyben járás magas térdemeléssel' : eqN + ', könnyű tempóban';
      const steps = [[cardT, wbCardio]].concat(moves), sec = steps.reduce((a, x) => a + x[1], 0), mn = Math.max(3, Math.min(5, Math.round(sec / 60)));
      const fmtS = v => v >= 60 ? Math.round(v / 60) + ' perc' : v + ' mp';
      return Object.assign({}, warm0, { id: 'wb', n: 'Bemelegítő sor', time: mn + ' perc', min: mn, pace: 'könnyű', how: steps.map(x => x[0] + ' · ' + fmtS(x[1])), steps, isWB: true }); };
    const warm = warm0 ? Object.assign({}, warm0, { min: Math.max(3, Math.min(5, Math.round((wbCardio + 150) / 60))) }) : null;""")
rep("const a = (warm ? [warm] : []).concat(pickEx(split(k)));", "const a = (warm ? [warmFor(split(k))] : []).concat(pickEx(split(k)));")
rep("hasSets: !x.time, setRow:", "isWB: !!x.isWB, wbGuide: () => { if (window.KDTimer && x.steps) window.KDTimer.seq(x.steps.map(z => ({ t: z[0], sec: z[1] })), 'Mehet az edzés!'); }, wbSkip: () => { const dn = Object.assign({}, this.state.done); dn[x.id] = true; dn['skip:' + x.id] = true; this.setState({ done: dn }); if (window.KDTimer) window.KDTimer.stop(); }, wbGuideTxt: 'Végigvezetsz (' + (x.time || '') + ')', hasSets: !x.time, setRow:")
rep("musc: x.time ? 'Keringés, egész test' :", "musc: x.isWB ? 'A mai izmokhoz igazítva' : x.time ? 'Keringés, egész test' :")
# 2026-12-18: rekordok, jelvények, fejlődési fotók
rep("    const wPanel = x => {", """    const recRows = Object.keys(wlog).map(id => { const x = EXI[id], h = wlog[id] || []; if (!x || !h.length) return null; const W = WSTEP[x.eq]; let best = null;
        h.forEach(e => (e.s || []).forEach(z => { const sc = W ? z.w * (1 + z.r / 30) : z.r; if (!best || sc > best.sc) best = { sc, w: z.w, r: z.r, d: e.d }; }));
        return best ? { n: x.n, v: W ? (best.w + '').replace('.', ',') + ' kg × ' + best.r : best.r + ' ismétlés', d: sDl(best.d), k: best.d } : null; }).filter(Boolean).sort((a, b) => SKEY(b.k) - SKEY(a.k));
    const bdg = (ok, t, sub) => ({ t, sub, op: ok ? '1' : '0.4', bg: ok ? '#C4532D' : 'transparent', fg: ok ? '#FFFFFF' : '#151311', mark: ok ? '✓' : '·', lab: t + (ok ? ', megszerezve' : ', még nincs meg') });
    const nLog = Object.keys(s.log || {}).length;
    const PP = s.progPics || [];
    const progVals = { recRows, hasRec: recRows.length > 0, noRec: !recRows.length,
      badges: [bdg(nLog >= 1, 'Első edzés', nLog >= 1 ? 'Megvan.' : 'Zárd le az első edzést.'), bdg(nLog >= 10, '10 edzés', Math.min(nLog, 10) + ' / 10'), bdg(streak >= 4, '4 hetes sorozat', Math.min(streak, 4) + ' / 4 hét'),
        bdg(Object.keys(s.sugOk || {}).length > 0, 'Első súlyemelés', Object.keys(s.sugOk || {}).length ? 'Megvan.' : 'Fogadj el egy súlyemelési javaslatot.')],
      progIn: isIn, progOut: !isIn, progEmpty: isIn && !PP.length, progHas: isIn && PP.length > 0,
      progPics: PP.map(p => ({ url: p.url, d: (() => { const q = p.d.split('-'); return q.length === 3 ? q[0] + '. ' + MNS[+q[1] - 1] + ' ' + (+q[2]) + '.' : p.d; })(), alt: 'Fejlődési fotó, ' + p.d,
        ask: () => this.setState({ progAsk: p.path }), asking: s.progAsk === p.path, notAsking: s.progAsk !== p.path,
        del: () => KB.progDel && KB.progDel(p.path), no: () => this.setState({ progAsk: '' }) })),
      onProg: e => { const f = e.target.files && e.target.files[0]; e.target.value = ''; if (f && KB.progUp) shrink(f, d => KB.progUp(d)); },
      progMsg: s.progBusy ? 'Feltöltés…' : (s.progMsg || ''), hasProgMsg: !!s.progBusy || !!s.progMsg };
    const wPanel = x => {""")
rep("...strVals, ...pgVals,", "...strVals, ...pgVals, ...progVals,")
# 2026-12-18: edzőcsevegő
rep("const pickEx = list => { const pools = list.map(id => D.ex.filter(x => x.pri === id && has(x.eq))", "const exOut = x => !!(s.chatEx || {})[x.id] || (s.chatEq || {})[x.eq] === dKey(TD);\n    const pickEx = list => { const pools = list.map(id => D.ex.filter(x => x.pri === id && has(x.eq) && !exOut(x))")
rep("const dose = Object.assign({}, base, { setsN, sets: String(setsN), min: Math.round(base.min * setsN / base.setsN) });",
    "const setsE = s.easy === dKey(TD) ? Math.max(1, setsN - 1) : setsN;\n    const dose = Object.assign({}, base, { setsN: setsE, sets: String(setsE), min: Math.round(base.min * setsE / base.setsN) });")
rep("    const wPanel = x => {", """    const chatSend = txt => { const st = this.state, C = window.KDCoach; if (!C || !String(txt || '').trim()) return;
      const r = C.reply(txt, { D, TK: dKey(TD), chatEx: st.chatEx || {}, chatEq: st.chatEq || {}, flags: st.flags || {}, sel: st.sel || {} });
      const o = { chat: (st.chat || []).concat([{ w: 'te', t: String(txt).slice(0, 300) }, { w: 'edzo', t: r.say }]).slice(-20), chatIn: '', chatOpen: true };
      if (r.patch) { const P = Object.assign({}, r.patch);
        if (P.goHome) { delete P.goHome; const pl = st.places || [], h = pl.find(q => q.id === 'otthon'); if (!h) o.places = pl.concat([{ id: 'otthon', n: 'Otthon', eq: ['talaj'] }]); o.gym = 'otthon'; o.done = {}; o.finished = false; o.gymTouched = true; }
        Object.assign(o, P); }
      this.setState(o); };
    const todayNames = listFor(TD).map(x => x.n);
    const CHIPS = ['Csak 20 percem van', 'Fáj a térdem', 'Foglalt egy gép', 'Ma otthon edzek', 'Fáradt vagyok', 'Visszaállítás'];
    const chatVals = { chatOpen: !!s.chatOpen, chatTog: () => this.setState({ chatOpen: !this.state.chatOpen }), chatExp: s.chatOpen ? 'true' : 'false', chatBtn: s.chatOpen ? 'Bezárom' : 'Megírom',
      chatMsgs: (s.chat || []).map(m => ({ t: m.t, me: m.w === 'te', ed: m.w !== 'te', who: m.w === 'te' ? 'Te' : 'Edző' })), hasChat: (s.chat || []).length > 0,
      chatIn: s.chatIn || '', onChatIn: e => this.setState({ chatIn: e.target.value }), chatGo: () => chatSend(this.state.chatIn),
      chatChips: CHIPS.map(n => ({ n, pick: () => n === 'Foglalt egy gép' ? this.setState({ chatOpen: true, chatIn: 'Foglalt a ' }) : chatSend(n) })),
      chatPlan: todayNames.length ? 'A mai terv most: ' + todayNames.join(', ') + '.' : 'Ma nincs edzés a tervben.',
      chatMods: [((Object.keys(s.chatEx || {}).length) ? Object.keys(s.chatEx).length + ' gyakorlat kivéve' : ''), (Object.keys(s.chatEq || {}).filter(k => s.chatEq[k] === dKey(TD)).length ? 'foglalt gép kihagyva' : ''), (s.easy === dKey(TD) ? 'könnyített nap' : '')].filter(Boolean).join(' · ') };
    const wPanel = x => {""")
rep("...pgVals, ...progVals,", "...pgVals, ...progVals, ...chatVals,")
# 2026-12-18: Mérés valódi adatokból (nem minta-előzményekből)
rep("const setM = k => e => { const m = Object.assign({}, this.state.m); m[k] = e.target.value; this.setState({ m }); };",
"""const setM = k => e => { const st = this.state, m = Object.assign({}, st.m), v = e.target.value; m[k] = v; const nd = new Date(), dk = nd.getFullYear() + '-' + (nd.getMonth() + 1) + '-' + nd.getDate();
      const mh = Object.assign({}, st.mHist); mh[dk] = Object.assign({}, mh[dk], { [k]: v }); this.setState({ m, mHist: mh }); };
    const MH = s.mHist || {}, MHK = Object.keys(MH).map(k => { const q = k.split('-'); return [k, new Date(+q[0], +q[1] - 1, +q[2])]; }).filter(a => !isNaN(a[1])).sort((a, b) => a[1] - b[1]);
    const wkEnd = i => { const d = new Date(); d.setHours(23, 59, 59, 0); d.setDate(d.getDate() - (d.getDay() + 6) % 7 + 6 - (7 - i) * 7); return d; };
    const valAt = (f, end) => { let v = null; MHK.forEach(([k, d]) => { if (d <= end && num(MH[k][f])) v = num(MH[k][f]); }); return v; };
    const mDays = f => MHK.filter(([k]) => num(MH[k][f])).length;""")
rep("const ws = D.wHist.concat([kg || D.wHist[D.wHist.length - 1]]);",
"""const wRaw = Array.from({ length: 8 }, (_, i) => valAt('suly', wkEnd(i))); if (kg) wRaw[7] = kg;
    const wOk = mDays('suly') >= 2 && wRaw.filter(v => v != null).length >= 2;
    const ws = wRaw.map(v => v == null ? (wRaw.find(x => x != null) || kg || 0) : v);""")
rep("const wp = {}; ws.forEach((v, i) => { wp['p' + i] = { x: px(i), y: py(v), t: (i === 7 ? 'Most' : (7 - i) + ' hete') + ': ' + hu(v) + ' kg' }; });",
    "const wp = {}; ws.forEach((v, i) => { wp['p' + i] = wRaw[i] == null ? { x: -40, y: -40, t: '' } : { x: px(i), y: py(v), t: (i === 7 ? 'Most' : (7 - i) + ' hete') + ': ' + hu(v) + ' kg' }; });")
rep("{ l: 'Testsúly, 8 hét', v: sign(ws[7] - ws[0]) + ' kg', t: 'Az elmúlt nyolc hét változása.' }",
    "{ l: 'Testsúly, 8 hét', v: wOk ? sign(ws[7] - wRaw.find(x => x != null)) + ' kg' : '–', t: wOk ? 'Az első mérésed óta (legfeljebb 8 hete).' : 'Két különböző napi mérés után számoljuk.' }")
rep("const circ = D.circ.map(([k, n, a]) => { const b = num(s.m[k]);",
    "const circ = D.circ.map(([k, n, a0]) => { const b = num(s.m[k]), fst = MHK.find(([kk, d]) => d >= wkEnd(0) - 7 * 864e5 && num(MH[kk][k])), tk = (() => { const t = new Date(); return t.getFullYear() + '-' + (t.getMonth() + 1) + '-' + t.getDate(); })(), a = fst && (mDays(k) >= 2 || (b && fst[0] !== tk)) ? num(MH[fst[0]][k]) : 0; if (!a) return { n, a: '', b: b ? hu(b, 0) + ' cm' : 'még nincs', wa: '0%', wb: (b / cmax * 100) + '%', diff: b ? 'első mérés' : '', arr: '', dot: b ? ' · ' : '' };")
rep("const cmax = Math.max.apply(null, D.circ.map(c => Math.max(c[2], num(s.m[c[0]])))) * 1.08 || 1;",
    "const cmax = Math.max.apply(null, D.circ.map(c => Math.max(num(s.m[c[0]]), ...MHK.map(([k]) => num(MH[k][c[0]]) || 0)))) * 1.08 || 1;")
rep("const tAll = D.tHist.concat([doneToday ? 1 : 0]);",
"""const tAll = Array.from({ length: 8 }, (_, i) => { const e = wkEnd(i), st0 = new Date(e); st0.setDate(st0.getDate() - 6); st0.setHours(0, 0, 0, 0);
      return Object.keys(s.log || {}).filter(k => { const q = k.split('-'), d = new Date(+q[0], +q[1] - 1, +q[2]); return d >= st0 && d <= e; }).length + (i === 7 && doneToday && !(s.log || {})[dKey(TD)] ? 1 : 0); });""")
rep("const kgw = kg || 75;", "const kgw = kg || (s.ft && s.ft.bw) || (s.sex === 'no' ? 65 : 80);")
rep("wLast: hu(ws[7]) + ' kg',", "wLast: ws[7] ? hu(ws[7]) + ' kg' : '', wOk, wNo: !wOk, wNoTxt: mDays('suly') ? 'Az első mérésed megvan. A grafikon a második, másik napon beírt testsúly után jelenik meg.' : 'Írd be fent a testsúlyod. Ha hetente egyszer frissíted, itt látod a változást.',")
rep("m: { suly: '80', mag: '180', derek: '88', mell: '102', felkar: '36', comb: '58' }", "m: {}, mHist: {}")
# 2026-12-18: összefoglaló: kihagyott tétel, beírt súlyok
rep("const minAll = todayRaw.reduce((a, x) => a + mins(x), 0), minDone = todayRaw.filter(isDone).reduce((a, x) => a + mins(x), 0);",
    "const skipd = x => !!s.done['skip:' + x.id], didIt = x => isDone(x) && !skipd(x);\n    const minAll = todayRaw.reduce((a, x) => a + mins(x), 0), minDone = todayRaw.filter(didIt).reduce((a, x) => a + mins(x), 0);")
rep("const kcal = Math.round(todayRaw.filter(isDone).reduce((a, x) => a + kcalOf(x), 0) / 5) * 5;", "const kcal = Math.round(todayRaw.filter(didIt).reduce((a, x) => a + kcalOf(x), 0) / 5) * 5;")
rep("const sumItems = todayRaw.map((x, i) => { const on = isDone(x); return { n: x.n, dose: today[i].dose, st: on ? 'Kész' : 'Hátravan', kc: on ? 'kb. ' + Math.round(kcalOf(x)) + ' kcal' : '',",
    "const sumItems = todayRaw.map((x, i) => { const on = isDone(x), sk = skipd(x); return { n: x.n, dose: today[i].dose, st: sk ? 'Kihagyva' : on ? 'Kész' : 'Hátravan', kc: on && !sk ? 'kb. ' + Math.round(kcalOf(x)) + ' kcal' : '',")
rep("items: todayRaw.map(x => ({ n: x.n, e: D.eq[x.eq].n, d: x.time ? x.time : dose.sets + ' × ' + repsOf(x), ok: isDone(x) ? 1 : 0 })) });",
    "items: todayRaw.map(x => { const wr = s.done['w:' + x.id] || [], hw = !!WSTEP[x.eq]; return { n: x.n, e: D.eq[x.eq].n, d: skipd(x) ? 'kihagyva' : x.time ? x.time : wr.length ? (wr.every(z => z.w === wr[0].w && z.r === wr[0].r) ? wr.length + ' × ' + wr[0].r + (hw ? ' · ' + (wr[0].w + '').replace('.', ',') + ' kg' : '') : hw ? wr.map(z => (z.w + '').replace('.', ',') + '×' + z.r).join(', ') + ' kg' : wr.map(z => z.r).join(', ') + ' ismétlés') : dose.sets + ' × ' + repsOf(x), ok: skipd(x) ? 2 : isDone(x) ? 1 : 0 }; }) });")
rep("mark: it.ok ? '✓' : '–', st: it.ok ? 'Kész' : 'Kimaradt', op: it.ok ? '1' : '0.6'", "mark: it.ok === 1 ? '✓' : '–', st: it.ok === 2 ? 'Kihagyva' : it.ok ? 'Kész' : 'Kimaradt', op: it.ok === 1 ? '1' : '0.6'")
rep("diff: b ? sign(b - a, 0) + ' cm' : '' }; });", "diff: b ? sign(b - a, 0) + ' cm' : '', arr: ' → ', dot: b ? ' · ' : '' }; });")
# 2026-12-18: izomtérkép-matrica a gyakorlatképen
rep("alt: e.n + ' a teremben', eqn: e.n, kind: e.kind,",
"""alt: e.n + ' a teremben', eqn: e.n, kind: e.kind, ...(() => { const sp = D.spots[s.sex] || [], pr = sp.filter(q => q[0] === x.pri), se = sp.filter(q => (x.sec || []).includes(q[0]));
        const side = pr.length ? pr[0][4] : (se.length ? se[0][4] : 'f'), mn = k => (D.muscles.find(m => m[0] === k) || [0, k])[1];
        const dots = pr.filter(q => q[4] === side).map(q => ({ x: q[1] + '%', y: q[2] + '%', sz: '14px', op: '1' })).concat(se.filter(q => q[4] === side).map(q => ({ x: q[1] + '%', y: q[2] + '%', sz: '9px', op: '0.75' })));
        return { hasMap: !!x.pri && pr.length > 0, mapPic: D.maps[s.sex][side], mapDots: dots, mapTxt: x.pri ? mn(x.pri) : '', mapSec: (x.sec || []).length ? 'Segít: ' + x.sec.map(mn).join(', ') : '' }; })(),""")
# 2026-12-19: üres edzés (egy kész gyakorlat sincs) ne számítson lezárt edzésnek
_old = "showLeft: !allDone && !doneToday, leftTxt: 'Még ' + (nAll - nDone) + ' gyakorlat van hátra.', finish: () => this.setState({ finished: true, day: TD, log: Object.assign({}, this.state.log, { [dKey(TD)]: rec() }) }),"
if _old in s:
    s = s.replace(_old, "showLeft: !allDone && !doneToday, canLeft: todayRaw.some(x => !x.isWB && didIt(x)), leftTxt: todayRaw.some(x => !x.isWB && didIt(x)) ? 'Még ' + (nAll - nDone) + ' gyakorlat van hátra.' : 'Még egy gyakorlat sincs kész. Ha megvan az első, le tudod zárni a napot.', finish: () => { if (!todayRaw.some(x => !x.isWB && didIt(x))) return; this.setState({ finished: true, day: TD, log: Object.assign({}, this.state.log, { [dKey(TD)]: rec() }) }); },")
else:
    print('FIGYELEM: a lezárás-javítás helye nem található')
# 2026-12-20: előfizetés és kuponok (sub.js) bekötése
_a1 = "const KB = window.KB || { on: false }, isIn = KB.on && !!s.user, GY = Object.assign({}, D.gyms, s.rg || {}), places = s.places || [];"
_a2 = "togLogin: set({ loginOpen: !s.loginOpen, gymOpen: false }),"
if 'KSub.sync' not in s:
    if s.count(_a1) == 1 and s.count(_a2) == 1:
        s = s.replace(_a1, _a1 + "\n    if (window.KSub) window.KSub.sync(s);")
        s = s.replace(_a2, _a2 + " hasSub: !!window.KSub && window.KSub.visible(), subTxt: window.KSub ? window.KSub.label(s) : 'Előfizetés', openSub: () => { if (window.KSub) window.KSub.open(); },")
    else:
        print('FIGYELEM: az előfizetés bekötésének helye nem található')
s = s.replace('__DATA__', 'window.__DATA').replace('__START__', 'edzes')
open(R + 'web/logic.js', 'w').write(s + '\nwindow.Component = Component;\n')
print('logic ok', len(s))
