#!/usr/bin/env bash
# Muestra el avance del pipeline.
cd "$(dirname "$0")/.."
total=$(python3 -c "import json;d=json.load(open('data/inventario.json'));print(len({v['id'] for g in d for v in g['videos']}))")
subs=$(ls data/subs/*.json3 2>/dev/null | wc -l)
seg=$(ls data/segmentos/*.json 2>/dev/null | wc -l)
sin=$(python3 -c "import json;print(len(json.load(open('data/sin-subtitulos.json'))))" 2>/dev/null || echo 0)
echo "Videos: $total · subtítulos: $subs · sin subtítulos: $sin · con separador: $seg"
echo "Procesos:"; ps -eo pid,etime,args | grep -E "scripts/(subtitulos|segmentar)\.py|correr-segmentacion" | grep -v grep
echo "Último subtítulo: $(tail -1 logs/subtitulos.log)"
echo "Último separador: $(grep -E "^Lote .*guardados" logs/tanda.log | tail -1)"
echo "Última tanda: $(grep -E "^=== " logs/tanda.log | tail -1)"
