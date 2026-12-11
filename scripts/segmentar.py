#!/usr/bin/env python3
"""Paso 3: separador por tema de cada video, a partir de sus subtítulos.

Arma la transcripción con marcas [mm:ss] y le pide a Claude (claude -p, sin herramientas)
un JSON con resumen, etiquetas de tema y secciones (inicio, fin, tema, detalle).
Retomable: saltea los que ya tienen data/segmentos/<id>.json.

Uso: segmentar.py [--modelo sonnet] [--paralelo 3] [--solo ID ...] [--limite N]
"""
import argparse
import json
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
DATA = RAIZ / "data"
SUBS = DATA / "subs"
SEG = DATA / "segmentos"
CWD_VACIO = Path(tempfile.mkdtemp(prefix="segmentar-"))  # sin CLAUDE.md ni proyecto

TEMAS = [
    "Fundamentos de ML", "Regresión y clasificación", "Redes neuronales y backpropagation",
    "Optimización y entrenamiento", "Probabilidad, estadística y matemática",
    "Teoría del aprendizaje", "Visión por computadora y CNNs", "Transformers y atención",
    "NLP y embeddings", "LLMs: preentrenamiento y escalado", "LLMs: fine-tuning, RLHF y alineación",
    "Prompting, razonamiento y agentes", "RAG y recuperación de información",
    "Modelos generativos (difusión, VAE, GAN, flujos)", "Aprendizaje por refuerzo y control",
    "Meta-learning, multitarea y transfer", "Grafos y GNNs", "Sistemas, GPUs y eficiencia",
    "Datos y evaluación", "Seguridad, interpretabilidad y robustez", "IA y sociedad, ética y economía",
    "IA aplicada (salud, ciencia, robótica)", "Interacción humano-IA", "Búsqueda, planificación y lógica",
    "Logística del curso",
]

SISTEMA = """Sos un asistente que arma índices de clases en video. Recibís la transcripción \
automática (en inglés) de una clase o charla, con marcas [mm:ss] o [h:mm:ss]. \
Devolvés SOLO un objeto JSON válido, sin texto antes ni después y sin bloque de código."""

PEDIDO = """Video: "{titulo}" ({curso}). Duración: {dur}.

Dividí el video en secciones por TEMA (no por minuto): cada sección es un bloque continuo \
donde se habla de un mismo tema. Usá entre 4 y 25 secciones según la duración y densidad \
(una clase de 80 min suele tener 8-16). Las secciones cubren el video entero sin huecos: \
la primera empieza en 00:00 y cada una termina donde empieza la siguiente.

Escribí en español rioplatense neutro; dejá en inglés los términos técnicos que se usan así \
(attention, embeddings, backpropagation, fine-tuning…).

Formato exacto:
{{
  "resumen": "2-3 oraciones sobre de qué trata el video",
  "temas": ["1 a 4 etiquetas, SOLO de la lista de abajo, la principal primero"],
  "conceptos": ["5-12 conceptos clave concretos, cortos"],
  "secciones": [
    {{"inicio": "mm:ss", "tema": "título corto y específico (máx 8 palabras)", \
"detalle": "una oración con lo que se explica", "etiqueta": "una de la lista de abajo"}}
  ]
}}

Lista de etiquetas permitidas: {temas}

Transcripción:
{texto}"""


def fmt(seg):
    seg = int(seg)
    h, m, s = seg // 3600, seg % 3600 // 60, seg % 60
    return f"{h}:{m:02d}:{s:02d}" if h else f"{m:02d}:{s:02d}"


def transcripcion(vid, cada=30):
    """Texto en renglones de ~30 s con su marca de tiempo."""
    d = json.loads((SUBS / f"{vid}.json3").read_text())
    renglones, actual, t0 = [], [], 0
    for ev in d.get("events", []):
        txt = "".join(s.get("utf8", "") for s in ev.get("segs") or []).replace("\n", " ").strip()
        if not txt:
            continue
        t = ev.get("tStartMs", 0) / 1000
        if actual and t - t0 >= cada:
            renglones.append(f"[{fmt(t0)}] {' '.join(actual)}")
            actual, t0 = [], t
        if not actual:
            t0 = t
        actual.append(txt)
    if actual:
        renglones.append(f"[{fmt(t0)}] {' '.join(actual)}")
    return "\n".join(renglones)


def a_segundos(marca):
    partes = [int(p) for p in str(marca).strip().split(":")]
    s = 0
    for p in partes:
        s = s * 60 + p
    return s


def llamar_claude(prompt, modelo):
    r = subprocess.run(
        ["claude", "-p", "--model", modelo, "--output-format", "json", "--tools", "",
         "--no-session-persistence", "--system-prompt", SISTEMA],
        input=prompt, capture_output=True, text=True, cwd=CWD_VACIO, timeout=900,
    )
    if r.returncode != 0:
        raise RuntimeError((r.stderr or r.stdout)[-400:])
    salida = json.loads(r.stdout)
    if salida.get("is_error"):
        raise RuntimeError(str(salida.get("result"))[-400:])
    return extraer_json(salida["result"])


def armar_prompt(v):
    texto = transcripcion(v["id"])
    if len(texto) < 500:
        raise RuntimeError("transcripción demasiado corta")
    return PEDIDO.format(titulo=v["titulo"], curso=v["grupo"], dur=fmt(v["duracion"]),
                         temas=" | ".join(TEMAS), texto=texto)


def extraer_json(texto):
    texto = texto.strip()
    return json.loads(texto[texto.find("{"): texto.rfind("}") + 1])


def guardar(v, res, modelo):
    """Normaliza (segundos, fin de cada sección, etiquetas válidas) y escribe el JSON."""
    secs = sorted(res["secciones"], key=lambda s: a_segundos(s["inicio"]))
    for s in secs:
        s["inicio_s"] = a_segundos(s["inicio"])
    for i, s in enumerate(secs):
        s["fin_s"] = secs[i + 1]["inicio_s"] if i + 1 < len(secs) else v["duracion"]
        if s.get("etiqueta") not in TEMAS:
            s["etiqueta"] = None
    res["secciones"] = secs
    res["temas"] = [t for t in res.get("temas", []) if t in TEMAS]
    res["modelo"] = modelo
    (SEG / f"{v['id']}.json").write_text(json.dumps(res, ensure_ascii=False, indent=1))
    return len(secs)


def procesar(v, modelo):
    return guardar(v, llamar_claude(armar_prompt(v), modelo), modelo)


def buscar_pendientes(solo=None, rehacer=False):
    """Videos únicos con subtítulos y sin separador (o todos con subtítulos si rehacer)."""
    inv = json.loads((DATA / "inventario.json").read_text())
    vistos, pendientes = set(), []
    for g in inv:
        grupo = f"{g['codigo']} {g['nombre']} {g['edicion']}".strip()
        for v in g["videos"]:
            if v["id"] in vistos:
                continue
            vistos.add(v["id"])
            if solo and v["id"] not in solo:
                continue
            if not (SUBS / f"{v['id']}.json3").exists():
                continue
            if (SEG / f"{v['id']}.json").exists() and not rehacer:
                continue
            pendientes.append({**v, "grupo": grupo})
    return pendientes


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--modelo", default="sonnet")
    ap.add_argument("--paralelo", type=int, default=3)
    ap.add_argument("--solo", nargs="*")
    ap.add_argument("--limite", type=int)
    ap.add_argument("--rehacer", action="store_true")
    a = ap.parse_args()
    SEG.mkdir(parents=True, exist_ok=True)

    pendientes = buscar_pendientes(a.solo, a.rehacer)
    if a.limite:
        pendientes = pendientes[: a.limite]
    print(f"{len(pendientes)} videos para segmentar con {a.modelo}", flush=True)

    errores = 0
    with ThreadPoolExecutor(a.paralelo) as ex:
        futuros = {ex.submit(procesar, v, a.modelo): v for v in pendientes}
        for i, f in enumerate(as_completed(futuros), 1):
            v = futuros[f]
            try:
                n = f.result()
                print(f"[{i}/{len(pendientes)}] {v['id']} {n} secciones · {v['titulo'][:70]}", flush=True)
            except Exception as e:  # noqa: BLE001
                errores += 1
                print(f"[{i}/{len(pendientes)}] {v['id']} ERROR {e}", flush=True)
                if "limit" in str(e).lower():
                    print("Límite de uso alcanzado: corto acá; volvé a correrlo más tarde.", flush=True)
                    ex.shutdown(cancel_futures=True)
                    break
    print(f"Listo. Errores: {errores}")


if __name__ == "__main__":
    sys.exit(main())
