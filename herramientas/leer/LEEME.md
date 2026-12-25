# Leer declaraciones nuevas del Congreso

Guía para añadir a la web las declaraciones de una legislatura (la XVI o las que cambien después).

## 0. Requisitos

`apt-get install -y tesseract-ocr tesseract-ocr-spa poppler-utils` y `pip install opencv-python-headless rapidocr-onnxruntime numpy playwright`.

## 1. Mirar si hay algo nuevo

congreso.es rechaza las peticiones desde servidores, así que se hace desde un navegador normal, en una pestaña abierta en https://www.congreso.es/es/opendata/diputados:

```js
const t = await (await fetch('https://ivarrado.me/quetienen/herramientas/leer/descargar.js', {cache:'no-store'})).text(); (0, eval)(t);
qt.fichas('XVI').then(r => qt.res = r); 'en marcha'      // tarda unos 4 minutos; mirar qt.estado y al final qt.res
```

`qt.res.nuevas` es el número de declaraciones de bienes que la web todavía no tiene. Si es 0, no hay nada que hacer.

## 2. Descargar

`qt.paquete('16').then(r => qt.pk = r)` baja los PDF nuevos y guarda `quetienen-congreso-16.tar` en Descargas. Si la web ya tenía datos de esa legislatura, usar `qt.paquete('16', true)` para bajarlos todos y rehacer el archivo completo: así se unen bien los cambios con las declaraciones anteriores.

## 3. Leer

```bash
mkdir -p /tmp/q16 && tar xf quetienen-congreso-16.tar -C /tmp/q16
QT=/tmp/q16 LEG=16 bash herramientas/leer/leer.sh
```

El resultado queda en `/tmp/q16/salida.json`, con el mismo formato que `data/congreso-15.json`.

Antes de nada:

- Comprobar que el formulario es el mismo que el de la XV (`formulario/`). `cells.py` imprime cuánto encaja cada página: por debajo de 0,9 hay que mirarla. Si el formulario ha cambiado, hacer un modelo nuevo **vacío** (sin datos ni firma de nadie) y ajustar las casillas de `cells.py`.
- `pages.txt` dice cuántas páginas tiene cada documento. Los de 1 página remiten a otra declaración; los de 3 están publicados sin las páginas 2 y 4.
- `PART` y `GR` en `export.py` son los partidos y grupos: añadir los nuevos.
- `ENGOB` en `sueldos.py`: diputados que a la vez son miembros del Gobierno (lamoncloa.gob.es). `CUANTIAS`: revisar congreso.es/cem/regecodip.

## 4. Revisar a ojo

`ver.py` recorta una casilla del PDF para mirarla: `QT=/tmp/q16 python3 herramientas/leer/ver.py /tmp/v.png 000123_000:4:prestamos.0.pend`

1. Todas las cifras de `work/dudosas.json`.
2. Los 10 valores más altos de cada ranking, y los líderes de cada partido.
3. Los bienes y deudas escritos en «observaciones» y «otras deudas»: no están en las tablas y hay que añadirlos en `EX` (o `OBL`) de `manual.py`.
4. Ocho documentos al azar, enteros, contra el PDF.

Las correcciones van en `manual.py` y se vuelve a ejecutar `build.py` y `export.py`.

**Nunca se publica:** direcciones de viviendas, nombres de familiares, matrículas, DNI ni números de cuenta. Buscarlos en todos los textos antes de subir.

Los sueldos y los datos salen solo de fuentes oficiales.

## 5. Publicar

Guardar el resultado en `data/congreso-16.json`, añadirlo a la web (`js/app.js`), probar todas las fichas en móvil y ordenador, y subir a `main`. Después, comprobar que se ve en https://ivarrado.me/quetienen/.
