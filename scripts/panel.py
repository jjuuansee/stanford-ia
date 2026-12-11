#!/usr/bin/env python3
"""Panel en vivo del pipeline: qué video se está bajando, barras de avance y qué etapa sigue.

Uso: python3 scripts/panel.py      (Ctrl+C para salir; solo lee, no toca nada)
"""
import json
import re
import shutil
import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
DATA = RAIZ / "data"
LOG_SUBS = RAIZ / "logs" / "subtitulos.log"
REFRESCO = 2  # segundos

R, B, D = "\033[0m", "\033[1m", "\033[2m"
VERDE, AMARILLO, ROJO, CIAN = "\033[32m", "\033[33m", "\033[31m", "\033[36m"


def cargar(p, defecto):
    try:
        return json.loads(p.read_text())
    except Exception:  # noqa: BLE001
        return defecto


def barra(hecho, total, ancho, color=VERDE):
    frac = hecho / total if total else 1
    llenos = int(frac * ancho)
    return f"{color}{'█' * llenos}{D}{'░' * (ancho - llenos)}{R} {frac:6.1%}"


def dur(seg):
    seg = int(seg)
    h, m = seg // 3600, seg % 3600 // 60
    return f"{h} h {m:02d} min" if h else f"{m} min {seg % 60:02d} s"


def corriendo(patron):
    """PIDs y argumentos de procesos cuyo comando contiene `patron` (sin contar este panel)."""
    salida = subprocess.run(["ps", "-eo", "pid=,args="], capture_output=True, text=True).stdout
    return [l.strip() for l in salida.splitlines() if patron in l and "panel.py" not in l]


def videos():
    inv = cargar(DATA / "inventario.json", [])
    vs = {}
    for g in inv:
        for v in g["videos"]:
            vs.setdefault(v["id"], {**v, "curso": f"{g['codigo']} {g['nombre']}".strip()})
    return vs


def main():
    vs = videos()
    historial = []  # (momento, subtítulos bajados) para estimar el ritmo
    while True:
        ancho = max(20, min(60, shutil.get_terminal_size().columns - 30))
        subs = {p.name.split(".")[0] for p in (DATA / "subs").glob("*.json3")} & vs.keys()
        seg = {p.stem for p in (DATA / "segmentos").glob("*.json")} & vs.keys()
        sin = cargar(DATA / "sin-subtitulos.json", {})
        con429 = sorted(k for k, v in sin.items() if v == "429")
        sin_subs = len(sin) - len(con429)
        lotes = cargar(DATA / "batches.json", [])
        en_vuelo = [l for l in lotes if not l["recogido"]]
        total = len(vs)
        ahora = time.time()
        historial = [(t, n) for t, n in historial if ahora - t < 600] + [(ahora, len(subs))]

        o = [f"{B}Stanford IA · pipeline{R}   {D}{datetime.now():%H:%M:%S} · Ctrl+C para salir{R}"]
        timer = subprocess.run(["systemctl", "--user", "list-timers", "stanford-ia.timer", "--no-legend"],
                               capture_output=True, text=True).stdout.split()
        if timer:
            prox = datetime.strptime(f"{timer[1]} {timer[2]}", "%Y-%m-%d %H:%M:%S")
            falta = max(0, int((prox - datetime.now()).total_seconds()))
            o.append(f"{D}timer horario activo · próxima tanda {prox:%H:%M} (en {falta // 60} min) · "
                     f"log: logs/tanda.log{R}")
        else:
            o.append(f"{D}timer horario apagado{R}")
        o.append("")

        # 1) Subtítulos
        bajando = corriendo("scripts/subtitulos.py")
        estado = f"{VERDE}● bajando{R}" if bajando else f"{D}○ detenido{R}"
        o.append(f"{B}1. Subtítulos de YouTube{R}  {estado}")
        pausa = DATA / ".pausa-youtube-hasta"
        if pausa.exists() and int(pausa.read_text().strip() or 0) > ahora:
            hasta = datetime.fromtimestamp(int(pausa.read_text().strip()))
            o.append(f"   {AMARILLO}⏸ YouTube bloqueó la conexión: el timer no pide subtítulos hasta las {hasta:%H:%M}{R}")
        resueltos = len(subs) + len(sin)
        o.append(f"   {barra(resueltos, total, ancho)}  {resueltos}/{total}")
        o.append(f"   {VERDE}{len(subs)} bajados{R} · {AMARILLO}{len(con429)} con 429{R} · "
                 f"{D}{sin_subs} sin subtítulos{R} · faltan {total - resueltos}")
        yt = corriendo("yt-dlp")
        actual = None
        for linea in yt:
            m = re.search(r"watch\?v=([\w-]{11})", linea)
            if m:
                actual = m.group(1)
        if actual and actual in vs:
            v = vs[actual]
            o.append(f"   {CIAN}▶ ahora:{R} {v['titulo'][:ancho + 10]}")
            o.append(f"     {D}{v['curso'][:ancho + 10]} · {dur(v['duracion'] or 0)} · {actual}{R}")
        elif bajando:
            o.append(f"   {D}▶ pausa entre videos (10–20 s){R}")
        if bajando and len(historial) > 1 and historial[-1][1] > historial[0][1]:
            ritmo = (historial[-1][0] - historial[0][0]) / (historial[-1][1] - historial[0][1])
            o.append(f"   {D}~{ritmo:.0f} s por video · terminaría en ~{dur(ritmo * (total - resueltos))}{R}")
        elif bajando:
            o.append(f"   {D}~25 s por video · terminaría en ~{dur(25 * (total - resueltos))}{R}")
        if LOG_SUBS.exists():
            ultimas = [l for l in LOG_SUBS.read_text().splitlines() if l.startswith(("[", "---"))][-4:]
            for l in ultimas:
                color = VERDE if l.endswith(" ok") else AMARILLO if "429" in l else D
                m = re.match(r"\[(\d+/\d+)\] ([\w-]{11}) (\S+)", l)
                if m and m.group(2) in vs:
                    l = f"[{m.group(1)}] {m.group(3):4} {vs[m.group(2)]['titulo']}"
                o.append(f"   {color}{l[:ancho + 25]}{R}")
        o.append("")

        # 2) Separador por tema
        falta_seg = len(subs - seg)
        o.append(f"{B}2. Separador por tema (Claude API, Batches){R}  "
                 + (f"{VERDE}● lote en proceso{R}" if en_vuelo else f"{D}○ sin lotes en vuelo{R}"))
        o.append(f"   {barra(len(seg), len(subs), ancho)}  {len(seg)}/{len(subs)} con subtítulos")
        for l in en_vuelo:
            o.append(f"   {CIAN}▶{R} lote {l['id'][-8:]} con {len(l['videos'])} videos, enviado {l['creado'][11:16]}")
        if falta_seg and not en_vuelo:
            o.append(f"   {AMARILLO}{falta_seg} videos esperan separador{R} → "
                     f"uv run scripts/segmentar_batch.py correr  {D}(~${falta_seg * 0.0021:.2f}){R}")
        gasto = sum((l.get("tokens_entrada", 0) * 0.05 + l.get("tokens_salida", 0) * 0.25) / 1e6 for l in lotes)
        o.append(f"   {D}gastado en la API: ${gasto:.2f}{R}")
        o.append("")

        # 3) Markdown y web
        datos = RAIZ / "web" / "datos.js"
        ultimo_seg = max((p.stat().st_mtime for p in (DATA / "segmentos").glob("*.json")), default=0)
        al_dia = datos.exists() and datos.stat().st_mtime >= ultimo_seg
        o.append(f"{B}3. Markdown y web{R}  " + (f"{VERDE}✓ al día{R}" if al_dia else
                 f"{AMARILLO}desactualizada{R} → python3 scripts/generar.py"))
        o.append(f"   {D}ver: bash scripts/web.sh → http://localhost:8765{R}")

        sys.stdout.write("\033[H\033[J" + "\n".join(o) + "\n")
        sys.stdout.flush()
        time.sleep(REFRESCO)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print()
