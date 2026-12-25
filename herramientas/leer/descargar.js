// Se pega en la consola de una pestaña abierta en https://www.congreso.es (la web rechaza las descargas desde servidores).
// 1) qt.fichas('XVI')   lee la ficha de cada diputado: declaraciones, cargos y fechas. Mirar qt.estado
// 2) qt.nuevas          declaraciones de bienes que la web todavía no tiene
// 3) qt.paquete('16')   baja los PDF nuevos y guarda un .tar con raw/index.json, raw/diputados.json, raw/eco.txt y raw/pdf/*.pdf
window.qt = (() => {
  const espera = ms => new Promise(r => setTimeout(r, ms));
  const q = { estado: { paso: '', n: 0, errores: [], listo: false }, indice: [], nuevas: [] };
  const url = (c, leg) => `/es/busqueda-de-diputados?p_p_id=diputadomodule&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_diputadomodule_mostrarFicha=true&codParlamentario=${c}&idLegislatura=${leg}&mostrarAgenda=false`;
  const texto = d => { d.querySelectorAll('script,style').forEach(x => x.remove()); return (d.querySelector('#portlet_diputadomodule') || d.body).textContent.replace(/[ \t\u00a0]+/g, ' ').replace(/\n\s*\n+/g, '\n'); };
  q.lee = (html, c) => {
    const d = new DOMParser().parseFromString(html, 'text/html'), docs = [], eco = [];
    d.querySelectorAll('a[href*="/docbienes/"],a[href*="/docacteco/"]').forEach(a => { const f = (a.textContent.match(/(\d\d\/\d\d\/\d{4})/) || [])[1], u = new URL(a.getAttribute('href'), 'https://www.congreso.es').pathname; (u.includes('docbienes') ? docs : eco).push([f || u.match(/_(\d{4})(\d\d)(\d\d)\.pdf/).slice(1).reverse().join('/'), u]); });
    const t = texto(d), nom = (t.match(/Diputados\s*\n\s*([^\n]+,[^\n]+)/) || [])[1]; if (!nom) return null;
    const [ap, n] = nom.split(',').map(s => s.trim()), i = t.indexOf('Histórico de cargos'), j = i < 0 ? t.search(/\n\s*Cargos\s*\n/) : i, fin = t.indexOf('Iniciativas Parlamentarias', j), cargos = []; let k = [];
    if (j >= 0) for (const s of t.slice(j, fin < 0 ? undefined : fin).split('\n').slice(1).map(s => s.trim()).filter(Boolean)) { if (/^desde el /.test(s)) k.push(s.slice(9)); else if (/^al \d/.test(s)) k.push(s.slice(3)); else { if (k.length >= 3) { cargos.push(k); k = []; } k.push(s); } }
    if (k.length >= 3) cargos.push(k);
    const ord = l => l.sort((a, b) => a[1].slice(-12, -4).localeCompare(b[1].slice(-12, -4)));
    return { c, name: `${n} ${ap}`, alta: (t.match(/Condición plena: (\S+)/) || [])[1] || null, baja: (t.match(/Causó baja el (\S+)/) || [])[1] || null, docs: ord(docs), eco: ord(eco), cargos };
  };
  q.fichas = async (leg, max = 450) => {
    const e = q.estado; Object.assign(e, { paso: 'fichas', n: 0, errores: [], listo: false }); q.indice = []; let c = 1, vacias = 0;
    const turno = async () => { while (c <= max && vacias < 8) { const k = c++; for (let i = 0; i < 3; i++) try { const r = await fetch(url(k, leg)); if (!r.ok) throw r.status; const x = q.lee(await r.text(), k); if (x) { q.indice.push(x); vacias = 0; } else vacias++; e.n++; break; } catch (x) { if (i === 2) e.errores.push([k, String(x)]); await espera(2000); } await espera(300); } };
    await Promise.all([turno(), turno()]); q.indice.sort((a, b) => a.c - b.c);
    const num = leg === 'XVI' ? '16' : leg; let ya = new Set();
    try { const r = await fetch(`https://ivarrado.me/quetienen/data/congreso-${num}.json`, { cache: 'no-store' }); if (r.ok) ya = new Set((await r.json()).flatMap(x => x.docs.map(y => y.u))); } catch { }
    q.nuevas = q.indice.flatMap(x => x.docs.map(y => y[1])).filter(u => !ya.has(u)); e.listo = true; return { diputados: q.indice.length, declaraciones: q.indice.reduce((a, x) => a + x.docs.length, 0), nuevas: q.nuevas.length, errores: e.errores };
  };
  const enc = new TextEncoder();
  q.tar = L => { const P = []; for (const [n, b] of L) { const h = new Uint8Array(512), p = (s, o) => h.set(enc.encode(s), o); p(n, 0); p('0000644\0', 100); p('0000000\0', 108); p('0000000\0', 116); p(b.length.toString(8).padStart(11, '0') + '\0', 124); p('00000000000\0', 136); p('        ', 148); p('0', 156); p('ustar\0' + '00', 257); p(h.reduce((a, x) => a + x, 0).toString(8).padStart(6, '0') + '\0 ', 148); P.push(h, b, new Uint8Array((512 - b.length % 512) % 512)); } P.push(new Uint8Array(1024)); return P; };
  q.paquete = async (num, todas = false) => {
    const e = q.estado; Object.assign(e, { paso: 'pdf', n: 0, errores: [], listo: false }); const L = [], U = todas ? q.indice.flatMap(x => x.docs.map(y => y[1])) : [...q.nuevas]; let i = 0;
    const turno = async () => { while (i < U.length) { const u = U[i++]; for (let k = 0; k < 3; k++) try { const r = await fetch(u); if (!r.ok) throw r.status; const b = new Uint8Array(await r.arrayBuffer()); if (b[0] !== 37) throw 'no es un PDF'; L.push(['raw/pdf/' + u.split('/').pop(), b]); e.n++; break; } catch (x) { if (k === 2) e.errores.push([u, String(x)]); await espera(2000); } await espera(300); } };
    await Promise.all([turno(), turno()]);
    const h = await (await fetch('/es/opendata/diputados')).text(), j = (h.match(/[^"']*DiputadosActivos[^"']*\.json/i) || [])[0]; if (j) L.push(['raw/diputados.json', enc.encode(await (await fetch(j)).text())]); else e.errores.push(['diputados.json', 'no encontrado en /es/opendata/diputados']);
    L.push(['raw/index.json', enc.encode(JSON.stringify(q.indice))], ['raw/eco.txt', enc.encode(q.indice.map(x => x.c + ':' + x.eco.map(y => { const m = y[1].match(/(\d+)_(\d+)_e_(\d+)_(\d{8})/); return m ? `${+m[1]}_${m[2]}_${+m[3]}_${m[4]}` : ''; }).filter(Boolean).join(',')).join(';'))]);
    q.blob = new Blob(q.tar(L), { type: 'application/x-tar' }); const a = document.createElement('a'); a.href = URL.createObjectURL(q.blob); a.download = `quetienen-congreso-${num}.tar`; document.body.append(a); a.click(); a.remove(); e.listo = true; return { archivos: L.length, mb: +(q.blob.size / 1e6).toFixed(1), errores: e.errores };
  };
  return q;
})();
'qt listo';
