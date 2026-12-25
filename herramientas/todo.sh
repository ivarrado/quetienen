#!/bin/sh
# Rehace todos los cálculos, en orden, después de cambiar datos. Los coches necesitan coches/tabla.json (coches/tabla.py la saca de la Orden HAC/1501/2025).
cd "$(dirname "$0")" && (cd historial && python3 otros.py) && python3 historial.py && python3 castellano.py && python3 partes.py && python3 catastral.py >/dev/null && { [ -f coches/tabla.json ] && (cd coches && python3 casa.py >/dev/null && python3 valor.py) || echo 'sin coches/tabla.json: no se tocan los vehículos'; } && python3 reciente.py && python3 indice.py && sh version.sh
