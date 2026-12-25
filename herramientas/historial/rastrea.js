// Recorre un portal oficial desde el navegador y enseña dónde publica las declaraciones de bienes. Uso: await RA('apellido1|apellido2')
window.RA = async (rx, seg = 34, ini = []) => {
  const nz = s => s.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase(), dec = s => { try { return decodeURIComponent(s) } catch { return s } };
  const VA = /transpar|corporaci|concejal|regidor|alcald|pleno|gobierno|govern|institucion|cargos|carrecs|electos|bienes|bens|interes|declaraci|organiz|publicidad.activa|cabildo|consejer|diputad|equipo|ayuntamiento|ajuntament|consistori/;
  const HIT = /(declaraci|registre?|registro).{0,70}(bienes|bens|interes|patrimon)|(bienes|bens)\b.{0,40}(activid|activit|patrimon|carrec|cargos|interes|inter[e]ssos|dret|derech)|(activi\w+|interes\w*|patrimon\w*).{0,25}\b(bienes|bens)\b|patrimonials?\b.*(declar|registr)/;
  const t0 = Date.now(), vis = new Set(), cola = [...ini.map(u => [-3, u]), [0, location.href]], H = new Map(), ext = new Map(); let n = 0, er = 0;
  const una = async ([p, u]) => {
    n++; let h; try { const r = await fetch(u, { signal: AbortSignal.timeout(9000) }); if (!/html/.test(r.headers.get('content-type') || 'html')) return; h = await r.text() } catch { er++; return }
    const d = new DOMParser().parseFromString(h, 'text/html');
    for (const a of d.querySelectorAll('a[href]')) {
      let v; try { v = new URL(a.getAttribute('href'), u) } catch { continue } if (!/^http/.test(v.protocol)) continue; v.hash = '';
      const t = a.textContent.replace(/\s+/g, ' ').trim(), T = nz(t + ' ' + (a.title || '') + ' ' + dec(v.pathname + v.search)), k = v.href;
      const hit = HIT.test(T) || (HIT.test(nz(dec(u))) || p < -1) && /\.(pdf|docx?|xlsx?|ods|odt|zip)(\?|$)|download|descarg|documento|file/i.test(k);
      if (hit && !H.has(k)) H.set(k, t);
      if (v.origin !== location.origin) { if ((hit || /transpar|sede/.test(v.host)) && !ext.has(v.host)) ext.set(v.host, k); continue }
      if (vis.has(k) || /\.(pdf|docx?|xlsx?|jpe?g|png|zip|mp4|ics|css|js)(\?|$)/i.test(k)) continue;
      if (hit) { vis.add(k); cola.push([-2, k]) } else if (VA.test(T) && p < 4) { vis.add(k); cola.push([p + (/transpar|corporaci|concejal|regidor|cargos|electos/.test(T) ? .3 : 1), k]) }
    }
  };
  const obrero = async () => { while (Date.now() - t0 < seg * 1000) { if (!cola.length) { if (!act) return; await new Promise(r => setTimeout(r, 200)); continue } cola.sort((a, b) => a[0] - b[0]); act++; await una(cola.shift()); act-- } };
  let act = 0; await Promise.all(Array.from({ length: 6 }, obrero));
  window.HH = H; const R = new RegExp(rx, 'i'), L = [...H].map(([u, t]) => [t.slice(0, 60), dec(u)]), S = L.filter(([t, u]) => R.test(nz(t + ' ' + u)));
  return JSON.stringify({ sitio: location.host, paginas: n, fallos: er, hallados: L.length, suyos: S.slice(0, 25), otros: L.filter(x => !S.includes(x)).slice(0, S.length ? 3 : 7).map(x => [x[0], x[1].slice(0, 170)]), fuera: [...ext].slice(0, 6).map(x => x[1].slice(0, 140)) });
};
