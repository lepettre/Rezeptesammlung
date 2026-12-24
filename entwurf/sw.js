/* Rezeptesammlung – Offline-Cache. Bei Änderungen an index.html VERSION erhöhen. */
const VERSION = 'v111';
const SHELL = 'rk-entwurf-' + VERSION;
const OCR = 'rk-ocr-v4';
const IMG = 'rk-img-v1';
const IMG_MAX = 300;
const SHELL_FILES = [
  './', 'index.html', 'manifest.webmanifest',
  '../fonts/ArchivoBlack-Regular.woff2', '../fonts/Archivo-var.woff2', '../fonts/SpaceMono-Regular.woff2', '../fonts/SpaceMono-Bold.woff2',
  '../fonts/Nunito-latin-700.woff2', '../fonts/Nunito-latinext-700.woff2', '../fonts/Nunito-latin-800.woff2', '../fonts/Nunito-latinext-800.woff2',
  '../fonts/Geist.woff2', '../fonts/Inter.woff2', '../fonts/Fraunces.woff2',
  '../icons/apple-touch-icon.png', '../icons/icon-192.png', '../icons/icon-512.png', '../icons/icon-maskable-512.png', '../icons/favicon-32.png'
];
/* Installation: alles direkt am Netz vorbei in den Cache (cache:'reload'), damit nie eine veraltete Kopie der Seite zurückbleibt */
self.addEventListener('install', e => {
  e.waitUntil(caches.open(SHELL)
    .then(c => c.addAll(SHELL_FILES.map(u => new Request(u, { cache: 'reload' }))))
    .then(() => self.skipWaiting()));
});
/* Die jetzige App fängt beim ersten Aufruf auch diese Adresse ab und merkt sich dabei die falsche Seite: ihre eigene Seite zurücklegen */
async function heilen() {
  try {
    const u = new URL('../index.html', self.registration.scope).href, krank = [];
    for (const k of await caches.keys()) if (k.startsWith('rk-shell-')) { const c = await caches.open(k), h = await c.match(u); if (h && (await h.text()).includes('rezeptkasten-entwurf')) krank.push(c); }
    if (!krank.length) return;
    const res = await fetch(u, { cache: 'reload' });
    if (!res.ok) return;
    const t = await res.text();
    for (const c of krank) await c.put(u, new Response(t, { headers: { 'content-type': 'text/html; charset=utf-8' } }));
  } catch (err) { /* ohne Netz: die Seite selbst holt es beim nächsten Start nach */ }
}
/* Der Entwurf antwortet auf die Nachfrage, die jetzige App nicht */
const istEntwurf = c => new Promise(r => { const m = new MessageChannel(); m.port1.onmessage = () => r(true); setTimeout(() => r(false), 800); c.postMessage('entwurf', [m.port2]); });
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys()
    .then(keys => Promise.all(keys.filter(k => k.startsWith('rk-entwurf-') && k !== SHELL).map(k => caches.delete(k))))
    .then(() => self.clients.claim())
    .then(heilen)
    // Fenster, in denen unter dieser Adresse noch die jetzige App steht, neu laden (nicht darauf warten: das Laden beginnt erst nach dem Aktivieren)
    .then(() => self.clients.matchAll({ type: 'window' }))
    .then(async cs => { for (const c of cs) if (/\/entwurf\//.test(new URL(c.url).pathname) && !(await istEntwurf(c))) c.navigate(c.url).catch(() => {}); }));
});
/* Fotos von Unsplash (Bildadresse wird im Rezept gespeichert): beim ersten Anzeigen merken, danach auch ohne Netz */
async function bild(req) {
  const c = await caches.open(IMG);
  const hit = await c.match(req.url);
  if (hit) return hit;
  try {
    const res = await fetch(req.url, { mode: 'cors', credentials: 'omit' });
    if (res.ok) {
      await c.put(req.url, res.clone());
      const keys = await c.keys();
      if (keys.length > IMG_MAX) await Promise.all(keys.slice(0, keys.length - IMG_MAX).map(k => c.delete(k)));
    }
    return res;
  } catch (err) {
    return fetch(req);
  }
}
self.addEventListener('fetch', e => {
  const req = e.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);
  if (url.origin !== location.origin) {
    if (req.destination === 'image' && /(^|\.)unsplash\.com$/.test(url.hostname)) e.respondWith(bild(req));
    return;
  }
  // Texterkennung und PDF: beim ersten Gebrauch laden, danach dauerhaft offline
  if (url.pathname.includes('/ocr/') || url.pathname.includes('/pdf/')) {
    e.respondWith(caches.open(OCR).then(async c => {
      const hit = await c.match(req);
      if (hit) return hit;
      const res = await fetch(req);
      if (res.ok) c.put(req, res.clone());
      return res;
    }));
    return;
  }
  // App-Seite: sofort aus dem Cache (startet auch im Flugmodus ohne Warten), im Hintergrund still erneuern
  if (req.mode === 'navigate') {
    e.waitUntil(heilen());
    e.respondWith((async () => {
      const c = await caches.open(SHELL);
      const hit = await c.match('index.html');
      const neu = fetch(req).then(res => { if (res && res.ok) c.put('index.html', res.clone()); return res; }).catch(() => null);
      if (hit) { e.waitUntil(neu); return hit; }
      return (await neu) || Response.error();
    })());
    return;
  }
  e.respondWith(caches.match(req).then(hit => hit || fetch(req)));
});
