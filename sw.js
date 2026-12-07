/* Guia do Hinário nº 5 — Service Worker V8 (correção emergencial).
   Base: sw.js V7. Nenhuma alteração em HTML, hinos ou dados pessoais. */
const CACHE = 'guia-hinario5-v8';
const PREVIOUS = 'guia-hinario5-v7';
const ROOT = new URL('./', self.location.href);
const MAIN = new URL('index.html', ROOT).href;
const TIMEOUT = 4000;

// Não bloquear a instalação com downloads de arquivos grandes.
self.addEventListener('install', event => {
  event.waitUntil(self.skipWaiting());
});
self.addEventListener('message', event => {
  if (event.data && event.data.type === 'SKIP_WAITING') {
    event.waitUntil(self.skipWaiting());
  }
});
self.addEventListener('activate', event => {
  // Preservar V7 como reserva offline até a V8 ser preenchida.
  // Não apagar localStorage, IndexedDB nem caches de outros aplicativos.
  event.waitUntil(self.clients.claim());
});

async function saved(key, version = CACHE) {
  try {
    if (!(await caches.has(version))) return undefined;
    return await (await caches.open(version)).match(key);
  } catch (_) { return undefined; }
}
async function store(key, copy) {
  try { await (await caches.open(CACHE)).put(key, copy); }
  catch (_) { /* Falha de cache não impede acesso online. */ }
}
function unavailable() {
  return new Response('Guia indisponível offline. Verifique a conexão e tente novamente.', {
    status: 503, headers: { 'Content-Type': 'text/plain; charset=utf-8' }
  });
}

self.addEventListener('fetch', event => {
  const request = event.request;
  const url = new URL(request.url);
  if (request.method !== 'GET' || url.origin !== ROOT.origin) return;
  if (!url.pathname.startsWith(ROOT.pathname)) return;
  if (request.headers.has('range') || url.pathname.includes('/audio/') ||
      /\.(mp3|m4a|wav|ogg|aac|flac|mp4|webm)$/i.test(url.pathname)) return;

  const isTest = /(?:^|\/)(?:teste-multimidia|indexUV)\.html$/i.test(url.pathname);
  const isMain = url.pathname === ROOT.pathname || url.pathname === ROOT.pathname + 'index.html';
  let testReferrer = false;
  try {
    const ref = new URL(request.referrer);
    testReferrer = ref.origin === ROOT.origin && /\/(?:teste-multimidia|indexUV)\.html$/i.test(ref.pathname);
  } catch (_) {}

  // Teste e backup nunca substituem o index offline de produção.
  if ((request.mode === 'navigate' && isTest) ||
      (testReferrer && /\/assets\/guia-chamados-v7\.81\.66\.js$/.test(url.pathname))) {
    event.respondWith(fetch(request, { cache: 'no-store' }));
    return;
  }

  if (request.mode === 'navigate') {
    const key = isMain ? MAIN : request;
    let write = Promise.resolve();
    const network = fetch(request, { cache: 'no-cache' }).then(response => {
      if (!response.ok || response.redirected || response.status !== 200) return response;
      // Clonar antes de entregar; a gravação não bloqueia a resposta.
      write = store(key, response.clone());
      return response;
    });
    event.waitUntil(network.then(() => write, () => {}));
    const fallback = (async () => {
      // V7 só é confiável para a chave do index (não para páginas de teste).
      return (await saved(key)) || (isMain ? await saved(MAIN, PREVIOUS) : undefined);
    })();
    const online = network.catch(() => null);
    event.respondWith((async () => {
      let timer;
      const deadline = new Promise(resolve => {
        timer = setTimeout(() => resolve(null), TIMEOUT);
      });
      try {
        const first = await Promise.race([online, deadline]);
        if (first && first.status < 500) return first;
        const cached = await fallback;
        if (cached) return cached;
        // Sem cache, não cancelar download válido apenas por conexão lenta.
        return first || (await online) || unavailable();
      } finally { clearTimeout(timer); }
    })());
    return;
  }

  // Recursos locais: cache V8 primeiro, rede depois, V7 só se offline.
  let write = Promise.resolve();
  const response = (async () => {
    const cached = await saved(request);
    if (cached) return cached;
    try {
      const fresh = await fetch(request);
      if (fresh.ok && fresh.status === 200 && !fresh.redirected) {
        write = store(request, fresh.clone());
      }
      return fresh;
    } catch (_) {
      return (await saved(request, PREVIOUS)) || Response.error();
    }
  })();
  event.respondWith(response);
  event.waitUntil(response.then(() => write, () => {}));
});
