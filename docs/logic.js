class Component extends DCLogic {
  constructor(props) {
    super(props);
    this.state = { screen: 'edzes', gym: 'oxy', sel: { mell: true, hat: true, comb: true, farizom: true }, goal: 'izom', days: 3, dur: 35, flags: {}, done: {}, finished: false,
      calView: 'ho', day: new Date().getDate(), log: {}, m: { suly: '80', mag: '180', derek: '88', mell: '102', felkar: '36', comb: '58' }, art: '', cat: 'mind', upSent: false, upName: '', maker: 'var', unk: 'var', email: '',
      logged: false, loginOpen: false, gymOpen: false,
      sex: 'ferfi', age: '30', body: 'atl', profOpen: true, own: {}, myPhoto: '', photoName: '', ownAsk: false, anim: {}, gymRegName: '', gymRegWeb: '', gymPhotos: 0, gymReg: 0 };
  }
  renderVals() {
    const D = window.__DATA, s = this.state;
    const ACC = '#C4532D', INK = '#151311', CREAM = '#F3EFE8', PAPER = '#FBF8F3', MUTE = '#5F5850', GREY = '#8E877E';
    const set = o => () => this.setState(o);
    const go = v => () => this.setState({ screen: v, art: '', gymOpen: false, loginOpen: false });
    const hu = (n, d) => Number(n).toFixed(d == null ? 1 : d).replace('.', ',');
    const sign = (n, d) => (n > 0 ? '+' : n < 0 ? '−' : '') + hu(Math.abs(n), d);
    const M = D.muscles, mName = id => (M.find(x => x[0] === id) || ['', 'Keringés'])[1];
    const gym = D.gyms[s.gym], has = id => gym.eq.indexOf(id) >= 0 || !!s.own[id];
    const chip = on => ({ pressed: on ? 'true' : 'false', bg: on ? INK : PAPER, fg: on ? CREAM : INK, bd: on ? INK : GREY });
    const opts = (arr, key) => arr.map(([v, n]) => Object.assign({ n, pick: set({ [key]: v }) }, chip(s[key] === v)));
    const togIn = (key, id) => () => { const o = Object.assign({}, this.state[key]); if (o[id]) delete o[id]; else o[id] = true; this.setState({ [key]: o }); };

    const TABS = [['edzes', 'Edzés'], ['naptar', 'Naptár'], ['meres', 'Mérés'], ['etkezes', 'Étkezés'], ['cikkek', 'Cikkek'], ['gepek', 'Gépek'], ['utmutato', 'Útmutató']];
    const tabs = TABS.map(([v, n]) => ({ n, go: go(v), cur: s.screen === v ? 'page' : undefined, bd: s.screen === v ? ACC : 'transparent', fg: s.screen === v ? '#FFFFFF' : '#CFC8BD' }));
    const gymMenu = Object.keys(D.gyms).map(k => ({ n: D.gyms[k].n, pick: set({ gym: k, done: {}, finished: false, gymOpen: false }), bg: s.gym === k ? INK : 'transparent', fg: s.gym === k ? CREAM : INK }));

    /* ---- terv ---- */
    const ids = M.map(x => x[0]).filter(id => s.sel[id]);
    const old60 = s.age === '60', soft = old60 || s.body === 'telt';
    const base0 = D.dose[s.goal];
    const base = old60 ? Object.assign({}, base0, { rest: D.restUp[base0.rest] || base0.rest, min: base0.min + 1 }) : base0;
    const WD = { 2: [1, 4], 3: [1, 3, 5], 4: [1, 2, 4, 5] }[s.days];
    const NOW = new Date(), TD = NOW.getDate(), YY = NOW.getFullYear(), MO = NOW.getMonth(), DIM = new Date(YY, MO + 1, 0).getDate(), OFF = (new Date(YY, MO, 1).getDay() + 6) % 7;
    const MNS = ['január','február','március','április','május','június','július','augusztus','szeptember','október','november','december'];
    const MIN = ['januárban','februárban','márciusban','áprilisban','májusban','júniusban','júliusban','augusztusban','szeptemberben','októberben','novemberben','decemberben'];
    const MAB = ['jan.','febr.','márc.','ápr.','máj.','jún.','júl.','aug.','szept.','okt.','nov.','dec.'];
    const MCap = MNS[MO][0].toUpperCase() + MNS[MO].slice(1), dKey = d => YY + '-' + (MO + 1) + '-' + d, doneToday = s.finished || !!(s.log || {})[dKey(TD)];
    const dLab = d => { const t = new Date(YY, MO, d); return MAB[t.getMonth()] + ' ' + t.getDate() + '.'; };
    const wd = d => ((OFF + d - 1) % 7 + 7) % 7 + 1;
    const slot = d => WD.indexOf(((d - TD) % 7 + 7) % 7 + 1);
    const split = k => ids.length < 3 ? ids : ids.filter((_, i) => i % 2 === k % 2);
    const warm0 = D.warm.find(x => has(x.eq));
    const warmMin = old60 ? 10 : s.age === '45' ? 9 : 0;
    const warm = warm0 && warmMin ? Object.assign({}, warm0, { time: warmMin + ' perc', min: warmMin }) : warm0;
    const withCardio = (s.goal === 'fogy' || s.body === 'telt') && has(D.cardio.eq);
    const rank = x => (s.own[x.eq] ? 0 : 1) + (soft && D.hard.indexOf(x.id) >= 0 ? 2 : 0);
    const cardioMin = s.dur <= 35 ? 10 : 20;
    const cardio = Object.assign({}, D.cardio, { time: cardioMin + ' perc', min: cardioMin });
    const nEx = Math.max(1, Math.round((s.dur - (warm ? warm.min : 0) - (withCardio ? cardioMin : 0)) / base.min));
    const pickEx = list => { const pools = list.map(id => D.ex.filter(x => x.pri === id && has(x.eq)).map((x, i) => [x, i]).sort((a, b) => rank(a[0]) - rank(b[0]) || a[1] - b[1]).map(a => a[0])), out = [];
      for (let r = 0; r < 4 && out.length < nEx; r++) pools.forEach(p => { if (p[r] && out.length < nEx) out.push(p[r]); });
      return out.sort((a, b) => list.indexOf(a.pri) - list.indexOf(b.pri)); };
    const avail = ids.length ? pickEx(split(0)).length : 0;
    const setsN = avail && avail < nEx ? Math.min(base.setsN + 2, Math.round(base.setsN * nEx / avail)) : base.setsN;
    const dose = Object.assign({}, base, { setsN, sets: String(setsN), min: Math.round(base.min * setsN / base.setsN) });
    const listFor = d => { const k = slot(d); if (k < 0 || !ids.length) return []; const a = (warm ? [warm] : []).concat(pickEx(split(k))); if (withCardio) a.push(cardio); return a; };
    const focusFor = d => { const k = slot(d); return k < 0 || !ids.length ? '' : split(k).map(mName).join(', '); };
    const cautionFor = x => { const f = D.caution.find(c => s.flags[c.id] && c.ex.indexOf(x.id) >= 0); return f ? f.t : ''; };
    const mins = x => x.min || dose.min;
    const view = (x, i) => {
      const e = D.eq[x.eq], on = !!s.done[x.id], cau = cautionFor(x), mk = s.maker === 'ok' && !!e.maker, an = x.anim || '', showAn = !!an && !!s.anim[x.id];
      return { num: ('0' + (i + 1)).slice(-2), n: x.n, img: e.img, pic: showAn ? an : e.img, hasAnim: !!an, togAnim: togIn('anim', x.id), animBtn: showAn ? 'Fotó' : 'Mozgás', animPressed: showAn ? 'true' : 'false', alt: e.n + ' a teremben', eqn: e.n, kind: e.kind,
        musc: x.time ? 'Keringés, egész test' : [x.pri].concat(x.sec).map(mName).join(' · '),
        stats: x.time ? [{ l: 'Hányszor', v: '1 alkalom' }, { l: 'Tempó', v: x.pace }, { l: 'Mennyi ideig', v: x.time }]
          : [{ l: 'Hányszor', v: dose.sets + ' × ' + dose.reps }, { l: 'Pihenő', v: dose.rest }, { l: 'Mennyi ideig', v: 'kb. ' + dose.min + ' perc' }],
        dose: x.time ? x.time : dose.sets + ' × ' + dose.reps + ' · pihenő ' + dose.rest,
        how: x.how.map(t => ({ t })), hasCau: !!cau, cau, hasMk: mk, mk: e.maker || '',
        pick: togIn('done', x.id), pressed: on ? 'true' : 'false', btn: on ? 'Megvan' : 'Kész',
        bbg: on ? INK : 'transparent', bfg: on ? CREAM : INK, ck: on ? CREAM : 'transparent' };
    };
    const muscles = M.map(([id, n]) => Object.assign({ n, pick: togIn('sel', id) }, chip(!!s.sel[id])));
    const spot = ([id, x, y, sd]) => { const on = !!s.sel[id]; return { n: mName(id), pick: togIn('sel', id), pressed: on ? 'true' : 'false', x: x + '%', y: y + '%',
      lpos: sd === 'l' ? 'right: 38px' : 'left: 38px', dot: on ? ACC : '#FFFFFF', bd: on ? '#FFFFFF' : ACC, lb: on ? ACC : 'rgba(255,255,255,0.94)', lf: on ? '#FFFFFF' : INK, fw: on ? '700' : '500' }; };
    const spotsF = D.spots[s.sex].filter(q => q[4] === 'f').map(spot), spotsB = D.spots[s.sex].filter(q => q[4] === 'b').map(spot);
    const goals = opts([['izom', 'Izomépítés'], ['fogy', 'Fogyás'], ['ero', 'Erő'], ['forma', 'Formában maradás']], 'goal');
    const dayOpts = opts([[2, '2 nap'], [3, '3 nap'], [4, '4 nap']], 'days');
    const flagOpts = D.caution.map(c => Object.assign({ n: c.n, pick: togIn('flags', c.id) }, chip(!!s.flags[c.id])));

    /* ---- ma ---- */
    const todayRaw = listFor(TD), today = todayRaw.map(view);
    const isDone = x => !!s.done[x.id];
    const nAll = todayRaw.length, nDone = todayRaw.filter(isDone).length;
    const str = todayRaw.filter(x => !x.time), strDone = str.filter(isDone);
    const minAll = todayRaw.reduce((a, x) => a + mins(x), 0), minDone = todayRaw.filter(isDone).reduce((a, x) => a + mins(x), 0);
    const md = {}; strDone.forEach(x => [x.pri].concat(x.sec).forEach(id => { md[id] = 1; }));
    const sum = [{ l: 'Gyakorlat', v: nDone + ' / ' + nAll }, { l: 'Sorozat', v: strDone.length * dose.setsN + ' / ' + str.length * dose.setsN }, { l: 'Idő', v: minDone + ' / ' + minAll + ' perc' }];
    const muscTxt = Object.keys(md).length ? M.filter(x => md[x[0]]).map(x => x[1]).join(', ') : '–';
    const ON = ['', 'Hétfőn', 'Kedden', 'Szerdán', 'Csütörtökön', 'Pénteken', 'Szombaton', 'Vasárnap'];
    let nextD = 0; for (let d = TD + 1; d <= TD + 7 && !nextD; d++) if (slot(d) >= 0) nextD = d;
    const nextTxt = !ids.length ? '' : 'Ma: ' + focusFor(TD) + '.' + (ids.length >= 3 && nextD ? ' ' + ON[wd(nextD)] + ': ' + focusFor(nextD) + '.' : '');

    /* ---- naptár ---- */
    const DN = ['Hétfő', 'Kedd', 'Szerda', 'Csütörtök', 'Péntek', 'Szombat', 'Vasárnap'];
    const status = d => { if (slot(d) < 0 || !ids.length) return 'pihen'; if (d < TD) return (s.log || {})[dKey(d)] ? 'kesz' : 'mult'; if (d === TD) return doneToday ? 'kesz' : 'ma'; return 'terv'; };
    const ST = { kesz: { t: 'Kész', bg: INK, fg: CREAM, bd: INK, bs: 'solid' }, kimaradt: { t: 'Kimaradt', bg: 'transparent', fg: MUTE, bd: GREY, bs: 'dashed' },
      ma: { t: 'Ma', bg: ACC, fg: '#FFFFFF', bd: ACC, bs: 'solid' }, terv: { t: 'Tervezve', bg: PAPER, fg: INK, bd: INK, bs: 'solid' }, mult: { t: 'Elmúlt', bg: 'transparent', fg: MUTE, bd: '#CFC7BA', bs: 'dashed' }, pihen: { t: 'Pihenőnap', bg: 'transparent', fg: MUTE, bd: '#CFC7BA', bs: 'solid' } };
    const cells = []; for (let i = 0; i < OFF; i++) cells.push({ blank: true, isDay: false });
    let cK = 0, cM = 0, cT = 0;
    for (let d = 1; d <= DIM; d++) {
      const sk = status(d), st = ST[sk], k = slot(d);
      if (sk === 'kesz') cK++; else if (sk === 'kimaradt') cM++; else if (sk === 'terv' || sk === 'ma') cT++;
      cells.push({ blank: false, isDay: true, d, tag: sk === 'pihen' ? '' : (ids.length < 3 ? 'A' : 'AB'[k % 2]), sub: d === TD ? 'ma' : '', bg: st.bg, fg: st.fg, bd: st.bd, bs: st.bs,
        sh: s.day === d ? '0 0 0 3px ' + (sk === 'ma' ? INK : ACC) : 'none', aria: MCap + ' ' + d + '., ' + DN[wd(d) - 1].toLowerCase() + ': ' + st.t, pick: set({ day: d }), pressed: s.day === d ? 'true' : 'false' });
    }
    while (cells.length % 7) cells.push({ blank: true, isDay: false });
    const selItems = listFor(s.day).map(view);
    const selSt = status(s.day);
    const week = [0, 1, 2, 3, 4, 5, 6].map(i => TD + i).map(d => { const it = listFor(d).map(view); return { name: DN[wd(d) - 1], date: dLab(d), st: ST[status(d)].t, focus: focusFor(d) || 'Pihenőnap', items: it, has: it.length > 0, bg: it.length ? PAPER : 'transparent' }; });

    /* ---- mérés ---- */
    const num = v => { const n = parseFloat(String(v).replace(',', '.')); return isFinite(n) && n > 0 ? n : 0; };
    const kg = num(s.m.suly), cm = num(s.m.mag), der = num(s.m.derek);
    const setM = k => e => { const m = Object.assign({}, this.state.m); m[k] = e.target.value; this.setState({ m }); };
    const fields = D.fields.map(([k, l, u]) => ({ id: 'm-' + k, l, u, v: s.m[k], on: setM(k) }));
    const bmi = kg && cm ? kg / Math.pow(cm / 100, 2) : 0;
    const bmiCat = !bmi ? 'Add meg a súlyod és a magasságod.' : bmi < 18.5 ? 'Sovány tartomány' : bmi < 25 ? 'Normál tartomány' : bmi < 30 ? 'Túlsúly tartomány' : 'Elhízás tartomány';
    const whtr = der && cm ? der / cm : 0;
    const ws = D.wHist.concat([kg || D.wHist[D.wHist.length - 1]]);
    const lo = Math.floor(Math.min.apply(null, ws) - 0.5), hi = Math.ceil(Math.max.apply(null, ws) + 0.5);
    const px = i => Math.round((48 + i * 568 / 7) * 10) / 10, py = v => Math.round((210 - (v - lo) / (hi - lo) * 190) * 10) / 10;
    const wp = {}; ws.forEach((v, i) => { wp['p' + i] = { x: px(i), y: py(v), t: (i === 7 ? 'Most' : (7 - i) + ' hete') + ': ' + hu(v) + ' kg' }; });
    const tiles = [
      { l: 'BMI', v: bmi ? hu(bmi) : '–', t: bmiCat + (bmi ? '. Izmos embernél félrevezető lehet.' : '') },
      { l: 'Derék–magasság arány', v: whtr ? hu(whtr, 2) : '–', t: '0,5 alatt szokás kedvezőnek tekinteni.' },
      { l: 'Testsúly, 8 hét', v: sign(ws[7] - ws[0]) + ' kg', t: 'Az elmúlt nyolc hét változása.' }
    ];
    const cmax = Math.max.apply(null, D.circ.map(c => Math.max(c[2], num(s.m[c[0]])))) * 1.08 || 1;
    const circ = D.circ.map(([k, n, a]) => { const b = num(s.m[k]); return { n, a: a + ' cm', b: b ? hu(b, 0) + ' cm' : '–', wa: (a / cmax * 100) + '%', wb: (b / cmax * 100) + '%', diff: b ? sign(b - a, 0) + ' cm' : '' }; });
    const tAll = D.tHist.concat([doneToday ? 1 : 0]);
    const tBars = tAll.map((v, i) => ({ v: String(v), h: Math.max(v / 4 * 100, 2) + '%', l: i === 7 ? 'ez a hét' : (7 - i) + '.', bg: i === 7 ? ACC : INK, tt: (i === 7 ? 'Ez a hét' : (7 - i) + ' hete') + ': ' + v + ' edzés' }));
    const load = ids.map(id => { let n = 0; WD.forEach((_, k) => { if (split(k).indexOf(id) >= 0) n += pickEx(split(k)).filter(x => x.pri === id).length * dose.setsN; }); return { n: mName(id), sets: n }; });
    const lmax = Math.max.apply(null, load.map(l => l.sets).concat([1]));
    const loadRows = load.map(l => ({ n: l.n, v: l.sets + ' sorozat', w: (l.sets / lmax * 100) + '%' }));

    /* ---- étkezés ---- */
    const pMid = Math.round(kg * 1.6), F = D.food[s.goal];
    const foodTiles = [
      { l: 'Fehérje naponta', v: kg ? 'kb. ' + pMid + ' g' : '–', t: kg ? Math.round(kg * 1.4) + '–' + Math.round(kg * 2) + ' g között jó, ' + s.m.suly + ' kg-ra számolva.' : 'Add meg a testsúlyod a Mérés fülön.' },
      { l: 'Étkezésenként', v: kg ? 'kb. ' + Math.round(pMid / 4) + ' g' : '–', t: 'Négy étkezésre elosztva: egy-két tenyérnyi hús, hal vagy túró.' },
      { l: 'Energia', v: F.ev, t: F.et },
      { l: 'Folyadék', v: '2–2,5 liter', t: 'Naponta összesen. Edzésnapon és melegben több.' }
    ];

    /* ---- cikkek ---- */
    const mkArt = a => Object.assign({}, a, { open: set({ art: a.id }), body: a.body.map(t => ({ t })) });
    const arts = D.arts.filter(a => s.cat === 'mind' || a.cat === s.cat).map(mkArt);
    const cur = D.arts.find(a => a.id === s.art);

    /* ---- gépek ---- */
    const gyms = Object.keys(D.gyms).map(k => { const g = D.gyms[k], on = s.gym === k; return { n: g.n, c: g.c, img: g.img, alt: g.alt, cnt: g.eq.length + ' gép és eszköz', btn: on ? 'Itt edzel' : 'Ide váltok',
      pick: set({ gym: k, done: {}, finished: false }), pressed: on ? 'true' : 'false', bbg: on ? INK : 'transparent', bfg: on ? CREAM : INK }; });
    const tools = gym.eq.map(id => { const e = D.eq[id], ms = {}; D.ex.forEach(x => { if (x.eq === id) [x.pri].concat(x.sec).forEach(m => { ms[m] = 1; }); });
      return { n: e.n, kind: e.kind, img: e.img, musc: M.filter(x => ms[x[0]]).map(x => x[1]).join(', ') || 'Bemelegítés, kardió' }; });

    /* ---- összesítés: kalória, izomtérkép ---- */
    const kgw = kg || 75;
    const met = x => x.id === 'c1' ? 5.3 : 3.5;
    const kcalOf = x => (met(x) - 1) * kgw * mins(x) / 60;
    const kcal = Math.round(todayRaw.filter(isDone).reduce((a, x) => a + kcalOf(x), 0) / 5) * 5;
    const score = {}; strDone.forEach(x => { score[x.pri] = (score[x.pri] || 0) + dose.setsN; x.sec.forEach(m => { score[m] = (score[m] || 0) + dose.setsN * 0.5; }); });
    const smax = Math.max.apply(null, Object.keys(score).map(k => score[k]).concat([0]));
    const lvl = id => { const v = score[id] || 0; return !v ? 0 : v >= 0.7 * smax ? 3 : v >= 0.35 * smax ? 2 : 1; };
    const HC = ['#FFFFFF', '#F7BFC8', '#EE6470', '#D4001A'];
    const HS = { vall: [13, 7], mell: [14, 7], bicepsz: [9, 9], has: [14, 11], comb: [13, 15], hat: [15, 11], tricepsz: [9, 9], derek: [15, 6], farizom: [14, 8], hcomb: [13, 13], vadli: [10, 10], alkar: [6, 10], csuklya: [16, 6], nyak: [7, 4], ferde: [7, 9], alsohas: [10, 5], kozelito: [6, 10], tavolito: [7, 9] };
    const heat = side => { const sp = D.spots[s.sex].filter(q => q[4] === side), out = [];
      sp.forEach(([id, x, y]) => { const L = lvl(id), pts = [[x, y]];
        if (Math.abs(x - 50) > 4 && !sp.some(q => q[0] === id && (q[1] - 50) * (x - 50) < 0)) pts.push([100 - x, y]);
        pts.forEach(([hx, hy]) => out.push(L ? { x: hx + '%', y: hy + '%', w: HS[id][0] + '%', h: HS[id][1] + '%', bg: HC[L], bd: 'none', fl: 'blur(5px)', op: '0.82' }
          : { x: hx + '%', y: hy + '%', w: '14px', h: '14px', bg: '#FFFFFF', bd: '2px solid #151311', fl: 'none', op: '1' })); });
      return out; };
    const lvNames = L => M.filter(m => lvl(m[0]) === L).map(m => m[1]).join(', ') || '–';
    const heatLegend = [{ c: HC[3], n: 'Erősen dolgozott', t: lvNames(3) }, { c: HC[2], n: 'Közepesen', t: lvNames(2) }, { c: HC[1], n: 'Alig', t: lvNames(1) }, { c: HC[0], n: 'Nem mozgott', t: lvNames(0) }];
    const sumItems = todayRaw.map((x, i) => { const on = isDone(x); return { n: x.n, dose: today[i].dose, st: on ? 'Kész' : 'Hátravan', kc: on ? 'kb. ' + Math.round(kcalOf(x)) + ' kcal' : '', ck: on ? '#ECE7DE' : 'transparent', op: on ? '1' : '0.6' }; });
    const allDone = nAll > 0 && nDone === nAll;

    /* ---- profil, saját eszköz ---- */
    const AG = D.ages, ageN = (AG.find(a => a[0] === s.age) || AG[1])[1];
    const BD = D.bodies[s.sex], bodyN = (BD.find(b => b[0] === s.body) || BD[1])[1];
    const bodies = BD.map(([v, n, img]) => ({ n, img, pick: set({ body: v }), pressed: s.body === v ? 'true' : 'false', bd: s.body === v ? ACC : 'transparent', bg: s.body === v ? INK : PAPER, fg: s.body === v ? CREAM : INK }));
    const hints = [];
    if (s.body === 'vekony') hints.push('Vékony alkatnál az izomépítés és egy kis kalóriatöbblet szokott beválni.');
    if (s.body === 'telt') hints.push('Teltebb alkatnál ízületkímélő gyakorlatok jönnek előre, a végére séta kerül.');
    if (old60) hints.push('60 felett hosszabb a bemelegítés és a pihenő. Új edzésprogram előtt érdemes orvossal beszélni.');
    else if (s.age === '45') hints.push('45 felett hosszabb a bemelegítés.');
    const exFor = id => D.ex.filter(x => x.eq === id);
    const ownOpts = D.own.map(([id, n]) => Object.assign({ n, pick: () => { const o = Object.assign({}, this.state.own); if (o[id]) delete o[id]; else o[id] = true; this.setState({ own: o, ownAsk: false }); } }, chip(!!s.own[id])));
    const myTools = D.own.filter(o => s.own[o[0]]).map(([id, n]) => ({ n, img: D.eq[id].img, exs: exFor(id).length + ' gyakorlat: ' + exFor(id).map(x => x.n).join(', '), del: togIn('own', id) }));
    const onPhoto = e => { const f = e.target.files && e.target.files[0]; if (!f) return; const r = new FileReader(); r.onload = () => this.setState({ myPhoto: String(r.result), photoName: f.name, ownAsk: false }); r.readAsDataURL(f); };

    const GS = [['Fotók feltöltve', 'A terem képei, gépei és eszközei.'], ['Gépi ellenőrzés', 'Megnézzük, hogy a fotók valódiak, egy teremben készültek, és egyeznek a terem nyilvános képeivel.'],
      ['Visszaigazolás e-mailben', 'A honlapotokon megadott címre küldünk egy linket. Erre kattintva igazoljátok, hogy ti vagytok.'], ['Elfogadva', 'A terem megjelenik az alkalmazásban, a gépeitekkel.']];
    const gymSteps = GS.map(([n, t], i) => { const done = i < s.gymReg, cur = i === s.gymReg; return { n, t, mark: done ? '✓' : String(i + 1), bg: done ? '#ECE7DE' : 'transparent', bd: cur || done ? '#ECE7DE' : '#6B645C' }; });
    const sc = s.screen;
    return {
      isEdzes: sc === 'edzes', isNaptar: sc === 'naptar', isMeres: sc === 'meres', isEtkezes: sc === 'etkezes', isCikkek: sc === 'cikkek', isGepek: sc === 'gepek', isUtmutato: sc === 'utmutato',
      sexOpts: opts([['ferfi', 'Férfi'], ['no', 'Nő']], 'sex'), ageOpts: opts(AG, 'age'), bodies, profOpen: s.profOpen, profClosed: !s.profOpen, togProf: set({ profOpen: !s.profOpen }),
      profTxt: (s.sex === 'no' ? 'Nő' : 'Férfi') + ' · ' + ageN + ' év · ' + bodyN.toLowerCase() + ' alkat', profHint: hints.join(' '), hasHint: hints.length > 0, mapF: D.maps[s.sex].f, mapB: D.maps[s.sex].b,
      ownOpts, myTools, hasOwn: myTools.length > 0, onPhoto, hasPhoto: !!s.myPhoto, myPhoto: s.myPhoto, photoName: s.photoName, ownLab: s.myPhoto ? 'Mi van a képen?' : 'Vagy válaszd ki',
      askUnknown: set({ ownAsk: true }), ownAsk: s.ownAsk, ownTxt: myTools.length ? 'Saját: ' + myTools.map(t => t.n).join(', ') : '', goSajat: go('gepek'),
      gymSteps, gymRegName: s.gymRegName, gymRegWeb: s.gymRegWeb, onGymRegName: e => this.setState({ gymRegName: e.target.value }), onGymRegWeb: e => this.setState({ gymRegWeb: e.target.value }),
      onGymPhotos: e => this.setState({ gymPhotos: (e.target.files || []).length, gymReg: Math.max(this.state.gymReg, 1) }), gymPhotoTxt: s.gymPhotos ? s.gymPhotos + ' fotó kiválasztva' : 'Még nincs fotó.',
      gymRegSend: () => { const n = this.state.gymRegName || '', w = this.state.gymRegWeb || ''; window.location.href = 'mailto:info@ori.hu?subject=' + encodeURIComponent('Terem csatlakozás: ' + n) + '&body=' + encodeURIComponent('Terem neve: ' + n + '\nHonlap: ' + w + '\n\nA gépek és eszközök fotóit csatoljátok ehhez a levélhez.'); this.setState({ gymReg: 2 }); },
      tabs, gymName: gym.n, gymMenu, togGym: set({ gymOpen: !s.gymOpen, loginOpen: false }), gymOpen: s.gymOpen, gymExp: s.gymOpen ? 'true' : 'false', goGepek: go('gepek'),
      goNaptar: go('naptar'), goMeres: go('meres'), goEtkezes: go('etkezes'),
      togLogin: set({ loginOpen: !s.loginOpen, gymOpen: false }), loginOpen: s.loginOpen, loginExp: s.loginOpen ? 'true' : 'false', logged: s.logged, notLogged: !s.logged,
      login: set({ logged: true, loginOpen: false, profOpen: false }), logout: set({ logged: false, loginOpen: false }), email: s.email, onEmail: e => this.setState({ email: e.target.value }),
      muscles, spotsF, spotsB, goals, dayOpts, flagOpts, count: ids.length + ' izomcsoport kijelölve',
      dur: s.dur, durTxt: s.dur + ' perc', onDur: e => this.setState({ dur: Number(e.target.value) }),
      today, hasPlan: nAll > 0, noPlan: nAll === 0, nextTxt, doneTxt: nDone + ' / ' + nAll + ' kész', pctW: (nAll ? Math.round(nDone / nAll * 100) : 0) + '%',
      timeTxt: 'Kb. ' + minAll + ' perc', sum: sum.concat([{ l: 'Plusz kalória', v: 'kb. ' + kcal + ' kcal' }]), muscTxt,
      kcalNote: 'Becslés ' + hu(kgw, 0) + ' kg testsúllyal, a kész gyakorlatok idejéből.', heatF: heat('f'), heatB: heat('b'), heatLegend, sumItems,
      showFinish: allDone && !doneToday, showLeft: !allDone && !doneToday, leftTxt: 'Még ' + (nAll - nDone) + ' gyakorlat van hátra.', finish: () => this.setState({ finished: true, day: TD, log: Object.assign({}, this.state.log, { [dKey(TD)]: 1 }) }), calTitle: MCap + ' ' + YY, monthIn: MIN[MO], isFinished: doneToday, notFinished: !doneToday,
      views: opts([['ho', 'Hónap'], ['het', 'Hét']], 'calView'), isHo: s.calView === 'ho', isHet: s.calView === 'het', cells, week,
      selTitle: MCap + ' ' + s.day + '., ' + DN[wd(s.day) - 1].toLowerCase(), selStatus: ST[selSt].t + (selSt !== 'pihen' ? ' · ' + focusFor(s.day) : ''), selItems, selHas: selItems.length > 0, selRest: selItems.length === 0,
      calStats: [{ l: 'Kész', v: String(cK) }, { l: 'Kimaradt', v: String(cM) }, { l: 'Hátravan', v: String(cT) }],
      legA: 'A nap: ' + (split(0).map(mName).join(', ') || '–'), legB: 'B nap: ' + split(1).map(mName).join(', '), hasB: ids.length >= 3, ramp: D.ramp,
      fields, tiles, wPts: ws.map((v, i) => px(i) + ',' + py(v)).join(' '), wp, wHi: hi + ' kg', wLo: lo + ' kg', wLast: hu(ws[7]) + ' kg', wLastY: Math.max(py(ws[7]) - 14, 14),
      bmiPos: Math.min(Math.max((bmi - 15) / 25 * 100, 0), 100) + '%', bmiTxt: bmi ? hu(bmi) : '–', hasBmi: bmi > 0, circ, tBars, loadRows, hasLoad: loadRows.length > 0,
      foodTiles, foodLead: F.lead, fatNote: s.goal === 'fogy' || !!s.sel.has, supps: D.supps, meals: D.meals,
      cats: opts([['mind', 'Mind'], ['izom', 'Izomépítés'], ['fogy', 'Fogyás']], 'cat'), lead: arts[0], restArts: arts.slice(1), isArtList: !cur, isArt: !!cur, art: cur ? mkArt(cur) : mkArt(D.arts[0]), artBack: set({ art: '' }),
      gyms, tools, toolCount: gym.eq.length + ' gép és eszköz', upName: s.upName, onUpName: e => this.setState({ upName: e.target.value }), upSend: set({ upSent: true }), upSent: s.upSent,
      unkSt: { 'var': 'Felismerésre vár', op: 'Elküldve az üzemeltetőnek', mail: 'E-mail elküldve a terem kapcsolattartójának' }[s.unk], askOp: set({ unk: 'op' }), askMail: set({ unk: 'mail' }),
      makerSt: { 'var': 'Jóváhagyásra vár', ok: 'Jóváhagyva, megjelenik a gépnél', no: 'Elutasítva' }[s.maker], approve: set({ maker: 'ok' }), reject: set({ maker: 'no' })
    };
  }
}

window.Component = Component;
