// Có mạng thì lấy bản mới, mất mạng thì dùng bản đã lưu.
const C='gracy-1',key=u=>u.origin+u.pathname;
self.addEventListener('install',e=>{self.skipWaiting();e.waitUntil(caches.open(C).then(c=>c.addAll(['./','mo.js','manifest.webmanifest'])))});
self.addEventListener('activate',e=>e.waitUntil(self.clients.claim()));
const ban=async(c,r,u)=>{const h=await c.match(key(u));if(h)return h;let n;try{n=await fetch(r)}catch(e){}const cu=(await c.keys()).filter(k=>/\.bin$/.test(new URL(k.url).pathname));if(!n||!n.ok)return cu.length?c.match(cu.pop()):n||Response.error();await c.put(key(u),n.clone());for(const k of cu.slice(0,-1))await c.delete(k);return n};
const moi=async(c,r,u)=>{let n;try{n=await fetch(r)}catch(e){}if(n&&n.ok){await c.put(key(u),n.clone());return n}return(await c.match(key(u)))||n||Response.error()};
self.addEventListener('fetch',e=>{const u=new URL(e.request.url);if(e.request.method!=='GET'||!(u.origin===location.origin||/\/(v\.json|app-\w+\.bin|icon-\d+\.png)$/.test(u.pathname)&&/company(\/|@)main\/web/.test(u.pathname)))return;e.respondWith(caches.open(C).then(c=>(/\.bin$/.test(u.pathname)?ban:moi)(c,e.request,u)))});
