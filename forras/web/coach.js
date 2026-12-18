/* Kondiedző – szabályalapú edzőcsevegő. Magyar kérésből tervmódosítást készít; nem hív külső szolgáltatást. */
(function () {
  function nz(t) { return String(t || '').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/\s+/g, ' ').trim(); }
  var EQK = {
    labtolo: ['labtolo', 'lab tolo', 'legpress', 'leg press'], mellgep: ['mellgep', 'mellnyomo', 'mell gep'], pillango: ['pillango'], lehuzo: ['lehuzo', 'lehuzas'],
    evezo: ['evezo'], vallgep: ['vallgep', 'vall gep', 'vallbol nyomo', 'vallnyomo'], labnyujto: ['labnyujto', 'lab nyujto'], labhajlito: ['labhajlito', 'lab hajlito'],
    csipotolo: ['csipoemelo', 'csipotolo', 'csipo gep'], hasgep: ['hasgep', 'haspres gep', 'has gep'], kabel: ['kabel', 'csiga', 'torony'], sulyzo: ['sulyzo', 'kezisulyzo'],
    futopad: ['futopad'], kerekpar: ['kerekpar', 'bicikli', 'szobabicikli'], vadligep: ['vadligep', 'vadli gep'], kettlebell: ['kettlebell', 'harangsulyzo'], hiper: ['hiper', 'hatfeszito']
  };
  var MUS = [
    [/\bmell/, ['mell'], 'mell'], [/\bvall/, ['vall'], 'váll'], [/\bhat(at|am|izom)?\b/, ['hat'], 'hát'], [/\bhas(at|izom|am)?\b/, ['has', 'ferde', 'alsohas'], 'has'],
    [/\blab(at|am|ak|akat)?\b|\bcomb/, ['comb', 'hcomb', 'kozelito', 'tavolito'], 'láb'], [/\bkar(om|t|ok|okat)?\b|bicepsz|tricepsz/, ['bicepsz', 'tricepsz'], 'kar'],
    [/fenek|farizom|\bfar\b/, ['farizom'], 'farizom'], [/vadli/, ['vadli'], 'vádli'], [/derek/, ['derek'], 'derék'], [/alkar/, ['alkar'], 'alkar'], [/nyak/, ['nyak'], 'nyak']
  ];
  var PAIN = [[/terd/, 'terd', 'térdet'], [/derek|\bhatam\b|\bhat(am)? faj|faj a hatam|gerinc/, 'derek', 'derekat'], [/vall/, 'vall', 'vállat'], [/nyak/, 'nyak', 'nyakat']];
  function minutes(t) {
    if (/negyed ora/.test(t)) return 15; if (/fel ora|felora/.test(t)) return 30; if (/haromnegyed ora/.test(t)) return 45; if (/(egy|1) ?ora\b/.test(t) && !/fel/.test(t)) return 60;
    var m = /(\d{1,3})\s*(perc|p\b|min)/.exec(t); return m ? +m[1] : 0;
  }
  window.KDCoach = {
    reply: function (raw, c) {
      var t = nz(raw), say = [], p = {}, D = c.D, TK = c.TK, did = false;
      if (!t) return { say: 'Írd meg, mi változott ma: mennyi időd van, mi fáj, melyik gép foglalt, vagy hol edzel.', patch: null };
      if (/mellkas|szivem|\bsziv\b|ajul|szedul|nem kapok levegot|nehezen kapok levegot|fullad/.test(t))
        return { say: 'Mellkasi fájdalommal, szédüléssel vagy légszomjjal ma ne eddz. Ha erős vagy nem múlik, hívd a 112-t, vagy fordulj orvoshoz. A tervet nem módosítom.', patch: null };
      if (/terhes|varandos|babat var|babat varok/.test(t))
        return { say: 'Várandósan az edzésről előbb beszélj az orvosoddal vagy a szülésznőddel. Addig nem állítom át helyetted a tervet.', patch: null };
      if (/beteg|lazas|lazam|influenza|megfaztam|covid|nathas/.test(t))
        return { say: 'Betegen jobb pihenni. Ha meggyógyultál, az első edzést kezdd könnyebben: írd be, hogy „könnyebb edzés”.', patch: null };
      if (/visszaall|alaphelyzet|eredeti terv|torold a modositas|minden mehet vissza|reset/.test(t)) {
        return { say: 'Visszaállítottam: nincs kivett gép vagy gyakorlat, és a mai nap sem könnyített. Az edzéshossz és az izomcsoportok maradtak.', patch: { chatEx: {}, chatEq: {}, easy: '' } };
      }
      var mn = minutes(t);
      if (mn) { var d = Math.max(20, Math.min(75, Math.round(mn / 5) * 5)); p.dur = d; did = true;
        say.push(mn < 20 ? 'A legrövidebb terv 20 perces, erre állítottam. Ha ennyi sincs, a bemelegítés után csináld meg az első két gyakorlatot.' : 'Átállítottam ' + d + ' percre, a gyakorlatok száma ehhez igazodik.'); }
      var pained = /faj|sajog|serul|huzodo|huzodott|fajdalom|randul|ficam|gyullad/.test(t);
      if (pained) {
        var hit = PAIN.filter(function (q) { return q[0].test(t); });
        if (hit.length) {
          var ex = Object.assign({}, c.chatEx), fl = Object.assign({}, c.flags), n = 0, parts = [];
          hit.forEach(function (q) { var cu = D.caution.find(function (x) { return x.id === q[1]; }); if (!cu) return; fl[q[1]] = true; parts.push(q[2]); cu.ex.forEach(function (id) { if (!ex[id]) { ex[id] = true; n++; } }); });
          p.chatEx = ex; p.flags = fl; did = true;
          say.push('Kivettem a ' + parts.join(' és a ') + ' terhelő gyakorlatokat' + (n ? ' (' + n + ' db)' : '') + ', a terv a többiből áll össze. Fájdalmon át ne eddz. Ha éles, erős, duzzanattal jár, vagy pár napon belül nem múlik, menj orvoshoz.');
        } else {
          say.push('Ha valami fáj, azt a részt ma hagyd pihenni. Írd meg, melyik testrészed fáj (térd, derék, váll vagy nyak), és kiveszem az azt terhelő gyakorlatokat. Erős vagy tartós fájdalommal menj orvoshoz.');
        }
      }
      if (/foglalt|nem szabad|elromlott|nem mukodik|rossz a|sorba kell|varni kell|nincs itt|nincs meg a|nincs ilyen/.test(t)) {
        var eqs = Object.keys(EQK).filter(function (id) { return EQK[id].some(function (k) { return t.indexOf(k) >= 0; }); });
        if (eqs.length) {
          var qe = Object.assign({}, c.chatEq); eqs.forEach(function (id) { qe[id] = TK; }); p.chatEq = qe; did = true;
          say.push('Ma kihagyom: ' + eqs.map(function (id) { return D.eq[id] ? D.eq[id].n.toLowerCase() : id; }).join(', ') + '. Helyette másik gépet vagy eszközt kapsz ugyanarra az izomra. Holnaptól újra a tervben lesz.');
        } else say.push('Melyik gép foglalt? Írd be a nevét, például: „foglalt a lábtoló”.');
      }
      if (/otthon|itthon|\bhaza\b|nincs gep|eszkoz nelkul|gep nelkul|nem megyek terembe|nem jutok el a terembe/.test(t)) {
        p.goHome = true; did = true; say.push('Otthoni tervre váltottam: saját testsúlyos gyakorlatok, matraccal. Ha van otthon kézisúlyzód vagy gumiszalagod, a Gépek fülön az „Otthon” helyhez hozzáadhatod.');
      }
      var noW = /\b(ne|nem|nelkul|hagyd ki|kihagy|kihagynam|kihagynam|helyett|ma nem|most nem|ne legyen)\b/.test(t), wantW = /edzenek|szeretnek|legyen benne|jo lenne|adj|tegyel bele|kerek/.test(t);
      if (!pained) {
        var ms = MUS.filter(function (q) { return q[0].test(t); });
        if (ms.length && (noW || wantW)) {
          var sel = Object.assign({}, c.sel);
          if (noW) { ms.forEach(function (q) { q[1].forEach(function (id) { delete sel[id]; }); });
            if (!Object.keys(sel).length) say.push('Ha mindent kiveszek, nem marad edzés. Írd meg, mit edzenél inkább, például: „ma hát és has”.');
            else { p.sel = sel; did = true; say.push('Kivettem: ' + ms.map(function (q) { return q[2]; }).join(', ') + '. A mai terv a megmaradt izmokra szól.'); } }
          else { ms.forEach(function (q) { sel[q[1][0]] = true; }); p.sel = sel; did = true; say.push('Hozzáadtam: ' + ms.map(function (q) { return q[2]; }).join(', ') + '.'); }
        }
      }
      if (/konnyebb|faradt|faradtan|kimerult|kevesebb|lazabb|nincs energiam|nem aludtam|alig aludtam|nyuzott/.test(t) && !mn) {
        p.easy = TK; did = true; say.push('Ma könnyített nap: gyakorlatonként eggyel kevesebb sorozat. Holnaptól megint a rendes terv jön.');
      }
      if (/nehezebb|kemenyebb|tul konnyu|keves volt|tobbet akarok/.test(t)) {
        did = true; say.push('Súlyt a gépeknél a + gombbal emelhetsz. Ha két edzésen át minden sorozat megvan, magamtól is javaslom. A 12 hetes ív is fokozatosan növeli a terhelést.');
      }
      if (!did) return { say: 'Ebben tudok segíteni: „csak 25 percem van”, „fáj a térdem”, „foglalt a lábtoló”, „ma otthon edzek”, „ma ne legyen láb”, „fáradt vagyok”, „visszaállítás”. A tervet rögtön átírom.', patch: null };
      return { say: say.join(' '), patch: p };
    }
  };
})();
