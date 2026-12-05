// Brain Gym service worker: app shell cached for offline use; question data
// is fetched fresh when online (so weekly news updates arrive) and falls back
// to the cached copy when offline.
const V='bg-v106'
const SHELL=['./','index.html','manifest.webmanifest','icon-v2-192.png','icon-v2-512.png','logo-mark.png','logo-mark-dark.png','apple-touch-icon-v2.png'];
const DATA=['gk','en','wf','rs','nw','nw-archive','es','rr','ar','dl','rd','tl','wg','sb','hl','bn','pw','brief'].map(f=>`data/${f}.json`);
self.addEventListener('install',e=>e.waitUntil(caches.open(V).then(c=>c.addAll([...SHELL,...DATA])).then(()=>self.skipWaiting())));
// On update, carry the help-language files over from the old cache before deleting it,
// so explanations keep working offline even if the first launch after an update has no signal.
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(async ks=>{const nc=await caches.open(V);
  for(const k of ks.filter(k=>k!==V)){const oc=await caches.open(k);for(const rq of await oc.keys()){if(rq.url.includes('/data/i18n/')&&!(await nc.match(rq))){const r=await oc.match(rq);if(r)await nc.put(rq,r)}}await caches.delete(k)}
}).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{
  const u=new URL(e.request.url);
  if(e.request.method!=='GET'||u.origin!==location.origin)return;
  const fresh=u.pathname.includes('/data/')||e.request.mode==='navigate';
  if(fresh){
    e.respondWith(fetch(e.request,{cache:'no-cache'}).then(r=>{const cp=r.clone();caches.open(V).then(c=>c.put(e.request,cp));return r}).catch(()=>caches.match(e.request,{ignoreSearch:true}).then(r=>r||caches.match('index.html'))));
  }else{
    e.respondWith(caches.match(e.request,{ignoreSearch:true}).then(r=>r||fetch(e.request)));
  }
});
