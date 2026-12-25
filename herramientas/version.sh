#!/bin/sh
# Antes de publicar: pone en index.html una versión nueva si ha cambiado algo, para que nadie vea ficheros viejos guardados en el móvil.
cd "$(dirname "$0")/.." && v=$(cat js/*.js css/*.css data/*.json | md5sum | cut -c1-8) && sed -i -E "s#(css/app\.css|js/app\.js)(\?v=[0-9a-f]+)?\"#\1?v=$v\"#" index.html && echo "$v"
