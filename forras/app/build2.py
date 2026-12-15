import json, sys
sys.path.insert(0, '/home/claude/izom/app')
import importlib, data
importlib.reload(data)
from data import DATA, U
from build import H, LAB, WRAP, BTN, CARD, FLAB, pills, head, sec_title, body, feature, NAPTAR, MERES, ETKEZES, CIKKEK, MA

def sub(s, pairs):
    for a, b in pairs:
        assert a in s, a[:60]
        s = s.replace(a, b)
    return s

CARET = '<svg aria-hidden="true" width="14" height="14" viewBox="0 0 14 14" fill="none"><path d="M2 5l5 5 5-5" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"></path></svg>'
TICK = '<svg aria-hidden="true" width="14" height="14" viewBox="0 0 14 14" fill="none"><path d="M2 7.5l3.2 3.2L12 4" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"></path></svg>'
MENU = "position:absolute;top:100%;z-index:10;box-sizing:border-box;background:#F3EFE8;color:#151311;border:1.5px solid #151311;padding:10px;display:flex;flex-direction:column;gap:6px"
MITEM = "min-height:44px;padding:0 12px;text-align:left;border:0;font:inherit;font-size:16px;font-weight:600;cursor:pointer"

NAV = f'''<header style="background-color:#0E0D0C;background-image:linear-gradient(90deg,rgba(14,13,12,0.9) 0%,rgba(14,13,12,0.72) 55%,rgba(14,13,12,0.55) 100%),url({U['hero']});background-size:cover;background-position:center 35%;color:#ECE7DE;position:relative;z-index:5;text-shadow:0 1px 2px rgba(0,0,0,0.5)"><div style="{WRAP};padding-top:8px;padding-bottom:8px;display:flex;flex-wrap:wrap;align-items:center;gap:6px 24px">
<div style="position:relative"><button type="button" onClick="{{{{togGym}}}}" aria-expanded="{{{{gymExp}}}}" style="min-height:48px;padding:0;background:transparent;border:0;color:#FFFFFF;{H};font-size:24px;display:inline-flex;align-items:center;gap:10px;cursor:pointer;text-align:left"><span style="font-family:'Archivo Narrow',sans-serif;font-stretch:100%;font-size:14px;font-weight:600;letter-spacing:0.14em;color:#D8D2C8">Terem:</span>{{{{gymName}}}}{CARET}</button>
<sc-if value="{{{{gymOpen}}}}" hint-placeholder-val="{{{{false}}}}"><div style="{MENU};left:0;min-width:300px"><sc-for list="{{{{gymMenu}}}}" as="g" hint-placeholder-count="2"><button type="button" onClick="{{{{g.pick}}}}" style="{MITEM};background:{{{{g.bg}}}};color:{{{{g.fg}}}}">{{{{g.n}}}}</button></sc-for><button type="button" onClick="{{{{goGepek}}}}" style="{MITEM};background:transparent;color:#151311;text-decoration:underline;font-weight:500">Minden terem</button></div></sc-if></div>
<nav aria-label="Fő" style="display:flex;flex-wrap:wrap;gap:2px;flex:1 1 auto"><sc-for list="{{{{tabs}}}}" as="t" hint-placeholder-count="7"><button type="button" onClick="{{{{t.go}}}}" aria-current="{{{{t.cur}}}}" style="min-height:44px;padding:0 14px;background:transparent;border:0;border-bottom:3px solid {{{{t.bd}}}};color:{{{{t.fg}}}};font:inherit;font-size:14px;font-weight:600;letter-spacing:0.08em;text-transform:uppercase;cursor:pointer">{{{{t.n}}}}</button></sc-for></nav>
<div style="position:relative">
<sc-if value="{{{{notLogged}}}}" hint-placeholder-val="{{{{true}}}}"><button type="button" onClick="{{{{togLogin}}}}" aria-expanded="{{{{loginExp}}}}" style="{BTN};min-height:44px;padding:0 20px;background:#C4532D;color:#FFFFFF;border:0">Belépés</button></sc-if>
<sc-if value="{{{{logged}}}}" hint-placeholder-val="{{{{false}}}}"><button type="button" onClick="{{{{togLogin}}}}" aria-expanded="{{{{loginExp}}}}" style="{BTN};min-height:44px;padding:0 16px;background:transparent;color:#ECE7DE;border:1px solid #6B645C">Fiókom{CARET}</button></sc-if>
<sc-if value="{{{{loginOpen}}}}" hint-placeholder-val="{{{{false}}}}"><div style="{MENU};right:0;width:300px;max-width:calc(100vw - 32px)">
<sc-if value="{{{{notLogged}}}}" hint-placeholder-val="{{{{true}}}}"><button type="button" onClick="{{{{login}}}}" style="{MITEM};background:#151311;color:#F3EFE8">Google-fiókkal</button>
<label for="email-be" style="{LAB};font-size:12px;color:#5F5850;margin-top:6px">E-mail-cím</label><input id="email-be" type="email" autocomplete="off" value="{{{{email}}}}" onChange="{{{{onEmail}}}}" style="min-height:44px;padding:0 10px;border:1.5px solid #8E877E;background:#FFFFFF;color:#151311;font:inherit;font-size:16px;box-sizing:border-box;width:100%">
<button type="button" onClick="{{{{login}}}}" style="{MITEM};background:#C4532D;color:#FFFFFF">Belépőlink e-mailben</button>
<button type="button" onClick="{{{{login}}}}" style="{MITEM};background:transparent;color:#151311;text-decoration:underline;font-weight:500">Jelszóval</button></sc-if>
<sc-if value="{{{{logged}}}}" hint-placeholder-val="{{{{false}}}}"><button type="button" onClick="{{{{logout}}}}" style="{MITEM};background:transparent;color:#151311">Kilépés</button></sc-if>
</div></sc-if></div>
</div></header>'''

# gyakorlatkártyák + összesítés a korábbi sablonból
CARDS = MA[MA.index('<sc-for list="{{today}}"'):MA.rindex('</section>\n</sc-if>')]
CARDS = sub(CARDS, [
 (f'<h2 style="margin:0;{H};font-size:clamp(28px,2.8vw,40px);line-height:0.98">{{{{x.n}}}}</h2>', f'<h3 style="margin:0;{H};font-size:clamp(28px,2.8vw,40px);line-height:0.98">{{{{x.n}}}}</h3>'),
 (f'<p style="margin:0 0 8px;{LAB};color:#E9A184">A végén összesítünk</p>', ''),
 ('Lezárva. Bekerült a naptáradba.', 'Lezárva.'),
 ('Megnézem a naptárban', 'Naptár'),
])
H2 = f"margin:0;{H};font-size:clamp(32px,3.6vw,52px);line-height:0.96"
EDZES = f'''<sc-if value="{{{{isEdzes}}}}" hint-placeholder-val="{{{{@@HD@@}}}}">
<section style="{WRAP};padding-top:48px;padding-bottom:56px">
<h1 style="margin:0 0 32px;{H};font-size:clamp(40px,5vw,76px);line-height:0.94">Mit szeretnél edzeni?</h1>
<div style="display:flex;flex-wrap:wrap;gap:48px;align-items:flex-start">
<div style="flex:1.3 1 520px;min-width:0;display:flex;flex-wrap:wrap;gap:16px;justify-content:center">{body('bodyf','spotsF','Elölről','Sportoló teste elölről, rajta kattintható izompontok')}{body('bodyb','spotsB','Hátulról','Sportoló teste hátulról, rajta kattintható izompontok')}</div>
<div style="flex:1 1 380px;min-width:0"><p style="{FLAB}">{{{{count}}}}</p>{pills('muscles','m')}</div>
</div></section>
<section style="background:#E9E3D8"><div style="{WRAP};padding-top:48px;padding-bottom:48px">
<h2 style="{H2};margin-bottom:28px">Hogyan szeretnél edzeni?</h2>
<div style="display:flex;flex-wrap:wrap;gap:28px 48px">
<div style="flex:1.4 1 300px;min-width:0"><p style="{FLAB}">Cél</p>{pills('goals','g')}</div>
<div style="flex:1 1 260px;min-width:0"><label for="hossz" style="{FLAB}">Edzés hossza</label><div style="display:flex;align-items:center;gap:16px"><input id="hossz" type="range" min="20" max="75" step="5" value="{{{{dur}}}}" onChange="{{{{onDur}}}}" style="flex:1 1 140px;min-width:0;height:44px;margin:0;accent-color:#C4532D"><strong style="{H};font-size:30px;white-space:nowrap">{{{{durTxt}}}}</strong></div></div>
<div style="flex:1 1 240px;min-width:0"><p style="{FLAB}">Hetente</p>{pills('dayOpts','d')}</div>
<div style="flex:1 1 240px;min-width:0"><p style="{FLAB}">Erre figyeljünk</p>{pills('flagOpts','f')}</div>
</div></div></section>
<section style="{WRAP};padding-top:56px;padding-bottom:88px;display:flex;flex-direction:column;gap:24px">
<div style="display:flex;flex-wrap:wrap;gap:24px 48px;align-items:flex-end;justify-content:space-between">
<div style="flex:1 1 480px;min-width:0"><h2 style="{H2}">Ezekkel a gépekkel, ezekkel a gyakorlatokkal</h2><p style="margin:12px 0 0;font-size:17px;color:#5F5850">{{{{nextTxt}}}}</p></div>
<div style="flex:0 1 340px;min-width:240px"><p style="margin:0 0 10px;display:flex;justify-content:space-between;gap:12px;{LAB}"><span>{{{{doneTxt}}}}</span><span>{{{{timeTxt}}}}</span></p><div style="height:10px;background:#D8D0C2"><div style="height:100%;width:{{{{pctW}}}};background:#C4532D"></div></div></div>
</div>
<sc-if value="{{{{noPlan}}}}" hint-placeholder-val="{{{{false}}}}"><p style="margin:0;padding:28px;border:1.5px dashed #8E877E;font-size:18px">Jelölj ki fent legalább egy izmot.</p></sc-if>
{CARDS}</section>
</sc-if>'''

NAPTAR2 = sub(NAPTAR, [('. A december 14. előtti napok mintaadatok.</p>', '</p>'),
 ('Napra, hétre és hónapra előre látod, mikor mit edzel. Koppints egy napra a részletekért.', 'Koppints egy napra a részletekért.')])
MERES2 = sub(MERES, [('Írd be, amit mértél. A grafikonok rögtön frissülnek, és az étkezési számaidat is ebből számoljuk.', 'Írd be, amit mértél.'),
 ('Ezek egészségadatok: csak a hozzájárulásoddal tároljuk, és bármikor törölheted.', 'Csak te látod, és bármikor törölheted.'),
 ('Kilogramm. A korábbi hetek mintaadatok, az utolsó pont a mostani súlyod.', 'Kilogramm.'), ('8 hete (minta)', '8 hete'),
 ('Darab. A korábbi hetek mintaadatok, az utolsó oszlop ez a hét.', 'Darab. Az utolsó oszlop ez a hét.'),
 ('Testtömegindex: a súly és a magasság aránya. Tájékoztató érték, nem diagnózis.', 'A súly és a magasság aránya. Tájékoztató érték.')])
ETKEZES2 = sub(ETKEZES, [('A terved mellé: mennyi fehérje, mennyi energia, mikor, miből. Számolgatás nélkül is működik.', 'Mennyi fehérje, mennyi energia, mikor, miből.')])
CIKKEK2 = sub(CIKKEK, [(' · Minta cikk · [SZERZŐ NEVE]', ' · [SZERZŐ NEVE]')])

GEPEK = f'''<sc-if value="{{{{isGepek}}}}" hint-placeholder-val="{{{{@@HG@@}}}}">
{head('Gépek és eszközök','{{gymName}}','{{toolCount}}. Mindegyiknél ott van, mire való.','trainer','Edző állványos telefonnal lefotóz egy mellgépet az üres teremben')}
<section style="{WRAP};padding-top:48px;padding-bottom:72px">
<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:32px 28px"><sc-for list="{{{{tools}}}}" as="t" hint-placeholder-count="8"><div style="min-width:0;display:flex;flex-direction:column;gap:8px"><img src="{{{{t.img}}}}" alt="" style="width:100%;aspect-ratio:4 / 3;object-fit:cover;display:block"><strong style="font-size:19px;line-height:1.25">{{{{t.n}}}}</strong><span style="font-size:15px;line-height:1.4">{{{{t.musc}}}}</span><span style="display:inline-flex;align-items:center;gap:6px;{LAB};font-size:12px;color:#5F5850">{TICK}Felismerve · {{{{t.kind}}}}</span></div></sc-for></div>
</section>
<section style="background:#E9E3D8"><div style="{WRAP};padding-top:64px;padding-bottom:72px;display:flex;flex-wrap:wrap;gap:48px;align-items:flex-start">
<div style="flex:1 1 440px;min-width:0;display:flex;flex-direction:column;gap:18px">
<h2 style="{H2}">Új gép vagy eszköz</h2>
<div data-picture-slot style="width:100%;aspect-ratio:4 / 3;background:#D8D0C2;display:flex;align-items:center;justify-content:center;font-size:15px;color:#3B3530">Húzd ide a fotót</div>
<div><label for="up-nev" style="{FLAB}">Név, ha tudod</label><input id="up-nev" type="text" value="{{{{upName}}}}" onChange="{{{{onUpName}}}}" style="width:100%;box-sizing:border-box;min-height:52px;padding:0 14px;border:1.5px solid #8E877E;background:#FFFFFF;color:#151311;font:inherit;font-size:17px"></div>
<button type="button" onClick="{{{{upSend}}}}" style="{BTN};align-self:flex-start;background:#151311;color:#F3EFE8;border:0">Feltöltöm</button>
<sc-if value="{{{{upSent}}}}" hint-placeholder-val="{{{{false}}}}"><p role="status" style="margin:0;padding:14px 16px;background:#FBF8F3;border:1.5px solid #151311;font-size:16px;line-height:1.5">Feltöltve. Felismerjük, mire való. Ha nem megy, megkérdezzük az üzemeltetőt vagy a terem kapcsolattartóját.</p></sc-if>
</div>
<div style="flex:1 1 440px;min-width:0;display:flex;flex-direction:column;gap:18px">
<h2 style="{H2}">Felismerésre vár</h2>
<div style="{CARD};padding:20px;display:flex;flex-wrap:wrap;gap:20px"><img src="{U['pin']}" alt="Közeli fotó egy súlyoszlopról" style="flex:0 0 180px;width:180px;height:180px;object-fit:cover;display:block"><div style="flex:1 1 220px;min-width:0;display:flex;flex-direction:column;gap:10px"><strong style="font-size:19px">Ismeretlen gép</strong><p style="margin:0;font-size:15px;line-height:1.5;color:#3B3530">Ebből a fotóból nem derül ki, mire való.</p><p role="status" style="margin:0;font-size:15px;font-weight:700">{{{{unkSt}}}}</p><div style="display:flex;flex-wrap:wrap;gap:8px"><button type="button" onClick="{{{{askOp}}}}" style="{BTN};min-height:44px;padding:0 16px;font-size:13px;background:#151311;color:#F3EFE8;border:0">Kérdés az üzemeltetőnek</button><button type="button" onClick="{{{{askMail}}}}" style="{BTN};min-height:44px;padding:0 16px;font-size:13px;background:transparent;color:#151311;border:2px solid #151311">E-mail a kapcsolattartónak</button></div></div></div>
<div style="{CARD};padding:20px;display:flex;flex-direction:column;gap:10px"><span style="{LAB};font-size:12px;color:#5F5850">Gyártói tájékoztató</span><strong style="font-size:19px">Lábtoló gép · [GYÁRTÓ NEVE]</strong><p role="status" style="margin:0;font-size:15px;font-weight:700">{{{{makerSt}}}}</p><div style="display:flex;flex-wrap:wrap;gap:8px"><button type="button" onClick="{{{{approve}}}}" style="{BTN};min-height:44px;padding:0 16px;font-size:13px;background:#151311;color:#F3EFE8;border:0">Jóváhagyom</button><button type="button" onClick="{{{{reject}}}}" style="{BTN};min-height:44px;padding:0 16px;font-size:13px;background:transparent;color:#151311;border:2px solid #151311">Elutasítom</button></div></div>
</div></div></section>
<section style="{WRAP};padding-top:64px;padding-bottom:88px"><h2 style="{H2};margin-bottom:28px">Másik teremben edzel?</h2>
<div style="display:flex;flex-wrap:wrap;gap:32px"><sc-for list="{{{{gyms}}}}" as="g" hint-placeholder-count="2"><article style="flex:1 1 480px;min-width:0;{CARD};display:flex;flex-direction:column"><img src="{{{{g.img}}}}" alt="{{{{g.alt}}}}" style="width:100%;aspect-ratio:16 / 9;object-fit:cover;display:block"><div style="padding:24px 28px 28px;display:flex;flex-direction:column;gap:8px"><h3 style="margin:0;{H};font-size:32px;line-height:1">{{{{g.n}}}}</h3><p style="margin:0;font-size:15px;color:#5F5850">{{{{g.c}}}} · {{{{g.cnt}}}}</p><button type="button" onClick="{{{{g.pick}}}}" aria-pressed="{{{{g.pressed}}}}" style="{BTN};margin-top:8px;align-self:flex-start;background:{{{{g.bbg}}}};color:{{{{g.bfg}}}};border:2px solid #151311">{{{{g.btn}}}}</button></div></article></sc-for></div>
</section>
</sc-if>'''

UTMUTATO = f'''<sc-if value="{{{{isUtmutato}}}}" hint-placeholder-val="{{{{@@HU@@}}}}">
{head('Útmutató','Így használd','','hero','Férfi a lehúzógépen, sötét teremben, felülről eső fényben','75% 30%')}
<section style="{WRAP};padding-top:88px;padding-bottom:88px;display:flex;flex-direction:column;gap:72px">
{feature('labtolo','Lábtoló gép a teremben','Gyakorlat','Kép a gépről, mellette a teendő.','Minden gyakorlatnál látod a gépet, és azt, hogy hogyan, hányszor, mennyi ideig.')}
{feature('pin','Kéz a súlyoszlop rögzítőtüskéjén','Pipálás','Ami megvan, kipipálod.','A végén összesítünk, a kész edzés bekerül a naptárba.',True)}
{feature('tape','Mérőszalag és jegyzetfüzet az öltözői padon','Mérés és étkezés','Látod, merre tartasz.','Beírod a méreteid, grafikont kapsz. Az étkezési számaid is ebből jönnek.')}
{feature('gym1','Edzőterem nagy ablakokkal','Termek','Máshol edzel? Váltasz.','Fent a terem nevére koppintasz, és az ottani gépekből kapod a tervet.',True)}
</section>
<section style="background:#C4532D;color:#FFFFFF"><div style="{WRAP};padding-top:72px;padding-bottom:72px;display:flex;flex-wrap:wrap;gap:32px 64px;align-items:center"><h2 style="margin:0;flex:1 1 420px;{H};font-size:clamp(40px,4.6vw,68px);line-height:0.94">Nem az edződ helyett. Mellette.</h2><p style="margin:0;flex:1 1 420px;font-size:19px;line-height:1.55">Ha van edződ, mutasd meg neki a tervet, és ő a te mozgásodhoz igazítja.</p></div></section>
</sc-if>'''

FOOT = f'''<footer style="margin-top:auto;background:#0E0D0C;color:#BDB6AB"><div style="{WRAP};padding-top:28px;padding-bottom:28px;display:flex;flex-wrap:wrap;justify-content:space-between;gap:8px 40px;font-size:13px;line-height:1.6"><p style="margin:0">Izomtérkép · [CÉGNÉV]</p><p style="margin:0">Általános edzési javaslat, nem orvosi tanács.</p></div></footer>'''

FLAGS = {'HD': 'edzes', 'HN': 'naptar', 'HE': 'meres', 'HF': 'etkezes', 'HC': 'cikkek', 'HG': 'gepek', 'HU': 'utmutato'}
def build(start, title, h):
    inner = ('<div style="min-height:100vh;display:flex;flex-direction:column;background:#F3EFE8;color:#151311;font-family:\'Archivo\',sans-serif">'
             + NAV + EDZES + NAPTAR2 + MERES2 + ETKEZES2 + CIKKEK2 + GEPEK + UTMUTATO + FOOT + '</div>')
    for k, v in FLAGS.items(): inner = inner.replace(f'@@{k}@@', 'true' if v == start else 'false')
    assert '@@' not in inner
    logic = open('/home/claude/izom/app/logic.js').read().replace('__START__', start).replace('__DATA__', json.dumps(DATA, ensure_ascii=False))
    return f'''<!doctype html>
<html lang="hu">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@75..100,400..800&family=Archivo+Narrow:wght@500;600&display=swap">
<style>
body{{margin:0}}
a{{color:inherit}}a:hover{{opacity:.8}}
sc-for,sc-if{{display:contents}}
button:focus-visible,input:focus-visible,a:focus-visible{{outline:3px solid #C4532D;outline-offset:2px}}
</style>
</helmet>
{inner}
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":1440,"height":{h}}}}}'>
{logic}
</script>
</body>
</html>
'''

SCREENS = [('Main.dc.html','edzes','Izomtérkép – Edzés',4450,'1 · Edzés (főoldal)'),
 ('A4-Naptar.dc.html','naptar','Izomtérkép – Naptár',1800,'2 · Naptár'),
 ('A5-Meres.dc.html','meres','Izomtérkép – Mérés',2300,'3 · Mérés'),
 ('A6-Etkezes.dc.html','etkezes','Izomtérkép – Étkezés',3150,'4 · Étkezés'),
 ('A7-Cikkek.dc.html','cikkek','Izomtérkép – Cikkek',1700,'5 · Cikkek'),
 ('A8-Gepek.dc.html','gepek','Izomtérkép – Gépek',3700,'6 · Gépek'),
 ('A9-Utmutato.dc.html','utmutato','Izomtérkép – Útmutató',3050,'7 · Útmutató')]
if __name__ == '__main__':
    import os
    for old in ['A2-Terv.dc.html', 'A3-Ma.dc.html', 'A8-Termek.dc.html']:
        p = '/home/claude/izom/project/' + old
        if os.path.exists(p): os.remove(p)
    for f, s, t, h, _ in SCREENS:
        out = build(s, t, h); open('/home/claude/izom/project/' + f, 'w').write(out); print(f, len(out))
    json.dump([[f, h, bt] for f, s, t, h, bt in SCREENS], open('/home/claude/izom/app/screens.json', 'w'), ensure_ascii=False)
