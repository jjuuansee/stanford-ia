# /// script
# requires-python = ">=3.10"
# dependencies = ["faster-whisper>=1.1", "numpy"]
# ///
"""Paso 2 alternativo: para un video sin subtítulos en YouTube, transcribe su audio con Whisper
(faster-whisper, en el CPU) y lo guarda como data/subs/<id>.json3, con el mismo formato que los
subtítulos de YouTube, así el separador y la web lo toman igual. También lo saca de
data/sin-subtitulos.json.

Uso (el audio se baja aparte, a una carpeta propia):
  yt-dlp --cookies-from-browser chromium+GNOMEKEYRING -f bestaudio -o '<carpeta>/audio.%(ext)s' <url>
  uv run scripts/transcribir.py <id> <carpeta>/audio.webm [--modelo small|medium|large-v3-turbo] [--hasta SEG]

Los modelos ya están en ~/.cache/huggingface (se usan sin conexión). --hasta corta a los primeros
SEG segundos y no guarda nada: sirve para medir la velocidad.
"""
import argparse
import json
import os
import subprocess
import sys
import time
from pathlib import Path

os.environ.setdefault("HF_HUB_OFFLINE", "1")
import numpy as np  # noqa: E402
from faster_whisper import WhisperModel  # noqa: E402

RAIZ = Path(__file__).resolve().parent.parent
DATA = RAIZ / "data"


def leer_audio(ruta, hasta=None):
    """Audio a 16 kHz mono float32 con el ffmpeg del sistema (el PyAV nuevo rompe decode_audio
    de faster-whisper: 'unexpected keyword argument metadata_errors')."""
    cmd = ["ffmpeg", "-nostdin", "-loglevel", "error", "-i", ruta]
    if hasta:
        cmd += ["-t", str(hasta)]
    cmd += ["-f", "f32le", "-ac", "1", "-ar", "16000", "-"]
    return np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, np.float32)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("vid")
    ap.add_argument("audio")
    ap.add_argument("--modelo", default="large-v3-turbo")
    ap.add_argument("--hasta", type=float, help="solo los primeros N segundos (prueba de velocidad)")
    a = ap.parse_args()

    modelo = WhisperModel(a.modelo, device="cpu", compute_type="int8", cpu_threads=os.cpu_count())
    t0 = time.time()
    audio = leer_audio(a.audio, a.hasta)
    segs, info = modelo.transcribe(
        audio, language="en", vad_filter=True, beam_size=5,
        condition_on_previous_text=False,  # evita que se quede repitiendo frases en clases largas
    )
    total = a.hasta or info.duration
    eventos, ultimo = [], 0
    for s in segs:
        texto = s.text.strip()
        if texto:
            eventos.append({"tStartMs": int(s.start * 1000), "dDurationMs": int((s.end - s.start) * 1000),
                            "segs": [{"utf8": texto}]})
        if s.end - ultimo >= 300 or s.end >= total:
            ultimo = s.end
            pasado = time.time() - t0
            print(f"{s.end / 60:5.1f}/{total / 60:.1f} min de audio · {pasado / 60:.1f} min · "
                  f"{pasado / s.end:.2f}x tiempo real", flush=True)
    pasado = time.time() - t0
    print(f"{len(eventos)} frases en {pasado / 60:.1f} min ({pasado / total:.2f}x tiempo real)", flush=True)
    if a.hasta:
        for e in eventos[:5]:
            print(" ", e["tStartMs"] // 1000, "s:", e["segs"][0]["utf8"])
        return

    destino = DATA / "subs" / f"{a.vid}.json3"
    destino.write_text(json.dumps({"events": eventos, "fuente": f"whisper {a.modelo}"}, ensure_ascii=False))
    p = DATA / "sin-subtitulos.json"
    sin = json.loads(p.read_text()) if p.exists() else {}
    if sin.pop(a.vid, None) is not None:
        p.write_text(json.dumps(sin, indent=1))
    print(f"guardado {destino.relative_to(RAIZ)}")


if __name__ == "__main__":
    sys.exit(main())
