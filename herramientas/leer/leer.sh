#!/bin/bash
# uso: QT=/ruta/carpeta LEG=16 bash leer.sh     (la carpeta tiene raw/index.json, raw/diputados.json y raw/pdf/*.pdf)
set -e
export QT="${QT:-$PWD}" LEG="${LEG:-16}"; A="$(cd "$(dirname "$0")" && pwd)"; mkdir -p "$QT/work"
for f in "$QT"/raw/pdf/*.pdf; do echo "$(pdfinfo "$f" 2>/dev/null | awk '/^Pages/{print $2}') $(basename "$f")"; done > "$QT/work/pages.txt"
echo "paginas por documento:"; cut -d' ' -f1 "$QT/work/pages.txt" | sort | uniq -c
python3 "$A/cells.py" && python3 "$A/ocr.py" && python3 "$A/fechas.py" && python3 "$A/build.py" && python3 "$A/export.py"
echo "Cifras dudosas (mirar el PDF): $QT/work/dudosas.json    Resultado: $QT/salida.json"
