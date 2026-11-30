// Pagewick offline support.
// Online: every navigation goes to the network untouched, so real status codes (200 / 404) pass through as-is.
// Offline: known pages come from the cache; anything else gets the cached 404 page, still with status 404.
const CACHE = 'pagewick-v1';
const SHELL = ['/', '/404.html', '/town.css', '/favicon.svg', '/about/', '/projects/', '/contact/'];

self.addEventListener('install', event => {
  event.waitUntil(caches.open(CACHE).then(cache => cache.addAll(SHELL)));
  self.skipWaiting();
});

self.addEventListener('activate', event => {
  event.waitUntil(
    caches.keys()
      .then(keys => Promise.all(keys.filter(k => k !== CACHE).map(k => caches.delete(k))))
      .then(() => self.clients.claim())
  );
});

self.addEventListener('fetch', event => {
  if (event.request.mode !== 'navigate') return;
  event.respondWith(fetch(event.request).catch(async () => {
    const cache = await caches.open(CACHE);
    const known = await cache.match(event.request, { ignoreSearch: true });
    if (known) return known;
    const page = await cache.match('/404.html');
    return new Response(await page.blob(), { status: 404, statusText: 'Not Found', headers: { 'Content-Type': 'text/html; charset=utf-8' } });
  }));
});
