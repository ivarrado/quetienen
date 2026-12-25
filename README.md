# quetienen

Los bienes que declararon los diputados del Congreso entre 2023 y 2026 (XV Legislatura): casas, dinero en cuentas, inversiones, préstamos y cómo han cambiado.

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

El sueldo es un cálculo: las [cuantías oficiales de 2026](https://www.congreso.es/cem/regecodip) aplicadas a los cargos que tenía cada diputado según su ficha del Congreso, en 14 pagas (`herramientas/sueldos.py`). El de los miembros del Gobierno sale de las tablas del Ministerio de Hacienda.

No se incluyen direcciones ni nombres de familiares.

La carpeta `herramientas` guarda los programas con los que se leyeron, para repetirlo cuando se publiquen las declaraciones de la XVI Legislatura.

## Uso

Es una web estática sin dependencias. Para verla en local: `python3 -m http.server`.

Tipografías: Bricolage Grotesque y Onest (licencia OFL).

Hecho por [ivarrado](https://ivarrado.me/). No es una web oficial.
