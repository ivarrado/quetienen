// quetienen, por ivarrado. Datos: declaraciones de bienes publicadas por cada institución.
const INST = [
  { id: 'congreso', gr: 'Cortes Generales', l: 'Congreso', n: 'Congreso de los Diputados', c: 'Congreso', an: '2023 a 2026', archivo: 'data/congreso-15.json', fuente: 'https://www.congreso.es', aprox: 'el Congreso', plano: 'Es el asiento que tenía cada diputado al acabar la legislatura, según las votaciones oficiales del Congreso. La forma del salón sale de un <a href="https://commons.wikimedia.org/wiki/File:Congreso_de_los_Diputados_de_la_XV_Legislatura_de_Espa%C3%B1a.svg" target="_blank" rel="noopener">dibujo libre de Wikimedia Commons</a>, porque el Congreso ha retirado su plano. Los vacíos no tenían diputado.', fotos: 'fotos/', filtros: true,
    lead: n => `Casas, ahorros, inversiones y préstamos que los ${n} diputados de 2023 a 2026 declararon al Congreso.`,
    hemi: 'Los 350 diputados que terminaron la legislatura. Toca un escaño para ver de quién es.',
    sueldo: 'Lo que le corresponde cobrar al año antes de impuestos: sueldo base, complementos por sus cargos e indemnización para gastos, con las cuantías oficiales de 2026 y 14 pagas. Quien está en el Gobierno cobra el sueldo de su cargo en vez del de diputado.' },
  { id: 'andalucia', gr: 'Parlamentos autonómicos', l: 'Andalucía', n: 'Parlamento de Andalucía', c: 'Parlamento andaluz', an: 'desde 2026', archivo: 'data/andalucia-13.json', fuente: 'https://www.parlamentodeandalucia.es', fotos: 'fotos/andalucia/', plano: true, catastral: true,
    lead: n => `Casas, ahorros, inversiones y préstamos que ${n} diputados andaluces han declarado al Parlamento de Andalucía desde las elecciones de mayo de 2026.`,
    hemi: 'Los diputados que ya tienen su declaración publicada. Toca un escaño para ver de quién es.',
    sueldo: 'Lo que cobra al año antes de impuestos según su última nómina publicada, con dos pagas extra. Quien está en el Gobierno andaluz cobra el sueldo de su cargo en vez del de diputado. No incluye las dietas por desplazamiento.' },
  { id: 'cataluna', gr: 'Parlamentos autonómicos', l: 'Cataluña', n: 'Parlamento de Cataluña', c: 'Parlamento catalán', an: 'desde 2024', archivo: 'data/cataluna-15.json', fuente: 'https://www.parlament.cat', fotos: 'fotos/cataluna/', plano: true, catastral: true, web: true, tv: 'Valor catastral o de compra', nada: 'Sin dato del año',
    lead: n => `Casas, ahorros, inversiones y préstamos que ${n} diputados catalanes declararon al Parlamento al llegar al escaño, casi todos en 2024.`,
    hemi: 'Los diputados que tienen ahora el escaño y su declaración publicada. Toca un escaño para ver de quién es.',
    sueldo: 'Lo que cobró del Parlamento en todo 2025, antes de impuestos: sueldo e indemnización para gastos.',
    sin: n => `${n} no salen: entraron con 2025 ya empezado o no tienen el dato publicado.`,
    que_cat: 'Suma del valor de sus inmuebles. Si solo tienen una parte, cuenta esa parte. El formulario pide el valor catastral o el precio de compra, el que sea más alto, así que no se puede comparar con el de otros parlamentos.' },
  { id: 'canarias', gr: 'Parlamentos autonómicos', l: 'Canarias', n: 'Parlamento de Canarias', c: 'Parlamento canario', an: 'desde 2023', archivo: 'data/canarias-11.json', fuente: 'https://www.parcan.es', fotos: 'fotos/canarias/', aprox: 'el Parlamento de Canarias', faltan: [{ n: 'José Bruno Ramírez Cubas', ap: 'Ramírez Cubas', pt: 'CCa', co: 'f0', id: 'jose-bruno-ramirez-cubas', pr: 'Lanzarote' }], plano: 'La forma de la sala y el sitio de cada grupo son los reales: salen de la <a href="https://www.parcan.es/informacion/salas/pleno/" target="_blank" rel="noopener">foto oficial del salón</a> y de la <a href="https://www.parcan.es/files/pub/bop/9l/2015/012/bo012.pdf" target="_blank" rel="noopener">norma de la Mesa</a>, que pone al Gobierno a un lado con sus grupos detrás y a la oposición enfrente. Arriba está la Mesa. Lo que el Parlamento no publica es la silla exacta de cada uno dentro de su grupo, así que ahí van por orden alfabético. Los vacíos son del Gobierno, de senadores o están libres.', nada: 'Sin sueldo fijo',
    lead: n => `Casas, ahorros, inversiones y préstamos que ${n} diputados canarios declararon al Parlamento de Canarias, casi todos en 2023.`,
    hemi: 'Los 70 diputados que tienen ahora el escaño. Toca uno para ver de quién es.',
    sueldo: 'Lo que cobra al año antes de impuestos quien se dedica solo al Parlamento, según las cantidades oficiales y su cargo.',
    sin: n => `${n} no salen: no tienen dedicación exclusiva y cobran por sesión, o están en el Gobierno de Canarias.` },
  { id: 'larioja', gr: 'Parlamentos autonómicos', l: 'La Rioja', n: 'Parlamento de La Rioja', c: 'Parlamento riojano', an: 'desde 2023', archivo: 'data/larioja-11.json', fuente: 'https://www.parlamento-larioja.org', fotos: 'fotos/larioja/', resumen: true, plano: 'Es el asiento real de cada diputado, con la numeración y la forma de la sala que usa la <a href="https://www.parlamento-larioja.org/" target="_blank" rel="noopener">web del Parlamento</a>. Abajo, la Mesa. Los vacíos están reservados al Gobierno o no los ocupa nadie.', med: ['patrimonio', 'sueldo', 'catastral', 'otrosb', 'deudas'], gob: 'Gobierno de La Rioja', tv: 'Valor de inmuebles',
    ficha: r => `/composicion-y-organos/legislatura-11/diputados/${r.id}`,
    lead: n => `Lo que valen los inmuebles, el resto de bienes y las deudas que ${n} diputados riojanos declararon al Parlamento de La Rioja, casi todos en 2023.`,
    hemi: 'Los 33 diputados que tienen ahora el escaño. Toca uno para ver de quién es.',
    sueldo: 'Lo que cobró del Parlamento en todo 2024, antes de impuestos: sueldo, indemnización, gastos y dietas.',
    sin: n => `${n} no salen: están en el Gobierno de La Rioja y su sueldo no lo paga el Parlamento, no tienen sueldo fijo o entraron con 2024 ya empezado.`,
    que_cat: 'Suma del valor de sus inmuebles, tal como la declaran. El formulario no dice si es el valor catastral o el de mercado, así que no se puede comparar con el de otros parlamentos.',
    solo: 'La declaración que publica el Parlamento de La Rioja solo tiene tres cifras: el valor de los inmuebles, el del resto de bienes y las deudas. No dice cuántas casas son, ni separa el dinero en cuentas, las inversiones y los vehículos.',
    notas: `<h2>Las declaraciones</h2><p>El Parlamento publica un resumen de una página en la ficha de cada diputado, con tres cifras: inmuebles, otros bienes y deudas. Las cifras están copiadas tal cual.</p><ul><li>Es lo que declara cada diputado. El Parlamento no comprueba si es correcto.</li><li>No dice cuántos inmuebles tienen ni qué hay dentro de «otros bienes»: puede ser dinero, inversiones, coches o joyas.</li><li>Casi todas son de junio y julio de 2023, cuando llegaron al escaño.</li><li>Si dejan una casilla en blanco, aquí cuenta como cero.</li></ul><h2>Los sueldos</h2><p>Salen de las <a href="https://transparencia.parlamento-larioja.org/informacion-institucional-y-organizativa/diputados-diputadas-y-personal-eventual/regimen-economico-de-los-diputados-y-diputadas" target="_blank" rel="noopener">percepciones económicas de 2024</a>, el último año publicado: lo que cobró cada uno en todo el año, antes de impuestos.</p><h2>Qué falta</h2><p>El sueldo de quienes están en el Gobierno de La Rioja.</p>` },
  { id: 'galicia', gr: 'Parlamentos autonómicos', l: 'Galicia', n: 'Parlamento de Galicia', c: 'Parlamento gallego', an: 'desde 2024', archivo: 'data/galicia-12.json', fuente: 'https://www.parlamentodegalicia.gal', fotos: 'fotos/galicia/', catastral: true, ex: ['patrimonio', 'catastral', 'irpf'], cs: [68e3, 71e3, 72e3, 80e3], nada: 'Sin dato', ing: 'Son ingresos netos del año anterior a la declaración. No cuenta lo que ya cobraba del Parlamento, porque el formulario pide no ponerlo.',
    plano: 'Es el asiento real de cada diputado, según el <a href="https://www.parlamentodegalicia.gal/Composicion/Organos/1200003/pleno-do-parlamento" target="_blank" rel="noopener">plano del Pleno</a> que publica el Parlamento. Abajo, la Mesa. Los vacíos son del Gobierno gallego o no los ocupa nadie.',
    ficha: r => `/Composicion/Deputados/${r.co}/${r.id}`,
    lead: n => `Casas, ahorros, inversiones y préstamos que ${n} diputados gallegos declararon al Parlamento de Galicia, casi todos en marzo de 2024.`,
    hemi: 'Los 72 diputados que tienen ahora el escaño. Toca uno para ver de quién es.',
    sueldo: 'Lo que cobra al año antes de impuestos quien se dedica solo al Parlamento, según las cantidades oficiales de 2026 y su cargo. Incluye la dieta fija mensual. Quien está en el Gobierno gallego cobra el sueldo de su cargo.',
    ns: 'Es lo que toca a quien se dedica solo al Parlamento, con las <a href="https://www.parlamentodegalicia.gal/Transparencia/Listado/deddad05-b1a0-4352-a0d1-9aadfd0fc775/retribucions-anuais-e-indemnizacions-de-deputados-e-altos-cargos" target="_blank" rel="noopener">cantidades oficiales de 2026</a>, antes de impuestos y contando 12 meses. El Parlamento no publica la nómina de cada uno ni quién renuncia a esa dedicación. Aparte les paga los viajes.',
    nx: 'Lo paga la Xunta, en vez del sueldo de diputado. Es la cantidad que fija la <a href="https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-3384" target="_blank" rel="noopener">ley de presupuestos de Galicia de 2026</a>, antes de impuestos. Puede cobrar además su antigüedad.',
    notas: `<h2>Las declaraciones</h2><p>El Parlamento publica un PDF de cada diputado cuando llega al escaño, y otro cada vez que comunica un cambio. Están en gallego; aquí está todo en castellano y las cifras son las del documento. Si algo no cuadra, vale el PDF oficial que hay en cada ficha.</p><ul><li>Es lo que declara cada diputado. El Parlamento no comprueba si es correcto.</li><li>Los inmuebles llevan el valor catastral, que se fija en torno a la mitad del precio de mercado. Alguno lo deja en blanco, y entonces no cuenta en el total.</li><li>Si solo tienen una parte de un inmueble, una cuenta o un préstamo, cuenta esa parte. Quien está casado en gananciales comparte por ley lo que compra, sus ahorros y sus deudas, así que cuenta la mitad.</li><li>En los documentos de cambios casi todos ponen solo lo que cambia. Lo demás se mantiene de la declaración anterior.</li><li>Los coches y las motos cuentan por lo que valían el año de la declaración según las <a href="https://www.boe.es/diario_boe/txt.php?id=BOE-A-2025-26357" target="_blank" rel="noopener">tablas de Hacienda</a>.</li></ul><h2>Los sueldos</h2><p>Salen del régimen económico de los diputados de 2026, que publica el Parlamento: 2.360 € al mes de asignación, un complemento según el cargo y 2.911 € al mes de dieta fija para alojamiento y comidas. Los miembros del Gobierno gallego cobran lo que dice la ley de presupuestos.</p><h2>Qué falta</h2><p>Noa Presas y Ramón Fernández Alfonzo no tienen ninguna declaración publicada. De Encarna Amigo solo hay la de la legislatura anterior.</p><h2>Qué no se muestra</h2><p>No se muestran direcciones, matrículas ni datos de familiares.</p>` },
  { id: 'extremadura', gr: 'Parlamentos autonómicos', l: 'Extremadura', n: 'Asamblea de Extremadura', c: 'Asamblea extremeña', an: 'desde 2026', art: 'la', archivo: 'data/extremadura-12.json', fuente: 'https://www.asambleaex.es', fotos: 'fotos/extremadura/', catastral: true, ex: ['patrimonio'], mix: true, cs: [69e3, 72e3, 77e3, 85e3], nada: 'Sin dato',
    plano: 'Es el asiento real de cada diputado, según el <a href="https://www.asambleaex.es/descargas/hemicicloXIIlegis.pdf" target="_blank" rel="noopener">plano oficial de la Asamblea</a>. Los vacíos son de miembros del Gobierno extremeño que no son diputados.',
    ficha: r => `/verdiputado-${r.co}`,
    lead: n => `Casas, ahorros, inversiones y préstamos que ${n} diputados extremeños declararon a la Asamblea de Extremadura al llegar al escaño, casi todos en enero de 2026.`,
    hemi: 'Los 65 diputados que tienen ahora el escaño. Toca uno para ver de quién es.',
    sueldo: 'Lo que cobra al año antes de impuestos según las cantidades oficiales de septiembre de 2026 y su cargo. Quien está en el Gobierno extremeño cobra el sueldo de su cargo.',
    sin: n => `${n} no salen: no se dedican solo a la Asamblea y cobran por sesión, o no consta si lo hacen.`,
    ns: 'Es la <a href="https://www.asambleaex.es/descargas/transparencia/Retribuciones_mesa_diputados.pdf" target="_blank" rel="noopener">cantidad oficial</a> del 1 de septiembre de 2026, antes de impuestos. Aparte le pagan los kilómetros, a 0,22 €.',
    nx: 'Lo paga la Junta, en vez del sueldo de diputado. Es la <a href="https://www.juntaex.es/transparencia/buen-gobierno/codigo-etico-y-retribuciones" target="_blank" rel="noopener">cantidad oficial de 2025</a> para ese cargo, antes de impuestos y sin contar la antigüedad.',
    notas: `<h2>Las declaraciones</h2><p>La Asamblea publica escaneada la que presenta cada diputado al llegar al escaño, casi siempre escrita a mano. Se han leído una a una mirando el documento. Aun así puede quedar algún error: si algo no cuadra, vale el PDF oficial que hay en cada ficha.</p><ul><li>Es lo que declara cada diputado. La Asamblea no comprueba si es correcto.</li><li>Ese formulario no pregunta cuánto valen los inmuebles. El valor catastral sale de otra declaración que presentan en enero. Si allí tampoco lo ponen, llevan el valor catastral medio de ese tipo de inmueble en su provincia, y delante pone «unos».</li><li>Muchos solo ponen los metros y la provincia. Por los metros se ha deducido si es una vivienda, un garaje o un trastero.</li><li>Si solo tienen una parte de un inmueble, una cuenta o un préstamo, cuenta esa parte. Quien está casado en gananciales comparte por ley lo que compra, sus ahorros y sus deudas, así que cuenta la mitad.</li><li>El dinero en cuentas es lo que ponen en sus depósitos o, si no lo detallan, el saldo medio del último año.</li><li>Los vehículos solo hay que declararlos si valen más de 6.000 €. Muchos no ponen el año, y entonces no se pueden contar.</li></ul><h2>Los sueldos</h2><p>Salen de las retribuciones oficiales a 1 de septiembre de 2026: 69.853 € al año para quien se dedica solo a la Asamblea, y algo más para los seis miembros de la Mesa. Los del Gobierno extremeño cobran lo que publica la Junta.</p><h2>Qué falta</h2><p>José María Saponi no tiene ninguna declaración publicada de esta legislatura.</p><h2>Qué no se muestra</h2><p>No se muestran direcciones, matrículas, referencias catastrales ni datos de familiares.</p>` },
  { id: 'madrid', gr: 'Parlamentos autonómicos', l: 'Madrid', n: 'Asamblea de Madrid', c: 'Asamblea madrileña', an: 'desde 2023', art: 'la', archivo: 'data/madrid-13.json', fuente: 'https://www.asambleamadrid.es', fotos: 'fotos/madrid/', catastral: true, ex: ['patrimonio'], cs: [31e3, 58e3, 68e3, 82e3], nada: 'Sin dato',
    plano: 'Es el asiento real de cada diputado, según el plano que hay en su <a href="https://www.asambleamadrid.es/composicion/diputados" target="_blank" rel="noopener">ficha oficial de la Asamblea</a>.',
    ficha: r => `/composicion/diputados/ficha-del-diputado?diputado=${r.co}&legislatura=13`,
    lead: n => `Casas, ahorros, inversiones y préstamos que ${n} diputados madrileños han declarado a la Asamblea de Madrid. Casi todas las declaraciones son de junio de 2023.`,
    hemi: 'Los diputados que tienen ahora el escaño. Toca uno para ver de quién es.',
    sueldo: 'Lo que cobra al año antes de impuestos, en 14 pagas, según las cantidades oficiales de 2026 y su cargo. Quien está en el Gobierno madrileño cobra el sueldo de su cargo.',
    sin: n => `${n} no salen: la Asamblea todavía no ha publicado su nómina.`,
    ns: 'Es la <a href="https://www.asambleamadrid.es/composicion/diputados/regimen-economico-social" target="_blank" rel="noopener">cantidad oficial de 2026</a>, antes de impuestos. Su cargo y si se dedica solo a la Asamblea salen de la última nómina que ha publicado la Asamblea.',
    nx: 'Lo paga la Comunidad de Madrid, en vez del sueldo de diputado. Es la <a href="https://www.comunidad.madrid/transparencia/retribuciones-altos-cargos" target="_blank" rel="noopener">cantidad oficial de 2026</a> para ese cargo, antes de impuestos.',
    notas: `<h2>Las declaraciones</h2><p>La Asamblea publica en la ficha de cada diputado la que presentó al llegar al escaño y las que ha presentado después si algo ha cambiado. Son documentos escaneados, así que se han leído una a una mirando el documento. Aun así puede quedar algún error: si algo no cuadra, vale el PDF oficial que hay en cada ficha.</p><ul><li>Es lo que declara cada diputado. La Asamblea no comprueba si es correcto.</li><li>Ese formulario no pregunta cuánto valen los inmuebles, ni siquiera el valor catastral. Los inmuebles llevan el valor catastral medio de ese tipo de inmueble en su provincia, y delante pone «unos».</li><li>Si solo tienen una parte de un inmueble, una cuenta o un préstamo, cuenta esa parte. Quien está casado en gananciales comparte por ley lo que compra, sus ahorros y sus deudas, así que cuenta la mitad.</li><li>Jorge Moruno, Marta Bernardo y Sergio Brabezo parece que escribieron alguna cantidad en miles de euros. Aquí se copia lo que pone el documento y hay un aviso en su ficha.</li></ul><h2>Los sueldos</h2><p>Un diputado que se dedica solo a la Asamblea cobra 4.039,79 € al mes y los demás 1.408,88 €, siempre en 14 pagas. Si además tiene un cargo en la Asamblea o en su grupo, se suma el complemento de ese cargo, y si tiene varios, solo el más alto. La presidenta, los consejeros y los viceconsejeros cobran de la Comunidad de Madrid.</p><h2>Qué falta</h2><p>Antonio Onetti, Eva María Gallego y Daniel García Iglesias acaban de llegar y la Asamblea todavía no ha publicado su declaración. La Asamblea tiene 135 escaños, pero su lista solo trae ahora 133 diputados. A Daniel García Iglesias todavía no le han puesto asiento. El plano tiene más asientos que diputados, y por eso se ven vacíos.</p><h2>Qué no se muestra</h2><p>No se muestran direcciones, matrículas, referencias catastrales ni datos de familiares.</p>` },
  { id: 'navarra', gr: 'Parlamentos autonómicos', l: 'Navarra', n: 'Parlamento de Navarra', c: 'Parlamento navarro', an: 'desde 2023', art: 'el', archivo: 'data/navarra-11.json', esp: true, fuente: 'https://parlamentodenavarra.es', fotos: 'fotos/navarra/', catastral: true, ex: ['patrimonio'], cs: [40e3, 60e3, 65e3, 75e3], nada: 'Sin dato',
    plano: 'Las sillas son las del <a href="https://parlamentodenavarra.es/es/contenido/descubre-el-parlamento" target="_blank" rel="noopener">salón de plenos</a> y cada grupo está en <a href="https://www.noticiasdenavarra.com/politica/2023/06/16/vox-principal-novedad-parlamento-navarra-6934683.html" target="_blank" rel="noopener">su zona real</a>. El Parlamento no publica qué silla ocupa cada uno dentro de su grupo, así que ese orden es orientativo. Arriba está la Mesa, con el presidente en el centro.',
    ficha: r => r.u,
    lead: n => `Casas, ahorros, inversiones y préstamos que ${n} parlamentarios navarros han declarado al Parlamento de Navarra. Cada año dicen si algo ha cambiado, y la mayoría de los datos llegan a 2026.`,
    hemi: 'Los 50 parlamentarios que tienen ahora el escaño. Toca uno para ver de quién es.',
    sueldo: 'Lo que cobró cada uno del Parlamento en todo 2025, antes de impuestos y sin contar los kilómetros. La presidenta de Navarra cobra el sueldo de su cargo.',
    sin: n => `${n} no salen: llegaron en diciembre de 2026 y todavía no se ha publicado lo que cobran.`,
    ns: 'Es la <a href="https://parlamentodenavarra.es/es/buscador-retribuciones" target="_blank" rel="noopener">cantidad oficial de 2025</a>, antes de impuestos y sin contar los kilómetros ni los atrasos de 2024.',
    nx: 'Lo paga el Gobierno de Navarra, en vez del sueldo de parlamentaria. Es la cantidad que fija para 2026 la <a href="https://www.boe.es/ccaa/bon/2025/260/n46100-46145.pdf" target="_blank" rel="noopener">ley de presupuestos de Navarra</a>, antes de impuestos.',
    notas: `<h2>Las declaraciones</h2><p>Cada parlamentario declara todo lo que tiene al llegar al escaño, y después cada año dice si algo ha cambiado. Aquí se han juntado: a la primera se le aplican los cambios que ha ido declarando. Puede quedar algún error: si algo no cuadra, vale el documento oficial que hay en su ficha.</p><ul><li>Es lo que declara cada uno. El Parlamento no comprueba si es correcto.</li><li>El enlace lleva a la ficha oficial, no al documento, porque la firma de muchos lleva el DNI.</li><li>El formulario no dice dónde está cada inmueble ni cuánto vale. Llevan el valor catastral medio de España de ese tipo de inmueble, y delante pone «unos».</li><li>Si solo tienen una parte de un inmueble, una cuenta o un préstamo, cuenta esa parte. En Navarra el régimen de conquistas es como los gananciales, así que cuenta la mitad.</li><li>El dinero en cuentas es el del día antes de declarar, no la media del año.</li><li>Si un año dicen que nada ha cambiado, los saldos son los de la última vez que los pusieron.</li></ul><h2>Los sueldos</h2><p>El Parlamento publica lo que cobró cada uno en todo el año. La mayoría cobró 60.903 € en 2025. Los portavoces y los demás miembros de la Mesa cobran 68.518 € al año, y el presidente, 83.330 €. Quien no tiene dedicación completa cobra por cada sesión a la que va.</p><h2>Qué falta</h2><p>Francisco Pérez, Joseba Ginés, Eva María Gorri y Mariano Herrero llegaron en diciembre de 2026 y el Parlamento todavía no ha publicado su declaración. María Teresa Nosti no dice cuánto dinero tiene en cuentas.</p><h2>Qué no se muestra</h2><p>No se muestran direcciones, matrículas, referencias catastrales ni datos de familiares.</p>` },
  { id: 'casareal', gr: 'Corona', l: 'Casa Real', n: 'Casa Real', c: 'Casa Real', an: '2026', fuente: 'https://www.casareal.es', fotos: 'fotos/casareal/', pagina: () => casaReal() },
];
let PL = null; // plano oficial de escaños de la institución, si lo publica
let K = INST[0], FUENTE = K.fuente;
const TODO = { id: 'todo', l: 'Todas las instituciones', n: 'todas las instituciones', pie: 'las propias instituciones' }; // la portada
const h = (p = '') => '#/' + (K === TODO ? '' : K.id + '/') + p;
const $ = (s, e = document) => e.querySelector(s), $$ = (s, e = document) => [...e.querySelectorAll(s)];
const esc = s => String(s ?? '').replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const plano = s => s.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase();
const nf = new Intl.NumberFormat('es-ES', { maximumFractionDigits: 0, useGrouping: 'always' });
const eur = v => v == null ? 'No declara' : nf.format(Math.round(v)) + ' €';
const corto = v => { const a = Math.abs(v), g = v < 0 ? '−' : ''; return a >= 1e6 ? g + (a / 1e6).toLocaleString('es-ES', { maximumFractionDigits: 2 }) + ' M€' : a >= 1e4 ? g + nf.format(Math.round(a / 1e3)) + ' mil €' : g + nf.format(Math.round(a)) + ' €'; };
const MES = ['enero', 'febrero', 'marzo', 'abril', 'mayo', 'junio', 'julio', 'agosto', 'septiembre', 'octubre', 'noviembre', 'diciembre'];
const fecha = f => { const [a, m, d] = f.split('-'); return `${+d} de ${MES[m - 1]} de ${a}`; };
const dia = x => x.ft || fecha(x.f), mes = x => x.ft ? x.ft[0].toUpperCase() + x.ft.slice(1) : mesAnio(x.f);
const mesAnio = f => { const [a, m] = f.split('-'); const s = MES[m - 1]; return s[0].toUpperCase() + s.slice(1) + ' ' + a; };
const plural = (n, u, p) => `${nf.format(n)} ${n === 1 ? u : p}`;
const mediana = l => { const a = l.filter(x => x != null).sort((x, y) => x - y); if (!a.length) return null; const m = a.length >> 1; return a.length % 2 ? a[m] : (a[m - 1] + a[m]) / 2; };

const I = {
  vivienda: '<path d="M4 11.2 12 4.5l8 6.7V19a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1z"/><path d="M10 20v-5.5h4V20"/>',
  garaje: '<path d="M3.5 20V9L12 4.5 20.5 9v11"/><path d="M7 20v-3.2l1.3-3.3h7.4l1.3 3.3V20M7 17h10"/>',
  trastero: '<rect x="4" y="9" width="16" height="11" rx="1.2"/><path d="M6 9V5h12v4M10 13h4"/>',
  local: '<path d="M4.5 10v10h15V10"/><path d="M3.5 10 5 5h14l1.5 5a2.8 2.8 0 0 1-5.6 0 2.8 2.8 0 0 1-5.7 0 2.8 2.8 0 0 1-5.7 0z"/><path d="M9 20v-4.5h6V20"/>',
  terreno: '<path d="M3 19.5h18M12 19.5v-6"/><path d="M12 14c-3.300 0-5-2-5-4.500S9 4 12 4s5 3 5 5.500S15.300 14 12 14z"/>',
  otro: '<path d="M5 20V5.500L12 4v16M12 9l7 1.500V20M3 20h18"/><path d="M8 9h1M8 13h1M15 14h1"/>',
  coche: '<path d="M4 16.500v-3.800l2-5.200h12l2 5.200v3.800zM4 12.700h16"/><circle cx="7.500" cy="17.500" r="1.800"/><circle cx="16.500" cy="17.500" r="1.800"/>',
  cuenta: '<ellipse cx="12" cy="6.800" rx="7" ry="2.800"/><path d="M5 6.800v5.100c0 1.500 3.100 2.800 7 2.800s7-1.300 7-2.800V6.800M5 12v5.100c0 1.500 3.100 2.800 7 2.800s7-1.300 7-2.800V12"/>',
  inversion: '<path d="M4 19.500h16M5 15l4.500-5 3.500 3 6-7.500M15 5.500h4v4"/>',
  deuda: '<path d="M6 3.500h9l3 3V20.500H6z"/><path d="M9 9h6M9 12.500h6M9 16h3"/>',
  irpf: '<circle cx="8" cy="8" r="2.600"/><circle cx="16" cy="16" r="2.600"/><path d="M18 6 6 18"/>',
  sube: '<path d="M12 19V5.500M6 11l6-6 6 6"/>',
  lista: '<path d="M4 6h15M4 12h11M4 18h7"/>', hemi: '<path d="M3 18a9 9 0 0 1 18 0M7.500 18a4.500 4.500 0 0 1 9 0"/><circle cx="12" cy="18" r=".8"/>',
  part: '<path d="M5 19V10M12 19V5M19 19v-6"/>', info: '<circle cx="12" cy="12" r="8.500"/><path d="M12 11v5M12 8v.1"/>', lupa: '<circle cx="11" cy="11" r="6.500"/><path d="m16 16 4.500 4.500"/>',
  pdf: '<path d="M6 3.500h8l4.500 4.500v12.500H6z"/><path d="M14 3.500V8h4.500M9 13h6M9 16.500h4"/>', atras: '<path d="M15 5 8 12l7 7"/>', compartir: '<path d="M12 15V4M8 7.500 12 3.500l4 4M6 12v7.500h12V12"/>', ingreso: '<rect x="3.500" y="7" width="17" height="11.500" rx="1.500"/><circle cx="12" cy="12.800" r="2.500"/>',
};
const ico = n => `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${I[n] || I.otro}</svg>`;
const TIPO = { vivienda: ['vivienda', 'viviendas'], garaje: ['garaje', 'garajes'], trastero: ['trastero', 'trasteros'], local: ['local, oficina o nave', 'locales, oficinas o naves'], terreno: ['terreno o finca', 'terrenos o fincas'], otro: ['otro inmueble', 'otros inmuebles'] };
const PART = { 'Geroa Bai': '#c0247a', 'Contigo Navarra': '#7a3b9a', 'Más Madrid': '#00998c', CUP: '#c9a100', Adelante: '#0f8f7a', 'Por Andalucía': '#d6246e', 'Podemos-IU': '#7a3b9a', 'Unidas por Extremadura': '#7a3b9a', Sumar: '#d6246e', Comunes: '#a02c8f', 'EH Bildu': '#7a9b16', BNG: '#5f9fd4', ERC: '#c98a00', PSOE: '#d8232a', PSC: '#d8232a', PNV: '#1c7a3e', Junts: '#12918a', CCa: '#c4a000', NC: '#5f9e1c', ASG: '#e0592a', AHI: '#3f8fbf', 'Democracia Ourensana': '#e08a1e', 'No adscrita': '#7a7a86', UPN: '#2a4b9b', PP: '#1668c7', VOX: '#4a9a1f', 'Aliança': '#0f3f73' };
let ORDEN = [];

let D = [], porId = new Map();
const APROX = o => 'Es aproximado: ' + (!o && K.aprox ? K.aprox + ' no publica cuánto valen los inmuebles' : 'esa declaración no dice cuánto valen los inmuebles') + ', así que cada uno cuenta por el valor catastral medio de ' + (K.esp ? 'España' : 'su provincia') + ' (Catastro, 2026) y solo por la parte que es suya. El valor catastral se fija en torno a la mitad del precio de mercado.';
// lo que vale un inmueble: aproximado o el que pone la declaración, siempre por la parte que es suya
const unos = v => 'unos\u00a0' + nf.format(v < 1e3 ? Math.round(v / 10) * 10 : v < 1e6 ? Math.round(v / 100) * 100 : Math.round(v / 1e4) * 1e4) + '\u00a0€';
const suya = (x, que = '') => x.e != null ? `<br>${x.g ? 'La mitad, por estar en gananciales' : `Su parte${x.k ? `, el ${nf.format(x.k)} %` : ''}`}, de ${eur(x.e).replace(/ €/, '\u00a0€')}${que}` : x.ns ? '<br>Tiene alguna compartida, pero no separa cuánto hay en ella. Aquí cuenta todo.' : '';
const vale = x => x.va == null ? `<b class="val no">Sin valor</b><small>${x.p === 'Extranjero' ? 'Está fuera de España' : /No pone el valor/.test(x.q || '') ? 'No lo pone' : 'No dice qué tipo de inmueble es'}</small>` : `<b class="val">${x.vr ? eur(x.va) : unos(x.va).replace(/^./, c => c.toUpperCase())}</b>${x.vt ? `<small>Su parte${x.pc ? `, el ${nf.format(x.pc)} %` : ', la mitad por ser ganancial'}, de ${(x.vr ? eur(x.vt) : unos(x.vt)).replace(/ €/, '\u00a0€')}</small>` : ''}`;
const VH = () => K.id === 'andalucia' ? 'Los vehículos cuentan por lo que declaran.' : 'Los coches y las motos cuentan por lo que valían el año de la declaración, según las tablas de Hacienda.';
const patri = r => { const m = { ...r.m, cat: r.m.cat ?? r.m.cae }; return (m.inm > 0 && m.cat == null) || (m.dep == null && m.inv == null && m.cat == null && m.deu == null && m.otr == null) ? null : Math.round(((m.dep || 0) + (m.otr || 0) + (m.inv || 0) + (m.cat || 0) + (m.vh || 0) - (m.deu || 0)) * 100) / 100; };
const TM = [
  { id: 'patrimonio', t: 'Patrimonio total', i: 'edif', c: 'inm', g: r => patri(r), solo_en: 'congreso andalucia cataluna canarias', cortes: [50e3, 150e3, 300e3, 600e3], que: () => K.resumen ? 'El valor de sus inmuebles más el del resto de sus bienes, menos lo que deben. Son las cifras que declaran.' : 'Dinero en cuentas, inversiones, inmuebles y vehículos, menos lo que deben en préstamos. ' + (K.aprox ? APROX() : 'Los inmuebles cuentan por el valor que declaran, que suele ser menor que el de mercado, y solo por la parte que es suya.') + ' ' + VH() },
  { id: 'cuentas', t: 'Dinero en cuentas', i: 'cuenta', c: 'cta', g: r => r.m.dep, eje: 'dinero', cortes: [10e3, 30e3, 60e3, 150e3], que: 'Saldo de cuentas y depósitos según su última declaración con ese dato.' },
  { id: 'sueldo', t: 'Sueldo al año', i: 'ingreso', c: 'cta', g: r => r.su?.p ? null : r.su?.a || null, eje: 'dinero', ex: true, nada: 'No cobra', cortes: { congreso: [65e3, 90e3, 100e3, 125e3], andalucia: [57e3, 60e3, 70e3, 85e3], cataluna: [80e3, 82e3, 85e3, 100e3], canarias: [57e3, 60e3, 70e3, 80e3], larioja: [45e3, 60e3, 63e3, 70e3] }, que: () => K.sueldo },
  { id: 'liquido', t: 'Dinero e inversiones', i: 'inv', c: 'cta', g: r => r.m.dep == null && r.m.inv == null ? null : (r.m.dep || 0) + (r.m.inv || 0), eje: 'dinero', cortes: [20e3, 60e3, 150e3, 400e3], que: () => 'Lo que declaran en cuentas más acciones, fondos, seguros y planes de pensiones.' },
  { id: 'inversiones', t: 'Inversiones', i: 'inversion', c: 'inv', g: r => r.m.inv, eje: 'dinero', cortes: [10e3, 40e3, 100e3, 300e3], que: 'Acciones, fondos, planes de pensiones, participaciones en empresas y otros bienes con valor. No incluye rentas ni seguros de vida.' },
  { id: 'viviendas', t: 'Viviendas', i: 'vivienda', c: 'inm', g: r => r.m.viv, u: ['vivienda', 'viviendas'], eje: 'cuenta', cortes: [0, 1, 2, 4], que: 'Casas y pisos declarados, también cuando solo tiene una parte.' },
  { id: 'inmuebles', t: 'Todos los inmuebles', i: 'otro', c: 'inm', g: r => r.m.inm, u: ['inmueble', 'inmuebles'], eje: 'cuenta', cortes: [0, 2, 4, 9], que: 'Viviendas, garajes, trasteros, locales y fincas, también cuando solo tiene una parte o son de una sociedad suya. Una herencia repartida entre hermanos puede sumar muchas fincas pequeñas.' },
  { id: 'catastral', t: 'Valor catastral', i: 'otro', c: 'inm', g: r => r.m.cat ?? null, eje: 'dinero', solo_en: 'andalucia cataluna', cortes: [40e3, 80e3, 150e3, 250e3], que: () => K.que_cat || 'Suma del valor catastral que declaran de sus inmuebles. Si solo tienen una parte, cuenta esa parte. Suele ser bastante menor que el precio de mercado.' },
  { id: 'otrosb', t: 'Otros bienes', i: 'inv', c: 'inv', g: r => r.m.otr ?? null, eje: 'dinero', solo_en: 'ninguna', cortes: [20e3, 50e3, 100e3, 250e3], que: 'Todo lo que declaran aparte de los inmuebles: dinero, inversiones, vehículos y lo demás, en una sola cifra.' },
  { id: 'deudas', t: 'Préstamos pendientes', i: 'deuda', c: 'deu', g: r => r.m.deu, eje: 'dinero', cortes: [25e3, 75e3, 150e3, 300e3], que: 'Lo que falta por pagar de hipotecas y otros préstamos.' },
  { id: 'irpf', t: 'IRPF pagado', i: 'irpf', c: 'veh', g: r => r.m.irpf, eje: 'dinero', solo_en: 'congreso canarias', cortes: [8e3, 15e3, 20e3, 30e3], que: 'Cuota del IRPF del año anterior a la declaración. Si es negativa, le devolvieron dinero.' },
  { id: 'crece', t: 'Más ahorro que en 2023', i: 'sube', c: 'cta', g: r => r.dif, eje: 'dinero', solo_en: 'congreso', solo: true, signo: true, que: 'Diferencia entre el saldo de cuentas de su primera y su última declaración. Puede deberse a una herencia, una venta o un cambio en lo que incluye.' },
];
let M = TM;
const medida = id => M.find(m => m.id === id) || M[0];
const valor = (m, v, largo) => v == null ? m.nada || 'No declara' : m.u ? plural(v, ...m.u) : (m.signo && v > 0 ? '+' : '') + (largo || m.ex ? eur(v) : corto(v));

const ini = r => { const n = r.n.split(' '), a = r.ap.replace(/^(de |del |la |las |los )+/i, ''); return (n[0][0] + a[0]).toUpperCase(); };
const fotosCasa = new Set(['felipe-vi', 'letizia-ortiz', 'sofia-de-grecia', 'camilo-villarino-marzo', 'mercedes-araujo-diaz-de-teran', 'eduardo-diz-monje', 'bernardo-francisco-lizaur-cuesta', 'marta-carazo-sebastian', 'carmen-castiella-ruiz-de-velasco']);
function av(r) {
  const k = r.kk || K;
  const casa = k.id === 'casareal';
  const archivo = casa ? plano(r.n).replaceAll(' ', '-') : r.co;
  const foto = !casa || fotosCasa.has(archivo);
  return `<span class="av" style="background:${PCOL[r.pt]}" aria-hidden="true">${ini(r)}${foto ? `<img src="${k.fotos}${archivo}.jpg" alt="" loading="lazy" decoding="async" onerror="this.remove()">` : ''}</span>`;
}
const sub = r => `${esc(r.pt)}, ${esc(r.pr)}`;
const est = { m: 'patrimonio', p: '', q: '', asc: false, n: 15 };

/* ---------- inicio: buscador y rankings ---------- */
function inicio() {
  const casa = D.filter(r => r.m.viv > 0).length, deuda = D.filter(r => r.m.deu > 0).length, dos = D.filter(r => r.m.viv > 1).length;
  pinta('inicio', 'Qué tienen los diputados', `
  <h1>¿Qué tienen los diputados?</h1>
  <p class="lead">${K.lead(D.length)}</p>
  <div class="find" role="search"><i>${ico('lupa')}</i><input id="q" type="search" placeholder="Nombre, partido o provincia" aria-label="Buscar por nombre, partido o provincia" autocomplete="off" role="combobox" aria-expanded="false" aria-controls="sug"><div class="sug" id="sug" role="listbox" hidden></div></div>
  <div class="facts">${K.resumen ? `
    <div class="fact"><b>${corto(mediana(D.map(patri)))}</b><span>de patrimonio, quitadas las deudas, tiene el diputado que queda justo en medio</span></div>
    <div class="fact"><b>${corto(mediana(D.map(r => r.m.cat || 0)))}</b><span>valen los inmuebles del que queda en medio</span></div>
    <div class="fact"><b>${corto(mediana(D.map(r => r.m.otr || 0)))}</b><span>suma el resto de bienes del que queda en medio</span></div>` : `
    <div class="fact"><b>${corto(mediana(D.map(r => r.m.dep)))}</b><span>en cuentas tiene el diputado que queda justo en medio</span></div>
    <div class="fact"><b>${Math.round(casa / D.length * 100)} %</b><span>declara al menos una vivienda, entera o en parte</span></div>
    <div class="fact"><b>${Math.round(dos / D.length * 100)} %</b><span>declara dos viviendas o más</span></div>`}
    <div class="fact"><b>${Math.round(deuda / D.length * 100)} %</b><span>está pagando una hipoteca u otro préstamo</span></div>
  </div>
  <section style="margin-top:0"><h2>Quién tiene más y quién gana más</h2><div id="rk"></div></section>`);
  buscador(); ranking();
}
function ranking() {
  const m = medida(est.m), caja = $('#rk');
  let L = D.filter(r => (!est.p || r.pt === est.p) && (!est.q || (est.q === 'sigue' ? r.xvi : r.fin)) && m.g(r) != null);
  if (m.u && !est.asc) L = L.filter(r => m.g(r) > 0); if (m.signo && !est.asc) L = L.filter(r => m.g(r) > 0);
  L.sort((a, b) => (est.asc ? 1 : -1) * (m.g(a) - m.g(b)) || a.ap.localeCompare(b.ap, 'es'));
  const max = Math.max(1, ...L.map(r => Math.abs(m.g(r)))), sin = D.filter(r => (!est.p || r.pt === est.p) && m.g(r) == null).length;
  caja.innerHTML = selMedida(M, est.m) + `<div class="bar2">
    <select id="fp" aria-label="Partido"><option value="">Todos los partidos</option>${ORDEN.map(p => `<option ${p === est.p ? 'selected' : ''}>${p}</option>`).join('')}</select>
    ${K.filtros ? `<select id="fq" aria-label="Quiénes"><option value="">Todos, 2023 a 2026</option><option value="fin" ${est.q === 'fin' ? 'selected' : ''}>Los 350 del final</option><option value="sigue" ${est.q === 'sigue' ? 'selected' : ''}>Repiten en la nueva legislatura</option></select>` : ''}
    <select id="fo" aria-label="Orden"><option value="">De más a menos</option><option value="1" ${est.asc ? 'selected' : ''}>De menos a más</option></select></div>
  <ol class="rank">${L.slice(0, est.n).map((r, i) => { const v = m.g(r); return `<li><a href="${h('d/' + r.id)}"><span class="n">${i + 1}</span>${av(r)}<span class="who"><b>${esc(r.n)}</b><small>${sub(r)}</small></span><span class="v">${valor(m, v)}</span><span class="b" style="width:${Math.max(.8, Math.abs(v) / max * 100)}%;background:var(--${m.c});animation-delay:${Math.min(i, 15) * 18}ms"></span></a></li>`; }).join('') || '<li style="padding:18px">Nadie con estos filtros declara este dato.</li>'}</ol>
  ${L.length > est.n ? `<button class="more">Ver ${Math.min(30, L.length - est.n)} más de ${L.length}</button>` : ''}
  <p class="note">${que(m)}${sin && !m.signo && !m.u ? m.nada ? K.sin ? ' ' + K.sin(sin) : ` ${plural(sin, 'diputado no cobra', 'diputados no cobran')} sueldo de la cámara.` : ` ${plural(sin, 'diputado no declara', 'diputados no declaran')} nada en este apartado.` : ''}</p>`;
  escuchaMedida(caja, id => { est.m = id; est.n = 15; ranking(); });
  $('#fp').onchange = e => { est.p = e.target.value; est.n = 15; ranking(); }; if ($('#fq')) $('#fq').onchange = e => { est.q = e.target.value; est.n = 15; ranking(); }; $('#fo').onchange = e => { est.asc = !!e.target.value; est.n = 15; ranking(); };
  const b = $('.more', caja); if (b) b.onclick = () => { const y = scrollY; est.n += 30; ranking(); scrollTo(0, y); };
}
const que = m => typeof m.que === 'function' ? m.que() : m.que || '';
const selMedida = (L, act) => `<div class="pick" role="group" aria-label="Qué comparar">${L.map(m => `<button type="button" data-m="${m.id}" aria-pressed="${m.id === act}">${ico(m.i)}${m.t}</button>`).join('')}</div>`;
function escuchaMedida(c, f) { const p = $('.pick', c), a = $('[aria-pressed=true]', p); if (a) p.scrollLeft = a.offsetLeft - p.clientWidth / 2 + a.clientWidth / 2; $$('button', p).forEach(b => b.onclick = () => f(b.dataset.m)); }
function buscador(L0 = D, ir = r => h('d/' + r.id), cara = av, linea = sub, nada = 'No hay ningún diputado con ese nombre, partido o provincia.') {
  const q = $('#q'), s = $('#sug'); let k = -1;
  const ver = () => {
    const t = plano(q.value.trim()).split(/\s+/).filter(Boolean); k = -1;
    if (!t.length) { s.hidden = true; q.setAttribute('aria-expanded', 'false'); return; }
    const L = L0.filter(r => t.every(x => r.busca.some(w => w.startsWith(x))));
    s.innerHTML = L.length ? L.slice(0, 40).map(r => `<a role="option" href="${ir(r)}">${cara(r)}<span><b>${esc(r.n)}</b><br><small style="color:var(--mut)">${linea(r)}</small></span></a>`).join('') : `<p>${nada}</p>`;
    s.style.maxHeight = '340px'; s.style.overflowY = 'auto'; s.hidden = false; q.setAttribute('aria-expanded', 'true');
  };
  q.oninput = ver; q.onfocus = ver;
  q.onkeydown = e => { const o = $$('a', s); if (e.key === 'ArrowDown' || e.key === 'ArrowUp') { e.preventDefault(); k = (k + (e.key === 'ArrowDown' ? 1 : -1) + o.length) % o.length; o.forEach((a, i) => a.setAttribute('aria-selected', i === k)); o[k]?.scrollIntoView({ block: 'nearest' }); } else if (e.key === 'Enter') { (o[k] || o[0])?.click(); } else if (e.key === 'Escape') s.hidden = true; };
  document.addEventListener('click', e => { if (!e.target.closest('.find')) s.hidden = true; });
}

/* ---------- hemiciclo ---------- */
let hm = 'partido';
function escanos(n) {
  const F = Math.max(3, Math.round(Math.sqrt(n / 4.3))), r0 = 150, dr = 248 / (F - 1), R = [...Array(F)].map((_, i) => r0 + i * dr), tot = R.reduce((a, b) => a + b, 0); let c = R.map(r => Math.round(n * r / tot)); c[F - 1] += n - c.reduce((a, b) => a + b, 0);
  return R.flatMap((r, i) => [...Array(c[i])].map((_, j) => { const a = Math.PI * (1 - j / (c[i] - 1)); return { x: 420 + r * Math.cos(a), y: 415 - r * Math.sin(a), a, r }; })).sort((p, q) => q.a - p.a || p.r - q.r);
}
function dibujo(S, col, dice, num, txt, que, P, rad) { // con plano oficial, cada uno en su asiento; sin él, repartidos en arcos
  const t = (x, y, f, g) => `<text x="${x}" y="${y}" text-anchor="middle" font-size="${f}" font-weight="700">${num}</text><text x="${x}" y="${y + g * 1.5}" text-anchor="middle" font-size="${g}">${txt}</text>`, at = i => `style="fill:${col(S[i])}" data-id="${S[i].id}" tabindex="${i % 50 ? -1 : 0}" role="button" aria-label="${S[i].falta ? esc(S[i].n) + ', sin declaración publicada' : dice(i)}"`;
  if (!PL) return `<svg class="hemi" viewBox="0 -8 840 448" role="group" aria-label="Escaños coloreados por ${esc(que)}">${P.map((p, i) => `<circle cx="${p.x.toFixed(1)}" cy="${p.y.toFixed(1)}" r="${rad.toFixed(1)}" ${at(i)}/>`).join('')}${t(420, 386, 52, 19)}</svg>`;
  const [w, hh, rx] = PL.s, en = new Set(S.map(r => PL.d[r.co])), caja = ([x, y, g], ex) => `<rect x="${(x - w / 2).toFixed(1)}" y="${(y - hh / 2).toFixed(1)}" width="${w}" height="${hh}" rx="${rx}"${g ? ` transform="rotate(${g} ${x} ${y})"` : ''} ${ex}/>`;
  return `<svg class="hemi plano" style="max-width:${PL.v[2] > PL.v[3] * 1.2 ? 820 : 520}px" viewBox="${PL.v.join(' ')}" role="group" aria-label="Asientos reales coloreados por ${esc(que)}">${PL.a.map((p, i) => en.has(i) ? '' : caja(p, 'class="vac"')).join('')}${S.map((r, i) => PL.d[r.co] == null ? '' : caja(PL.a[PL.d[r.co]], at(i))).join('')}${t(...PL.t)}</svg>`;
}
function cerca(e) { // en el móvil los asientos son pequeños: vale tocar al lado
  let m = 16, c = null; $$('.hemi [data-id]').forEach(x => { const b = x.getBoundingClientRect(), d = Math.hypot(b.x + b.width / 2 - e.clientX, b.y + b.height / 2 - e.clientY); if (d < m) { m = d; c = x; } }); return c;
}
function hemiciclo() {
  const L = [...D.filter(r => r.fin), ...(K.faltan || []).map(r => ({ ...r, m: {}, falta: 1 }))].sort((a, b) => ORDEN.indexOf(a.pt) - ORDEN.indexOf(b.pt)), P = escanos(L.length), med = [{ id: 'partido', t: 'Partido', i: 'part' }, ...M.filter(m => !m.solo)];
  // dentro de cada partido se ordena por la medida para que se vea el reparto
  const dib = () => {
    const m = med.find(x => x.id === hm), S = [...L], cor = (m.id === 'sueldo' && K.cs) || m.cortes?.[K.id] || m.cortes, rad = Math.min(20, 248 / (Math.max(3, Math.round(Math.sqrt(L.length / 4.3))) - 1) * .371); if (hm !== 'partido') S.sort((a, b) => ORDEN.indexOf(a.pt) - ORDEN.indexOf(b.pt) || (m.g(b) ?? -1) - (m.g(a) ?? -1));
    const nivel = v => v == null ? 0 : m.u ? (v === 0 ? 0 : 1 + cor.slice(1).filter(c => v > c).length) : 1 + cor.filter(c => v >= c).length;
    const col = r => hm === 'partido' ? PART[r.pt] : `var(--r${Math.min(5, nivel(m.g(r)))})`;
    const con = hm === 'partido' ? 0 : L.filter(r => m.g(r) != null && (!m.u || m.g(r) > 0)).length;
    let ley;
    if (hm === 'partido') ley = ORDEN.map(p => [PART[p], `${p} (${L.filter(r => r.pt === p).length})`]);
    else if (m.u) { const c = cor; ley = [['var(--r0)', 'Ninguno'], ...c.slice(1).map((x, i) => { const de = c[i] + 1; return [`var(--r${i + 1})`, de === x ? `${x}` : `De ${de} a ${x}`]; }), [`var(--r${c.length})`, `${c.at(-1) + 1} o más`]]; }
    else { const c = cor; ley = [['var(--r0)', m.nada || 'No declara'], ['var(--r1)', `Menos de ${corto(c[0])}`], ...c.slice(1).map((x, i) => [`var(--r${i + 2})`, `Hasta ${corto(x)}`]), ['var(--r5)', `Más de ${corto(c.at(-1))}`]]; }
    pinta('hemiciclo', 'Hemiciclo', `<h1>El hemiciclo, por lo que declara</h1><p class="lead">${K.hemi}</p>
    <div id="hc" style="margin-top:14px">${selMedida(med, hm)}</div>
    <div class="panel">${dibujo(S, col, i => `${esc(S[i].n)}, ${esc(S[i].pt)}${hm === 'partido' ? '' : ', ' + valor(m, m.g(S[i]))}`, hm === 'partido' ? L.length : con, hm === 'partido' ? 'escaños' : m.u ? 'declaran alguno' : m.nada ? 'lo cobran' : 'lo declaran', m.t.toLowerCase(), P, rad)}
    <div class="legend">${ley.map(([c, t]) => `<span><i style="background:${c}"></i>${t}</span>`).join('')}</div></div>
    <p class="note">${PL && K.plano !== true ? K.plano : PL ? 'Es el asiento real de cada diputado, según el plano que publica el parlamento. Los que están vacíos no tienen a nadie o son de alguien sin declaración publicada.' : 'Los escaños van de izquierda a derecha por partido y, dentro de cada partido, de más a menos. No es el asiento real de cada uno' + (K.sinplano || '') + '.'} ${que(m)}</p>`, true);
    escuchaMedida($('#hc'), id => { hm = id; cierra(); dib(); });
    $('.hemi').onclick = e => { const c = e.target.closest('[data-id]') || cerca(e); if (c) abre(L.find(r => r.id === c.dataset.id), hm === 'partido' ? M[0] : m, c); };
    $('.hemi').onkeydown = e => { const c = e.target.closest('[data-id]'); if (!c) return; const n = e.key === 'ArrowRight' ? c.nextElementSibling : e.key === 'ArrowLeft' ? c.previousElementSibling : null; if (n?.dataset.id) { e.preventDefault(); n.focus(); } if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); c.dispatchEvent(new MouseEvent('click', { bubbles: true })); } };
  };
  dib();
}
function abre(r, m, el) {
  $$('.on').forEach(x => x.classList.remove('on')); el?.classList.add('on'); const s = $('#sheet');
  s.innerHTML = `<div class="r">${av(r)}<div><b>${esc(r.n)}</b><br><small style="color:var(--mut)">${sub(r)}${PL?.n[r.co] ? `. Escaño ${PL.n[r.co]}` : ''}</small></div><button class="x" aria-label="Cerrar">×</button></div>${r.falta ? '<p>Sin declaración publicada.</p>' : `<p class="big">${valor(m, m.g(r), true)}</p><small style="color:var(--mut)">${m.t}</small><a class="btn" href="${h('d/' + r.id)}">Ver todo lo que declara</a>`}`;
  s.hidden = false; s.style.animation = 'none'; s.offsetWidth; s.style.animation = ''; $('.x', s).onclick = cierra;
}
const cierra = () => { $('#sheet').hidden = true; $$('.on').forEach(x => x.classList.remove('on')); };

/* ---------- partidos ---------- */
let pm = 'patrimonio';
function partidos() {
  const A = D.filter(r => r.fin), med = M.filter(m => !m.solo), dib = () => { // A: solo quien tenía el escaño al acabar la legislatura (o lo tiene hoy)
    const m = medida(pm), W = 680, sig = m.id === 'patrimonio', din = m.eje === 'dinero', X0 = 8, X1 = W - 12;
    const conMed = ['patrimonio', 'liquido', 'cuentas', 'deuda', 'deudas', 'prestamos', 'otrosb', 'catastral', 'irpf'].includes(m.id);
    const top = Math.max(...A.map(r => m.g(r) ?? 0)), bajo = sig ? Math.min(0, ...A.map(r => m.g(r) ?? 0)) : 0, f = din ? v => Math.log10(1 + Math.max(0, v) / 1000) : v => Math.sign(v) * Math.sqrt(Math.abs(v)), min = f(bajo), max = f(top), x = v => X0 + (f(v) - min) / (max - min || 1) * (X1 - X0);
    let marcas = (sig ? [-3e5, -1e5, 0, 1e5, 5e5, 1e6, 2e6] : din ? [0, 1e4, 1e5, 1e6] : [0, 1, 5, 10, 20, 50]).filter(v => v <= top && v >= bajo); if (sig || din) { const L = [0]; for (const v of [...marcas.filter(v => v > 0), ...marcas.filter(v => v < 0).reverse()]) if (L.every(q => Math.abs(x(v) - x(q)) > 122)) L.push(v); marcas = L.sort((a, b) => a - b); }
    const eje = `<svg class="axis" viewBox="0 0 ${W} 30" aria-hidden="true">${marcas.map((v, i) => `<text x="${x(v)}" y="21" style="font-size:25px" text-anchor="${x(v) < 50 ? 'start' : x(v) > W - 58 ? 'end' : 'middle'}">${din || sig ? corto(v) : v}</text>`).join('')}</svg>`;
    const G = ORDEN.map(p => ({ p, L: A.filter(r => r.pt === p) })).filter(g => g.L.length).sort((a, b) => b.L.length - a.L.length);
    pinta('partidos', 'Partidos', `<h1>Partido a partido</h1><p class="lead">Cada punto es un diputado y la raya marca ${conMed ? 'al que queda justo en medio de su partido' : 'la media de su partido'}. ${K.filtros ? `Solo entran los ${A.length} que tenían el escaño al acabar la legislatura.` : 'Solo entran los que tienen el escaño ahora.'}</p>
    <div id="pc" style="margin-top:14px">${selMedida(med, pm)}</div><div class="panel">${eje}${G.map(({ p, L }) => {
      const V = L.map(r => [r, m.g(r) ?? (m.nada || sig ? null : 0)]).filter(v => v[1] != null).sort((a, b) => a[1] - b[1]), md = conMed ? mediana(V.map(v => v[1])) ?? 0 : V.reduce((a, v) => a + v[1], 0) / (V.length || 1), cub = {}, H = L.length > 60 ? 110 : L.length > 20 ? 72 : 40;
      const ptos = V.map(([r, v]) => { const cx = x(v), b = Math.round(cx / 9), n = cub[b] = (cub[b] || 0) + 1, lado = (n % 2 ? 1 : -1) * Math.floor(n / 2) * 8; return `<circle cx="${cx.toFixed(1)}" cy="${(H / 2 + Math.max(-H / 2 + 6, Math.min(H / 2 - 6, lado))).toFixed(1)}" r="5" fill="${PART[p]}" fill-opacity=".62" data-id="${r.id}"><title>${esc(r.n)}: ${valor(m, m.g(r))}</title></circle>`; }).join('');
      return `<div class="prow"><div class="t"><i style="background:${PART[p]}"></i><b>${p}</b><small>${plural(L.length, 'diputado', 'diputados')}</small><em>${m.u ? md.toLocaleString('es-ES', { maximumFractionDigits: 1 }) : corto(md)}</em></div><svg viewBox="0 0 ${W} ${H}" role="img" aria-label="${p}: ${m.u ? md.toLocaleString('es-ES', { maximumFractionDigits: 1 }) : corto(md)} ${conMed ? 'de mediana' : 'de media'}">${marcas.map(v => `<line x1="${x(v)}" x2="${x(v)}" y1="0" y2="${H}" stroke="var(--line)"/>`).join('')}${ptos}<line x1="${x(md)}" x2="${x(md)}" y1="2" y2="${H - 2}" stroke="var(--ink)" stroke-width="3.500" stroke-linecap="round"/></svg></div>`; }).join('')}${eje}</div>
    <p class="note">${conMed ? 'El número de la derecha es la mediana: la mitad del partido declara menos y la otra mitad, más. Aquí se usa en vez de la media porque unos pocos con mucho dinero la subirían y no diría cómo es un diputado normal.' : 'El número de la derecha es la media del partido.'} ${m.nada ? 'No cuenta a quien no cobra de la cámara o no tiene el dato.' : sig ? 'Está por debajo de cero quien debe más de lo que tiene.' : 'Quien no declara nada cuenta como cero.'}${conMed ? '' : ' Un solo diputado con mucho más que el resto la sube bastante, sobre todo en los partidos pequeños.'}${din ? ' La escala va de diez en diez veces para que se vean tanto los saldos pequeños como los grandes.' : ''} ${que(m)}</p>`, true);
    escuchaMedida($('#pc'), id => { pm = id; cierra(); dib(); });
    $$('.prow svg').forEach(s => s.onclick = e => { const c = e.target.closest('circle'); if (c) abre(porId.get(c.dataset.id), m, c); });
  }; dib();
}

/* ---------- inmuebles ---------- */
function inmuebles() {
  const T = {}, P = {}, H = {}; let n = 0, parte = 0, conPc = 0;
  D.forEach(r => ult(r).s.inm.forEach(x => { let k = 0; for (const t in x.t) { T[t] = (T[t] || 0) + x.t[t]; k += x.t[t]; } n += k; if (x.p) P[x.p] = (P[x.p] || 0) + k; if (x.h) H[x.h] = (H[x.h] || 0) + 1; if (x.pc) { conPc++; if (x.pc < 100) parte++; } }));
  const top = Object.entries(P).filter(([p]) => p !== 'Extranjero').sort((a, b) => b[1] - a[1]), mx = top[0]?.[1], hs = Object.entries(H).sort((a, b) => b[1] - a[1]), hx = hs[0]?.[1], hay = Object.values(H).reduce((a, b) => a + b, 0) > n * .3;
  const NH = { compra: 'Comprados', herencia: 'Heredados', 'donación': 'Donados', 'autoconstrucción': 'Construidos por ellos' };
  const barras = L => `<div class="bars">${L.map(([k, v, m]) => `<div><span class="k">${k}</span><span><span class="t" style="display:block;width:${v / m * 100}%"></span></span><span class="q">${nf.format(v)}</span></div>`).join('')}</div>`;
  pinta('inmuebles', 'Inmuebles', `<h1>${nf.format(n)} casas, garajes, locales y fincas</h1><p class="lead">Lo que suman los ${D.length} diputados en su última declaración. ${parte / conPc > .5 ? 'Muchos son solo una parte: en' : 'Algunos son solo una parte: en'} ${Math.round(parte / conPc * 100)} de cada 100 casos en que indican el porcentaje, no son dueños del todo.</p>
  <section><div class="types">${['vivienda', 'garaje', 'trastero', 'local', 'terreno', 'otro'].map(t => `<div>${ico(t)}<b>${nf.format(T[t] || 0)}</b><span>${TIPO[t][1]}</span></div>`).join('')}</div></section>
  <div class="cols">${top.length ? '' : '<section><div class="hd"><h2>Dónde están</h2></div><p class="none">La declaración no pregunta en qué provincia está cada uno.</p></section>'}<section${top.length ? '' : ' hidden'}><div class="hd"><h2>Dónde están</h2></div><div class="panel" id="pv">${barras(top.slice(0, 12).map(([k, v]) => [k, v, mx]))}${top.length > 12 ? `<button class="more">Ver las ${top.length} provincias</button>` : ''}</div><p class="note">${P.Extranjero ? `${plural(P.Extranjero, 'está', 'están')} en el extranjero. ` : ''}Hay más donde hay más diputados.</p></section>
  <section>${hay ? `<div class="hd"><h2>Cómo los consiguieron</h2></div><div class="panel">${barras(hs.map(([k, v]) => [NH[k], v, hx]))}</div><p class="note">Cuenta cada línea de la declaración en la que lo indican.</p>` : ''}
  <div class="hd"${hay ? ' style="margin-top:30px"' : ''}><h2>Quién declara más viviendas</h2></div><ol class="rank">${[...D].sort((a, b) => b.m.viv - a.m.viv).slice(0, 5).map((r, i) => `<li><a href="${h('d/' + r.id)}"><span class="n">${i + 1}</span>${av(r)}<span class="who"><b>${esc(r.n)}</b><small>${sub(r)}</small></span><span class="v">${r.m.viv}</span></a></li>`).join('')}</ol></section></div>`);
  if ($('#pv .more')) $('#pv .more').onclick = () => { $('#pv').innerHTML = barras(top.map(([k, v]) => [k, v, mx])); };
}

/* ---------- ficha ---------- */
const ult = r => { const L = [...r.todo].reverse().filter(d => d.m); return L.find(d => !d.nd) || L[0]; }; // la más reciente que se ha podido leer, sea de la institución que sea
const T_DOC = ['Declaración inicial', 'Cambio comunicado', 'Declaración final'];
const donut = pc => { const R = 19, c = 2 * Math.PI * R; return `<svg class="pc" viewBox="0 0 46 46" role="img" aria-label="Tiene el ${pc} %"><circle cx="23" cy="23" r="${R}" fill="none" stroke="var(--line)" stroke-width="5"/><circle cx="23" cy="23" r="${R}" fill="none" stroke="var(--inm)" stroke-width="5" stroke-dasharray="${c * pc / 100} ${c}" transform="rotate(-90 23 23)"/><text x="23" y="27" text-anchor="middle">${pc < 1 ? '<1' : Math.round(pc)}%</text></svg>`; };
const nombreInm = t => { const p = Object.entries(t).map(([k, n]) => n > 1 ? `${n} ${TIPO[k][1]}` : TIPO[k][0]); const s = p.length > 1 ? p.slice(0, -1).join(', ') + ' y ' + p.at(-1) : p[0]; return s[0].toUpperCase() + s.slice(1); };
function comparado(m, v) { if (v == null) return ''; const L = D.map(r => m.g(r) ?? 0), menos = L.filter(x => x < v).length / L.length; return menos >= .5 ? `Más que ${Math.round(menos * 100)} de cada 100 diputados` : `Menos que ${Math.round(L.filter(x => x > v).length / L.length * 100)} de cada 100 diputados`; }
function ficha(id, i) {
  const r = porId.get(id); if (!r) return noHay();
  const TD = r.todo, con = TD.map((d, j) => [d, j]).filter(([d]) => d.m), j = i ?? TD.indexOf(ult(r)), d = TD[j], s = d.s, m = d.m, KD = d.oi ? INST.find(k => k.id === d.oi) || { id: 'local', catastral: 1 } : K, enl = x => x.oi ? x.u : FUENTE + x.u;
  const quieto = i != null, her = new Set(d.h || []), HN = { inm: 'inmuebles', val: 'inversiones', otros: 'otros bienes', veh: 'vehículos', pre: 'préstamos', dep: 'cuentas', irpf: 'IRPF' };
  const lista = a => a.length > 1 ? a.slice(0, -1).join(', ') + ' y ' + a.at(-1) : a[0];
  const antes = TD.slice(0, j + 1).filter(x => x.m).reverse(), GEN = { Casado: 'Casado/a', Soltero: 'Soltero/a', Divorciado: 'Divorciado/a', Viudo: 'Viudo/a', Separado: 'Separado/a' };
  const civ = k => { const v = antes.find(x => x[k])?.[k]; return GEN[v] || v; };
  const oficial = K.id === 'canarias' ? `${FUENTE}/composicion/diputados/diputado/${r.co}/` : K.id === 'cataluna' ? `${FUENTE}/web/composicio/diputats-fitxa/index.html?p_codi=${r.co}&p_legislatura=15` : K.ficha ? FUENTE + K.ficha(r) : K.id === 'andalucia' ? `${FUENTE}/webdinamica/portal-web-parlamento/composicionyfuncionamiento/organosparlamentarios/pleno.do?codmie=${r.co}&nlegis=13&codorg=3` : `${FUENTE}/es/busqueda-de-diputados?p_p_id=diputadomodule&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_diputadomodule_mostrarFicha=true&codParlamentario=${r.co}&idLegislatura=XV&mostrarAgenda=false`;
  const avisos = [];
  if (d.fu) avisos.push('No le cabía todo en las tablas y puso parte de sus bienes o deudas en otros apartados del documento. Están incluidos aquí.');
  if (d.falta) avisos.push('El Congreso publicó este documento sin las páginas 2 y 4. Los inmuebles, cuentas y préstamos que ves son los de su declaración anterior.');
  else if (d.h?.length && d.par) avisos.push(`En este documento solo puso lo que cambiaba. ${lista([...new Set(d.h.map(k => HN[k]))]).replace(/^./, c => c.toUpperCase())}: lo último que había declarado.`);
  if (d.bl?.length) avisos.push(`En este documento dejó en blanco un apartado que antes rellenaba: ${lista(d.bl.map(k => HN[k]))}.`);
  if (d.oi) avisos.push(`${d.ft ? `Declaración sin día exacto: ${d.ft}` : `Declaración presentada en ${mesAnio(d.f).toLowerCase()}`}. ${d.o}. ${j === TD.indexOf(ult(r)) ? 'Es la más reciente que hay de esta persona.' : 'El patrimonio de arriba es el de la más reciente.'}`);
  if (d.nt) avisos.push(esc(d.nt));
  if (d.nd) avisos.push(d.nd === 3 ? 'Este formulario no pregunta cuánto dinero tenía en cuentas.' : d.nd > 1 ? 'Este resumen no dice cuánto dinero tenía en cuentas ni cuánto debía.' : 'Este formulario no dice cuánto debe, aunque tuviera préstamos.');
  if (r.pend && d === ult(r)) avisos.push('Repite como diputado y su declaración final es la misma que ha presentado para la legislatura nueva. El Congreso aún no la ha publicado; esto es lo último que se conoce.');
  const pasivo = m.deu || 0, activo = (m.dep || 0) + (m.inv || 0), mx = Math.max(activo, pasivo, 1);
  const tot = {}; s.inm.forEach(x => { for (const t in x.t) tot[t] = (tot[t] || 0) + x.t[t]; });
  const inmueble = x => `<li class="it"><span class="ic">${ico(Object.keys(x.t).sort((a, b) => Object.keys(TIPO).indexOf(a) - Object.keys(TIPO).indexOf(b))[0])}</span><span><b>${nombreInm(Object.fromEntries(Object.entries(x.t).sort((a, b) => Object.keys(TIPO).indexOf(a[0]) - Object.keys(TIPO).indexOf(b[0]))))}</b><small>${[x.l && x.p && x.p !== 'Extranjero' ? `${esc(x.l)} (${esc(x.p)})` : esc(x.l || x.p || ''), x.y ? `desde ${x.y}` : ''].filter(Boolean).join(', ')}</small><small>${[x.h ? { compra: 'Por compra', herencia: 'Por herencia', 'donación': 'Por donación', 'autoconstrucción': 'Autoconstrucción' }[x.h] : '', x.d ? { 'nuda propiedad': 'nuda propiedad, sin derecho a usarlo', usufructo: 'usufructo, solo el uso', gananciales: 'bien ganancial', multipropiedad: 'propiedad compartida', 'derecho de superficie': 'derecho de superficie' }[x.d] : ''].filter(Boolean).join(', ').replace(/^./, c => c.toUpperCase())}</small>${x.q ? `<small class="q">${esc(x.q)}</small>` : ''}${vale(x)}</span>${x.pc ? donut(x.pc) : '<span></span>'}</li>`;
  const sumI = s.inm.reduce((a, x) => a + (x.va || 0), 0), realI = s.inm.every(x => x.vr);
  const pic = Object.entries(tot).flatMap(([t, n]) => n > 6 ? [`<span title="${TIPO[t][1]}">${ico(t)}</span><em>× ${n}</em>`] : Array(n).fill(`<span title="${TIPO[t][0]}">${ico(t)}</span>`)).join('') + s.veh.map(() => `<span class="v" title="vehículo">${ico('coche')}</span>`).join('');
  const it = (ic, t, sm, v, col, ex = '') => `<li class="it"><span class="ic" style="${col ? `color:var(--${col});background:color-mix(in srgb,var(--${col}) 15%,var(--card))` : ''}">${ico(ic)}</span><span><b>${esc(t)}</b>${sm ? `<small>${sm}</small>` : ''}</span>${v != null ? `<span class="v">${v}</span>` : '<span></span>'}${ex}</li>`;
  const sec = (t, sum, cuerpo, vacio, extra = '') => `<section><div class="hd"><h2>${t}</h2>${sum ? `<span class="sum">${sum}</span>` : ''}</div>${cuerpo ? `<ul class="items ${extra}">${cuerpo}</ul>` : `<p class="none">${vacio}</p>`}</section>`;
  const inv = [...s.val, ...s.otros.filter(x => !x.n)], raros = s.otros.filter(x => x.n);
  const NR = { salario: 'Sueldo u honorarios', dividendos: 'Dividendos', intereses: 'Intereses', otras: 'Otros ingresos' };
  const ing = d.ren.map(x => it('ingreso', x.d || NR[x.k], NR[x.k], x.v != null ? eur(x.v) + (x.per ? '<small>al mes</small>' : '') : null, 'cta')).join('') + raros.map(x => it(x.n === 'seguro' ? 'deuda' : 'ingreso', x.d, x.n === 'seguro' ? 'Seguro de vida: es la cobertura, no dinero ahorrado' : 'Lo puso en «otros bienes, rentas o derechos»', x.v != null ? eur(x.v) : null, 'veh')).join('');
  pinta('inicio', r.n, `<button class="back">${ico('atras')}Volver</button>
  <div class="head">${av(r)}<div><h1>${esc(r.n)}</h1><p>${esc(r.pt)}${r.fe && r.fe !== r.pt ? ` (${esc(r.fe)})` : ''}, escaño por ${esc(r.pr)}</p>${r.xvi ? '<span class="tag">Repite en la legislatura nueva</span>' : ''}${(r.tb || []).map(([i, d, t]) => `<a class="tag" href="#/${i}/d/${d}">También: ${esc(t)}</a>`).join('')}</div></div>
  <div class="quien">${r.bio ? `<ul class="bio">${r.bio.map((b, n) => `<li${n > 2 ? ' hidden' : ''}>${esc(b)}</li>`).join('')}</ul>${r.bio.length > 3 ? '<button type="button" class="lnk" id="bio">Ver toda su biografía</button>' : ''}` : ''}
    <dl><div><dt>Grupo</dt><dd>${esc(r.g)}</dd></div><div><dt>En el escaño</dt><dd>${!r.a ? 'En esta legislatura' : `${r.b ? 'Del' : 'Desde el'} ${fecha(r.a)}`}${r.b ? ` al ${fecha(r.b)}` : ''}</dd></div>${civ('civ') ? `<div><dt>Estado civil</dt><dd>${civ('civ')}</dd></div>` : ''}${civ('reg') && /Casad|Pareja/.test(civ('civ') || '') ? `<div><dt>Régimen económico</dt><dd>${civ('reg')}</dd></div>` : ''}</dl>
    <a class="btn sec" href="${oficial}" target="_blank" rel="noopener">Ver su página y su foto</a></div>
  ${sueldo(r)}
  ${patri(r) == null ? '' : `<section class="pat"><div class="hd"><h2>Patrimonio total</h2><span class="sum">${r.m.cae != null || (r.m.vh && K.id !== 'andalucia') ? 'unos ' : ''}${eur(patri(r)).replace('-', '−')}</span></div><div class="panel"><ul class="nom">${[['Dinero en cuentas', r.m.dep, 'cta'], ['Inversiones', r.m.inv, 'inv'], ['Otros bienes', r.m.otr, 'inv'], [(r.m.can ? 'Inmuebles a su nombre' : 'Inmuebles') + (r.m.cae != null ? ', valor aproximado' : ''), r.m.cat ?? r.m.cae, 'inm'], ['Vehículos' + (K.id === 'andalucia' ? '' : ', valor aproximado'), r.m.vh, 'veh'], ['Préstamos', r.m.deu ? -r.m.deu : null, 'deu']].filter(x => x[1]).map(([t, v, c]) => `<li><i style="background:var(--${c})"></i><span><b>${t}</b></span><span class="v">${v < 0 ? '−' : ''}${eur(Math.abs(v))}</span></li>`).join('')}</ul></div><p class="note">${r.m.cae != null ? APROX(ult(r).oi) + (r.m.can ? ` ${r.m.can === 1 ? 'Otro inmueble es' : `Otros ${r.m.can} inmuebles son`} de una sociedad suya${r.m.cas ? ` y ${r.m.can === 1 ? 'vale' : 'valen'} ${unos(r.m.cas)}` : ''}. No se suma${r.m.can === 1 ? '' : 'n'} aparte porque ya está${r.m.can === 1 ? '' : 'n'} dentro de lo que valen sus participaciones, en Inversiones.` : '') + (r.m.caf ? ` ${plural(r.m.caf, 'inmueble se queda', 'inmuebles se quedan')} sin valor.` : '') : K.resumen ? 'Es lo que valen sus bienes menos lo que debe, con las cifras de su última declaración.' : 'Los inmuebles cuentan por el valor que declara, que suele ser menor que el de mercado, y solo por la parte que es suya.'}${r.m.vh ? ' ' + VH() : ''}</p></section>`}
  <div class="hd dec"><h2>Lo que declara tener</h2></div>
  <div class="dates" role="group" aria-label="Declaración que se muestra">${con.map(([x, k]) => `<button type="button" data-j="${k}" aria-pressed="${k === j}"><b>${mes(x)}</b><small>${x.oi ? x.oi === K.id ? x.o.split(', ')[1].replace(' legislatura', '').replace(/^/, 'Legislatura ') : x.oc || INST.find(q => q.id === x.oi).l : T_DOC[x.t].replace('Declaración ', '').replace(/^./, c => c.toUpperCase())}</small></button>`).join('')}</div>
  ${avisos.map(a => `<div class="warn">${ico('info')}<span>${a}</span></div>`).join('')}
  ${d.sum ? `<div class="panel"><ul class="nom">${[['Inmuebles', d.sum[0], 'inm'], ['Otros bienes', d.sum[1], 'inv'], ['Deudas', d.sum[2], 'deu']].map(([t, v, c]) => `<li><i style="background:var(--${c})"></i><span><b>${t}</b></span><span class="v">${v == null ? 'En blanco' : eur(v)}</span></li>`).join('')}</ul></div><p class="note">${K.solo}</p>` : `<div class="panel bal"><div><div class="l"><span>Dinero e inversiones</span><b>${eur(activo || null)}</b></div><div class="track">${m.dep ? `<span style="width:${m.dep / mx * 100}%;background:var(--cta)"></span>` : ''}${m.inv ? `<span style="width:${m.inv / mx * 100}%;background:var(--inv)"></span>` : ''}</div>
    <div class="l" style="margin-top:14px"><span>Préstamos pendientes</span><b>${d.nd && d.nd !== 3 ? 'No se sabe' : eur(m.deu)}</b></div><div class="track">${m.deu ? `<span style="width:${m.deu / mx * 100}%;background:var(--deu)"></span>` : ''}</div>
    <div class="keys"><span><i style="background:var(--cta)"></i>Cuentas</span><span><i style="background:var(--inv)"></i>Inversiones</span><span><i style="background:var(--deu)"></i>Préstamos</span></div></div>
    <div><div class="l"><span>Inmuebles y vehículos</span><b>${m.inm + m.veh || 'Ninguno'}</b></div><div class="pict">${pic}</div>${sumI ? `<p class="note" style="margin-top:9px">Los inmuebles valen ${realI ? eur(sumI) : unos(sumI)}</p>` : ''}</div></div>
${sec('Inmuebles', m.inm ? sumI ? realI ? eur(sumI) : unos(sumI) : plural(m.inm, 'inmueble', 'inmuebles') : '', s.inm.filter(x => x.s !== 's').map(inmueble).join('') || (s.inm.length ? '<li class="it solo"><span>A su nombre no declara ninguno.</span></li>' : ''), 'No declara ningún inmueble.', 'two')}
  ${s.inm.some(x => x.s === 's') ? `<h3 class="soc">A nombre de una sociedad suya</h3><ul class="items two">${s.inm.filter(x => x.s === 's').map(inmueble).join('')}</ul>` : ''}
  ${s.inm.length ? `<p class="note">${KD.aprox ? 'El precio es aproximado: el valor catastral medio de ese tipo de inmueble en su provincia, según el Catastro. Se fija en torno a la mitad del precio de mercado. Si la declaración pone el valor, se usa ese.' : KD.id === 'cataluna' ? 'Es el valor que declara: el catastral o el de compra, el que sea más alto.' : KD.id === 'local' ? (s.inm.some(x => x.vc != null) ? 'Es el valor que declara, que puede ser el catastral o el de mercado. Si no lo pone, es el valor catastral medio de su provincia.' : 'El precio es aproximado: la declaración no lo dice, así que es el valor catastral medio de ese tipo de inmueble en su provincia, según el Catastro. Se fija en torno a la mitad del precio de mercado.') : s.inm.some(x => x.va != null && !x.vr) ? (s.inm.some(x => x.vr) ? 'Es el valor catastral que declara. Los que llevan «unos» no lo ponen: es el valor catastral medio de ese tipo de inmueble en su provincia.' : 'No pone cuánto valen. Es el valor catastral medio de ese tipo de inmueble en ' + (KD.esp ? 'España' : 'su provincia') + ', según el Catastro, que se fija en torno a la mitad del precio de mercado.') : 'Es el valor catastral que declara. Se fija en torno a la mitad del precio de mercado.'}</p>` : ''}
  ${sec('Dinero en cuentas', eur(m.dep), s.dep ? it('cuenta', s.dep.d || 'Cuentas y depósitos', comparado(TM.find(x => x.id === 'cuentas'), m.dep) + suya(s.dep), null, 'cta') : '', d.nd === 3 ? 'El formulario no lo pregunta.' : d.nd > 1 ? 'El resumen no dice cuánto tiene.' : 'No declara dinero en cuentas.')}
  ${sec('Inversiones y otros bienes', m.inv ? eur(m.inv) : '', inv.map(x => it('inversion', x.d || 'Sin descripción', suya(x).slice(4), x.v != null ? eur(x.v) : 'Sin valor', 'inv')).join(''), d.nd === 2 ? 'El resumen no lo dice.' : 'No declara acciones, fondos ni planes de pensiones.', 'two')}
  ${s.part ? `<p class="note">Sociedades participadas por las suyas: ${esc(s.part)}</p>` : ''}
  ${sec('Vehículos', m.vh ? (s.veh.some(x => x.va && !x.vr) ? unos(m.vh) : eur(m.vh)) : '', s.veh.map(x => it('coche', x.d || 'Vehículo', [x.y ? `Desde ${x.y}` : '', x.vt ? `Su ${x.va * 2 - x.vt < 2 && x.va * 2 - x.vt > -2 ? 'mitad' : 'parte'}, de ${(x.vr ? eur(x.vt) : unos(x.vt)).replace(/ €/, '\u00a0€')}` : ''].filter(Boolean).join('<br>'), x.va ? (x.vr ? eur(x.va) : unos(x.va)) : x.v != null ? eur(x.v) : null, 'veh')).join(''), KD.id === 'andalucia' ? 'No declara ninguno que valga más de 6.000 €.' : 'No declara ningún vehículo.', 'two')}
  ${s.veh.some(x => x.va && !x.vr) ? '<p class="note">La declaración no dice cuánto valen. Es lo que valían ese año según las tablas de Hacienda: el precio de nuevo menos lo que pierden por cada año.</p>' : ''}
  ${sec('Préstamos', m.deu ? eur(m.deu) : '', s.pre.map(x => { const pag = x.c && x.p != null && x.p <= x.c ? (1 - x.p / x.c) * 100 : null; return it('deuda', x.d || 'Préstamo', x.y ? `Desde ${x.y}${suya(x, ' que faltan')}` : suya(x, ' que faltan').slice(4), x.p != null ? eur(x.p) : 'Sin dato', 'deu', pag != null ? `<div class="pg"><div role="img" aria-label="Pagado el ${Math.round(pag)} %"><i style="width:${pag}%"></i></div><p>Pagado el ${Math.round(pag)} % de ${eur(x.c)}</p></div>` : x.n ? `<div class="pg"><p>Pone ${eur(x.c)} concedidos y más pendiente que eso. Parece una errata del documento.</p></div>` : ''); }).join(''), d.nd && d.nd !== 3 ? 'El formulario no dice cuánto debe.' : 'No declara préstamos.', 'two')}
  ${d.obl ? `<h3 style="margin:18px 0 10px">Otras obligaciones</h3><ul class="items two">${d.obl.map(x => it('deuda', x, '', null, 'deu')).join('')}</ul>` : ''}
  ${KD.catastral && !ing && m.irpf == null ? '' : sec(KD.catastral && !d.ren.length && m.irpf == null ? 'Seguros de vida y otros' : 'Ingresos e impuestos', '', ing + (m.irpf != null ? it('irpf', m.irpf < 0 ? 'IRPF: le devolvieron' : 'IRPF pagado', 'Del año anterior a la declaración', eur(Math.abs(m.irpf)), 'veh') : ''), 'No declara otros ingresos.', 'two')}
  ${KD.ing ? `<p class="note">${KD.ing}</p>` : KD.catastral ? '' : KD.id === 'canarias' ? '<p class="note">Son los ingresos netos del año anterior a la declaración.</p>' : '<p class="note">El sueldo de diputado está arriba, aparte, porque el formulario pide no incluirlo.</p>'}`}
  ${evolucion(r)}
  ${TD.some(x => x.ob) ? `<section><div class="hd"><h2>Lo que explica</h2></div>${TD.filter(x => x.ob).map(x => `<blockquote class="panel"><p>${esc(x.ob)}</p><cite>Observaciones de la declaración: ${dia(x)}</cite></blockquote>`).join('')}</section>` : ''}
  <section><div class="hd"><h2>Documentos oficiales</h2></div><ul class="docs">${[...TD].reverse().map(x => `<li><a href="${enl(x)}" target="_blank" rel="noopener"><i>${ico('pdf')}</i><span><b>${K.web || x.oi || K.resumen ? 'Declaración de bienes' : T_DOC[x.t]}</b><small>${x.ft ? mes(x) : fecha(x.f)}${x.oi ? `. ${x.o}${x.sum ? `. Publica solo las sumas: inmuebles, ${eur(x.sum[0])}; otros bienes, ${eur(x.sum[1])}; deudas, ${eur(x.sum[2])}` : x.no ? `. ${x.no}` : x.m ? '' : '. Solo en PDF'}` : ''}${x.r ? '. Una hoja que remite a la declaración de la legislatura nueva' : x.falta ? '. Publicada sin las páginas 2 y 4' : x.obs ? '. Incluye observaciones del diputado' : ''}</small></span><span class="go">${K.web || (x.oi === 'local' && !/\.pdf/i.test(x.u)) ? 'Abrir' : 'Abrir PDF'}</span></a></li>`).join('')}${(r.mas || []).map(([t, u, q]) => `<li><a href="${FUENTE}${u}" target="_blank" rel="noopener"><i>${ico('pdf')}</i><span><b>${t}</b><small>${q}</small></span><span class="go">Abrir</span></a></li>`).join('')}${(r.eco || []).map(x => `<li><a href="${FUENTE}${x.u}" target="_blank" rel="noopener"><i>${ico('pdf')}</i><span><b>Intereses económicos</b><small>${dia(x)}. Trabajos anteriores, regalos, donaciones y otros intereses</small></span><span class="go">Abrir PDF</span></a></li>`).join('')}</ul></section>
  <section><div class="acts"><button class="btn sec" id="comp">${ico('compartir')}Compartir esta ficha</button></div></section>`, quieto);
  const bb = $('#bio'); if (bb) bb.onclick = () => { $$('.bio li').forEach(l => l.hidden = false); bb.remove(); };
  $('.back').onclick = () => prev ? history.back() : location.hash = h();
  $$('.dates button').forEach(b => b.onclick = () => ficha(id, +b.dataset.j));
  const act = $('.dates [aria-pressed=true]'); if (act) act.parentElement.scrollLeft = act.offsetLeft - act.parentElement.offsetLeft - 60;
  $('#comp').onclick = async e => { const u = location.href.split('#')[0] + h('d/' + r.id); try { if (navigator.share) await navigator.share({ title: `Qué tiene ${r.n}`, url: u }); else { await navigator.clipboard.writeText(u); e.target.textContent = 'Enlace copiado'; } } catch { } };
}
const eur2 = v => v.toLocaleString('es-ES', { minimumFractionDigits: 2, maximumFractionDigits: 2, useGrouping: 'always' }) + ' €';
function sueldo(r) {
  const s = r.su; if (!s) return ''; if (s.l || s.x || s.q) return sueldoGen(s); if (s.y) return sueldoAnual(r, s); if (K.id === 'canarias') return sueldoCanarias(r, s); const AND = K.id === 'andalucia';
  if (s.no) return `<section class="sue"><div class="hd"><h2>Lo que cobra</h2></div><p class="none">Según su nómina de ${MES[+s.f.slice(5, 7) - 1]}, no cobra sueldo del Parlamento.</p></section>`;
  const P = [...(s.g ? [[s.g[0], s.g[1], 'cta', `Lo paga ${AND ? 'la Junta' : 'el Gobierno'}, en vez del sueldo de diputado`]] : [['Sueldo base', s.b, 'cta', 'Igual para todos los diputados']]), ...(s.c || []).map(([t, v]) => [t, v, 'inv', t.startsWith('Antig') ? 'Se la pagan por sus años de servicio' : 'Complemento por el cargo']), ...(s.i ? [['Indemnización para gastos', s.i, 'veh', `${r.pr === 'Madrid' ? 'Menor por tener el escaño por Madrid' : 'Mayor por tener el escaño fuera de Madrid'}. No paga impuestos`]] : [])];
  const antes = s.f < '2026';
  return `<section class="sue"><div class="hd"><h2>Lo que cobra</h2><span class="sum">${eur(s.a)} al año</span></div>
  <div class="panel"><div class="l"><span>${AND ? s.np === 12 ? 'Cada mes, en 12 pagas' : 'Cada mes, más dos pagas extra' : s.g ? 'Cada mes' : 'En cada una de las 14 pagas'}</span><b>${eur(s.t)}</b></div><div class="track">${P.map(([, v, c]) => `<span style="width:${v / s.t * 100}%;background:var(--${c})"></span>`).join('')}</div>
  <ul class="nom">${P.map(([t, v, c, q]) => `<li><i style="background:var(--${c})"></i><span><b>${esc(t)}</b><small>${q}</small></span><span class="v">${eur2(v)}</span></li>`).join('')}</ul>
  ${s.h ? `<details><summary>${plural(s.h.length, 'cargo con complemento', 'cargos con complemento')} en la legislatura</summary><ul>${s.h.map(([t, a, b]) => `<li>${esc(t)}<small>${b ? `${mesAnio(a)} a ${mesAnio(b).toLowerCase()}` : `Desde ${mesAnio(a).toLowerCase()}`}</small></li>`).join('')}</ul></details>` : ''}</div>
  ${AND ? `<p class="note">${s.g ? 'Cantidad oficial de 2026 para ese cargo, antes de impuestos.' : `Es lo que pone en su nómina de ${MES[+s.f.slice(5, 7) - 1]}, que publica el Parlamento, antes de impuestos.${s.n ? ` Ese mes le quedaron ${eur2(s.n)} netos.` : ''} Aparte cobra dietas por desplazamiento.`}</p>` : `<p class="note">Antes de impuestos, con los cargos que tenía el ${fecha(s.f)}${antes ? ', al dejar el escaño, y las cuantías de 2026 (entonces eran algo menores)' : ' y las cuantías de 2026'}. Es un cálculo con las <a href="${FUENTE}/cem/regecodip" target="_blank" rel="noopener">cantidades oficiales</a>, no su nómina.${s.g ? ' El sueldo del Gobierno son 12 pagas al año; la indemnización se cuenta en 14.' : ''}</p>`}</section>`;
}
function evolucion(r) {
  const P = r.todo.filter(d => d.m); if (P.length < 2) return r.pend ? '' : `<section><div class="hd"><h2>Cómo ha cambiado</h2></div><p class="none">${r.todo.length > 1 ? 'Sus declaraciones anteriores están abajo, en los documentos oficiales. Todavía no se han pasado a este gráfico.' : 'Solo hay una declaración publicada, así que todavía no se puede comparar.'}</p></section>`;
  const t0 = +new Date(P[0].f), t1 = +new Date(P.at(-1).f), W = 340, H = 120;
  const G = [['Dinero en cuentas', 'dep', 'cta', 'dep'], ['Inversiones y otros bienes', 'inv', 'inv', 'val'], ['Préstamos pendientes', 'deu', 'deu', 'pre'], ['Inmuebles', 'inm', 'inm', 'inm']].map(([t, k, c, h]) => {
    const V = P.filter(d => (k !== 'dep' || d.m.dep != null) && (k !== 'deu' || !d.nd || d.nd === 3) && (k !== 'inv' || d.nd !== 2)).map(d => ({ f: d.f, v: d.m[k] ?? 0, h: d.h?.includes(h) })), mx = Math.max(0, ...V.map(v => v.v)); if (!mx || V.length < 2) return '';
    const x = f => t1 === t0 ? W / 2 : 14 + (new Date(f) - t0) / (t1 - t0) * (W - 28), y = v => 98 - v / mx * 66, a = V[0], b = V.at(-1), fm = v => k === 'inm' ? nf.format(v) : corto(v), dif = b.v - a.v;
    const l = V.map((v, i) => `${i ? 'L' : 'M'}${x(v.f).toFixed(1)} ${y(v.v).toFixed(1)}`).join('');
    return `<div class="panel"><h3>${t}</h3><small style="color:var(--mut)">${dif === 0 ? 'Sin cambios' : `${fm(Math.abs(dif))} ${dif > 0 ? 'más' : 'menos'} que al principio`}</small><svg viewBox="0 0 ${W} ${H}" role="img" aria-label="${t}: ${V.map(v => `${mesAnio(v.f)}, ${fm(v.v)}`).join('; ')}"><line x1="0" x2="${W}" y1="98" y2="98" stroke="var(--line)"/><path d="${l}L${x(b.f)} 98L${x(a.f)} 98Z" fill="var(--${c})" opacity=".12"/><path d="${l}" fill="none" stroke="var(--${c})" stroke-width="2.500" stroke-linejoin="round"/>${V.map(v => `<circle cx="${x(v.f)}" cy="${y(v.v)}" r="5" fill="${v.h ? 'var(--card)' : `var(--${c})`}" stroke="${v.h ? `var(--${c})` : 'var(--card)'}" stroke-width="2"><title>${mesAnio(v.f)}: ${fm(v.v)}${v.h ? ' (no lo volvió a declarar)' : ''}</title></circle>`).join('')}<text class="b" x="4" y="${y(a.v) - 11}">${fm(a.v)}</text><text class="b" x="${W - 4}" y="${y(b.v) - 11}" text-anchor="end">${fm(b.v)}</text><text x="4" y="115">${mesAnio(a.f)}</text><text x="${W - 4}" y="115" text-anchor="end">${mesAnio(b.f)}</text></svg></div>`;
  }).join('');
  const hueco = P.some(d => d.h?.length);
  return `<section><div class="hd"><h2>Cómo ha cambiado</h2></div>${G ? `<div class="evo">${G}</div>` : ''}${hueco ? '<p class="note">Un punto hueco indica que en ese documento no repitió el dato y se mantiene el anterior.</p>' : ''}</section>`;
}
const noHay = () => pinta('inicio', 'No encontrado', '<h1>Esta ficha no existe</h1><p class="lead">Puede que el enlace esté mal copiado. Búscalo por su nombre en el inicio.</p><p style="margin-top:18px"><a class="btn" href="${h()}">Ir al buscador</a></p>');

/* ---------- los datos ---------- */
function datos() {
  if (K.id === 'andalucia') return datosAndalucia(); if (K.id === 'cataluna') return datosCataluna(); if (K.id === 'canarias') return datosCanarias(); if (K.notas) return datosGen();
  const n = D.reduce((a, r) => a + r.docs.length, 0), p = D.filter(r => r.pend).length;
  pinta('datos', 'Los datos', `<div class="prose"><h1>De dónde sale todo esto</h1><p class="lead">De las ${n} declaraciones de bienes y rentas que el Congreso ha publicado de los ${D.length} diputados de la XV Legislatura.</p>
  <h2>Cómo se han leído</h2><p>El Congreso las publica escaneadas, una por una y sin una tabla con los datos. Un programa ha leído cada casilla con dos lectores distintos y las cifras en las que no coincidían se han revisado mirando el documento. Aun así puede quedar algún error: por eso cada ficha enlaza al PDF oficial, que es el que vale.</p>
  <h2>Qué tener en cuenta</h2><ul>
  <li>Es lo que declara cada diputado. El Congreso no comprueba si es correcto.</li>
  <li>El Congreso no publica cuánto valen los inmuebles. Aquí llevan un precio aproximado: el valor catastral medio de ese tipo de inmueble en su provincia, según el <a href="https://www.catastro.hacienda.gob.es/" target="_blank" rel="noopener">Catastro</a>. Ese valor se fija en torno a la mitad del precio de mercado.</li>
  <li>Si solo tienen una parte de un inmueble, cuenta ese porcentaje.</li>
  <li>Los coches y las motos cuentan por lo que valían el año de la declaración según las <a href="https://www.boe.es/diario_boe/txt.php?id=BOE-A-2025-26357" target="_blank" rel="noopener">tablas de Hacienda</a>. No cuentan los barcos, los de una empresa ni los que no dicen el modelo.</li>
  <li>Los inmuebles de una sociedad suya salen en su ficha con su precio, pero no se suman al patrimonio, porque ya están dentro de lo que valen sus participaciones.</li>
  <li>Si una cuenta, un fondo o un préstamo es compartido, cuenta solo su parte, según el porcentaje que ponen. Quien está casado en gananciales comparte por ley lo que compra, sus ahorros y sus deudas, así que cuenta la mitad. No se reparten las herencias, las donaciones, los planes de pensiones ni lo que marca como suyo al 100 %. En la ficha se ven las dos cifras. No se aplica cuando el documento ya da solo su parte ni cuando no separa las cuentas compartidas de las demás.</li>
  <li>El porcentaje que tienen de una empresa no se aplica, porque lo que declaran ya es el valor de sus participaciones.</li>
  <li>Cada uno rellena a su manera. Hay quien mete los fondos o planes de pensiones en el apartado de cuentas.</li>
  <li>Algunos escriben bienes o deudas en las observaciones porque no les caben en las tablas. También se cuentan.</li>
  <li>Las fechas no son iguales para todos. Quien dejó el escaño en 2023 tiene datos de 2023.</li>
  <li>Si alguien escribió «me remito a la declaración anterior», se mantiene lo que había declarado y se avisa.</li></ul>
  <h2>Cómo se calcula el sueldo</h2><p>El Congreso publica <a href="${FUENTE}/cem/regecodip" target="_blank" rel="noopener">cuánto paga por cada cargo</a> y, en la ficha de cada diputado, qué cargos ha tenido y cuándo. Aquí se juntan las dos cosas. No es la nómina de nadie: el Congreso no la publica persona a persona.</p><ul>
  <li>Se usan las cuantías de 2026 y los cargos del último día antes de disolverse el Congreso, o del último día en el escaño.</li>
  <li>El Congreso dice que los complementos «de cada grupo no son acumulables». Aquí se suma como mucho uno por cargo en la Cámara y otro por comisión, el más alto de cada uno. A la Mesa no se le suman las comisiones en las que está por ser la Mesa.</li>
  <li>La portavocía sustituta no sale en la tabla oficial, así que no lleva complemento.</li>
  <li>Una persona no puede cobrar dos sueldos públicos. Quien está en el Gobierno cobra el de su cargo, según las <a href="https://www.sepg.pap.hacienda.gob.es/sitios/sepg/es-ES/CostesPersonal/EstadisticasInformes/Paginas/RetribucionesPersonalFuncionario.aspx" target="_blank" rel="noopener">tablas de Hacienda</a>, sin contar la antigüedad. La indemnización para gastos sí es compatible, y se suma sin saber si alguien ha renunciado a ella.</li>
  <li>El Congreso publica cantidades mensuales y no dice cuántas pagas son. Para el total del año se cuentan 14, que es lo que dan por hecho los medios que publican estos sueldos. El Gobierno cobra en 12.</li>
  <li>Tampoco se cuentan los viajes, el taxi (hasta 3.000 € al año) ni lo que cobren de su partido.</li></ul>
  <h2>Qué falta</h2><p>La XVI Legislatura empezó el 23 de diciembre de 2026 y sus declaraciones aún no estaban publicadas al hacer esta web. ${p} diputados que repiten dejaron como declaración final esa misma, así que se añadirá cuando salga.</p>
  <h2>Qué no se muestra</h2><p>No se muestran direcciones ni nombres de familiares, aunque aparezcan en algún documento: son personas que no tienen un cargo público.</p>
  <h2>Fotografías</h2><p>Los retratos oficiales de la XV Legislatura son del <a href="${FUENTE}/es/busqueda-de-diputados">Congreso de los Diputados</a> e incluyen fotografías de Verónica Povedano y Eulogio Valdenebro Manso. Las copias proceden de <a href="https://github.com/MarcoAnarmo/CongresoAbierto/tree/4eaaa9fecefeec6be2827db1565c233d87079f52/data/fotos">Congreso Abierto</a> (4 de octubre de 2026) y <a href="https://makespainmakesense.es/politicos/">Make Spain Make Sense</a> (11 de noviembre de 2026). Actualizamos esta colección el 25 de diciembre de 2026.</p>
  <h2>Descargar</h2><p>Puedes usar los datos libremente citando la fuente: Congreso de los Diputados, elaboración de quetienen.</p><p><button class="btn" id="csv">Descargar tabla (CSV)</button><a class="btn sec" href="${K.archivo}" download>Datos completos (JSON)</a></p>
  <h2>¿Ves un error?</h2><p>Escribe a <a href="mailto:yo@ivarrado.me?subject=Error%20en%20quetienen">yo@ivarrado.me</a> con el nombre del diputado y lo que no cuadra.</p></div>`);
  $('#csv').onclick = csv;
}
function csv() {
  const c = v => v == null ? '' : typeof v === 'number' ? String(v).replace('.', ',') : `"${String(v).replace(/"/g, '""')}"`;
  const f = [['Diputado', 'Partido', 'Grupo', 'Provincia', 'Fecha', 'Tipo', 'Cuentas', 'Inversiones', 'Préstamos pendientes', 'Inmuebles', 'Viviendas', 'Vehículos', 'IRPF', 'Cobra al mes (cálculo)', 'Cobra al año (cálculo)', 'PDF'], ...D.flatMap(r => r.docs.filter(d => d.m).map(d => [r.n, r.pt, r.g, r.pr, d.f, T_DOC[d.t], d.m.dep, d.m.inv, d.m.deu, d.m.inm, d.m.viv, d.m.veh, d.m.irpf, r.su?.t, r.su?.a, FUENTE + d.u]))];
  const a = document.createElement('a'); a.href = URL.createObjectURL(new Blob(['\ufeff' + f.map(l => l.map(c).join(';')).join('\r\n')], { type: 'text/csv' })); a.download = `quetienen-${K.id}.csv`; a.click();
}

function casaReal() { // una sola página: publican pocas cifras y todas caben aquí
  const FAM = [['Felipe VI', 290000, 'El Rey'], ['Letizia Ortiz', 160000, 'La Reina'], ['Sofía de Grecia', 131000, 'La Reina Sofía, madre del Rey']];
  const CAR = [['Camilo Villarino Marzo', 178915.94, 'Jefe de la Casa', 68], ['Mercedes Araújo Díaz de Terán', 157658.5, 'Secretaria general', 86], ['Eduardo Diz Monje', 135859.76, 'Jefe del Cuarto Militar', 82], ['Juan Carlos González Díez', 127125.7, 'Jefe del Gabinete de Planificación y Coordinación', 72], ['Miguel Ángel Herráiz Alarcón', 126719.01, 'Jefe del Servicio de Seguridad', 60], ['Alfonso Azores García', 126419.1, 'Jefe de Administración, Infraestructura y Servicios', 76], ['Bernardo Francisco Lizaur Cuesta', 126164.92, 'Jefe de Protocolo', 62], ['Marta Carazo Sebastián', 124806.1, 'Jefa de la Secretaría de la Reina', 90], ['Carmen Castiella Ruiz de Velasco', 122972.45, 'Consejera diplomática', 84], ['Rosa Lerchundi Ariceta', 122886.1, 'Directora de Comunicación', 88], ['Ana Varela Varela', 122886.1, 'Interventora', 80]];
  const Q = FUENTE + '/ES/Transparencia/informacioninstitucional/Paginas/quien_es_quien';
  const filas = L => `<ul class="pagos">${L.map(([t, v, q, id]) => `<li>${av({ n: t, ap: t.split(' ')[1], pt: 'Casa Real' })}<span><b>${id ? `<a href="${Q}_interior.aspx?data=${id}" target="_blank" rel="noopener">${t}</a>` : t}</b><small>${q}</small></span><strong>${eur(v)}</strong><i style="width:${v / FAM[0][1] * 100}%"></i></li>`).join('')}</ul>`;
  const din = 2267942.8, arte = 305450, tot = din + arte, W = FUENTE + '/ES/Transparencia/informacioneconomica/Ejercicio2026/Paginas/', C = FUENTE + '/sitios/listasaux/Documents/Comunicados/20220425_';
  const doc = (t, q, u) => `<li><a href="${u}" target="_blank" rel="noopener"><i>${ico('pdf')}</i><span><b>${t}</b><small>${q}</small></span><span class="go">Abrir</span></a></li>`;
  pinta('inicio', 'Casa Real', `<h1>¿Qué tiene y qué cobra<br>la Casa Real?</h1><p class="lead">Lo que cobran este año el Rey, las dos reinas y los altos cargos de la Casa, y el patrimonio que hizo público el Rey.</p>
  <section><div class="hd"><h2>Lo que cobran en 2026</h2></div>${filas(FAM)}<p class="note">Cantidad presupuestada para todo el año, antes de impuestos. Solo publican lo que cobran estas tres personas de la familia.</p></section>
  <section><div class="hd"><h2>El patrimonio del Rey</h2><span class="sum">${eur(tot)}</span></div>
  <div class="panel"><div class="track"><span style="width:${din / tot * 100}%;background:var(--cta)"></span><span style="width:${arte / tot * 100}%;background:var(--veh)"></span></div>
  <ul class="nom"><li><i style="background:var(--cta)"></i><span><b>Cuentas e inversiones</b><small>Lo publican en una sola cifra, sin separar</small></span><span class="v">${eur2(din)}</span></li><li><i style="background:var(--veh)"></i><span><b>Arte, antigüedades y joyas</b><small>De carácter personal, según tasación</small></span><span class="v">${eur2(arte)}</span></li></ul></div>
  <p class="note">Es de abril de 2022, el único que hemos encontrado en su web. Dice que sale sobre todo de lo que ha cobrado desde 1998: 4.275.796,94 € antes de impuestos. En la web no aparece el patrimonio de las dos reinas.</p></section>
  <section><div class="hd"><h2>Los altos cargos de la Casa</h2></div>${filas(CAR)}<p class="note">Presupuestado para 2026, antes de impuestos y con la antigüedad incluida. Las barras usan la misma escala que las de arriba. Toca un nombre para ver su perfil oficial.</p></section>
  <section><div class="hd"><h2>Documentos oficiales</h2></div><ul class="docs">${doc('Retribuciones de la Familia Real', 'Año 2026', W + 'retribuciones-de-familia-real.aspx')}${doc('Retribuciones de los altos cargos', 'Año 2026', W + 'retribuciones-de-altos-cargos.aspx')}${doc('Quién es quién en la Casa', 'Nombres y cargos', Q + '.aspx')}${doc('Patrimonio del Rey', '25 de abril de 2022. Nota con el detalle', C + 'nota_adjunta_comunicado.pdf')}${doc('Comunicado sobre el patrimonio', '25 de abril de 2022', C + 'comunicado.pdf')}</ul></section>
  <details class="prose"><summary>Fuentes de los retratos</summary><p>Fotos recortadas o reducidas para esta página.</p><ul>
  <li><a href="https://commons.wikimedia.org/wiki/File:Daiga_Mieri%C5%86a_tiekas_ar_Sp%C4%81nijas_karali_-_53814974005_%28cropped%29-2.jpg">Felipe VI</a> · Saeima · <a href="https://creativecommons.org/licenses/by-sa/2.0/">CC BY-SA 2.0</a></li>
  <li><a href="https://commons.wikimedia.org/wiki/File:Queen_Letizia_2026_%28cropped%29.jpg">Letizia Ortiz</a> · Esteban González // Emiliano García-Page · <a href="https://creativecommons.org/licenses/by-sa/4.0/">CC BY-SA 4.0</a></li>
  <li><a href="https://commons.wikimedia.org/wiki/File:Karaliene_Sofija_%28cropped%29.jpg">Sofía de Grecia</a> · Cancillería del Estado de Letonia · <a href="https://creativecommons.org/licenses/by-sa/2.0/">CC BY-SA 2.0</a></li>
  <li><a href="https://commons.wikimedia.org/wiki/File:Camilo_Villarino_2022_%28cropped%29.jpg">Camilo Villarino Marzo</a> · Comisión Europea, Aurore Martignoni · <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a></li>
  <li><a href="https://commons.wikimedia.org/wiki/File:Marta_Carazo.jpg">Marta Carazo Sebastián</a> · 12tv, edición de B.N.Sanchez · <a href="https://creativecommons.org/licenses/by/3.0/">CC BY 3.0</a></li>
  <li>Casa del Rey · <a href="https://www.eldebate.com/espana/casa-real/20241206/quienes-son-dos-nuevas-colaboradoras-rey_251022.html">Mercedes Araújo y Carmen Castiella</a> · <a href="${Q}_interior.aspx?data=62">Bernardo Lizaur</a></li>
  <li><a href="https://www.mujerhoy.com/celebrities/realeza/eduardo-diz-monje-jefe-cuarto-militar-rey-felipe-vi-amistad-20251101082448-nt.html">Eduardo Diz Monje, vía Mujer Hoy</a></li></ul></details>`);
}
function sueldoGen(s) { // s.l: partidas [nombre, cantidad, color, explicación] al mes; s.x: cargo de gobierno, con su sueldo al año
  if (s.q) return `<section class="sue"><div class="hd"><h2>Lo que cobra</h2></div><p class="none">${s.q}</p></section>`;
  const P = s.x ? [[s.x, s.a, 'cta', 'En todo el año']] : s.l, T = P.reduce((a, x) => a + x[1], 0);
  return `<section class="sue"><div class="hd"><h2>Lo que cobra</h2><span class="sum">${eur(s.a)} al año</span></div>
  <div class="panel">${s.x || s.an ? '' : `<div class="l"><span>${s.np === 14 ? 'En cada una de las 14 pagas' : 'Cada mes'}</span><b>${eur(s.t)}</b></div>`}<div class="track">${P.map(([, v, c]) => `<span style="width:${v / T * 100}%;background:var(--${c})"></span>`).join('')}</div>
  <ul class="nom">${P.map(([t, v, c, q]) => `<li><i style="background:var(--${c})"></i><span><b>${esc(t)}</b><small>${q}</small></span><span class="v">${eur2(v)}</span></li>`).join('')}</ul></div>
  <p class="note">${s.x ? K.nx : K.ns}</p></section>`;
}
function sueldoAnual(r, s) { // parlamentos que publican lo cobrado en el año entero
  if (s.o === 'gov') return `<section class="sue"><div class="hd"><h2>Lo que cobra</h2><span class="sum">${eur(s.a)} en ${s.y}</span></div>
  <div class="panel"><ul class="nom"><li><i style="background:var(--cta)"></i><span><b>${esc(s.c)}</b><small>Lo paga la Generalitat, en vez del sueldo de diputado</small></span><span class="v">${eur2(s.a)}</span></li></ul></div>
  <p class="note">Es la cantidad oficial de ${s.y} para ese cargo, antes de impuestos, según la <a href="https://analisi.transparenciacatalunya.cat/d/3b6m-hrxk" target="_blank" rel="noopener">tabla de retribuciones de la Generalitat</a>. Del Parlamento no cobró nada ese año.</p></section>`;
  if (s.o === 'gob' || s.o === 'sin') return `<section class="sue"><div class="hd"><h2>Lo que cobra</h2></div><p class="none">${s.o === 'gob' ? `Está en el ${K.gob}, que es quien le paga el sueldo. Ese sueldo aún no está aquí.` : 'No tiene sueldo fijo del Parlamento.'} En ${s.y} el Parlamento le pagó ${eur(s.i)} en indemnizaciones y dietas.</p></section>`;
  const P = [['Sueldo', s.r, 'cta', 'Con los complementos por sus cargos'], K.resumen ? ['Indemnización, gastos y dietas', s.i, 'veh', 'Lo que cobró aparte del sueldo'] : ['Indemnización para gastos', s.i, 'veh', 'Para viajes y desplazamientos. No paga impuestos']].filter(x => x[1]);
  return `<section class="sue"><div class="hd"><h2>Lo que cobra</h2><span class="sum">${eur(s.a)} en ${s.y}</span></div>
  <div class="panel"><div class="track">${P.map(([, v, c]) => `<span style="width:${v / s.a * 100}%;background:var(--${c})"></span>`).join('')}</div>
  <ul class="nom">${P.map(([t, v, c, q]) => `<li><i style="background:var(--${c})"></i><span><b>${t}</b><small>${q}</small></span><span class="v">${eur2(v)}</span></li>`).join('')}</ul></div>
  <p class="note">Es lo que cobró del Parlamento en ${s.y}, antes de impuestos, según publica el propio Parlamento.${s.p ? ' No es un año entero, porque entró con el año ya empezado; por eso no sale en el ranking de sueldos.' : ''}${s.o === 'ren' ? ' Renunció a la indemnización para gastos.' : s.o === 'ind' ? ' Solo cobra la indemnización: renunció al sueldo.' : ''}</p></section>`;
}
function sueldoCanarias(r, s) {
  const cab = t => `<section class="sue"><div class="hd"><h2>Lo que cobra</h2>${t}</div>`;
  if (s.o === 'gob') return `${cab('')}<p class="none">Está en el Gobierno de Canarias, que es quien le paga. Ese sueldo aún no está aquí.</p></section>`;
  if (s.o === 'nex') return `${cab('')}<p class="none">No tiene dedicación exclusiva, así que no cobra un sueldo del Parlamento: solo indemnizaciones por las sesiones a las que va.</p></section>`;
  const P = [['Sueldo', s.b, 'cta', 'Igual para todos los que se dedican solo al Parlamento. 14 pagas'], ...(s.c || []).map(([t, v]) => [t, v, 'inv', 'Complemento por el cargo. 12 pagas'])];
  return `${cab(`<span class="sum">${eur(s.a)} al año</span>`)}
  <div class="panel"><div class="l"><span>Cada mes</span><b>${eur(s.t)}</b></div><div class="track">${P.map(([, v, c]) => `<span style="width:${v / s.t * 100}%;background:var(--${c})"></span>`).join('')}</div>
  <ul class="nom">${P.map(([t, v, c, q]) => `<li><i style="background:var(--${c})"></i><span><b>${esc(t)}</b><small>${q}</small></span><span class="v">${eur2(v)}</span></li>`).join('')}</ul></div>
  <p class="note">Antes de impuestos. Es un cálculo con las cantidades que aprobó la Mesa del Parlamento en julio de 2024 y el cargo que tiene ahora, no su nómina. Aparte cobra indemnizaciones por desplazamiento.</p></section>`;
}
function datosCanarias() {
  const n = D.reduce((a, r) => a + r.docs.length, 0);
  pinta('datos', 'Los datos', `<div class="prose"><h1>De dónde sale todo esto</h1><p class="lead">De las ${n} declaraciones de bienes que publica el Parlamento de Canarias en la ficha de cada diputado.</p>
  <h2>Las declaraciones</h2><p>El Parlamento las publica escaneadas. Se han leído una a una mirando el documento. Aun así puede quedar algún error: si algo no cuadra, vale el PDF oficial que hay en cada ficha.</p><ul>
  <li>Es lo que declara cada diputado. El Parlamento no comprueba si es correcto.</li>
  <li>Casi todas son de junio de 2023, cuando llegaron al escaño. Solo se publica otra si cambian algo.</li>
  <li>La declaración no dice cuánto valen los inmuebles. Aquí llevan un precio aproximado: el valor catastral medio de ese tipo de inmueble en su provincia, según el <a href="https://www.catastro.hacienda.gob.es/" target="_blank" rel="noopener">Catastro</a>. Ese valor se fija en torno a la mitad del precio de mercado.</li>
  <li>Si solo tienen una parte de un inmueble, una cuenta o un préstamo, cuenta esa parte. Quien está casado en gananciales comparte por ley lo que compra, sus ahorros y sus deudas, así que cuenta la mitad.</li>
  <li>Los coches y las motos cuentan por lo que valían el año de la declaración según las <a href="https://www.boe.es/diario_boe/txt.php?id=BOE-A-2025-26357" target="_blank" rel="noopener">tablas de Hacienda</a>. Muchos no ponen el modelo, y entonces no se pueden contar.</li>
  <li>Los ingresos son los netos del año anterior a la declaración, en los trabajos que tenían entonces.</li></ul>
  <h2>Los sueldos</h2><p>Salen del <a href="${FUENTE}/transparencia/administracion/" target="_blank" rel="noopener">acuerdo de la Mesa del Parlamento de julio de 2024</a>: 4.054 € al mes en 14 pagas para quien tiene dedicación exclusiva, y un complemento en 12 pagas para la Mesa y las portavocías. Quien no tiene dedicación exclusiva solo cobra por las sesiones a las que va.</p>
  <h2>Qué falta</h2><p>De los 70 diputados, falta José Bruno Ramírez Cubas, que aún no tiene ninguna declaración publicada. Tampoco está lo que cobran los miembros del Gobierno de Canarias.</p>
  <h2>Fotografías</h2><p>Los retratos proceden de las fichas oficiales del <a href="${FUENTE}">Parlamento de Canarias</a>. Cada ficha enlaza al original.</p>
  <h2>Descargar</h2><p>Puedes usar los datos libremente citando la fuente: Parlamento de Canarias, elaboración de quetienen.</p><p><button class="btn" id="csv">Descargar tabla (CSV)</button><a class="btn sec" href="${K.archivo}" download>Datos completos (JSON)</a></p>
  <h2>¿Ves un error?</h2><p>Escribe a <a href="mailto:yo@ivarrado.me?subject=Error%20en%20quetienen">yo@ivarrado.me</a> con el nombre del diputado y lo que no cuadra.</p></div>`);
  $('#csv').onclick = csv;
}
function datosGen() {
  pinta('datos', 'Los datos', `<div class="prose"><h1>De dónde sale todo esto</h1><p class="lead">De las declaraciones de bienes que publica ${K.art || 'el'} ${K.n}.</p>${K.notas}
  <h2>Descargar</h2><p>Puedes usar los datos libremente citando la fuente: ${K.n}, elaboración de quetienen.</p><p><button class="btn" id="csv">Descargar tabla (CSV)</button><a class="btn sec" href="${K.archivo}" download>Datos completos (JSON)</a></p>
  <h2>¿Ves un error?</h2><p>Escribe a <a href="mailto:yo@ivarrado.me?subject=Error%20en%20quetienen">yo@ivarrado.me</a> con el nombre del diputado y lo que no cuadra.</p></div>`);
  $('#csv').onclick = csv;
}
function datosCataluna() {
  pinta('datos', 'Los datos', `<div class="prose"><h1>De dónde sale todo esto</h1><p class="lead">De las declaraciones de bienes y las rentas anuales que publica el Parlamento de Cataluña en la ficha de cada diputado.</p>
  <h2>Las declaraciones</h2><p>El Parlamento las publica como texto en su web, en catalán. Aquí está todo traducido al castellano, también las biografías y las observaciones, y las cifras están copiadas tal cual. Si algo no cuadra, vale la página oficial que enlaza cada ficha.</p><ul>
  <li>Es lo que declaró cada diputado al llegar al escaño. El Parlamento no comprueba si es correcto.</li>
  <li>De cada inmueble se declara el valor catastral o el precio de compra, el que sea más alto. No se puede comparar con el valor catastral de otros parlamentos. Si solo tienen una parte, cuenta ese porcentaje.</li>
  <li>El formulario no pregunta en qué provincia está cada inmueble.</li>
  <li>Del dinero en cuentas ponen solo la parte que es suya.</li></ul>
  <h2>Los sueldos</h2><p>Es lo que cada uno cobró del Parlamento en todo 2025, antes de impuestos: el sueldo con sus complementos y la indemnización para gastos. Lo publica el Parlamento cada año antes de abril.</p>
  <p>Quien está en el Gobierno catalán no cobra del Parlamento, sino de la Generalitat: es la cantidad oficial de 2025 para su cargo.</p>
  <h2>Qué falta</h2><p>El Parlamento tiene 135 escaños y aquí hay ${D.length} diputados. Los demás no tienen aún la declaración publicada o su ficha oficial da error.</p>
  <h2>Qué no se muestra</h2><p>No se muestran direcciones, matrículas, lugar de residencia ni datos de familiares.</p>
  <h2>Fotografías</h2><p>Los retratos proceden de las fichas oficiales del <a href="${FUENTE}">Parlamento de Cataluña</a>. Cada ficha enlaza al original.</p>
  <h2>Descargar</h2><p>Puedes usar los datos libremente citando la fuente: Parlamento de Cataluña, elaboración de quetienen.</p><p><button class="btn" id="csv">Descargar tabla (CSV)</button><a class="btn sec" href="${K.archivo}" download>Datos completos (JSON)</a></p>
  <h2>¿Ves un error?</h2><p>Escribe a <a href="mailto:yo@ivarrado.me?subject=Error%20en%20quetienen">yo@ivarrado.me</a> con el nombre del diputado y lo que no cuadra.</p></div>`);
  $('#csv').onclick = csv;
}
function datosAndalucia() {
  const n = D.reduce((a, r) => a + r.docs.length, 0);
  pinta('datos', 'Los datos', `<div class="prose"><h1>De dónde sale todo esto</h1><p class="lead">De las ${n} declaraciones de actividades, bienes e intereses y las nóminas que publica el Parlamento de Andalucía en la ficha de cada diputado.</p>
  <h2>Las declaraciones</h2><p>Son documentos con texto, no escaneados, así que un programa los lee directamente. La lectura se comprueba línea a línea: si algo no encaja, se mira a mano. Aun así, si algo no cuadra, vale el PDF oficial que hay en cada ficha.</p><ul>
  <li>Es lo que declara cada diputado. El Parlamento no comprueba si es correcto.</li>
  <li>Los inmuebles llevan su valor catastral, que suele ser bastante menor que el precio de mercado. Cuando solo tienen una parte, cuenta ese porcentaje del valor que declaran. Alguno puede haber puesto ya solo el de su parte.</li>
  <li>Con las cuentas, los fondos y los préstamos se hace lo mismo: si pone «50 %», cuenta la mitad de la cifra que escribieron. En la ficha se ven las dos.</li>
  <li>El porcentaje que tienen de una empresa no se aplica, porque lo que declaran ya es el valor de sus participaciones.</li>
  <li>Solo tienen que declarar los vehículos y otros bienes que valgan más de 6.000 €, y los seguros de vida de más de 30.000 €.</li>
  <li>Algunos ponen varias cosas en una sola línea, y así aparecen.</li>
  <li>En cuatro documentos, la frase del trabajo o cargo anterior es la de otro diputado. Ahí se ponen los cargos que cada uno detalla más abajo en su propia declaración.</li></ul>
  <h2>Los sueldos</h2><p>Salen de la última nómina mensual que publica el Parlamento. Para el total del año se suman las dos pagas extra, de junio y diciembre. No incluyen las dietas semanales por desplazamiento, de 200 a 500 € según la distancia, que no aparecen en la nómina.</p>
  <p>Quien está en el Gobierno andaluz no cobra del Parlamento. Su sueldo es el que fija la <a href="https://www.juntadeandalucia.es/boja/2026/14/48" target="_blank" rel="noopener">resolución oficial de 2026</a> para su cargo, sin contar la antigüedad.</p>
  <h2>Qué falta</h2><p>Faltan los diputados que han entrado hace poco y aún no tienen su declaración publicada.</p>
  <h2>Qué no se muestra</h2><p>No se muestran direcciones ni nombres de familiares, aunque aparezcan en algún documento.</p>
  <h2>Fotografías</h2><p>Los retratos proceden del Parlamento de Andalucía, de la Junta de Andalucía y de las demás fuentes que se indican abajo. Se han recortado o reducido a un máximo de 200 píxeles de ancho. Cada foto conserva su licencia original.</p>
  <details><summary>Ver fuentes, autores y licencias</summary><ul>
  <li>Parlamento de Andalucía (<a href="https://creativecommons.org/licenses/by/2.0/">CC BY 2.0</a>) · <a href="https://commons.wikimedia.org/wiki/File:Mar%C3%ADa_de_los_%C3%81ngeles_F%C3%A9rriz_(40694195934).jpg" title="María de los Ángeles Férriz (40694195934)">María de los Ángeles Férriz Gómez</a>, <a href="https://commons.wikimedia.org/wiki/File:Mar%C3%ADa_del_Carmen_Garc%C3%ADa_Bueno_(38470757814).jpg" title="María del Carmen García Bueno (38470757814)">María del Carmen García Bueno</a>, <a href="https://commons.wikimedia.org/wiki/File:(Esperanza_G%C3%B3mez)_1A_PLENO_180321_(39132651980)_(cropped).jpg" title="(Esperanza Gómez) 1A PLENO 180321 (39132651980) (cropped)">Esperanza Gómez Corona</a>, <a href="https://commons.wikimedia.org/wiki/File:Olga_Manzano_P%C3%A9rez_(27851025838).jpg" title="Olga Manzano Pérez (27851025838)">Olga Manzano Pérez</a></li>
  <li>Ajuntament de Sabadell (<a href="https://creativecommons.org/licenses/by/2.0/">CC BY 2.0</a>) · <a href="https://commons.wikimedia.org/wiki/File:(Francisco_Reyes)_Recepci%C3%B3_a_la_Diputaci%C3%B3_de_Ja%C3%A9n.jpg" title="(Francisco Reyes) Recepció a la Diputació de Jaén">Francisco Reyes Martínez</a></li>
  <li>Alberanonn (<a href="https://creativecommons.org/licenses/by-sa/4.0/">CC BY-SA 4.0</a>) · <a href="https://commons.wikimedia.org/wiki/File:Antonio_Repullo_Milla.jpg">Antonio Jesús Repullo Milla</a></li>
  <li>Artistosteles (<a href="https://creativecommons.org/licenses/by-sa/4.0/">CC BY-SA 4.0</a>) · <a href="https://commons.wikimedia.org/wiki/File:Antonio_Ma%C3%ADllo_(2026)_cropped.jpg">Antonio Maíllo Cañadas</a></li>
  <li>Ayuntamiento de Conil de la Frontera (<a href="https://creativecommons.org/licenses/by-sa/4.0/">CC BY-SA 4.0</a>) · <a href="https://commons.wikimedia.org/wiki/File:Ernesto_Alba.jpg">Ernesto Alba Aragón</a></li>
  <li>Congreso de los Diputados (Verónica Povedano), vía Make Spain Make Sense (11 de noviembre de 2026) · <a href="https://makespainmakesense.es/persona/maria-jesus-montero-cuadrado/">María Jesús Montero Cuadrado</a>, <a href="https://makespainmakesense.es/persona/jose-ignacio-romani-cantera/">José Ignacio Romaní Cantera</a></li>
  <li>Cvluis (<a href="https://creativecommons.org/licenses/by-sa/4.0/">CC BY-SA 4.0</a>) · <a href="https://commons.wikimedia.org/wiki/File:Antoniosaldana.png">Antonio Saldaña Moreno</a></li>
  <li>J. M. Grimaldi / Junta de Andalucía (recorte de Andreuvv) (<a href="https://creativecommons.org/licenses/by-sa/4.0/">CC BY-SA 4.0</a>) · <a href="https://commons.wikimedia.org/wiki/File:Francisco_Cuenca_2017.png">Francisco Cuenca Rodríguez</a></li>
  <li>Junta de Andalucía (<a href="https://creativecommons.org/licenses/by/2.5/">CC BY 2.5</a>) · <a href="https://commons.wikimedia.org/wiki/File:2025_11_05_Consejo_de_Gobierno_y_posterior_rueda_de_prensa_(cropped).jpg" title="2025 11 05 Consejo de Gobierno y posterior rueda de prensa (cropped)">Jorge Ángel Paradela Gutiérrez</a></li>
  <li>Junta de Andalucía (<a href="https://creativecommons.org/licenses/by-sa/2.0/">CC BY-SA 2.0</a>) · <a href="https://commons.wikimedia.org/wiki/File:Roc%C3%ADo_Blanco_Eguren_2019_(cropped).jpg" title="Rocío Blanco Eguren 2019 (cropped)">Rocío Pilar Blanco Eguren</a>, <a href="https://commons.wikimedia.org/wiki/File:Roc%C3%ADo_D%C3%ADaz_Jim%C3%A9nez.jpg" title="Rocío Díaz Jiménez">María Rocío Díaz Jiménez</a>, <a href="https://commons.wikimedia.org/wiki/File:Jos%C3%A9_Ignacio_Garc%C3%ADa_2023_(cropped).jpg" title="José Ignacio García 2023 (cropped)">José Ignacio García Sánchez</a>, <a href="https://commons.wikimedia.org/wiki/File:Mario_Jim%C3%A9nez_(cropped).jpg" title="Mario Jiménez (cropped)">Mario Jesús Jiménez Díaz</a>, <a href="https://commons.wikimedia.org/wiki/File:Patricia_del_Pozo_(cropped).jpg" title="Patricia del Pozo (cropped)">Patricia del Pozo Fernández</a>, <a href="https://commons.wikimedia.org/wiki/File:Rodrigo_S%C3%A1nchez_Haro_2017_(cropped).jpg" title="Rodrigo Sánchez Haro 2017 (cropped)">Rodrigo Sánchez Haro</a>, <a href="https://commons.wikimedia.org/wiki/File:2024_01_29_Consejo_de_Gobierno_y_posterior_rueda_de_prensa._-_53495578061.jpg" title="2024 01 29 Consejo de Gobierno y posterior rueda de prensa. - 53495578061">Antonio Sanz Cabello</a></li>
  <li>Junta de Andalucía (<a href="https://creativecommons.org/licenses/by-sa/2.5/">CC BY-SA 2.5</a>) · <a href="https://commons.wikimedia.org/wiki/File:2022_07_26_Toma_de_posesi%C3%B3n_del_Consejo_de_Gobierno._Y_posterior_primer_consejo_de_gobierno._-_52243170601_(cropped).jpg" title="2022 07 26 Toma de posesión del Consejo de Gobierno. Y posterior primer consejo de gobierno. - 52243170601 (cropped)">Carlos Arturo Bernal Bergua</a>, <a href="https://commons.wikimedia.org/wiki/File:2022_07_26_Toma_de_posesi%C3%B3n_del_Consejo_de_Gobierno._Y_posterior_primer_consejo_de_gobierno._-_52242192447_(cropped).jpg" title="2022 07 26 Toma de posesión del Consejo de Gobierno. Y posterior primer consejo de gobierno. - 52242192447 (cropped)">Catalina Montserrat García Carrasco</a></li>
  <li>Junta de Andalucía (<a href="https://creativecommons.org/licenses/by-sa/4.0/">CC BY-SA 4.0</a>) · <a href="https://commons.wikimedia.org/wiki/File:Carolina_Espa%C3%B1a_Reina.jpg">Carolina España Reina</a>, <a href="https://commons.wikimedia.org/wiki/File:Loles_L%C3%B3pez_Gabarro.jpg">María Dolores López Gabarro</a>, <a href="https://commons.wikimedia.org/wiki/File:Juanma_Moreno_-_Presidente_de_la_Junta_de_Andaluc%C3%ADa_-_2025.jpg">Juan Manuel Moreno Bonilla</a>, <a href="https://commons.wikimedia.org/wiki/File:Jos%C3%A9_Antonio_Nieto.jpg">José Antonio Nieto Ballesteros</a></li>
  <li>Junta de Andalucía (Junta Informa) (<a href="https://creativecommons.org/licenses/by-sa/2.0/">CC BY-SA 2.0</a>) · <a href="https://commons.wikimedia.org/wiki/File:(Ver%C3%B3nica_P%C3%A9rez)_Constituci%C3%B3n_del_Parlamento_de_Andaluc%C3%ADa_(17209272795)_(cropped).jpg" title="(Verónica Pérez) Constitución del Parlamento de Andalucía (17209272795) (cropped)">Verónica Pérez Fernández</a></li>
  <li>Jvr997 (<a href="https://creativecommons.org/licenses/by-sa/4.0/">CC BY-SA 4.0</a>) · <a href="https://commons.wikimedia.org/wiki/File:Ramon-pacheco2022.jpg">Ramón Fernández-Pacheco Monterreal</a></li>
  <li>LuisaLopMes (<a href="https://creativecommons.org/licenses/by-sa/4.0/">CC BY-SA 4.0</a>) · <a href="https://commons.wikimedia.org/wiki/File:Manuel_A._Gonz%C3%A1lez.jpg">Manuel Andrés González Rivera</a></li>
  <li>Maniko UwU (<a href="https://creativecommons.org/licenses/by-sa/4.0/">CC BY-SA 4.0</a>) · <a href="https://commons.wikimedia.org/wiki/File:Daniel_Perez,_PSOE_de_M%C3%A1laga.jpg">Daniel Pérez Morales</a></li>
  <li>Manuelpral (<a href="https://creativecommons.org/licenses/by-sa/4.0/">CC BY-SA 4.0</a>) · <a href="https://commons.wikimedia.org/wiki/File:Jota_Carmona.jpg">José Ramón Carmona Sánchez</a></li>
  <li>Partido Popular de Cantabria (<a href="https://creativecommons.org/licenses/by/2.0/">CC BY 2.0</a>) · <a href="https://commons.wikimedia.org/wiki/File:La_presidenta_nacional_del_Nuevas_Generaciones,_Beatriz_Jurado,_durante_su_intervenci%C3%B3n_en_el_IX_Congreso_Regional_de_NNGG_Cantabria_en_2012.jpg" title="La presidenta nacional del Nuevas Generaciones, Beatriz Jurado, durante su intervención en el IX Congreso Regional de NNGG Cantabria en 2012">María Beatriz Jurado Fernández de Córdoba</a></li>
  <li>Sandruki1980 (<a href="https://creativecommons.org/licenses/by-sa/4.0/">CC BY-SA 4.0</a>) · <a href="https://commons.wikimedia.org/wiki/File:Ana_Mestre_en_el_Parlamento_de_Andaluc%C3%ADa.jpg">Ana Mestre García</a></li>
  <li>Socialistas Vascos Euskal Sozialistak (<a href="https://creativecommons.org/licenses/by/3.0/">CC BY 3.0</a>) · <a href="https://commons.wikimedia.org/wiki/File:(Mar%C3%ADa_M%C3%A1rquez_Romero)_20190126_Mendia_reivindica_una_Ley_vasca_de_Memoria_Hist%C3%B3rica.jpg" title="(María Márquez Romero) 20190126 Mendia reivindica una Ley vasca de Memoria Histórica">María Márquez Romero</a></li>
  <li>VOX Parlamento de Andalucía (<a href="https://creativecommons.org/publicdomain/zero/1.0/">CC0</a>) · <a href="https://www.flickr.com/photos/195294208@N02/55340600404/">Paula de los Ángeles Badanelli Berriozábal</a>, <a href="https://www.flickr.com/photos/195294208@N02/53057368993/">Juan José Bosquet Arias</a>, <a href="https://www.flickr.com/photos/195294208@N02/55207963847/">Javier Cortés Lucena</a>, <a href="https://commons.wikimedia.org/wiki/File:Manuel_Gavira_2026_(cropped).jpg">Manuel Gavira Florentino</a>, <a href="https://www.flickr.com/photos/195294208@N02/54902593292/">Ricardo López Olea</a>, <a href="https://www.flickr.com/photos/195294208@N02/53542964066/">Benito Morillo Alejo</a>, <a href="https://www.flickr.com/photos/195294208@N02/55352818215/">Beatriz Sánchez Agustino</a>, <a href="https://www.flickr.com/photos/195294208@N02/53236417388/">Rafael Segovia Brome</a>, <a href="https://www.flickr.com/photos/195294208@N02/52974882935/">Antonio Sevilla Rodríguez</a></li>
  <li>Vox España (<a href="https://creativecommons.org/publicdomain/zero/1.0/">CC0</a>) · <a href="https://commons.wikimedia.org/wiki/File:Cristina_Pel%C3%A1ez_2023_(cropped).jpg">María Cristina Peláez Izquierdo</a></li>
  </ul></details>
  <h2>Descargar</h2><p>Puedes usar los datos libremente citando la fuente: Parlamento de Andalucía, elaboración de quetienen.</p><p><button class="btn" id="csv">Descargar tabla (CSV)</button><a class="btn sec" href="${K.archivo}" download>Datos completos (JSON)</a></p>
  <h2>¿Ves un error?</h2><p>Escribe a <a href="mailto:yo@ivarrado.me?subject=Error%20en%20quetienen">yo@ivarrado.me</a> con el nombre del diputado y lo que no cuadra.</p></div>`);
  $('#csv').onclick = csv;
}

/* ---------- navegación ---------- */
let prev = false, ultimo = '';
const GR = [['Corona', 'Corona'], ['Cortes Generales', 'Cortes Generales'], ['Parlamentos autonómicos', 'Parlamento autonómico'], ['Ciudades autónomas', 'Ciudad autónoma']];
function marca(k) { // botón central con la institución que se está viendo
  $('#inst').dataset.inst = k.id; $('#inst small').textContent = (GR.find(g => g[0] === k.gr) || [, 'Estás viendo'])[1]; $('#inst b').textContent = k.l;
  $$('#elige a').forEach(a => a.dataset.inst === k.id ? a.setAttribute('aria-current', 'true') : a.removeAttribute('aria-current'));
}
const tarjetas = () => GR.map(([g]) => [g, INST.filter(k => k.gr === g)]).filter(x => x[1].length).map(([g, L]) => `<section><h3>${g}</h3><ul>${L.map(k => `<li><a href="#/${k.id}" data-inst="${k.id}"><b>${k.l}</b><small>${k.an}</small></a></li>`).join('')}</ul></section>`).join('');
{ const d = $('#elige');
  $('#elige div').innerHTML = `<section><ul><li class="ancho"><a href="#/" data-inst="todo"><b>Todas las instituciones</b><small>Buscar a cualquier cargo y comparar a todos</small></a></li></ul></section>` + tarjetas();
  $('#inst').onclick = () => { d.showModal(); d.querySelector('[aria-current]')?.focus({ preventScroll: true }); };
  d.onclick = e => { if (e.target === d || e.target.closest('a,button')) d.close(); };
}
/* portada: todas las instituciones juntas */
let T = null; const est0 = { m: 'patrimonio', k: '', p: '', n: 15 };
async function indice() { // cada persona, con la forma que esperan las medidas de TM
  T ||= (await fetch('data/indice.json' + V).then(r => { if (!r.ok) throw r.status; return r.json(); })).map(x => { const [dep, inv, deu, inm, viv, veh, a, cat, vh, otr] = x.m, k = INST.find(i => i.id === x.k); return { ...x, id: x.i, kk: k, co: x.c, pt: x.t, pr: x.r, ap: x.a, m: { dep, inv, deu, inm, viv, veh, cat, vh, otr }, su: { a }, busca: [...plano(`${x.n} ${x.t} ${x.r} ${k.l}`).split(/[^a-z0-9]+/), plano(k.l), plano(x.r)] }; });
}
const PCOL = { ...PART, 'Casa Real': '#64288c' };
const subT = r => `${r.k === 'casareal' ? '' : esc(r.pt) + ', '}${esc(r.k === 'casareal' ? r.pr : r.kk.l)}`, dir = r => `#/${r.k}${r.id ? '/d/' + r.id : ''}`;
function portada() {
  const n = T.length;
  pinta('inicio', 'Qué tienen los políticos', `<h1>¿Qué tienen los políticos?</h1>
  <p class="lead">Casas, ahorros, inversiones, préstamos y sueldo de ${nf.format(n)} cargos públicos, sacados de los documentos oficiales.</p>
  <div class="find" role="search"><i>${ico('lupa')}</i><input id="q" type="search" placeholder="Busca a cualquier cargo" aria-label="Buscar por nombre, partido, provincia o institución" autocomplete="off" role="combobox" aria-expanded="false" aria-controls="sug"><div class="sug" id="sug" role="listbox" hidden></div></div>
  <div class="insts">${tarjetas()}</div>
  <a class="teaser" href="#/coches"><span><b>¿Quién tiene los mejores coches?</b><small>Todos los que declaran, del más caro al más barato</small></span>${ico('coche')}</a>
  <section><h2>Los que más tienen y más ganan</h2><div id="rk"></div></section>`);
  buscador(T, dir, av, subT, 'No hay ningún cargo con ese nombre, partido, provincia o institución.'); rankingT();
}
/* coches: precio de nuevo según las tablas de Hacienda */
let AU = null; const esC = { c: 'coche', k: '', p: '', n: 20 };
const MARCA = b => ({ BMW: 'BMW', KIA: 'Kia', MG: 'MG', BYD: 'BYD', DS: 'DS', SEAT: 'Seat', SSANYONG: 'SsangYong', MINI: 'Mini' }[b] || b.toLowerCase().replace(/(^|[ -])\w/g, x => x.toUpperCase()));
function coches() {
  const P = new Map(T.map(r => [r.k + r.id, r])), cc = AU.filter(x => x.c === 'coche'), marcas = Object.entries(cc.reduce((a, x) => { if (x.b) a[x.b] = (a[x.b] || 0) + 1; return a; }, {})).sort((a, b) => b[1] - a[1]).slice(0, 12);
  pinta('inicio', 'Los coches de los políticos', `<h1>¿Quién tiene los mejores coches?</h1><p class="lead">Los ${nf.format(AU.length)} coches, motos y barcos que declaran, ordenados por lo que costaba cada modelo nuevo.</p>
  <button class="back">${ico('atras')}Volver</button><section style="margin-top:8px"><div id="ck"></div></section>
  <section><h2>Las marcas que más se repiten</h2><div class="panel"><ul class="marcas">${marcas.map(([b, n]) => `<li><span>${esc(MARCA(b))}</span><i style="width:${n / marcas[0][1] * 100}%"></i><b>${n}</b></li>`).join('')}</ul></div></section>`);
  $('.back').onclick = () => { location.hash = '#/'; };
  const dib = () => {
    const pr = x => x.p ?? x.v, L = AU.filter(x => x.c === esC.c).map(x => ({ x, r: P.get(x.k + x.i) })).filter(o => o.r && (!esC.k || o.x.k === esC.k) && (!esC.p || o.r.pt === esC.p)).sort((a, b) => esC.c === 'coche' ? (pr(b.x) || 0) - (pr(a.x) || 0) || a.x.d.localeCompare(b.x.d, 'es') : (b.x.v || 0) - (a.x.v || 0) || a.x.d.localeCompare(b.x.d, 'es')), mx = L.length ? pr(L[0].x) || 1 : 1, sin = cc.filter(x => !pr(x)).length;
    $('#ck').innerHTML = `<div class="pick" role="group" aria-label="Qué ver">${[['coche', 'Coches'], ['moto', 'Motos'], ['barco', 'Barcos'], ['otro', 'Tractores y otros']].map(([i, t]) => `<button type="button" data-m="${i}" aria-pressed="${i === esC.c}">${t}</button>`).join('')}</div><div class="bar2"><select id="fk" aria-label="Institución"><option value="">Todas las instituciones</option>${INST.filter(k => AU.some(x => x.k === k.id)).map(k => `<option value="${k.id}" ${k.id === esC.k ? 'selected' : ''}>${k.l}</option>`).join('')}</select><select id="fp" aria-label="Partido"><option value="">Todos los partidos</option>${Object.keys(PART).filter(p => T.some(r => r.pt === p && (!esC.k || r.k === esC.k))).map(p => `<option ${p === esC.p ? 'selected' : ''}>${p}</option>`).join('')}</select></div>
    <ol class="rank">${L.slice(0, esC.n).map(({ x, r }, i) => `<li><a href="${dir(r)}"><span class="n">${i + 1}</span>${av(r)}<span class="who"><b>${x.d === 'Sin descripción' ? 'No dice qué coche es' : esc(x.d)}</b><small>${esc(r.n)}. ${subT(r)}${x.y ? `. Comprado en ${x.y}` : ''}</small></span><span class="v">${esC.c === 'coche' ? pr(x) ? corto(pr(x)) : '' : x.v ? corto(x.v) : ''}${esC.c === 'coche' ? `<small>${x.p ? 'nuevo' : x.v ? 'declara' : 'sin precio'}</small>` : ''}</span>${esC.c === 'coche' && pr(x) ? `<span class="b" style="width:${Math.max(.8, pr(x) / mx * 100)}%"></span>` : ''}</a></li>`).join('') || '<li style="padding:18px">Nadie con estos filtros declara ninguno.</li>'}</ol>
    ${L.length > esC.n ? `<button class="more">Ver ${Math.min(30, L.length - esC.n)} más de ${L.length}</button>` : ''}
    <p class="note">${esC.c === 'coche' ? `El precio es aproximado: lo que cuesta ese modelo nuevo, en una versión normal, según la tabla oficial de Hacienda para 2026. No es lo que vale hoy ni lo que pagaron, porque las declaraciones no lo dicen, y muchos son de segunda mano. ${sin} coches están al final sin precio porque no ponen el modelo, no está en la tabla o es un clásico.` : 'Las motos y los barcos no se pueden ordenar por precio: casi nadie pone cuánto valen.'} Alguno es solo en parte suyo o de su empresa.</p>`;
    const c = $('#ck'); escuchaMedida(c, id => { esC.c = id; esC.n = 20; dib(); }); $('#fk').onchange = e => { esC.k = e.target.value; esC.p = ''; esC.n = 20; dib(); }; $('#fp').onchange = e => { esC.p = e.target.value; esC.n = 20; dib(); };
    const b = $('.more', c); if (b) b.onclick = () => { const y = scrollY; esC.n += 30; dib(); scrollTo(0, y); };
  }; dib();
}
function rankingT() {
  const L0 = ['patrimonio', 'sueldo', 'liquido', 'cuentas', 'inversiones', 'viviendas', 'inmuebles', 'deudas'].map(id => TM.find(m => m.id === id)), m = L0.find(x => x.id === est0.m) || L0[0], caja = $('#rk');
  const L = T.filter(r => r.f && (!est0.k || r.k === est0.k) && (!est0.p || r.pt === est0.p) && m.g(r) > 0).sort((a, b) => m.g(b) - m.g(a) || a.ap.localeCompare(b.ap, 'es')), max = m.g(L[0] || { m: {}, su: {} }) || 1;
  const P = Object.keys(PART).filter(p => T.some(r => r.pt === p && (!est0.k || r.k === est0.k)));
  caja.innerHTML = selMedida(L0, m.id) + `<div class="bar2"><select id="fk" aria-label="Institución"><option value="">Todas las instituciones</option>${INST.map(k => `<option value="${k.id}" ${k.id === est0.k ? 'selected' : ''}>${k.l}</option>`).join('')}</select><select id="fp" aria-label="Partido"><option value="">Todos los partidos</option>${P.map(p => `<option ${p === est0.p ? 'selected' : ''}>${p}</option>`).join('')}</select></div>
  <ol class="rank">${L.slice(0, est0.n).map((r, i) => `<li><a href="${dir(r)}"><span class="n">${i + 1}</span>${av(r)}<span class="who"><b>${esc(r.n)}</b><small>${subT(r)}</small></span><span class="v">${valor(m, m.g(r))}</span><span class="b" style="width:${Math.max(.8, m.g(r) / max * 100)}%"></span></a></li>`).join('') || '<li style="padding:18px">Nadie con estos filtros declara este dato.</li>'}</ol>
  ${L.length > est0.n ? `<button class="more">Ver ${Math.min(30, L.length - est0.n)} más de ${L.length}</button>` : ''}
  <p class="note">${m.id === 'patrimonio' ? 'Dinero en cuentas, inversiones, inmuebles y vehículos, menos lo que deben en préstamos. Los vehículos cuentan por lo que declaran o, si no lo dicen, por lo que valían el año de la declaración según las tablas de Hacienda. Los inmuebles cuentan por su valor catastral y solo por la parte que es suya. En el Congreso es una aproximación, porque no publica cuánto valen: se usa el valor catastral medio de su provincia según el Catastro.' : m.id === 'sueldo' ? 'Lo que cobran al año por su cargo, antes de impuestos. En el Congreso, Andalucía y la Casa Real es de 2026; en Cataluña, lo cobrado en 2025.' : 'Cada uno, con la última declaración que ha publicado su institución. Cada parlamento usa su propio formulario, así que las comparaciones entre instituciones son orientativas.'} Quien está en dos instituciones sale dos veces.</p>`;
  escuchaMedida(caja, id => { est0.m = id; est0.n = 15; rankingT(); });
  $('#fk').onchange = e => { est0.k = e.target.value; est0.p = ''; est0.n = 15; rankingT(); }; $('#fp').onchange = e => { est0.p = e.target.value; est0.n = 15; rankingT(); };
  const b = $('.more', caja); if (b) b.onclick = () => { const y = scrollY; est0.n += 30; rankingT(); scrollTo(0, y); };
}
function pinta(tab, titulo, html, quieto) {
  const y = scrollY; $('#main').innerHTML = html + `<footer>Hecho por <a href="https://ivarrado.me/">ivarrado</a> con los datos publicados por ${K.pie || (K.pagina ? 'la ' : (K.art || 'el') + ' ') + K.n}. No es una web oficial.</footer>`;
  const h1 = $('#main').firstElementChild; if (h1.tagName === 'H1') { const he = document.createElement('div'), l = h1.nextElementSibling; he.className = 'hero'; h1.before(he); he.append(h1); if (l?.className === 'lead') he.append(l); }
  document.title = tab === 'inicio' && titulo.startsWith('Qué') ? titulo : `${titulo} | quetienen`;
  $$('.tabs a').forEach(a => a.dataset.t === tab ? a.setAttribute('aria-current', 'page') : a.removeAttribute('aria-current'));
  scrollTo(0, quieto ? y : 0);
}
const pos = {};
async function ruta() {
  cierra(); if (ultimo) prev = true; const hh = decodeURIComponent(location.hash.slice(1)) || '/', p = hh.split('/').filter(Boolean);
  const k = !p.length || p[0] === 'coches' ? TODO : INST.find(x => x.id === p[0]) || INST[0]; if (k.id === p[0]) p.shift(); // las direcciones viejas, sin institución, son del Congreso
  document.documentElement.dataset.inst = k.id; const tc = getComputedStyle(document.documentElement).getPropertyValue('--bg'); $$('meta[name=theme-color]').forEach(x => { x.content = tc; });
  document.body.classList.toggle('solo', k === TODO || !!k.pagina); if (k === TODO) { K = k; D = []; marca(k); $('#main').ariaBusy = 'true'; try { await indice(); if (p[0] === 'coches') AU ||= await fetch('data/coches.json' + V).then(r => r.json()); if ((decodeURIComponent(location.hash.slice(1)) || '/') !== hh) return; p[0] === 'coches' ? coches() : portada(); } catch (e) { console.error(e); $('#main').innerHTML = '<div class="loading">No se han podido cargar los datos. Comprueba la conexión y vuelve a entrar.</div>'; } finally { $('#main').ariaBusy = null; } if (pos[hh] && volviendo) scrollTo(0, pos[hh]); volviendo = false; ultimo = hh; return; }
  if (k.pagina) { K = k; FUENTE = k.fuente; D = []; marca(k); k.pagina(); ultimo = hh; return; }
  if (k !== K || !D.length) { marca(k); $('#main').ariaBusy = 'true'; try { await carga(k); } catch (e) { console.error(e); $('#main').innerHTML = '<div class="loading">No se han podido cargar los datos. Comprueba la conexión.<br><button class="btn" id="otra">Volver a intentarlo</button></div>'; $('#otra').onclick = ruta; D = []; return; } finally { $('#main').ariaBusy = null; } if ((decodeURIComponent(location.hash.slice(1)) || '/') !== hh) return; }
  ({ hemiciclo, partidos, inmuebles: K.resumen ? inicio : inmuebles, datos }[p[0]] || (p[0] === 'd' ? () => ficha(p[1]) : inicio))();
  if (pos[hh] && volviendo) scrollTo(0, pos[hh]); volviendo = false; ultimo = hh;
}
const cache = {}, V = new URL(import.meta.url).search; // la versión va en la dirección, para no mezclar ficheros viejos y nuevos
async function carga(k) {
  const L = cache[k.id] ||= await fetch(k.archivo + V).then(r => { if (!r.ok) throw r.status; return r.json(); });
  const his = await (cache.his ||= fetch('data/historial.json' + V).then(r => r.json()).catch(() => ({})));
  const planos = k.plano ? await (cache.planos ||= fetch('data/escanos.json' + V).then(r => r.json()).catch(() => ({}))) : {};
  K = k; FUENTE = k.fuente; D = L.filter(r => !r.falta); if (D.length < L.length) K.faltan = L.filter(r => r.falta); PL = planos[k.id] || null; porId = new Map(); ORDEN = Object.keys(PART).filter(p => D.some(r => r.pt === p)); M = TM.filter(m => k.med ? k.med.includes(m.id) : !m.solo_en || m.solo_en.split(' ').includes(k.id) || k.ex?.includes(m.id)); TM.find(m => m.id === 'sueldo').nada = k.nada || 'No cobra'; TM.find(m => m.id === 'catastral').t = k.tv ? 'Valor de inmuebles' : 'Valor catastral';
  D.forEach(r => { porId.set(r.id, r); r.todo ||= [...(his[k.id + '/' + r.id]?.docs || []), ...r.docs].sort((a, b) => a.f < b.f ? -1 : a.f > b.f ? 1 : 0); r.busca ||= [...plano(`${r.n} ${r.pt} ${r.pr} ${r.g}`).split(/[^a-z0-9]+/), plano(r.pr)]; const e = r.docs.filter(d => d.m && !d.h?.includes('dep') && d.m.dep != null); r.dif = e.length > 1 ? e.at(-1).m.dep - e[0].m.dep : null; });
  Object.assign(est, { p: '', q: '', n: 15 }); if (!M.includes(medida(est.m)) || !M.some(m => m.id === est.m)) est.m = 'patrimonio'; if (hm !== 'partido' && !M.some(m => m.id === hm)) hm = 'partido'; if (!M.some(m => m.id === pm)) pm = 'patrimonio';
  $$('.tabs a').forEach(a => { a.href = h(a.dataset.t === 'inicio' ? '' : a.dataset.t); a.hidden = a.dataset.t === 'inmuebles' && !!k.resumen; }); marca(k); 
}
let volviendo = false; addEventListener('popstate', () => volviendo = true);
addEventListener('scroll', () => { if (ultimo) pos[ultimo] = scrollY; }, { passive: true });
document.addEventListener('click', e => { if (e.target.closest('a[href^="#/"]')) volviendo = false; });
history.scrollRestoration = 'manual';
$$('[data-i]').forEach(e => e.innerHTML = ico(e.dataset.i));
addEventListener('hashchange', ruta); ruta();
