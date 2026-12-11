#!/usr/bin/env python3
"""Paso 2: baja los subtítulos en inglés (json3, con marcas de tiempo) de cada video del inventario.

Retomable: saltea los que ya están en data/subs/. Va despacio para evitar el 429 de YouTube;
si un video da 429 lo reintenta una vez y sigue con el próximo. Los videos sin subtítulos quedan en
data/sin-subtitulos.json (los que dieron 429 quedan como "429";
`subtitulos.py --reintentar-429` los vuelve a probar; `--max N` baja como mucho N videos).
"""
import json
import random
import subprocess
import sys
import time
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
DATA = RAIZ / "data"
SUBS = DATA / "subs"
YTDLP = str(Path.home() / ".local/bin/yt-dlp") if (Path.home() / ".local/bin/yt-dlp").exists() else "yt-dlp"
PAUSA = (10, 20)  # segundos entre videos
MAX_429 = 8  # videos seguidos con 429 antes de cortar


def ya_esta(vid):
    return (SUBS / f"{vid}.json3").exists()


def bajar(vid, idioma="en"):
    """Una sola llamada por video: subtítulos en inglés manuales si hay, si no los automáticos
    (yt-dlp prioriza los manuales cuando existen los dos). Pide un solo archivo ("en") para
    hacer una sola descarga de subtítulos, que es justo el pedido que YouTube limita con 429.

    idioma="en-orig": el reconocimiento de voz en inglés tal cual. En algunos videos YouTube toma
    como pista base una mal detectada (holandés, árabe…) y el "en" de yt-dlp es una traducción de
    esa (tlang=en), que da 429 siempre; "en-orig" es la pista en inglés real y baja sin problema."""
    cmd = [YTDLP, "--cookies-from-browser", "chromium+GNOMEKEYRING", "--skip-download", "--no-warnings",
           "--sub-format", "json3", "--sub-langs", idioma, "--write-subs", "--write-auto-subs",
           "-o", str(SUBS / f"tmp_{vid}"), f"https://www.youtube.com/watch?v={vid}"]
    r = subprocess.run(cmd, capture_output=True, text=True)
    archivos = sorted(SUBS.glob(f"tmp_{vid}.*.json3"))
    if archivos:
        archivos[0].rename(SUBS / f"{vid}.json3")
        for a in archivos[1:]:
            a.unlink()
        return "ok"
    err = r.stderr + r.stdout
    if "429" in err or "Too Many Requests" in err:
        return "429"
    if "Sign in to confirm" in err or "bot" in err.lower():
        return "429"
    if "Private video" in err or "unavailable" in err.lower():
        return "no-disponible"
    return "sin-subs"


def main():
    SUBS.mkdir(parents=True, exist_ok=True)
    inv = json.loads((DATA / "inventario.json").read_text())
    vids = []
    for g in inv:
        for v in g["videos"]:
            if v["id"] not in vids:
                vids.append(v["id"])
    faltan = [v for v in vids if not ya_esta(v)]
    sin = json.loads((DATA / "sin-subtitulos.json").read_text()) if (DATA / "sin-subtitulos.json").exists() else {}
    if "--reintentar-429" in sys.argv:  # vuelve a probar los que quedaron con 429
        saltear = {k for k, v in sin.items() if v != "429"}
    else:
        saltear = set(sin)
    faltan = [v for v in faltan if v not in saltear]
    if "--saltear" in sys.argv:  # para recorrer los 429 de a tandas sin repetir los mismos
        faltan = faltan[int(sys.argv[sys.argv.index("--saltear") + 1]):]
    if "--max" in sys.argv:  # tope de videos por corrida (lo usa el timer horario)
        faltan = faltan[: int(sys.argv[sys.argv.index("--max") + 1])]
    print(f"{len(vids)} videos, faltan {len(faltan)}", flush=True)

    # Un 429 suele ser de un video puntual (subtítulos automáticos detectados en otro idioma:
    # YouTube limita las traducciones automáticas), no un bloqueo general. Se reintenta una vez,
    # se anota como "429" y se sigue. Muchos videos seguidos con 429 sí es un bloqueo: corta.
    antes_429 = {k for k, v in sin.items() if v == "429"}
    racha = []  # videos seguidos con 429
    reintento = "--reintentar-429" in sys.argv
    for i, vid in enumerate(faltan, 1):
        # Al reintentar un 429, primero la pista "en-orig" (ver bajar); si no existe, la "en" de siempre.
        res = bajar(vid, "en-orig") if reintento else bajar(vid)
        if reintento and res not in ("ok", "429"):
            res = bajar(vid)
        if res == "429":
            time.sleep(60)
            res = bajar(vid, "en-orig") if reintento else bajar(vid)
        racha = racha + [vid] if res == "429" else []
        if len(racha) >= MAX_429:
            # Es un bloqueo general: los de la racha no tienen nada de malo, vuelven a la cola.
            for v in racha[:-1]:
                if v not in antes_429:
                    sin.pop(v, None)
            (DATA / "sin-subtitulos.json").write_text(json.dumps(sin, indent=1))
            print(f"--- {time.strftime('%F %T')} {MAX_429} videos seguidos con 429: parece un "
                  "bloqueo general de YouTube. Corto; probá más tarde.", flush=True)
            return 1
        if res == "ok":
            sin.pop(vid, None)
        else:
            sin[vid] = res
        (DATA / "sin-subtitulos.json").write_text(json.dumps(sin, indent=1))
        print(f"[{i}/{len(faltan)}] {vid} {res}", flush=True)
        time.sleep(random.uniform(*PAUSA))


if __name__ == "__main__":
    sys.exit(main())
