import json, sys
sys.path.insert(0, '/home/claude/izom/app')
import build2
from build2 import NAV, EDZES, NAPTAR2, MERES2, ETKEZES2, CIKKEK2, GEPEK, UTMUTATO, FOOT, FLAGS, sub, H2
from build import H, LAB, WRAP, BTN, CARD, FLAB, pills, feature
from data import DATA, U

PLAY = '<svg aria-hidden="true" width="12" height="12" viewBox="0 0 12 12"><path d="M2 1l9 5-9 5z" fill="currentColor"></path></svg>'
PROFILE = f'''<section style="background:#E9E3D8"><div style="{WRAP};padding-top:16px;padding-bottom:16px">
<sc-if value="{{{{profClosed}}}}" hint-placeholder-val="{{{{false}}}}"><div style="display:flex;flex-wrap:wrap;gap:4px 20px;align-items:center;justify-content:space-between"><p style="margin:0;font-size:17px;font-weight:600">{{{{profTxt}}}}</p><button type="button" onClick="{{{{togProf}}}}" style="min-height:44px;background:transparent;border:0;padding:0;font:inherit;font-size:15px;text-decoration:underline;color:#151311;cursor:pointer">Módosítom</button></div></sc-if>
<sc-if value="{{{{profOpen}}}}" hint-placeholder-val="{{{{true}}}}"><div style="display:flex;flex-wrap:wrap;gap:28px 56px;align-items:flex-start;padding:24px 0">
<div style="flex:1 1 300px;min-width:0;display:flex;flex-direction:column;gap:24px">
<div><p style="{FLAB}">Nem</p>{pills('sexOpts','o')}</div>
<div><p style="{FLAB}">Korosztály</p>{pills('ageOpts','a')}</div>
<button type="button" onClick="{{{{togProf}}}}" style="{BTN};align-self:flex-start;background:#151311;color:#F3EFE8;border:0">Kész</button>
</div>
<div style="flex:1.5 1 420px;min-width:0"><p style="{FLAB}">Alkat</p><div style="display:flex;gap:12px"><sc-for list="{{{{bodies}}}}" as="b" hint-placeholder-count="3"><button type="button" onClick="{{{{b.pick}}}}" aria-pressed="{{{{b.pressed}}}}" style="flex:1 1 0;min-width:0;max-width:210px;padding:0;border:4px solid {{{{b.bd}}}};background:{{{{b.bg}}}};color:{{{{b.fg}}}};cursor:pointer;display:flex;flex-direction:column"><img src="{{{{b.img}}}}" alt="" style="display:block;width:100%;aspect-ratio:2 / 3;object-fit:cover"><span style="display:block;padding:10px 6px;font:inherit;font-size:15px;font-weight:700;text-align:center">{{{{b.n}}}}</span></button></sc-for></div></div>
</div></sc-if>
</div></section>'''

EDZES3 = sub(EDZES, [
 (f'<section style="{WRAP};padding-top:48px;padding-bottom:56px">\n<h1', PROFILE + f'\n<section style="{WRAP};padding-top:48px;padding-bottom:56px">\n<h1'),
 (f'<img src="{U["bodyf"]}" alt="Sportoló teste elölről', '<img src="{{mapF}}" alt="Sportoló teste elölről'),
 (f'<img src="{U["bodyb"]}" alt="Sportoló teste hátulról', '<img src="{{mapB}}" alt="Sportoló teste hátulról'),
 (f'<h2 style="{H2};margin-bottom:28px">Hogyan szeretnél edzeni?</h2>', f'<h2 style="{H2};margin-bottom:28px">Hogyan szeretnél edzeni?</h2>\n<sc-if value="{{{{hasHint}}}}" hint-placeholder-val="{{{{false}}}}"><p style="margin:-12px 0 28px;font-size:17px;line-height:1.5;color:#3B3530;max-width:80ch">{{{{profHint}}}}</p></sc-if>'),
 ('<img src="{{x.img}}" alt="{{x.alt}}" style="display:block;width:100%;height:100%;object-fit:cover">',
  '<img src="{{x.pic}}" alt="{{x.alt}}" style="display:block;width:100%;height:100%;object-fit:cover"><sc-if value="{{x.hasAnim}}" hint-placeholder-val="{{false}}"><button type="button" onClick="{{x.togAnim}}" aria-pressed="{{x.animPressed}}" style="position:absolute;left:16px;bottom:16px;min-height:44px;padding:0 16px;display:inline-flex;align-items:center;gap:8px;background:#C4532D;color:#FFFFFF;border:0;font:inherit;font-size:13px;font-weight:700;letter-spacing:0.08em;text-transform:uppercase;cursor:pointer">' + PLAY + '{{x.animBtn}}</button></sc-if>'),
 ('<sc-if value="{{noPlan}}" hint-placeholder-val="{{false}}"><p', f'<div style="display:flex;flex-wrap:wrap;gap:10px 20px;align-items:center"><button type="button" onClick="{{{{goSajat}}}}" style="{BTN};min-height:44px;padding:0 18px;font-size:13px;background:transparent;color:#151311;border:2px solid #151311">+ Saját gép vagy tárgy</button><span style="font-size:15px;color:#3B3530">{{{{ownTxt}}}}</span></div>\n<sc-if value="{{{{noPlan}}}}" hint-placeholder-val="{{{{false}}}}"><p'),
])

def heatfig(img, lst, alt):
    return ('<div style="position:relative;flex:1 1 0;min-width:0;max-width:340px;overflow:hidden"><img src="{{' + img + '}}" alt="' + alt + '" style="display:block;width:100%;height:auto">'
            '<sc-for list="{{' + lst + '}}" as="h" hint-placeholder-count="8"><span aria-hidden="true" style="position:absolute;left:{{h.x}};top:{{h.y}};width:{{h.w}};height:{{h.h}};transform:translate(-50%,-50%);box-sizing:border-box;border-radius:50%;background:{{h.bg}};border:{{h.bd}};filter:{{h.fl}};opacity:{{h.op}}"></span></sc-for></div>')
SUMCHECK = '<svg aria-hidden="true" width="20" height="20" viewBox="0 0 22 22" fill="none" style="flex:none"><rect x="1.5" y="1.5" width="19" height="19" stroke="#ECE7DE" stroke-width="2"></rect><path d="M6 11.5l3.4 3.4L16 8" stroke="{{t.ck}}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"></path></svg>'
SUMMARY = f'''<section style="margin-top:32px;background:#151311;color:#ECE7DE;padding:40px">
<h2 style="margin:0 0 28px;{H};font-size:clamp(36px,4vw,60px);line-height:0.95">Összesítés</h2>
<div style="display:flex;flex-wrap:wrap;gap:24px 40px"><sc-for list="{{{{sum}}}}" as="k" hint-placeholder-count="4"><div style="flex:1 1 170px;border-top:2px solid #ECE7DE;padding-top:10px"><div style="{LAB};font-size:12px;color:#BDB6AB">{{{{k.l}}}}</div><div style="{H};font-size:40px;line-height:1.08">{{{{k.v}}}}</div></div></sc-for></div>
<p style="margin:12px 0 0;font-size:14px;color:#BDB6AB">{{{{kcalNote}}}}</p>
<div style="margin-top:36px;display:flex;flex-wrap:wrap;gap:40px;align-items:flex-start">
<div style="flex:1.1 1 420px;min-width:0"><p style="margin:0 0 12px;{LAB};font-size:12px;color:#BDB6AB">Ezekkel dolgoztál</p><div style="display:flex;gap:12px">{heatfig('mapF','heatF','A test elölről, a megmozgatott izmok színnel jelölve')}{heatfig('mapB','heatB','A test hátulról, a megmozgatott izmok színnel jelölve')}</div></div>
<div style="flex:1 1 380px;min-width:0;display:flex;flex-direction:column;gap:32px">
<ul style="margin:0;padding:0;list-style:none;display:flex;flex-direction:column;gap:14px"><sc-for list="{{{{heatLegend}}}}" as="g" hint-placeholder-count="4"><li style="display:flex;gap:14px;align-items:flex-start"><span aria-hidden="true" style="flex:none;width:22px;height:22px;margin-top:2px;box-sizing:border-box;border-radius:50%;background:{{{{g.c}}}};border:1px solid #ECE7DE"></span><div><strong style="display:block;font-size:17px">{{{{g.n}}}}</strong><span style="font-size:15px;line-height:1.45;color:#D8D2C8">{{{{g.t}}}}</span></div></li></sc-for></ul>
<div><p style="margin:0 0 12px;{LAB};font-size:12px;color:#BDB6AB">Feladatok</p><ol style="margin:0;padding:0;list-style:none"><sc-for list="{{{{sumItems}}}}" as="t" hint-placeholder-count="5"><li style="padding:12px 0;border-bottom:1px solid #4A443E;display:flex;gap:12px;align-items:center;opacity:{{{{t.op}}}}">{{SUMCHECK}}<div style="flex:1 1 auto;min-width:0"><div style="font-size:16px;font-weight:700">{{{{t.n}}}}</div><div style="font-size:14px;color:#D8D2C8">{{{{t.dose}}}} · {{{{t.st}}}}</div></div><span style="flex:none;font-size:14px;white-space:nowrap">{{{{t.kc}}}}</span></li></sc-for></ol></div>
</div></div>
<div style="margin-top:36px;padding-top:28px;border-top:1px solid #4A443E">
<sc-if value="{{{{showFinish}}}}" hint-placeholder-val="{{{{false}}}}"><button type="button" onClick="{{{{finish}}}}" style="{BTN};background:#C4532D;color:#FFFFFF;border:0">Lezárom az edzést</button></sc-if>
<sc-if value="{{{{showLeft}}}}" hint-placeholder-val="{{{{true}}}}"><div style="display:flex;flex-wrap:wrap;gap:8px 24px;align-items:center"><p style="margin:0;font-size:18px;font-weight:700">{{{{leftTxt}}}}</p><button type="button" onClick="{{{{finish}}}}" style="min-height:44px;background:transparent;border:0;padding:0;font:inherit;font-size:15px;text-decoration:underline;color:#ECE7DE;cursor:pointer">Lezárom így</button></div></sc-if>
<sc-if value="{{{{isFinished}}}}" hint-placeholder-val="{{{{false}}}}"><div style="display:flex;flex-wrap:wrap;gap:16px;align-items:center"><p style="margin:0;{H};font-size:32px">Lezárva.</p><button type="button" onClick="{{{{goNaptar}}}}" style="{BTN};background:transparent;color:#ECE7DE;border:2px solid #ECE7DE">Naptár</button></div></sc-if>
</div>
</section>'''.replace('{SUMCHECK}', SUMCHECK)
TEREM = f"""<section style="background:#151311;color:#ECE7DE"><div style="{WRAP};padding-top:64px;padding-bottom:72px;display:flex;flex-wrap:wrap;gap:48px;align-items:flex-start">
<div style="flex:1 1 420px;min-width:0;display:flex;flex-direction:column;gap:18px">
<h2 style="margin:0;{H};font-size:clamp(32px,3.6vw,52px);line-height:0.96">Teremként csatlakozol?</h2>
<p style="margin:0;font-size:18px;line-height:1.5;color:#D8D2C8">Töltsd fel a terem fotóit, gépeit és eszközeit. Ellenőrizzük, hogy tényleg a teremből jöttek, és a honlapotokon megadott címre küldünk visszaigazolást.</p>
<div><label for="t-nev" style="{FLAB};color:#BDB6AB">Terem neve</label><input id="t-nev" type="text" value="{{{{gymRegName}}}}" onChange="{{{{onGymRegName}}}}" style="width:100%;box-sizing:border-box;min-height:52px;padding:0 14px;border:1.5px solid #8E877E;background:#FFFFFF;color:#151311;font:inherit;font-size:17px"></div>
<div><label for="t-web" style="{FLAB};color:#BDB6AB">Honlap</label><input id="t-web" type="url" value="{{{{gymRegWeb}}}}" onChange="{{{{onGymRegWeb}}}}" style="width:100%;box-sizing:border-box;min-height:52px;padding:0 14px;border:1.5px solid #8E877E;background:#FFFFFF;color:#151311;font:inherit;font-size:17px"></div>
<label style="{BTN};align-self:flex-start;position:relative;background:#C4532D;color:#FFFFFF;cursor:pointer">Fotók feltöltése<input type="file" accept="image/*" multiple onChange="{{{{onGymPhotos}}}}" aria-label="A terem fotóinak feltöltése" style="position:absolute;inset:0;width:100%;height:100%;opacity:0;cursor:pointer"></label>
<p style="margin:0;font-size:15px;color:#D8D2C8">{{{{gymPhotoTxt}}}}</p>
<button type="button" onClick="{{{{gymRegSend}}}}" style="{BTN};align-self:flex-start;background:#ECE7DE;color:#151311;border:0">Ellenőrzést kérek</button>
</div>
<ol style="flex:1 1 380px;min-width:0;margin:0;padding:0;list-style:none;display:flex;flex-direction:column"><sc-for list="{{{{gymSteps}}}}" as="v" hint-placeholder-count="4"><li style="padding:18px 0;border-bottom:1px solid #4A443E;display:flex;gap:16px;align-items:flex-start"><span aria-hidden="true" style="flex:none;width:28px;height:28px;box-sizing:border-box;border-radius:50%;background:{{{{v.bg}}}};border:2px solid {{{{v.bd}}}};color:#151311;font-weight:800;font-size:14px;display:flex;align-items:center;justify-content:center">{{{{v.mark}}}}</span><div><strong style="display:block;font-size:18px">{{{{v.n}}}}</strong><span style="font-size:15px;line-height:1.45;color:#D8D2C8">{{{{v.t}}}}</span></div></li></sc-for></ol>
</div></section>"""
_a = EDZES3.index('<section style="margin-top:32px;background:#151311'); _b = EDZES3.index('</section>', _a) + len('</section>')
EDZES3 = EDZES3[:_a] + SUMMARY + EDZES3[_b:]

SAJAT = f'''<section style="{WRAP};padding-top:56px;padding-bottom:16px;display:flex;flex-wrap:wrap;gap:40px;align-items:flex-start">
<img src="{U['foto']}" alt="Kéz telefonnal lefotóz egy kettlebellt" style="flex:1.1 1 440px;min-width:0;width:100%;aspect-ratio:16 / 9;object-fit:cover;display:block">
<div style="flex:1 1 420px;min-width:0;display:flex;flex-direction:column;gap:18px">
<h2 style="{H2}">Fotózz le bármit</h2>
<p style="margin:0;font-size:18px;line-height:1.5;color:#3B3530">Gépet vagy tárgyat, otthon vagy bármelyik teremben. Gyakorlatokat kapsz hozzá.</p>
<label style="{BTN};align-self:flex-start;position:relative;background:#C4532D;color:#FFFFFF;cursor:pointer">Fotó készítése<input type="file" accept="image/*" capture="environment" onChange="{{{{onPhoto}}}}" aria-label="Fotó készítése vagy kiválasztása" style="position:absolute;inset:0;width:100%;height:100%;opacity:0;cursor:pointer"></label>
<sc-if value="{{{{hasPhoto}}}}" hint-placeholder-val="{{{{false}}}}"><div style="display:flex;gap:14px;align-items:center"><img src="{{{{myPhoto}}}}" alt="A lefotózott eszköz" style="width:112px;height:84px;object-fit:cover;display:block;background:#D8D0C2"><span style="font-size:15px;overflow-wrap:anywhere">{{{{photoName}}}}</span></div></sc-if>
<div><p style="{FLAB}">{{{{ownLab}}}}</p>{pills('ownOpts','o')}<button type="button" onClick="{{{{askUnknown}}}}" style="margin-top:8px;min-height:44px;background:transparent;border:0;padding:0;font:inherit;font-size:15px;text-decoration:underline;color:#151311;cursor:pointer">Nem tudom, mi ez</button></div>
<sc-if value="{{{{ownAsk}}}}" hint-placeholder-val="{{{{false}}}}"><p role="status" style="margin:0;padding:14px 16px;background:#FBF8F3;border:1.5px solid #151311;font-size:16px;line-height:1.5">Megkérdezzük, és szólunk, amint megvan.</p></sc-if>
<sc-if value="{{{{hasOwn}}}}" hint-placeholder-val="{{{{false}}}}"><ul style="margin:0;padding:0;list-style:none;display:flex;flex-direction:column;gap:12px"><sc-for list="{{{{myTools}}}}" as="t" hint-placeholder-count="2"><li style="display:flex;gap:14px;align-items:center;{CARD};padding:10px"><img src="{{{{t.img}}}}" alt="" style="width:112px;height:84px;object-fit:cover;flex:none;display:block"><div style="flex:1 1 auto;min-width:0"><div style="font-weight:700;font-size:17px">{{{{t.n}}}}</div><div style="font-size:14px;line-height:1.4;color:#5F5850">{{{{t.exs}}}}</div></div><button type="button" onClick="{{{{t.del}}}}" style="flex:none;min-height:44px;background:transparent;border:0;padding:0 6px;font:inherit;font-size:14px;text-decoration:underline;color:#151311;cursor:pointer">Törlöm</button></li></sc-for></ul></sc-if>
</div></section>'''
GEPEK3 = sub(GEPEK, [
 (f'<section style="{WRAP};padding-top:48px;padding-bottom:72px">\n<div style="display:grid', SAJAT + f'\n<section style="{WRAP};padding-top:56px;padding-bottom:72px">\n<h2 style="{H2};margin-bottom:28px">A terem gépei és eszközei</h2>\n<div style="display:grid'),
])
UTMUTATO3 = sub(UTMUTATO, [
 ('Minden gyakorlatnál látod a gépet, és azt, hogy hogyan, hányszor, mennyi ideig.', 'Minden gyakorlatnál látod a gépet, és azt, hogy hogyan, hányszor, mennyi ideig. Ahol van, a mozgást is megmutatjuk.'),
 ("</section>\n<section style=\"background:#C4532D", feature('foto', 'Kéz telefonnal lefotóz egy kettlebellt', 'Saját eszköz', 'Fotózz le bármit.', 'Gépet vagy tárgyat, teremtől függetlenül. Gyakorlatokat kapsz hozzá.') + "\n</section>\n<section style=\"background:#C4532D"),
])

GEPEK3 = GEPEK3.replace('<section style="{WRAP};padding-top:64px;padding-bottom:88px"><h2'.replace('{WRAP}', WRAP), TEREM + '\n<section style="' + WRAP + ';padding-top:64px;padding-bottom:88px"><h2', 1)
assert 'Teremként csatlakozol' in GEPEK3

def build(start, title, h):
    inner = ('<div style="min-height:100vh;display:flex;flex-direction:column;background:#F3EFE8;color:#151311;font-family:\'Archivo\',sans-serif">'
             + NAV + EDZES3 + NAPTAR2 + MERES2 + ETKEZES2 + CIKKEK2 + GEPEK3 + UTMUTATO3 + FOOT + '</div>')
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
button:focus-visible,input:focus-visible,a:focus-visible,label:focus-within{{outline:3px solid #C4532D;outline-offset:2px}}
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

SCREENS = [('Main.dc.html','edzes','Izomtérkép – Edzés',5650,'1 · Edzés (főoldal)'),
 ('A4-Naptar.dc.html','naptar','Izomtérkép – Naptár',1800,'2 · Naptár'),
 ('A5-Meres.dc.html','meres','Izomtérkép – Mérés',2300,'3 · Mérés'),
 ('A6-Etkezes.dc.html','etkezes','Izomtérkép – Étkezés',3150,'4 · Étkezés'),
 ('A7-Cikkek.dc.html','cikkek','Izomtérkép – Cikkek',1700,'5 · Cikkek'),
 ('A8-Gepek.dc.html','gepek','Izomtérkép – Gépek',5250,'6 · Gépek'),
 ('A9-Utmutato.dc.html','utmutato','Izomtérkép – Útmutató',3650,'7 · Útmutató')]
if __name__ == '__main__':
    for f, s, t, h, _ in SCREENS:
        out = build(s, t, h); open('/home/claude/izom/project/' + f, 'w').write(out); print(f, len(out))
    json.dump([[f, h, bt] for f, s, t, h, bt in SCREENS], open('/home/claude/izom/app/screens.json', 'w'), ensure_ascii=False)
