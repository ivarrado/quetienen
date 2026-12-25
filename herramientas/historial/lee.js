// Lee un PDF desde la propia web oficial: LT(url) da el texto por renglones; VP([[url,página,y0,y1]…],ancho) dibuja páginas encima para verlas.
Promise.withResolvers || (Promise.withResolvers = function () { let a, b; const p = new Promise((x, y) => { a = x; b = y }); return { promise: p, resolve: a, reject: b } });
window.requestAnimationFrame = f => setTimeout(() => f(performance.now()), 0);
window.DOCS = window.DOCS || {};
window.PD1 = async u => {
  if (DOCS[u]) return DOCS[u];
  if (!window.PJS) { window.PJS = await import('https://cdnjs.cloudflare.com/ajax/libs/pdf.js/4.10.38/pdf.min.mjs'); PJS.GlobalWorkerOptions.workerSrc = URL.createObjectURL(new Blob([await (await fetch('https://cdnjs.cloudflare.com/ajax/libs/pdf.js/4.10.38/pdf.worker.min.mjs')).text()], { type: 'text/javascript' })) }
  const r = await fetch(u), b = new Uint8Array(await r.arrayBuffer()); if (b[0] !== 37) throw Error('no es PDF ' + r.status + ' ' + r.headers.get('content-type'));
  return DOCS[u] = await PJS.getDocument({ data: b }).promise;
};
window.LT = async (u, a = 1, z = 99) => {
  const d = await PD1(u), O = [];
  for (let i = a; i <= Math.min(z, d.numPages); i++) {
    const g = await d.getPage(i), c = await g.getTextContent(), R = [];
    for (const t of c.items) { if (!t.str.trim()) continue; const y = g.view[3] - t.transform[5], r = R.find(r => Math.abs(r.y - y) < 4); r ? r.t.push([t.transform[4], t.str.trim()]) : R.push({ y, t: [[t.transform[4], t.str.trim()]] }) }
    O.push('[' + i + '] ' + R.sort((a, b) => a.y - b.y).map(r => r.t.sort((a, b) => a[0] - b[0]).map(t => t[1]).join('|')).join(' / '));
  }
  return d.numPages + ' pág\n' + O.join('\n');
};
window.VP = async (L, W = 500) => {
  if (!window.CAPA) { window.CAPA = document.createElement('div'); CAPA.style.cssText = 'position:fixed;inset:0;z-index:2147483647;background:#fff;overflow:auto;display:flex;flex-wrap:wrap;align-content:flex-start'; document.documentElement.append(CAPA) }
  CAPA.innerHTML = ''; CAPA.style.display = 'flex';
  for (const [u, p, y0 = 0, y1 = 100] of L) {
    const g = await (await PD1(u)).getPage(p), s = W / g.getViewport({ scale: 1 }).width, v = g.getViewport({ scale: s }), c = document.createElement('canvas'); c.width = v.width; c.height = v.height;
    await g.render({ canvasContext: c.getContext('2d'), viewport: v, intent: 'print' }).promise;
    const d = document.createElement('canvas'), a = v.height * y0 / 100; d.width = W; d.height = v.height * (y1 - y0) / 100; d.getContext('2d').drawImage(c, 0, -a); CAPA.append(d);
  }
  return [innerWidth, innerHeight, CAPA.scrollHeight];
};
// enlaces a documentos dentro de una página de la misma web
window.EN = async (u, rx = '\\.(pdf|docx?|odt)|download|descarg') => { const d = new DOMParser().parseFromString(await (await fetch(u)).text(), 'text/html'); return [...d.querySelectorAll('a[href],iframe[src],embed[src],object[data]')].map(a => [a.textContent.trim().slice(0, 50), new URL(a.getAttribute('href') || a.getAttribute('src') || a.getAttribute('data'), u).href]).filter(x => new RegExp(rx, 'i').test(x[1])) };
