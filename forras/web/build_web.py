import json, re, os, shutil, sys, copy, hashlib
sys.path.insert(0, '/home/claude/izom/app')
import data as d
from PIL import Image, ImageDraw, ImageFont
R = '/home/claude/izom'; OUT = R + '/site'
if os.path.exists(OUT): shutil.rmtree(OUT)
os.makedirs(OUT + '/img')
# blob id -> local file
bmap = {}
for k, v in list(d.IDS.items()) + list(d.IDS2.items()):
    f = R + '/up/' + k + '.jpg'
    if os.path.exists(f): bmap[v] = f
for ex, v in d.ANIM.items():
    f = R + '/up/an_' + ex + '.webp'
    if os.path.exists(f): bmap[v] = f
def url(m):
    bid = m.group(1)
    if bid not in bmap: print('HIÁNYZÓ KÉP', bid); return m.group(0)
    src = bmap[bid]; name = os.path.basename(src)
    dst = OUT + '/img/' + name
    if not os.path.exists(dst):
        if src.endswith('.jpg'):
            im = Image.open(src); im.thumbnail((1600, 1600)); im.save(dst, quality=80, optimize=True, progressive=True)
        else: shutil.copy(src, dst)
    return 'img/' + name
BL = re.compile(r'/_blob/([0-9a-f]{32})')
# data a nyilvános változathoz
D = copy.deepcopy(d.DATA)
D['gyms'].pop('minta', None)
for e in D['eq'].values():
    if 'maker' in e: e['maker'] = 'Az ülést úgy állítsd be, hogy a térded ne nyúljon túl a lábfejeden. Edzés előtt nézd meg, hogy a rögzítőcsap a helyén van-e.'
dj = BL.sub(url, json.dumps(D, ensure_ascii=False))
logic = open(R + '/app/logic.js').read().replace('__DATA__', 'window.__DATA')
logic = logic.replace("__START__", "edzes")
logic = logic.replace("gymRegSend: set({ gymReg: 3 }),",
  "gymRegSend: () => { const n = this.state.gymRegName || '', w = this.state.gymRegWeb || ''; window.location.href = 'mailto:info@ori.hu?subject=' + encodeURIComponent('Terem csatlakozás: ' + n) + '&body=' + encodeURIComponent('Terem neve: ' + n + '\\nHonlap: ' + w + '\\n\\nA gépek és eszközök fotóit csatoljátok ehhez a levélhez.'); this.setState({ gymReg: 2 }); },")
assert 'window.location.href' in logic
html = open(R + '/project/Main.dc.html').read()
helmet = html[html.index('<helmet>') + 8:html.index('</helmet>')]
body = html[html.index('</helmet>') + 9:html.index('</x-dc>')]
for a, b in [('[CÉGNÉV]', 'kondiedzo.hu'), ('[SZERZŐ NEVE]', 'Kondiedző szerkesztőség'), ('[GYÁRTÓ NEVE]', 'gyártói leírás')]:
    body = body.replace(a, b)
left = re.findall(r'\[[A-ZÁÉÍÓÖŐÚÜŰ][A-ZÁÉÍÓÖŐÚÜŰ ]+\]', body + dj)
print('maradt helykitöltő:', set(left))
body = body.replace('<p style="margin:0">Általános edzési javaslat, nem orvosi tanács.</p>', '<p style="margin:0">Általános edzési javaslat, nem orvosi tanács. <a href="adatvedelem.html">Adatkezelés</a></p>')
body = BL.sub(url, body); helmet = BL.sub(url, helmet)
open(OUT + '/data.js', 'w').write('window.__DATA = ' + dj + ';\n')
open(OUT + '/logic.js', 'w').write(logic + '\nwindow.Component = Component;\n')
shutil.copy(R + '/web/runtime.js', OUT + '/runtime.js')
V = hashlib.md5((dj + logic + body).encode()).hexdigest()[:8]
INSTALL = open(R + '/web/install.html').read()
page = f'''<!doctype html>
<html lang="hu">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Kondiedző – edzésterv a terem gépeiből</title>
<meta name="description" content="Jelöld be, mit edzenél, és megkapod a gyakorlatokat a terem gépeivel: hányszor, mennyi pihenővel, képpel.">
<meta name="theme-color" content="#0E0D0C">
<link rel="manifest" href="manifest.webmanifest">
<link rel="icon" href="icons/icon-192.png">
<link rel="apple-touch-icon" href="icons/icon-192.png">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="Kondiedző">
<meta name="mobile-web-app-capable" content="yes">
{helmet}
<style>#app:empty::before{{content:"Betöltés…";display:block;padding:40px;font-family:sans-serif}}</style>
</head>
<body>
<div id="app"></div>
<template id="tpl">{body}</template>
{INSTALL}
<noscript>A Kondiedző működéséhez engedélyezd a JavaScriptet.</noscript>
<script src="data.js?v={V}"></script>
<script src="runtime.js?v={V}"></script>
<script src="logic.js?v={V}"></script>
</body>
</html>
'''
open(OUT + '/index.html', 'w').write(page)
# ikonok
os.makedirs(OUT + '/icons')
def icon(sz, pad):
    im = Image.new('RGB', (sz, sz), '#0E0D0C'); dr = ImageDraw.Draw(im)
    f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', int(sz * (0.62 - pad)))
    dr.text((sz / 2, sz * 0.47), 'K', font=f, fill='#F3EFE8', anchor='mm')
    w = sz * (0.34 - pad / 2); dr.rectangle([sz / 2 - w / 2, sz * (0.74 - pad / 3), sz / 2 + w / 2, sz * (0.78 - pad / 3)], fill='#C4532D')
    return im
for sz in (192, 512): icon(sz, 0).save(OUT + f'/icons/icon-{sz}.png')
icon(512, 0.16).save(OUT + '/icons/maskable-512.png')
man = {'name': 'Kondiedző', 'short_name': 'Kondiedző', 'description': 'Edzésterv a terem gépeiből, izomcsoport szerint.', 'lang': 'hu',
       'start_url': '/#edzes', 'scope': '/', 'display': 'standalone', 'background_color': '#F3EFE8', 'theme_color': '#0E0D0C',
       'icons': [{'src': 'icons/icon-192.png', 'sizes': '192x192', 'type': 'image/png'}, {'src': 'icons/icon-512.png', 'sizes': '512x512', 'type': 'image/png'},
                 {'src': 'icons/maskable-512.png', 'sizes': '512x512', 'type': 'image/png', 'purpose': 'maskable'}]}
open(OUT + '/manifest.webmanifest', 'w').write(json.dumps(man, ensure_ascii=False, indent=1))
files = ['./', 'index.html', 'data.js?v=' + V, 'runtime.js?v=' + V, 'logic.js?v=' + V, 'manifest.webmanifest'] + ['img/' + f for f in sorted(os.listdir(OUT + '/img'))]
sw = f'''const C = 'kondiedzo-{V}';
const PRE = {json.dumps(files)};
self.addEventListener('install', e => {{ e.waitUntil(caches.open(C).then(c => c.addAll(PRE)).then(() => self.skipWaiting())); }});
self.addEventListener('activate', e => {{ e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== C).map(k => caches.delete(k)))).then(() => self.clients.claim())); }});
self.addEventListener('fetch', e => {{
  if (e.request.method !== 'GET') return;
  if (e.request.mode === 'navigate') {{ e.respondWith(fetch(e.request).catch(() => caches.match('index.html'))); return; }}
  e.respondWith(caches.match(e.request).then(r => r || fetch(e.request).then(res => {{ const cp = res.clone(); if (res.ok && new URL(e.request.url).origin === location.origin) caches.open(C).then(c => c.put(e.request, cp)); return res; }})));
}});
'''
open(OUT + '/sw.js', 'w').write(sw)
shutil.copy(R + '/web/adatvedelem.html', OUT + '/adatvedelem.html')
open(OUT + '/CNAME', 'w').write('kondiedzo.hu\n')
open(OUT + '/.nojekyll', 'w').write('')
os.makedirs(OUT + '/.well-known', exist_ok=True)
if os.path.exists(R + '/web/assetlinks.json'): shutil.copy(R + '/web/assetlinks.json', OUT + '/.well-known/assetlinks.json')
print('kész', V, sum(os.path.getsize(os.path.join(a, f)) for a, _, fs in os.walk(OUT) for f in fs) // 1024, 'KB')
