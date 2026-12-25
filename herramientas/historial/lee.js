// Lee un PDF desde la propia web oficial: LT(url) da el texto por renglones; VP([[url,página,y0,y1]…],ancho) dibuja páginas encima para verlas.
Promise.withResolvers || (Promise.withResolvers = function () { let a, b; const p = new Promise((x, y) => { a = x; b = y }); return { promise: p, resolve: a, reject: b } });
window.requestAnimationFrame = f => setTimeout(() => f(performance.now()), 0);
window.DOCS = window.DOCS || {};
window.PD1 = async u => {
  if (DOCS[u]) return DOCS[u];
  if (!window.PJS) { window.PJS = await import('https://cdnjs.cloudflare.com/ajax/libs/pdf.js/4.10.38/pdf.min.mjs'); PJS.GlobalWorkerOptions.workerSrc = URL.createObjectURL(new Blob([await (await fetch('https://cdnjs.cloudflare.com/ajax/libs/pdf.js/4.10.38/pdf.worker.min.mjs')).text()], { type: 'text/javascript' })) }
  let r = await fetch(u); if (/html/.test(r.headers.get('content-type'))) { const v = (await r.text()).match(/\/preview\/pdf\/[^"']+/); if (v) r = await fetch(v[0]) }
  const b = new Uint8Array(await r.arrayBuffer()); if (b[0] !== 37) throw Error('no es PDF ' + r.status + ' ' + r.headers.get('content-type'));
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
// DI({persona:[urls en orden]}): la primera entera y de las siguientes solo lo que cambia
window.DI = async (G, corta = 230) => {
  const N = s => s.replace(/\|/g, ' ').replace(/\s+/g, ' ').trim(), le = s => s.replace(/[^a-zñáéíóú]/gi, '').toLowerCase(), A = [], F = {};
  for (const [per, us] of Object.entries(G)) for (const u of us) { let s; try { s = await LT(u) } catch (e) { s = 'x\n' + e } A.push([per, u, s.split('\n').slice(1).join(' / ').split(' / ').map(x => N(x.replace(/^\[\d+\] /, ''))).filter(Boolean)]) }
  for (const a of A) for (const l of new Set(a[2])) F[l] = (F[l] || 0) + 1;
  const o = []; let prev, pp;
  for (const [per, u, L] of A) {
    const M = L.filter(l => !(A.length > 2 && F[l] >= A.length * .7 && !/\d{3}|%/.test(l)) && l.length < corta && !/^(www\.|https?:|P[aá]gina|Fdo|En cumplimiento|Apellido|Nombre|Clase|\(\d\))|7\/1985|7\/85|bajo su resp/.test(l));
    if (per !== pp) { o.push('### ' + per); prev = null }
    const mas = prev ? M.filter(l => !prev.includes(l)) : M, me = prev ? prev.filter(l => !M.includes(l) && !mas.some(x => le(x) === le(l))) : [];
    o.push('= ' + decodeURIComponent(u.split('/').pop()) + ' [' + L.join('').length + ']: ' + (prev ? '+ ' : '') + mas.join(' / ') + (me.length ? ' − ' + me.join(' / ') : '')); prev = M; pp = per;
  }
  return o.join('\n');
};
// sedes de Gestiona (sedelectronica.es): pulsa los apartados del portal de transparencia uno tras otro
window.GE = async rx => { const a = [...document.querySelectorAll('a')].find(x => new RegExp(rx, 'i').test(x.textContent.replace(/\s+/g, ' '))); if (!a) return 'no está: ' + LI('\\(\\s*\\d+'); setTimeout(() => a.click(), 60); return 1 };
window.LI = (rx = '\\(\\s*\\d+', n = 40) => JSON.stringify([location.href, [...document.querySelectorAll('a')].map(x => [x.textContent.replace(/\s+/g, ' ').trim().slice(0, 110), x.href.endsWith('#') ? '' : x.href]).filter(x => new RegExp(rx, 'i').test(x[0])).slice(0, n)]);
