const C = 'kondiedzo-7cc1fdd4';
const PRE = ["./", "index.html", "data.js?v=7cc1fdd4", "supabase.js?v=2", "config.js?v=7cc1fdd4", "backend.js?v=7cc1fdd4", "sub.js?v=7cc1fdd4", "timer.js?v=7cc1fdd4", "coach.js?v=7cc1fdd4", "runtime.js?v=7cc1fdd4", "logic.js?v=7cc1fdd4", "manifest.webmanifest", "img/bodyb.jpg?v=8c3da448", "img/bodyf.jpg?v=5a91f20a", "img/f_back.jpg?v=c2af0ee0", "img/f_front.jpg?v=7f9c8a14", "img/f_telt.jpg?v=03e4377a", "img/f_vekony.jpg?v=f2e73142", "img/gym1.jpg?v=4c3ba4fb", "img/hero.jpg?v=25cd2ea9", "img/m_telt.jpg?v=efaa83c1", "img/m_vekony.jpg?v=1c509af3"];
self.addEventListener('install', e => { e.waitUntil(caches.open(C).then(c => c.addAll(PRE.map(u => new Request(u, { cache: 'reload' })))).then(() => self.skipWaiting())); });
self.addEventListener('activate', e => { e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== C).map(k => caches.delete(k)))).then(() => self.clients.claim())); });
self.addEventListener('fetch', e => {
  if (e.request.method !== 'GET') return;
  if (new URL(e.request.url).origin !== location.origin) return;
  if (e.request.mode === 'navigate') { e.respondWith(fetch(e.request).catch(() => caches.match('index.html'))); return; }
  e.respondWith(caches.match(e.request).then(r => r || fetch(e.request).then(res => { const cp = res.clone(); if (res.ok && new URL(e.request.url).origin === location.origin) caches.open(C).then(c => c.put(e.request, cp)); return res; })));
});
self.addEventListener('push', e => { let d = {}; try { d = e.data ? e.data.json() : {}; } catch (x) { d = { body: e.data ? e.data.text() : '' }; }
  e.waitUntil(self.registration.showNotification(d.title || 'Kondiedző', { body: d.body || 'Ma edzésnap van.', icon: 'icons/icon-192.png', badge: 'icons/icon-192.png', lang: 'hu', tag: 'kondiedzo-nap', data: { url: d.url || '/#edzes' } })); });
self.addEventListener('notificationclick', e => { e.notification.close(); const u = new URL((e.notification.data && e.notification.data.url) || '/#edzes', self.location.origin).href;
  e.waitUntil(self.clients.matchAll({ type: 'window', includeUncontrolled: true }).then(cs => { for (const c of cs) { if (c.url.indexOf(self.location.origin) === 0 && 'focus' in c) { c.navigate(u); return c.focus(); } } return self.clients.openWindow(u); })); });
