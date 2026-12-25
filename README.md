# quetienen

Los bienes que declaran los políticos españoles y lo que cobran: casas, dinero en cuentas, inversiones, préstamos y sueldo.

Por ahora: Congreso de los Diputados (2023 a 2026) Parlamento de Andalucía (desde 2026), Parlament de Catalunya (desde 2024) y Casa Real (2026).

**Web:** https://ivarrado.me/quetienen/

## Qué hay

- Rankings y buscador por nombre, partido o provincia
- Hemiciclo interactivo
- Comparación por partidos
- Todos los inmuebles
- Lo que cobra cada diputado al año, según sus cargos
- Ficha de cada diputado, con su evolución y el PDF oficial de cada declaración

## Datos

`data/congreso-15.json` sale de las 833 declaraciones de bienes y rentas publicadas en [congreso.es](https://www.congreso.es/es/busqueda-de-diputados). Son documentos escaneados: cada casilla se ha leído con dos lectores de texto distintos y las cifras que no coincidían se han revisado con el documento delante. Si algo no cuadra, vale el PDF oficial.

El valor de los inmuebles (`herramientas/catastral.py`) es el que declaran en Andalucía y Cataluña. El Congreso no lo publica, así que se usa el valor catastral medio por provincia y tipo de las [estadísticas del Catastro](https://www.catastro.hacienda.gob.es/) de 2026 (`herramientas/catastro-2026.csv`). Siempre cuenta solo la parte que es suya. Lo mismo se hace con las cuentas, fondos y préstamos compartidos (`herramientas/partes.py`). Las declaraciones anteriores de cada persona, también de otras administraciones, están en `data/historial.json` (`herramientas/historial.py`). Al cambiar datos se rehace todo con `sh herramientas/todo.sh`.

El precio de los coches es el de un modelo nuevo en las tablas de Hacienda para 2026, [Orden HAC/1501/2025](https://www.boe.es/diario_boe/txt.php?id=BOE-A-2025-26357) (`herramientas/coches`).

El sueldo es un cálculo: las [cuantías oficiales de 2026](https://www.congreso.es/cem/regecodip) aplicadas a los cargos que tenía cada diputado según su ficha del Congreso, en 14 pagas (`herramientas/sueldos.py`). El de los miembros del Gobierno sale de las tablas del Ministerio de Hacienda.

`data/andalucia-13.json` sale de las declaraciones y las nóminas que publica el [Parlamento de Andalucía](https://www.parlamentodeandalucia.es/web/guest/diputados) en la ficha de cada diputado (`herramientas/andalucia`).

`data/canarias-11.json` sale de las declaraciones escaneadas que publica [parcan.es](https://www.parcan.es) en la ficha de cada diputado, leídas a mano. Los sueldos se calculan con el acuerdo de la Mesa de julio de 2024.

`herramientas/reciente.py` hace que las cifras de cada persona salgan siempre de su declaración más reciente, aunque la presentara en otra institución.

`data/cataluna-15.json` sale de las declaraciones y las rentas anuales de la ficha de cada diputado en [parlament.cat](https://www.parlament.cat) (`herramientas/cataluna`).

`data/escanos.json` tiene el asiento real de cada diputado, sacado del plano que publican el Parlamento de Andalucía y el Parlament de Catalunya. En el Congreso, el asiento de cada uno sale de las [votaciones oficiales](https://www.congreso.es/es/opendata/votaciones) (`herramientas/escanos`) y la forma del salón, de un [dibujo CC0 de Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Congreso_de_los_Diputados_de_la_XV_Legislatura_de_Espa%C3%B1a.svg), porque el Congreso ha retirado su plano.

No se incluyen direcciones ni nombres de familiares.

La carpeta `herramientas` guarda los programas con los que se leyeron, para repetirlo cuando se publiquen las declaraciones de la XVI Legislatura.

## Uso

Es una web estática sin dependencias. Para verla en local: `python3 -m http.server`.

Tipografías: Bricolage Grotesque y Onest (licencia OFL).

Hecho por [ivarrado](https://ivarrado.me/). No es una web oficial.
