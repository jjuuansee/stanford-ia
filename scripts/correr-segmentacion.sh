#!/usr/bin/env bash
# Segmenta en tandas mientras los subtítulos siguen bajando; después de cada tanda regenera
# markdown/ y web/datos.js. Si se alcanza el límite de uso de Claude, espera 30 min y retoma.
cd "$(dirname "$0")/.."
while true; do
  salida=$(python3 -u scripts/segmentar.py --modelo haiku --paralelo 3 2>&1 | tee -a logs/segmentar.log)
  python3 scripts/generar.py >> logs/segmentar.log 2>&1
  if grep -q "^0 videos para segmentar" <<<"$salida" && ! ps -eo args | grep -q "^python3 -u scripts/subtitulos.py\|/python3 -u scripts/subtitulos.py"; then
    echo "Todo segmentado." | tee -a logs/segmentar.log; break
  fi
  if grep -q "Límite de uso" <<<"$salida"; then sleep 1800; else sleep 300; fi
done
