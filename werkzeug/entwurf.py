import re,sys,os
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/';D=sys.argv[1]+'/entwurf/';os.makedirs(D,exist_ok=True)
s=open(R+'index.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80]); s=s.replace(a,b)
HEAD="""<meta name="robots" content="noindex"><script>
/* Zweite Version: eigener Speicher neben der jetzigen App. Deren Daten werden nur gelesen, nie geändert. */
if(!/\\/entwurf\\//.test(location.pathname)){
  /* Diese Seite liegt im Zwischenspeicher der jetzigen App: richtige Seite holen und neu laden */
  window.stop(); (async()=>{ const u=new URL('./index.html',location.href).href, res=await fetch(u+'?neu='+Date.now(),{cache:'no-store'}); if(!res.ok) return; const t=await res.text();
    for(const k of await caches.keys()) if(k.startsWith('rk-shell-')) await (await caches.open(k)).put(u,new Response(t,{headers:{'content-type':'text/html; charset=utf-8'}}));
    location.reload(); })();
  throw new Error('Falsche Adresse, Seite wird neu geladen');
}
if(navigator.serviceWorker){ navigator.serviceWorker.addEventListener('message',e=>{ if(e.data==='entwurf'&&e.ports[0]) e.ports[0].postMessage(1); }); navigator.serviceWorker.startMessages(); }
(()=>{ const L=window.localStorage, P='entwurf:';
  if(!L.getItem(P+'kopie')){ for(const k of ['rezeptkasten.v1','rezeptkasten.pref','rkCollections','rkFix','rkLab','ocrReady','rkSeeded']){ const v=L.getItem(k); if(v!=null&&L.getItem(P+k)==null) L.setItem(P+k,v); } L.setItem(P+'kopie','1'); }
  Object.defineProperty(window,'localStorage',{value:{getItem:k=>L.getItem(P+k),setItem:(k,v)=>L.setItem(P+k,v),removeItem:k=>L.removeItem(P+k)}});
})();
</script>"""
s=s.replace('<meta charset="utf-8">','<meta charset="utf-8">'+HEAD,1)
r("const LS_KEY='rezeptkasten.v1'","if(!/\\/entwurf\\//.test(location.pathname)) throw new Error('Falsche Adresse');\nconst LS_KEY='rezeptkasten.v1'")
s=re.sub(r'<title>([^<]*)</title>',r'<title>\1 Entwurf</title>',s,count=1)
r("const DB_NAME='rezeptkasten', STORE='recipes';","""const DB_NAME='rezeptkasten-entwurf', STORE='recipes';
/* Rezepte der jetzigen App einmal übernehmen: nur lesender Zugriff; gibt es die Datenbank nicht, wird auch keine angelegt */
async function kopie(){
  if(localStorage.getItem('rezepteKopiert')) return;
  const alt=await new Promise((res,rej)=>{ const q=indexedDB.open('rezeptkasten'); q.onupgradeneeded=()=>q.transaction.abort(); q.onerror=e=>{ e.preventDefault(); q.error&&q.error.name==='AbortError'?res(null):rej(q.error); }; q.onsuccess=()=>res(q.result); });
  if(alt){ const rs=await new Promise((res,rej)=>{ const q=alt.transaction(STORE,'readonly').objectStore(STORE).getAll(); q.onsuccess=()=>res(q.result||[]); q.onerror=()=>rej(q.error); }); alt.close();
    await idbTx(st=>rs.forEach(x=>st.put(x)));
    const n=await new Promise((res,rej)=>{ getDB().then(db=>{ const q=db.transaction(STORE).objectStore(STORE).count(); q.onsuccess=()=>res(q.result); q.onerror=()=>rej(q.error); }); });
    if(n<rs.length) throw new Error('Kopie unvollständig'); }
  localStorage.setItem('rezepteKopiert','1');
}""")
r("    recipes = await idbAll();\n    for(const r of recipes){ if(migrateRecipe","    await kopie(); recipes = await idbAll();\n    for(const r of recipes){ if(migrateRecipe")
r("const first=isNew && (pref.tour||0)<TOUR_V;","const first=(pref.tour||0)<TOUR_V;")
s=re.sub(r'url\(fonts/','url(../fonts/',s); s=s.replace('href="icons/','href="../icons/').replace('src="icons/','src="../icons/')
r("new URL('ocr/', location.href)","new URL('../ocr/', location.href)")
s=re.sub(r"(['\"`])(ocr|pdf)/",r"\1../\2/",s).replace("'../../","'../")
r("fetch('freebie.bin'","fetch('../freebie.bin'")
open(D+'index.html','w').write(s)
w=open(R+'sw.js').read()
def q(a,b):
    global w
    assert w.count(a)==1,a; w=w.replace(a,b)
q("'rk-shell-' + VERSION","'rk-entwurf-' + VERSION")
w=w.replace("'fonts/","'../fonts/").replace("'icons/","'../icons/")
q("keys.filter(k => k !== SHELL && k !== OCR && k !== IMG)","keys.filter(k => k.startsWith('rk-entwurf-') && k !== SHELL)")
q("    .then(() => self.clients.claim()));","""    .then(() => self.clients.claim())
    .then(heilen)
    // Fenster, in denen unter dieser Adresse noch die jetzige App steht, neu laden (nicht darauf warten: das Laden beginnt erst nach dem Aktivieren)
    .then(() => self.clients.matchAll({ type: 'window' }))
    .then(async cs => { for (const c of cs) if (/\\/entwurf\\//.test(new URL(c.url).pathname) && !(await istEntwurf(c))) c.navigate(c.url).catch(() => {}); }));""")
q("  if (req.mode === 'navigate') {","  if (req.mode === 'navigate') {\n    e.waitUntil(heilen());")
q("self.addEventListener('activate'","""/* Die jetzige App fängt beim ersten Aufruf auch diese Adresse ab und merkt sich dabei die falsche Seite: ihre eigene Seite zurücklegen */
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
self.addEventListener('activate'""")
open(D+'sw.js','w').write(w)
m=open(R+'manifest.webmanifest').read().replace('"Rezeptesammlung"','"Rezeptesammlung Entwurf"').replace('"Rezepte"','"Entwurf"').replace('"icons/','"../icons/')
open(D+'manifest.webmanifest','w').write(m)
