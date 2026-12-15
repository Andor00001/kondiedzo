const C = 'kondiedzo-5e96a1c7';
const PRE = ["./", "index.html", "data.js?v=5e96a1c7", "runtime.js?v=5e96a1c7", "logic.js?v=5e96a1c7", "manifest.webmanifest", "img/an_comb1.webp", "img/an_far1.webp", "img/an_far2.webp", "img/an_has2.webp", "img/an_hat1.webp", "img/an_hat2.webp", "img/an_mell1.webp", "img/an_mell2.webp", "img/bodyb.jpg", "img/bodyf.jpg", "img/csipotolo.jpg", "img/evezo.jpg", "img/f_back.jpg", "img/f_front.jpg", "img/f_telt.jpg", "img/f_vekony.jpg", "img/food1.jpg", "img/food2.jpg", "img/food3.jpg", "img/foto.jpg", "img/futopad.jpg", "img/gumi.jpg", "img/gym1.jpg", "img/hands.jpg", "img/hasgep.jpg", "img/hero.jpg", "img/hip.jpg", "img/hiper.jpg", "img/kabel.jpg", "img/kerekpar.jpg", "img/kettlebell.jpg", "img/labda.jpg", "img/labhajlito.jpg", "img/labnyujto.jpg", "img/labtolo.jpg", "img/lehuzo.jpg", "img/m_telt.jpg", "img/m_vekony.jpg", "img/mellgep.jpg", "img/pillango.jpg", "img/pin.jpg", "img/row.jpg", "img/sulyzo.jpg", "img/tape.jpg", "img/trainer.jpg", "img/vadligep.jpg", "img/vallgep.jpg"];
self.addEventListener('install', e => { e.waitUntil(caches.open(C).then(c => c.addAll(PRE)).then(() => self.skipWaiting())); });
self.addEventListener('activate', e => { e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== C).map(k => caches.delete(k)))).then(() => self.clients.claim())); });
self.addEventListener('fetch', e => {
  if (e.request.method !== 'GET') return;
  if (e.request.mode === 'navigate') { e.respondWith(fetch(e.request).catch(() => caches.match('index.html'))); return; }
  e.respondWith(caches.match(e.request).then(r => r || fetch(e.request).then(res => { const cp = res.clone(); if (res.ok && new URL(e.request.url).origin === location.origin) caches.open(C).then(c => c.put(e.request, cp)); return res; })));
});
