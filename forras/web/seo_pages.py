# Keresőbarát aloldalak, sitemap, robots, llms.txt és a főoldal SEO-fejléce.
# Használat: python3 seo_pages.py [kimeneti mappa]   (alapból: ../../docs)
# Újrafuttatható: a főoldalon a <!--SEO:...--> jelölők közti részt cseréli.
import json, os, re, sys, html, unicodedata, datetime

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..', '..', 'docs'))
SITE = 'https://kondiedzo.hu'
TODAY = datetime.date.today().isoformat()
ORG = {'@type': 'Organization', 'name': 'Országos Rendezvényiroda Zrt.', 'email': 'info@ori.hu', 'address': {'@type': 'PostalAddress', 'addressLocality': 'Budaörs', 'addressCountry': 'HU'}}

raw = open(os.path.join(OUT, 'data.js'), encoding='utf8').read()
D = json.loads(raw[raw.index('=') + 1:].strip().rstrip(';'))
E = lambda t: html.escape(str(t), quote=True)

def slug(t):
    t = unicodedata.normalize('NFKD', t.lower()).encode('ascii', 'ignore').decode()
    return re.sub(r'[^a-z0-9]+', '-', t).strip('-')

def img(u):  # "img/x.jpg?v=.." -> "/img/x.jpg?v=.."
    return '/' + u.lstrip('/') if u else ''

MN = dict(D['muscles'])
EQ = D['eq']
EX = D['ex']
DOSE = D['dose']
GOALN = {'izom': 'izomépítéshez', 'fogy': 'fogyáshoz', 'ero': 'erőfejlesztéshez', 'forma': 'formában maradáshoz'}
CAU = {}
for c in D['caution']:
    for x in c['ex']: CAU.setdefault(x, []).append(c)

# egyedi slugok a gyakorlatoknak
seen = {}
for x in EX:
    s = slug(x['n'])
    if s in seen: s = s + '-' + slug(EQ[x['eq']]['n'])
    seen[s] = 1; x['_s'] = s
MSLUG = {k: slug(n) for k, n in D['muscles']}

CSS = '''*{box-sizing:border-box}body{margin:0;background:#F3EFE8;color:#151311;font:18px/1.6 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}
a{color:#9C3F20}img{max-width:100%;height:auto;display:block}
.top{background:#0E0D0C;color:#ECE7DE}.top div{max-width:960px;margin:0 auto;padding:14px 24px;display:flex;gap:18px;align-items:center;flex-wrap:wrap}
.top a{color:#ECE7DE;text-decoration:none;font-weight:700;letter-spacing:.06em;text-transform:uppercase;font-size:14px}.top a.logo{font-size:18px;margin-right:auto}
main{max-width:960px;margin:0 auto;padding:28px 24px 64px}
.crumb{font-size:14px;color:#5F5850;margin:0 0 14px}.crumb a{color:#5F5850}
h1{font-size:clamp(32px,5vw,52px);line-height:1.02;margin:0 0 14px;text-transform:uppercase;letter-spacing:-.01em;font-weight:900}
h2{font-size:24px;line-height:1.15;margin:36px 0 10px;text-transform:uppercase;font-weight:800}
.lead{font-size:20px;color:#3B3530;margin:0 0 22px;max-width:60ch}
.hero{width:100%;aspect-ratio:16/10;object-fit:cover;margin:0 0 24px;background:#ddd}
.tags{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 18px;padding:0;list-style:none}.tags li a,.tags li span{display:inline-block;padding:6px 12px;border:1.5px solid #151311;text-decoration:none;color:#151311;font-size:15px}
ol.steps li{margin:0 0 10px}
table{border-collapse:collapse;width:100%;max-width:640px;font-size:16px}td,th{border-bottom:1px solid #CFC8BD;padding:10px 8px;text-align:left}
.note{padding:14px 16px;border:1.5px solid #151311;background:#FBF8F3;margin:18px 0}
.cta{display:inline-block;margin:26px 0 0;padding:16px 26px;background:#C4532D;color:#fff;text-decoration:none;font-weight:800;letter-spacing:.08em;text-transform:uppercase;font-size:15px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:18px;margin:12px 0 0;padding:0;list-style:none}
.grid a{display:block;text-decoration:none;color:#151311;background:#FBF8F3;height:100%}.grid img{aspect-ratio:4/3;object-fit:cover;width:100%}.grid span{display:block;padding:10px 12px 14px;font-weight:700;line-height:1.3}.grid small{display:block;font-weight:400;color:#5F5850;margin-top:4px}
footer{background:#0E0D0C;color:#CFC8BD;font-size:15px}footer div{max-width:960px;margin:0 auto;padding:24px}footer a{color:#ECE7DE}'''

NAV = '<header class="top"><div><a class="logo" href="/">Kondiedző</a><a href="/gyakorlatok/">Gyakorlatok</a><a href="/izomcsoport/">Izomcsoportok</a><a href="/cikkek/">Cikkek</a><a href="/#edzes">Edzéstervem</a></div></header>'
FOOT = '<footer><div>Kondiedző · kondiedzo.hu · Általános edzési javaslat, nem orvosi tanács. Panasz, betegség vagy 60 év felett új edzésprogram előtt beszélj orvossal. · <a href="/adatvedelem.html">Adatkezelés</a></div></footer>'

def page(path, title, desc, body, og_img='/img/hero.jpg', ld=None):
    url = SITE + path
    lds = ''.join('<script type="application/ld+json">' + json.dumps(x, ensure_ascii=False) + '</script>' for x in (ld or []))
    doc = f'''<!doctype html>
<html lang="hu">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="article"><meta property="og:locale" content="hu_HU"><meta property="og:site_name" content="Kondiedző">
<meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{SITE + og_img.split('?')[0]}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0E0D0C">
<link rel="icon" href="/icons/icon-192.png"><link rel="manifest" href="/manifest.webmanifest">
<style>{CSS}</style>
{lds}
</head>
<body>
{NAV}
<main>
{body}
</main>
{FOOT}
</body>
</html>
'''
    fp = os.path.join(OUT, path.lstrip('/'))
    if fp.endswith('/'): fp += 'index.html'
    os.makedirs(os.path.dirname(fp), exist_ok=True)
    open(fp, 'w', encoding='utf8').write(doc)
    return url

def crumbs(items):
    h = '<p class="crumb">' + ' › '.join(f'<a href="{u}">{E(n)}</a>' if u else E(n) for n, u in items) + '</p>'
    ld = {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': n, **({'item': SITE + u} if u else {})} for i, (n, u) in enumerate(items)]}
    return h, ld

def doseRows(x):
    if x.get('reps'):
        return '<p>Ajánlott adag: <strong>' + E(x['reps']) + '</strong> sorozatonként, a célodhoz igazított sorozatszámmal és pihenővel. A Kondiedző az edzésre szánt időd alapján számolja ki.</p>'
    rows = ''.join(f'<tr><td>{E(GOALN[g].capitalize())}</td><td>{E(v["sets"])} × {E(v["reps"])}</td><td>{E(v["rest"])}</td></tr>' for g, v in DOSE.items())
    return '<table><thead><tr><th>Cél</th><th>Sorozat × ismétlés</th><th>Pihenő</th></tr></thead><tbody>' + rows + '</tbody></table>'

urls = [(SITE + '/', '1.0')]

# ---- gyakorlat-oldalak
for x in EX:
    e = EQ[x['eq']]; pri = MN.get(x['pri'], ''); sec = [MN[m] for m in x.get('sec', []) if m in MN]
    title = f"{x['n']} ({e['n']}) – így csináld helyesen | Kondiedző"
    desc = f"{x['n']} lépésről lépésre: {pri.lower()} edzés {e['n'].lower()} használatával" + (f", segít: {', '.join(s.lower() for s in sec)}" if sec else '') + '. Sorozat, ismétlés, pihenő, képpel.'
    ch, cld = crumbs([('Kondiedző', '/'), ('Gyakorlatok', '/gyakorlatok/'), (pri, '/izomcsoport/' + MSLUG[x['pri']] + '.html'), (x['n'], None)])
    steps = ''.join(f'<li>{E(t)}</li>' for t in x['how'])
    cau = ''.join(f'<p class="note"><strong>{E(c["n"])}panasz esetén:</strong> {E(c["t"])}</p>' for c in CAU.get(x['id'], []))
    same = [y for y in EX if y['pri'] == x['pri'] and y['id'] != x['id']][:6]
    rel = ''.join(f'<li><a href="/gyakorlatok/{y["_s"]}.html"><img src="{img(EQ[y["eq"]]["img"])}" alt="{E(EQ[y["eq"]]["n"])}" loading="lazy" width="400" height="300"><span>{E(y["n"])}<small>{E(EQ[y["eq"]]["n"])}</small></span></a></li>' for y in same)
    body = f'''{ch}
<h1>{E(x['n'])}</h1>
<p class="lead">{E(e['kind'])}: <strong>{E(e['n'])}</strong>. Fő izom: <strong>{E(pri)}</strong>{('. Segít: ' + E(', '.join(sec))) if sec else ''}.</p>
<img class="hero" src="{img(e['img'])}" alt="{E(e['n'])} a teremben – {E(x['n'])}" width="1200" height="750">
<ul class="tags"><li><a href="/izomcsoport/{MSLUG[x['pri']]}.html">{E(pri)}</a></li>{''.join(f'<li><a href="/izomcsoport/{MSLUG[m]}.html">{E(MN[m])}</a></li>' for m in x.get('sec', []) if m in MN)}</ul>
<h2>Hogyan csináld</h2>
<ol class="steps">{steps}</ol>
{cau}
<h2>Hányszor, mennyi pihenővel</h2>
{doseRows(x)}
<p>Az első két-három alkalommal olyan súllyal dolgozz, amellyel az utolsó ismétlés is szép formában megy. Ha minden sorozat könnyen megvan a felső ismétlésszámmal, a következő edzésen emelj egy fokozatot.</p>
<a class="cta" href="/#edzes">Kérem a saját edzéstervemet</a>
{('<h2>Hasonló gyakorlatok: ' + E(pri.lower()) + '</h2><ul class="grid">' + rel + '</ul>') if rel else ''}'''
    ld = [cld, {'@context': 'https://schema.org', '@type': 'HowTo', 'name': x['n'], 'description': desc, 'inLanguage': 'hu', 'image': SITE + img(e['img']).split('?')[0],
                'tool': [{'@type': 'HowToTool', 'name': e['n']}], 'step': [{'@type': 'HowToStep', 'position': i + 1, 'text': t} for i, t in enumerate(x['how'])]}]
    urls.append((page('/gyakorlatok/' + x['_s'] + '.html', title, desc, body, e['img'], ld), '0.6'))

# ---- izomcsoport-oldalak
for k, n in D['muscles']:
    lst = [x for x in EX if x['pri'] == k]; helps = [x for x in EX if k in x.get('sec', [])][:8]
    if not lst: continue
    eqs = sorted({EQ[x['eq']]['n'] for x in lst})
    title = f'{n} edzés gépen és eszközzel – {len(lst)} gyakorlat | Kondiedző'
    desc = f'{n} edzése a teremben: {len(lst)} gyakorlat ({", ".join(eqs[:4]).lower()}{"…" if len(eqs) > 4 else ""}), lépésenkénti leírással, sorozat- és ismétlésszámmal.'
    ch, cld = crumbs([('Kondiedző', '/'), ('Izomcsoportok', '/izomcsoport/'), (n, None)])
    card = lambda x: f'<li><a href="/gyakorlatok/{x["_s"]}.html"><img src="{img(EQ[x["eq"]]["img"])}" alt="{E(EQ[x["eq"]]["n"])}" loading="lazy" width="400" height="300"><span>{E(x["n"])}<small>{E(EQ[x["eq"]]["n"])}</small></span></a></li>'
    body = f'''{ch}
<h1>{E(n)}: gyakorlatok gépen és eszközzel</h1>
<p class="lead">{len(lst)} gyakorlat, amelyben ez a fő dolgozó izom: {E(n.lower())}. Mindegyiknél leírjuk, hogyan csináld, és hány sorozatot, ismétlést, mennyi pihenővel.</p>
<ul class="grid">{''.join(card(x) for x in lst)}</ul>
{('<h2>Ezekben is dolgozik</h2><ul class="grid">' + ''.join(card(x) for x in helps) + '</ul>') if helps else ''}
<h2>Mennyit edzd?</h2>
{doseRows({})}
<a class="cta" href="/#edzes">Összeállítom a heti tervemet</a>'''
    ld = [cld, {'@context': 'https://schema.org', '@type': 'ItemList', 'name': f'{n} gyakorlatok', 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'url': SITE + '/gyakorlatok/' + x['_s'] + '.html', 'name': x['n']} for i, x in enumerate(lst)]}]
    urls.append((page('/izomcsoport/' + MSLUG[k] + '.html', title, desc, body, EQ[lst[0]['eq']]['img'], ld), '0.7'))

# ---- gyűjtőoldalak
ch, cld = crumbs([('Kondiedző', '/'), ('Izomcsoportok', None)])
body = ch + '<h1>Izomcsoportok</h1><p class="lead">Válaszd ki, mit edzenél, és nézd meg, melyik gépen vagy eszközzel érdemes.</p><ul class="grid">' + ''.join(
    f'<li><a href="/izomcsoport/{MSLUG[k]}.html"><span>{E(n)}<small>{sum(1 for x in EX if x["pri"] == k)} gyakorlat</small></span></a></li>' for k, n in D['muscles'] if any(x['pri'] == k for x in EX)) + '</ul><a class="cta" href="/#edzes">Kérem a saját edzéstervemet</a>'
urls.append((page('/izomcsoport/', 'Izomcsoportok – melyik izmot milyen géppel edzd | Kondiedző', 'Mell, hát, váll, kar, has, comb, farizom, vádli és a többi: izomcsoportonként a legjobb gépek és gyakorlatok a teremben.', body, ld=[cld]), '0.8'))

ch, cld = crumbs([('Kondiedző', '/'), ('Gyakorlatok', None)])
groups = ''
for cat, ids in D.get('catalog', []):
    xs = [x for x in EX if x['eq'] in ids]
    if xs: groups += f'<h2>{E(cat)}</h2><ul class="grid">' + ''.join(f'<li><a href="/gyakorlatok/{x["_s"]}.html"><img src="{img(EQ[x["eq"]]["img"])}" alt="{E(EQ[x["eq"]]["n"])}" loading="lazy" width="400" height="300"><span>{E(x["n"])}<small>{E(EQ[x["eq"]]["n"])} · {E(MN.get(x["pri"], ""))}</small></span></a></li>' for x in xs) + '</ul>'
body = ch + f'<h1>Gyakorlatok gépenként</h1><p class="lead">{len(EX)} gyakorlat teremgépekre, kézi eszközökre és szabadtéri kondiparkra. Mindegyiknél: hogyan csináld, hányszor, mennyi pihenővel.</p>' + groups + '<a class="cta" href="/#edzes">Kérem a saját edzéstervemet</a>'
urls.append((page('/gyakorlatok/', 'Konditermi gyakorlatok gépenként – képpel, leírással | Kondiedző', f'{len(EX)} gyakorlat gépenként és eszközönként: mellgép, lehúzógép, lábtoló, kábelgép, súlyzó, kettlebell, kondipark. Helyes kivitelezés, sorozat, ismétlés, pihenő.', body, ld=[cld]), '0.8'))

# ---- cikkek
arts = []
for a in D['arts']:
    s = slug(a['t']); arts.append((a, s))
    ch, cld = crumbs([('Kondiedző', '/'), ('Cikkek', '/cikkek/'), (a['t'], None)])
    body = ch + f'<p class="crumb">{E(a["catN"])} · {E(a["min"])} olvasás</p><h1>{E(a["t"])}</h1><p class="lead">{E(a["lead"])}</p><img class="hero" src="{img(a["img"])}" alt="{E(a.get("alt", a["t"]))}" width="1200" height="750">' + ''.join(f'<p>{E(p)}</p>' for p in a['body']) + '<a class="cta" href="/#edzes">Kérem a saját edzéstervemet</a>'
    ld = [cld, {'@context': 'https://schema.org', '@type': 'Article', 'headline': a['t'], 'description': a['lead'], 'inLanguage': 'hu', 'image': SITE + img(a['img']).split('?')[0], 'publisher': ORG, 'author': {'@type': 'Organization', 'name': 'Kondiedző'}, 'mainEntityOfPage': SITE + '/cikkek/' + s + '.html'}]
    urls.append((page('/cikkek/' + s + '.html', a['t'] + ' | Kondiedző', a['lead'] + ' ' + a['body'][0][:110].rsplit(' ', 1)[0] + '…', body, a['img'], ld), '0.7'))
ch, cld = crumbs([('Kondiedző', '/'), ('Cikkek', None)])
body = ch + '<h1>Cikkek izomépítésről és fogyásról</h1><p class="lead">Rövid, érthető írások arról, ami a teremben tényleg számít.</p><ul class="grid">' + ''.join(
    f'<li><a href="/cikkek/{s}.html"><img src="{img(a["img"])}" alt="{E(a.get("alt", ""))}" loading="lazy" width="400" height="300"><span>{E(a["t"])}<small>{E(a["catN"])} · {E(a["min"])}</small></span></a></li>' for a, s in arts) + '</ul>'
urls.append((page('/cikkek/', 'Cikkek izomépítésről és fogyásról | Kondiedző', 'Mennyi fehérje kell, miért áll meg a mérleg, mit csinálj az első négy héten: rövid, érthető cikkek a teremről.', body, ld=[cld]), '0.7'))
urls.append((SITE + '/adatvedelem.html', '0.2'))

# ---- sitemap, robots, llms.txt, 404
open(os.path.join(OUT, 'sitemap.xml'), 'w', encoding='utf8').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(
    f'<url><loc>{u}</loc><lastmod>{TODAY}</lastmod><priority>{p}</priority></url>\n' for u, p in urls) + '</urlset>\n')
open(os.path.join(OUT, 'robots.txt'), 'w').write('User-agent: *\nAllow: /\n\nSitemap: ' + SITE + '/sitemap.xml\n')
open(os.path.join(OUT, 'llms.txt'), 'w', encoding='utf8').write(f'''# Kondiedző

> Magyar nyelvű edzéstervező webalkalmazás (kondiedzo.hu). A felhasználó bejelöli, mely izmait szeretné edzeni, megadja a célját (izomépítés, fogyás, erő, formában maradás), az edzés hosszát és heti gyakoriságát, és a Kondiedző az adott terem gépeiből összeállítja a gyakorlatokat sorozat-, ismétlés- és pihenőidővel, képpel. Telefonra telepíthető (Android, iPhone), belépés nélkül is működik.

Üzemeltető: Országos Rendezvényiroda Zrt., Budaörs (info@ori.hu). Az ajánlások általános edzési javaslatok, nem orvosi tanácsok.

## Fő oldalak
- [Edzéstervező alkalmazás]({SITE}/#edzes): izomcsoport-választás, napi és heti terv, pipálás, összefoglaló az edzőnek
- [Gyakorlatok gépenként]({SITE}/gyakorlatok/): {len(EX)} gyakorlat leírással
- [Izomcsoportok]({SITE}/izomcsoport/): melyik izmot melyik géppel
- [Cikkek]({SITE}/cikkek/)
- [Adatkezelés]({SITE}/adatvedelem.html)

## Ajánlott adagolás cél szerint
''' + ''.join(f'- {GOALN[g].capitalize()}: {v["sets"]} sorozat × {v["reps"]} ismétlés, {v["rest"]} pihenő\n' for g, v in DOSE.items()) + '\n## Izomcsoportok\n' + ''.join(
    f'- [{n}]({SITE}/izomcsoport/{MSLUG[k]}.html)\n' for k, n in D['muscles'] if any(x['pri'] == k for x in EX)) + '\n## Cikkek\n' + ''.join(f'- [{a["t"]}]({SITE}/cikkek/{s}.html): {a["lead"]}\n' for a, s in arts))
page('/404.html', 'Nincs ilyen oldal | Kondiedző', 'Ez az oldal nem található.', '<h1>Ez az oldal nincs meg</h1><p class="lead">Lehet, hogy elírás, vagy az oldal elköltözött.</p><a class="cta" href="/">Vissza a Kondiedzőhöz</a> <p><a href="/gyakorlatok/">Gyakorlatok</a> · <a href="/izomcsoport/">Izomcsoportok</a> · <a href="/cikkek/">Cikkek</a></p>')

# ---- főoldal: SEO-fejléc + kereshető alsó blokk
ip = os.path.join(OUT, 'index.html'); h = open(ip, encoding='utf8').read()
head = f'''<!--SEO:HEAD-->
<link rel="canonical" href="{SITE}/">
<meta property="og:type" content="website"><meta property="og:locale" content="hu_HU"><meta property="og:site_name" content="Kondiedző">
<meta property="og:title" content="Kondiedző – edzésterv a terem gépeiből"><meta property="og:description" content="Jelöld be, mit edzenél, és megkapod a gyakorlatokat a terem gépeivel: hányszor, mennyi pihenővel, képpel.">
<meta property="og:url" content="{SITE}/"><meta property="og:image" content="{SITE}/img/hero.jpg"><meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<script type="application/ld+json">{json.dumps({'@context': 'https://schema.org', '@graph': [
    {'@type': 'WebApplication', '@id': SITE + '/#app', 'name': 'Kondiedző', 'url': SITE + '/', 'inLanguage': 'hu', 'applicationCategory': 'HealthApplication', 'operatingSystem': 'Android, iOS, böngésző',
     'description': 'Edzéstervező alkalmazás: izomcsoport, cél és edzésidő alapján összeállítja a gyakorlatokat a konditerem gépeiből, sorozat-, ismétlés- és pihenőidővel.', 'publisher': ORG},
    {'@type': 'WebSite', '@id': SITE + '/#site', 'name': 'Kondiedző', 'url': SITE + '/', 'inLanguage': 'hu', 'publisher': ORG}]}, ensure_ascii=False)}</script>
<style>@media (min-width:761px) and (max-width:1500px){{nav[aria-label="Fő"] button{{padding:0 9px!important;letter-spacing:.04em!important}}}}
@media (max-width:600px){{#kd-inst-btn{{min-height:44px!important;padding:0 14px!important;font-size:12px!important}}}}
.kd-seo{{background:#0E0D0C;color:#CFC8BD;font:15px/1.6 system-ui,-apple-system,"Segoe UI",sans-serif;padding:8px 24px 96px}}.kd-seo>div{{max-width:1320px;margin:0 auto}}.kd-seo a{{color:#ECE7DE}}.kd-seo p{{margin:0 0 10px;max-width:80ch}}.kd-seo nav{{display:flex;flex-wrap:wrap;gap:6px 18px;margin:0 0 10px}}.kd-seo nav a{{font-weight:700;text-transform:uppercase;letter-spacing:.06em;font-size:13px}}</style>
<!--/SEO:HEAD-->'''
foot = f'''<!--SEO:FOOT-->
<section class="kd-seo" aria-label="Tudnivalók"><div>
<nav aria-label="Tudástár"><a href="/gyakorlatok/">Gyakorlatok gépenként</a><a href="/izomcsoport/">Izomcsoportok</a><a href="/cikkek/">Cikkek</a><a href="/adatvedelem.html">Adatkezelés</a></nav>
<p>A Kondiedző edzéstervet készít a konditerem gépeiből: jelöld be, mit edzenél, válaszd ki a célodat és az időt, és megkapod a gyakorlatokat sorozat-, ismétlés- és pihenőidővel, képpel. Belépés nélkül is működik, telefonra is telepíthető.</p>
</div></section>
<!--/SEO:FOOT-->'''
h = re.sub(r'<!--SEO:HEAD-->.*?<!--/SEO:HEAD-->\n?', '', h, flags=re.S); h = re.sub(r'<!--SEO:FOOT-->.*?<!--/SEO:FOOT-->\n?', '', h, flags=re.S)
h = h.replace('</head>', head + '\n</head>', 1)
h = h.replace('<template id="tpl">', foot + '\n<template id="tpl">', 1)
# JS nélküli olvasóknak (AI-keresők): rövid, valódi tartalom az #app-ban; a program betöltéskor lecseréli
pre = '<div id="app"><div style="padding:40px 24px;font-family:sans-serif;max-width:720px"><h1 style="margin:0 0 12px">Kondiedző – edzésterv a terem gépeiből</h1><p>Betöltés…</p></div></div>'
h = re.sub(r'<div id="app">.*?</div>(?=\n<!--SEO:FOOT-->)', pre, h, count=1, flags=re.S) if '<div id="app"></div>' not in h else h.replace('<div id="app"></div>', pre, 1)
open(ip, 'w', encoding='utf8').write(h)
print('SEO kész:', len(urls), 'URL a sitemapben')
