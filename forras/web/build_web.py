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
    return 'img/' + name + '?v=' + hashlib.md5(open(dst, 'rb').read()).hexdigest()[:8]
BL = re.compile(r'/_blob/([0-9a-f]{32})')
# data a nyilvános változathoz
D = copy.deepcopy(d.DATA)
D['gyms'].pop('minta', None)
for e in D['eq'].values():
    if 'maker' in e: e['maker'] = 'Az ülést úgy állítsd be, hogy a térded ne nyúljon túl a lábfejeden. Edzés előtt nézd meg, hogy a rögzítőcsap a helyén van-e.'
dj = BL.sub(url, json.dumps(D, ensure_ascii=False))
import subprocess
subprocess.run(['python3', R + '/web/patch_logic.py'], check=True); subprocess.run(['python3', R + '/web/patch_body.py'], check=True)
logic = open(R + '/web/logic.js').read()
html = open(R + '/project/Main.dc.html').read()
helmet = html[html.index('<helmet>') + 8:html.index('</helmet>')]
helmet = helmet.replace('</style>', open(R + '/web/site.css').read() + '</style>')
body = open(R + '/web/body.html').read()
left = re.findall(r'\[[A-ZÁÉÍÓÖŐÚÜŰ][A-ZÁÉÍÓÖŐÚÜŰ ]+\]', body + dj)
print('maradt helykitöltő:', set(left))
for k in d.LOCAL_IMGS:
    im = Image.open(R + '/up/' + k + '.jpg'); im.thumbnail((1280, 1280)); im.save(OUT + '/img/' + k + '.jpg', quality=78, optimize=True, progressive=True)
body = BL.sub(url, body); helmet = BL.sub(url, helmet)
open(OUT + '/data.js', 'w').write('window.__DATA = ' + dj + ';\n')
open(OUT + '/logic.js', 'w').write(logic)
shutil.copy(R + '/web/backend.js', OUT + '/backend.js'); shutil.copy(R + '/web/vendor/supabase.js', OUT + '/supabase.js')
CFG = json.load(open(R + '/web/backend/config.json')) if os.path.exists(R + '/web/backend/config.json') else None
open(OUT + '/config.js', 'w').write('window.__KB_CFG = ' + json.dumps(CFG) + ';\n')
shutil.copy(R + '/web/sub.js', OUT + '/sub.js'); shutil.copy(R + '/web/elofizetes.html', OUT + '/elofizetes.html'); shutil.copy(R + '/web/runtime.js', OUT + '/runtime.js'); shutil.copy(R + '/web/timer.js', OUT + '/timer.js'); shutil.copy(R + '/web/coach.js', OUT + '/coach.js')
V = hashlib.md5((dj + logic + body + open(R + '/web/backend.js').read() + open(R + '/web/sub.js').read() + open(R + '/web/runtime.js').read() + open(R + '/web/timer.js').read() + open(R + '/web/coach.js').read() + json.dumps(CFG) + str(sorted((f, os.path.getsize(OUT + '/img/' + f)) for f in os.listdir(OUT + '/img')))).encode()).hexdigest()[:8]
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
<script src="supabase.js?v=2"></script>
<script src="config.js?v={V}"></script>
<script src="backend.js?v={V}"></script>
<script src="sub.js?v={V}"></script>
<script src="timer.js?v={V}"></script>
<script src="coach.js?v={V}"></script>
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
files = ['./', 'index.html', 'data.js?v=' + V, 'supabase.js?v=2', 'config.js?v=' + V, 'backend.js?v=' + V, 'sub.js?v=' + V, 'timer.js?v=' + V, 'coach.js?v=' + V, 'runtime.js?v=' + V, 'logic.js?v=' + V, 'manifest.webmanifest'] + ['img/' + f + ('?v=' + hashlib.md5(open(OUT + '/img/' + f, 'rb').read()).hexdigest()[:8] if ('img/' + f + '?v=') in (dj + body + helmet) else '') for f in sorted(os.listdir(OUT + '/img')) if re.match(r'(hero|bodyf|bodyb|f_|m_|gym1)', f)]  # a többi kép első megnézéskor kerül a tárba
sw = f'''const C = 'kondiedzo-{V}';
const PRE = {json.dumps(files)};
self.addEventListener('install', e => {{ e.waitUntil(caches.open(C).then(c => c.addAll(PRE.map(u => new Request(u, {{ cache: 'reload' }})))).then(() => self.skipWaiting())); }});
self.addEventListener('activate', e => {{ e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== C).map(k => caches.delete(k)))).then(() => self.clients.claim())); }});
self.addEventListener('fetch', e => {{
  if (e.request.method !== 'GET') return;
  if (new URL(e.request.url).origin !== location.origin) return;
  if (e.request.mode === 'navigate') {{ e.respondWith(fetch(e.request).catch(() => caches.match('index.html'))); return; }}
  e.respondWith(caches.match(e.request).then(r => r || fetch(e.request).then(res => {{ const cp = res.clone(); if (res.ok && new URL(e.request.url).origin === location.origin) caches.open(C).then(c => c.put(e.request, cp)); return res; }})));
}});
self.addEventListener('push', e => {{ let d = {{}}; try {{ d = e.data ? e.data.json() : {{}}; }} catch (x) {{ d = {{ body: e.data ? e.data.text() : '' }}; }}
  e.waitUntil(self.registration.showNotification(d.title || 'Kondiedző', {{ body: d.body || 'Ma edzésnap van.', icon: 'icons/icon-192.png', badge: 'icons/icon-192.png', lang: 'hu', tag: 'kondiedzo-nap', data: {{ url: d.url || '/#edzes' }} }})); }});
self.addEventListener('notificationclick', e => {{ e.notification.close(); const u = new URL((e.notification.data && e.notification.data.url) || '/#edzes', self.location.origin).href;
  e.waitUntil(self.clients.matchAll({{ type: 'window', includeUncontrolled: true }}).then(cs => {{ for (const c of cs) {{ if (c.url.indexOf(self.location.origin) === 0 && 'focus' in c) {{ c.navigate(u); return c.focus(); }} }} return self.clients.openWindow(u); }})); }});
'''
open(OUT + '/sw.js', 'w').write(sw)
shutil.copy(R + '/web/adatvedelem.html', OUT + '/adatvedelem.html')
open(OUT + '/CNAME', 'w').write('kondiedzo.hu\n')
open(OUT + '/.nojekyll', 'w').write('')
os.makedirs(OUT + '/.well-known', exist_ok=True)
if os.path.exists(R + '/web/assetlinks.json'): shutil.copy(R + '/web/assetlinks.json', OUT + '/.well-known/assetlinks.json')
subprocess.run(['python3', R + '/web/seo_pages.py', OUT], check=True)  # aloldalak, sitemap, robots, llms.txt, SEO-fejléc
print('kész', V, sum(os.path.getsize(os.path.join(a, f)) for a, _, fs in os.walk(OUT) for f in fs) // 1024, 'KB')
