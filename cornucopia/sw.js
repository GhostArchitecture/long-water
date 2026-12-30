/* Keeps Sonic Cornucopia working offline. It shares an address with Striddent, so it only ever touches its own caches. */
const MINE = 'cornucopia-', CACHE = MINE + 'v10';
/* the hand tracker, put here by cam/play.js the first time someone turns the camera on. It outlives updates to the page */
const HANDS = MINE + 'hands-1';
const FILES = ['./', 'ear.js', 'manifest.webmanifest', 'icon.png', 'icon-192.png', 'cam/play.js?v=16', 'cam/read.js?v=16', 'cam/baton.js?v=16', 'cam/strike.js?v=16', 'cam/learn.js?v=16', 'fonts/grenze-gotisch-latin-600-normal.woff2', 'fonts/alegreya-sans-latin-500-normal.woff2', 'fonts/alegreya-sans-latin-700-normal.woff2', 'fonts/alegreya-latin-400-normal.woff2', 'fonts/fraunces-latin-600-normal.woff2'];
self.addEventListener('install', e => e.waitUntil(caches.open(CACHE).then(c => c.addAll(FILES)).then(() => self.skipWaiting())));
self.addEventListener('activate', e => e.waitUntil(caches.keys().then(k => Promise.all(k.filter(n => n.startsWith(MINE) && n !== CACHE && n !== HANDS).map(n => caches.delete(n)))).then(() => self.clients.claim())));
self.addEventListener('fetch', e => {
  const r = e.request;
  if (r.method !== 'GET' || !r.url.startsWith(self.registration.scope)) return;
  if (r.mode === 'navigate') {
    /* The newest page when there is a connection, the saved one when there is not */
    e.respondWith(fetch(r).then(a => { if (a.ok) { const c = a.clone(); e.waitUntil(caches.open(CACHE).then(k => k.put('./', c))) } return a }).catch(() => caches.open(CACHE).then(k => k.match('./'))));
    return;
  }
  e.respondWith(caches.open(CACHE).then(k => k.match(r)).then(a => a || fetch(r)));
});
