const CACHE = 'sanplay-v13';
const CORE = ['./', './index.html', './manifest.webmanifest', './icon.svg'];

self.addEventListener('install', e => {
  self.skipWaiting();
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(CORE)).catch(() => {}));
});

self.addEventListener('activate', e => {
  e.waitUntil(
    caches.keys()
      .then(ks => Promise.all(ks.filter(k => k !== CACHE).map(k => caches.delete(k))))
      .then(() => self.clients.claim())
  );
});

self.addEventListener('fetch', e => {
  const req = e.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);
  if (url.origin !== location.origin) return;
  // Stale-while-revalidate for data.json & icons: instant 0ms launch, background refresh
  if (url.pathname.endsWith('/data.json') || /\.(png|svg|webmanifest)$/.test(url.pathname)) {
    const isData = url.pathname.endsWith('/data.json');
    e.respondWith(
      caches.open(CACHE).then(c => c.match(req, isData ? {ignoreSearch: true} : undefined).then(hit => {
        const net = fetch(req).then(res => { if (res.ok) c.put(isData ? './data.json' : req, res.clone()); return res; }).catch(() => hit);
        return hit || net;
      }))
    );
    return;
  }
  e.respondWith(
    fetch(req).then(res => {
      if (res.ok) { const copy = res.clone(); caches.open(CACHE).then(c => c.put(req, copy)); }
      return res;
    }).catch(() => caches.match(req).then(r => r || (req.mode === 'navigate' ? caches.match('./index.html') : undefined)))
  );
});
