#!/usr/bin/env bash
# Una tanda del timer horario (stanford-ia.timer): baja unos pocos subtítulos (YouTube corta
# después de ~30-45 seguidos), manda los nuevos al separador por la API (Batches) y regenera
# la web. Cuando ya no queda nada por hacer, apaga el timer.
#
# Orden: primero los videos nunca intentados; cuando se acaban, una sola pasada más por los
# que dieron 429 (data/.reintento-429-hecho marca que ya se hizo).
set -uo pipefail
cd "$(dirname "$0")/.."
POR_TANDA=15
LOG=logs/tanda.log
exec >>"$LOG" 2>&1
exec 9>/tmp/stanford-ia-tanda.lock
flock -n 9 || { echo "$(date '+%F %T') la tanda anterior sigue corriendo; salteo"; exit 0; }
echo "=== $(date '+%F %T') tanda"

# La key vive en la config de fish; un servicio de systemd no la carga solo.
if [ -z "${ANTHROPIC_API_KEY:-}" ]; then
  ANTHROPIC_API_KEY=$(sed -nE 's/^set -gx ANTHROPIC_API_KEY "([^"]+)".*/\1/p' \
    "$HOME/.config/fish/conf.d/anthropic-api-key.fish" 2>/dev/null)
  export ANTHROPIC_API_KEY
fi

cuenta() {  # nunca-intentados  con-429  con-subs-sin-separador
  python3 - <<'PY'
import json, os
inv = json.load(open("data/inventario.json"))
ids = {v["id"] for g in inv for v in g["videos"]}
sin = json.load(open("data/sin-subtitulos.json")) if os.path.exists("data/sin-subtitulos.json") else {}
subs = {f.split(".")[0] for f in os.listdir("data/subs") if f.endswith(".json3")} & ids
seg = {f[:-5] for f in os.listdir("data/segmentos")} & ids
print(len(ids - subs - sin.keys()), sum(v == "429" for v in sin.values()), len(subs - seg))
PY
}

read -r nuevos con429 sin_seg < <(cuenta)
echo "nunca intentados: $nuevos · con 429: $con429 · sin separador: $sin_seg"

PAUSA_HORAS=4
bloqueado() {  # subtitulos.py sale con 1 cuando YouTube bloquea en general
  if [ "$1" -eq 1 ]; then
    date -d "+$PAUSA_HORAS hours" +%s > data/.pausa-youtube-hasta
    echo "bloqueo general de YouTube: no pido subtítulos hasta $(date -d "+$PAUSA_HORAS hours" '+%F %H:%M')"
  fi
}

if [ "$(cat data/.pausa-youtube-hasta 2>/dev/null || echo 0)" -gt "$(date +%s)" ]; then
  echo "YouTube en pausa hasta $(date -d @"$(cat data/.pausa-youtube-hasta)" '+%F %H:%M'): salteo subtítulos"
elif [ "$nuevos" -gt 0 ]; then
  python3 -u scripts/subtitulos.py --max "$POR_TANDA" | tee -a logs/subtitulos.log
  bloqueado "${PIPESTATUS[0]}"
elif [ "$con429" -gt 0 ] && [ ! -e data/.reintento-429-hecho ]; then
  # Reintenta los 429 de a una tanda por hora hasta haberlos probado todos una vez más.
  # Los que bajan salen de la lista, así que el desplazamiento solo cuenta los que siguen con 429.
  probados=$(cat data/.reintento-429-probados 2>/dev/null || echo 0)
  python3 -u scripts/subtitulos.py --reintentar-429 --saltear "$probados" --max "$POR_TANDA" | tee -a logs/subtitulos.log
  bloqueado "${PIPESTATUS[0]}"
  read -r _ despues _ < <(cuenta)
  probados=$((probados + POR_TANDA - (con429 - despues)))
  echo "$probados" > data/.reintento-429-probados
  [ "$probados" -ge "$despues" ] && touch data/.reintento-429-hecho
fi

read -r nuevos con429 sin_seg < <(cuenta)
if [ "$sin_seg" -gt 0 ]; then
  if [ -n "${ANTHROPIC_API_KEY:-}" ]; then
    uv run -q scripts/segmentar_batch.py correr
  else
    echo "falta ANTHROPIC_API_KEY: no mando el separador"
  fi
fi

read -r nuevos con429 sin_seg < <(cuenta)
if [ "$nuevos" -eq 0 ] && { [ "$con429" -eq 0 ] || [ -e data/.reintento-429-hecho ]; } && [ "$sin_seg" -eq 0 ]; then
  echo "$(date '+%F %T') todo listo ($con429 quedaron con 429 definitivo): apago el timer"
  notify-send "Stanford IA" "Terminó: todos los videos posibles tienen separador." 2>/dev/null || true
  systemctl --user disable --now stanford-ia.timer
fi
echo "=== $(date '+%F %T') fin de tanda"
