#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.10"
# dependencies = ["anthropic"]
# ///
"""Paso 3 con la API de Anthropic (Message Batches, 50 % más barato) en vez de `claude -p`.

No usa la cuota de la suscripción de Claude: se paga aparte, con la cuenta de la consola.
Credenciales: `ant auth login` o la variable ANTHROPIC_API_KEY.

Mismo prompt y mismo formato de salida que segmentar.py (data/segmentos/<id>.json).
Lleva la cuenta de los lotes enviados en data/batches.json, así que es retomable:
si se corta, `recoger` busca los resultados de los lotes que quedaron en vuelo.

Uso (desde la carpeta del proyecto):
  uv run scripts/segmentar_batch.py enviar [--limite N] [--solo ID ...] [--rehacer]
  uv run scripts/segmentar_batch.py recoger     # guarda los resultados de los lotes terminados
  uv run scripts/segmentar_batch.py estado      # lotes en vuelo y gasto acumulado
  uv run scripts/segmentar_batch.py correr      # recoger + enviar + esperar + recoger + generar.py
"""
import argparse
import json
import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path

import anthropic
from anthropic.types.message_create_params import MessageCreateParamsNonStreaming
from anthropic.types.messages.batch_create_params import Request

sys.path.insert(0, str(Path(__file__).resolve().parent))
import segmentar as S  # noqa: E402

MODELO = "claude-haiku-5-5"
# Thinking adaptativo (prendido por defecto en Haiku 5.5); el esfuerzo se fija explícito.
ESFUERZO = "medium"
MAX_TOKENS = 32000  # incluye el thinking
# USD por millón de tokens, Haiku 5.5 con prompts < 100K, ya con el 50 % de descuento de Batches.
PRECIO_ENTRADA, PRECIO_SALIDA = 0.10 / 2, 0.50 / 2
ESTADO = S.DATA / "batches.json"


def leer_estado():
    return json.loads(ESTADO.read_text()) if ESTADO.exists() else []


def escribir_estado(lotes):
    ESTADO.write_text(json.dumps(lotes, ensure_ascii=False, indent=1))


def en_vuelo(lotes):
    return {vid for l in lotes if not l["recogido"] for vid in l["videos"]}


def costo(lote):
    return (lote.get("tokens_entrada", 0) * PRECIO_ENTRADA
            + lote.get("tokens_salida", 0) * PRECIO_SALIDA) / 1e6


def enviar(client, limite=None, solo=None, rehacer=False):
    lotes = leer_estado()
    ocupados = en_vuelo(lotes)
    pendientes = [v for v in S.buscar_pendientes(solo, rehacer) if v["id"] not in ocupados]
    if limite:
        pendientes = pendientes[:limite]
    pedidos, videos = [], []
    for v in pendientes:
        try:
            prompt = S.armar_prompt(v)
        except Exception as e:  # noqa: BLE001
            print(f"  salteo {v['id']}: {e}")
            continue
        pedidos.append(Request(
            custom_id=v["id"],  # los ids de YouTube cumplen el formato de custom_id
            params=MessageCreateParamsNonStreaming(
                model=MODELO,
                max_tokens=MAX_TOKENS,
                thinking={"type": "adaptive"},
                output_config={"effort": ESFUERZO},
                system=S.SISTEMA,
                messages=[{"role": "user", "content": prompt}],
            ),
        ))
        videos.append(v["id"])
    if not pedidos:
        print("Nada para enviar.")
        return None
    lote = client.messages.batches.create(requests=pedidos)
    lotes.append({"id": lote.id, "creado": datetime.now().isoformat(timespec="seconds"),
                  "modelo": MODELO, "videos": videos, "recogido": False})
    escribir_estado(lotes)
    print(f"Lote {lote.id} enviado con {len(videos)} videos.")
    return lote.id


def recoger(client):
    lotes = leer_estado()
    videos = {v["id"]: v for v in S.buscar_pendientes(rehacer=True)}
    for l in lotes:
        if l["recogido"]:
            continue
        lote = client.messages.batches.retrieve(l["id"])
        c = lote.request_counts
        if lote.processing_status != "ended":
            print(f"Lote {l['id']}: {lote.processing_status} · {c.processing} en proceso, "
                  f"{c.succeeded} listos, {c.errored} con error")
            continue
        ok = err = 0
        ent = sal = 0
        for r in client.messages.batches.results(l["id"]):
            vid = r.custom_id
            try:
                if r.result.type != "succeeded":
                    detalle = r.result.error.error.message if r.result.type == "errored" else ""
                    raise RuntimeError(f"{r.result.type} {detalle}".strip())
                msg = r.result.message
                ent += msg.usage.input_tokens
                sal += msg.usage.output_tokens
                if msg.stop_reason != "end_turn":
                    raise RuntimeError(f"stop_reason={msg.stop_reason}")
                texto = "".join(b.text for b in msg.content if b.type == "text")
                n = S.guardar(videos[vid], S.extraer_json(texto), MODELO)
                ok += 1
                print(f"  {vid} {n} secciones · {videos[vid]['titulo'][:70]}")
            except Exception as e:  # noqa: BLE001
                err += 1
                print(f"  {vid} ERROR {str(e)[:300]}")
        l.update(recogido=True, ok=ok, errores=err, tokens_entrada=ent, tokens_salida=sal)
        escribir_estado(lotes)
        print(f"Lote {l['id']}: {ok} guardados, {err} con error (se reenvían en el próximo "
              f"`enviar`) · {ent:,} tokens de entrada, {sal:,} de salida · ${costo(l):.3f}")


def estado(client):
    lotes = leer_estado()
    for l in lotes:
        if l["recogido"]:
            print(f"{l['id']} ({l['creado']}): recogido · {l['ok']} ok, {l['errores']} errores · "
                  f"${costo(l):.3f}")
        else:
            lote = client.messages.batches.retrieve(l["id"])
            c = lote.request_counts
            print(f"{l['id']} ({l['creado']}): {lote.processing_status} · {c.processing} en "
                  f"proceso, {c.succeeded} listos, {c.errored} con error")
    total = sum(costo(l) for l in lotes)
    print(f"Pendientes sin enviar: {len(S.buscar_pendientes()) - len(en_vuelo(lotes))} · "
          f"gasto recogido: ${total:.3f}")


def correr(client, limite=None):
    recoger(client)
    enviar(client, limite)
    while en_vuelo(leer_estado()):
        time.sleep(120)
        recoger(client)
    subprocess.run([sys.executable, str(S.RAIZ / "scripts" / "generar.py")], check=False)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("accion", choices=["enviar", "recoger", "estado", "correr"])
    ap.add_argument("--limite", type=int)
    ap.add_argument("--solo", nargs="*")
    ap.add_argument("--rehacer", action="store_true")
    a = ap.parse_args()
    S.SEG.mkdir(parents=True, exist_ok=True)
    import os
    if not (os.environ.get("ANTHROPIC_API_KEY") or os.environ.get("ANTHROPIC_AUTH_TOKEN")
            or (Path.home() / ".config" / "anthropic").exists()):
        print("No hay credenciales de la API de Anthropic en esta terminal.\n"
              "Creá una key en la consola (Claves de API → Crear clave → En otro lugar) y cargala:\n"
              "  set -Ux ANTHROPIC_API_KEY sk-ant-...      (fish)\n"
              "o entrá con `ant auth login`. Después volvé a correr este comando.")
        return 1
    client = anthropic.Anthropic()
    if a.accion == "enviar":
        enviar(client, a.limite, a.solo, a.rehacer)
    elif a.accion == "recoger":
        recoger(client)
    elif a.accion == "estado":
        estado(client)
    else:
        correr(client, a.limite)


if __name__ == "__main__":
    sys.exit(main())
