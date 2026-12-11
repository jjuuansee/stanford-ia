#!/usr/bin/env python3
"""Paso 1: inventario de videos de IA del canal Stanford Online.

Lee las playlists elegidas (CURSOS y COLECCIONES), baja la lista de videos de cada
una y además revisa todos los uploads del canal para rescatar videos sueltos de IA.
Escribe data/inventario.json. Se puede volver a correr: recalcula todo.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
DATA = RAIZ / "data"
CANAL = "https://www.youtube.com/@stanfordonline"

# (playlist_id, código de materia, nombre corto, edición, área)
CURSOS = [
    ("PLXRTcAYPI4AU", "CS312", "Deep Learning Alchemy", "", "Deep Learning"),
    ("PLDrJO3v_iAZY", "CS193T", "Thinking with AI", "Otoño 2026", "IA general"),
    ("PLPRcF5HR02_U", "CS329Z", "Engineering AI Agents", "Otoño 2026", "Agentes"),
    ("PLYiycvG2rxJ0", "EE292R", "AI and Data for Science", "", "IA aplicada"),
    ("PLakGfbKCei80", "CME295", "Transformers and Large Language Models", "Otoño 2026", "LLMs y NLP"),
    ("PLa9dmHsLK9dg", "AA203", "Optimal and Learning-Based Control", "Primavera 2026", "Aprendizaje por refuerzo y control"),
    ("PLaqpC4kq8Gpw", "CS229", "Machine Learning", "Primavera 2026", "Machine Learning"),
    ("PLangBM27OtEA", "CS329A", "Self-Improving AI Agents", "", "Agentes"),
    ("PLoROMvodv4rMqXOcazWaTUHhq-yembLCV", "CS336", "Language Modeling from Scratch", "Primavera 2026", "LLMs y NLP"),
    ("PLoROMvodv4rNdy8rt2rZ4T2xM0OjADnfu", "CME296", "Diffusion & Large Vision Models", "", "Modelos generativos"),
    ("PLoROMvodv4rMeDqwS1yFl3j3sR_-MQNEN", "CS221", "Artificial Intelligence: Principles and Techniques", "Otoño 2025", "IA general"),
    ("PLoROMvodv4rPwxE0ONYRa_itZFdaKCylL", "CS224R", "Deep Reinforcement Learning", "", "Aprendizaje por refuerzo y control"),
    ("PLoROMvodv4rOCXd21gf0CF4xr35yINeOy", "CME295", "Transformers and Large Language Models", "Otoño 2025", "LLMs y NLP"),
    ("PLoROMvodv4rNRRGdS0rBbXOUGA0wjdh1X", "CS230", "Deep Learning", "Otoño 2025", "Deep Learning"),
    ("PLoROMvodv4rNm525zyAObP4al43WAifZz", "CS329H", "Machine Learning from Human Preferences", "Otoño 2024", "Alineación y seguridad"),
    ("PLoROMvodv4rOmsNzYBMe0gJY2XS8AQg16", "CS231N", "Deep Learning for Computer Vision", "2025", "Visión por computadora"),
    ("PLoROMvodv4rOY23Y0BoGoBGgQ1zmU_MT_", "CS336", "Language Modeling from Scratch", "Primavera 2025", "LLMs y NLP"),
    ("PLoROMvodv4rOaMFbaqxPDoLWjDaRAdP9D", "CS224N", "NLP with Deep Learning", "Primavera 2024", "LLMs y NLP"),
    ("PLoROMvodv4rN4wG6Nk6sNpTEbuOSosZdX", "CS234", "Reinforcement Learning", "Primavera 2024", "Aprendizaje por refuerzo y control"),
    ("PLoROMvodv4rN1Xruk6giv3dapv0WIdz68", "ECON295-CS323", "The AI Awakening: Economy and Society", "2024", "IA y sociedad"),
    ("PLoROMvodv4rPOWA-omMM6STXaWW4FvJT8", "CS236", "Deep Generative Models", "2023", "Modelos generativos"),
    ("PLoROMvodv4rPP6braWoRt5UCXYZ71GZIQ", "STATS-PY", "Statistical Learning with Python", "", "Machine Learning"),
    ("PLoROMvodv4rOP-ImU-O1rYRg2RFxomvFp", "CS224W", "Machine Learning with Graphs", "2021 (Leskovec)", "Machine Learning"),
    ("PLoROMvodv4rMFqRtEuo6SGjY4XbRIVRd4", "CS224N", "NLP with Deep Learning", "2023", "LLMs y NLP"),
    ("PLoROMvodv4rOwvldxftJTmoR3kRcWkJBp", "XCS224U", "Natural Language Understanding", "Primavera 2023", "LLMs y NLP"),
    ("PLoROMvodv4rNyWOpJg_Yh4NSqI4Z4vOYy", "CS229", "Machine Learning", "Primavera 2022", "Machine Learning"),
    ("PLoROMvodv4rNjRoawgt72BBNwL2V7doGI", "CS330", "Deep Multi-Task and Meta Learning", "Otoño 2022", "Deep Learning"),
    ("PLoROMvodv4rPh6wa6PGcHH6vMG9sEIPxL", "XAI-WS", "Machine Learning Explainability Workshop", "", "Alineación y seguridad"),
    ("PLoROMvodv4rP8nAmISxFINlGKSK4rbLKh", "CS229M", "Machine Learning Theory", "Otoño 2021", "Machine Learning"),
    ("PLoROMvodv4rMIJ-TvblAIkw28Wxi27B36", "CS330", "Deep Multi-Task & Meta Learning", "Otoño 2021", "Deep Learning"),
    ("PLoROMvodv4rOzrYsAxzQyHb8n_RWNuS1e", "STATS-R", "Statistical Learning with R", "", "Machine Learning"),
    ("PLoROMvodv4rNiJRchCzutFw5ItR_Z27CM", "CS25", "Transformers United", "", "LLMs y NLP"),
    ("PLoROMvodv4rOca_Ovz1DvdtWuz8BfSWL2", "CS221", "Artificial Intelligence: Principles and Techniques", "Otoño 2021", "IA general"),
    ("PLoROMvodv4rNtnS3JSRRZzLWQo2dd6XNs", "CS521", "AI Safety Seminar", "", "Alineación y seguridad"),
    ("PLoROMvodv4rPt5D0zs3YhbWSZA8Q_DyiJ", "CS224U", "Natural Language Understanding", "Primavera 2021", "LLMs y NLP"),
    ("PLoROMvodv4rOxuwpC_raecBCd5Jf54lEa", "CS330", "Deep Multi-task and Meta Learning", "Otoño 2020", "Deep Learning"),
    ("PLoROMvodv4rOSH4v6133s9LFPRHjEmbmJ", "CS224N", "NLP with Deep Learning", "Invierno 2021", "LLMs y NLP"),
    ("PLoROMvodv4rNH7qL6-efu_q2_bPuy0adh", "CS229", "Machine Learning", "Verano 2019 (Avati)", "Machine Learning"),
    ("PLoROMvodv4rPLKxIpqhjhPgdQy7imNkDn", "CS224W", "Machine Learning with Graphs", "", "Machine Learning"),
    ("PLoROMvodv4rN_Uy7_wmS051_q1d6akXmK", "EE104", "Introduction to Machine Learning", "", "Machine Learning"),
    ("PLoROMvodv4rMC6zfYmnD7UG3LVvwaITY5", "CS330", "Deep Multi-Task and Meta Learning", "2019", "Deep Learning"),
    ("PLoROMvodv4rO1NB9TD4iUZ3qghGEGtqNX", "CS221", "Artificial Intelligence: Principles and Techniques", "Otoño 2019", "IA general"),
    ("PLoROMvodv4rMiGQp3WXShtMGgzqpfVfbU", "CS229", "Machine Learning (Andrew Ng)", "Otoño 2018", "Machine Learning"),
    ("PLoROMvodv4rObpMCir6rNNUlFAn56Js20", "CS224U", "Natural Language Understanding", "Primavera 2019", "LLMs y NLP"),
    ("PLoROMvodv4rOSOPzutgyCTapiGlY2Nd8u", "CS234", "Reinforcement Learning", "Invierno 2019", "Aprendizaje por refuerzo y control"),
    ("PLoROMvodv4rOABXSygHTsbvUz4G_YQhOb", "CS230", "Deep Learning", "Otoño 2018", "Deep Learning"),
    ("PLoROMvodv4rOhcuXMZkNm7j3fVwBBY42z", "CS224N", "NLP with Deep Learning", "Invierno 2019", "LLMs y NLP"),
]

# Colecciones temáticas de IA (no son materias): sus videos van a "Charlas y seminarios".
COLECCIONES = [
    ("PLoROMvodv4rPGKmWOqLsEujoRzBgvM6_Q", "AI Luminaries"),
    ("PLoROMvodv4rPZxxeUFvQHCkZJsaEBdDZj", "Transformers"),
    ("PLoROMvodv4rN1mbD35Xtasgh-C65cEuBy", "Future of Artificial Intelligence"),
    ("PLoROMvodv4rPAuXU5vKnZN-tySsKBt2mO", "Human-AI Interaction"),
    ("PLoROMvodv4rP-3x6kRrpNOiFc-1p1QUKf", "Deep Learning"),
    ("PLoROMvodv4rObv1FMizXqumgVVdzX4_05", "Large Language Models (LLMs)"),
    ("PLoROMvodv4rMC33Ucp4aumGNn8SpjEork", "Agentic AI"),
    ("PLoROMvodv4rPXCVjB8Xy1eiWGIAOBwNEf", "AI in Healthcare"),
    ("PLoROMvodv4rOu17_W_IfCghVFseNVTLNp", "Artificial Intelligence 2024"),
    ("PLoROMvodv4rMbaJmLqUr7VboM3Ps2zqZf", "Generative AI Program"),
    ("PLoROMvodv4rNKje3pxkgUPo4ArR4YV_xE", "Top AI Project Mistakes"),
    ("PLoROMvodv4rMz_ejLp-P-286MdZsX_g3T", "GenAI Myths: BUSTED"),
    ("PLoROMvodv4rPEjA3yzoqkq3J321MfH7FZ", "Artificial Intelligence 2023"),
    ("PLoROMvodv4rPdB06edO_1srHLDIwzMz4G", "Chris Manning AI Q+A 2023"),
    ("PLoROMvodv4rNS_gfs76OBp97bXIhYWt07", "Conversations with Andrew Ng"),
    ("PLoROMvodv4rPgrvmYbBrxZCK_GwXvDVL3", "Artificial Intelligence"),
]

# Sueltos que el filtro de palabras atrapa pero no son de IA.
EXCLUIR = {"iHirjErBrU0", "PbZPat3ANJ8", "LB7R657sHJQ", "vQsjYYB4pNA"}
MIN_SEG_CHARLA = 300  # en colecciones y sueltos, menos de 5 min son promos

# Palabras para rescatar videos sueltos de IA entre todos los uploads del canal.
PALABRAS_IA = re.compile(
    r"\b(AI|A\.I\.|artificial intelligence|machine learning|deep learning|neural|"
    r"LLMs?|GPT|transformers?|language models?|NLP|natural language|reinforcement|"
    r"generative|GenAI|diffusion|computer vision|agents?|agentic|chatbot|alignment|"
    r"foundation models?|embedding|ChatGPT|Claude|Gemini|ML)\b",
    re.I,
)


def yt_flat(url):
    r = subprocess.run(
        ["yt-dlp", "--flat-playlist", "-J", "--no-warnings", url],
        capture_output=True, text=True,
    )
    if r.returncode != 0:
        print(f"  ! error en {url}: {r.stderr.strip()[-200:]}", file=sys.stderr)
        return []
    return [e for e in (json.loads(r.stdout).get("entries") or []) if e and e.get("id")]


def video(e):
    return {
        "id": e["id"],
        "titulo": e.get("title") or "",
        "duracion": int(e.get("duration") or 0),
    }


def main():
    DATA.mkdir(exist_ok=True)
    cursos, ids_vistos = [], set()

    for pid, codigo, nombre, edicion, area in CURSOS:
        print(f"Curso {codigo} {edicion}…", flush=True)
        vids = [video(e) for e in yt_flat(f"https://www.youtube.com/playlist?list={pid}")]
        vids = [v for v in vids if v["titulo"] not in ("[Private video]", "[Deleted video]")]
        for i, v in enumerate(vids, 1):
            v["orden"] = i
        ids_vistos.update(v["id"] for v in vids)
        cursos.append({"tipo": "curso", "playlist": pid, "codigo": codigo, "nombre": nombre,
                       "edicion": edicion, "area": area, "videos": vids})

    colecciones = []
    for pid, nombre in COLECCIONES:
        print(f"Colección {nombre}…", flush=True)
        vids = [video(e) for e in yt_flat(f"https://www.youtube.com/playlist?list={pid}")]
        # Un video que ya está en un curso queda solo en el curso.
        vids = [v for v in vids if v["id"] not in ids_vistos
                and v["duracion"] >= MIN_SEG_CHARLA
                and v["titulo"] not in ("[Private video]", "[Deleted video]")]
        for i, v in enumerate(vids, 1):
            v["orden"] = i
        ids_vistos.update(v["id"] for v in vids)
        colecciones.append({"tipo": "coleccion", "playlist": pid, "codigo": "", "nombre": nombre,
                            "edicion": "", "area": "Charlas y seminarios", "videos": vids})

    print("Uploads del canal (videos sueltos)…", flush=True)
    sueltos = []
    for e in yt_flat(f"{CANAL}/videos") + yt_flat(f"{CANAL}/streams"):
        if e["id"] in ids_vistos or e["id"] in EXCLUIR or not PALABRAS_IA.search(e.get("title") or ""):
            continue
        if (e.get("duration") or 0) < MIN_SEG_CHARLA:
            continue
        ids_vistos.add(e["id"])
        sueltos.append(video(e))
    for i, v in enumerate(sueltos, 1):
        v["orden"] = i
    colecciones = [c for c in colecciones if c["videos"]]
    colecciones.append({"tipo": "coleccion", "playlist": "", "codigo": "", "nombre": "Videos sueltos de IA",
                        "edicion": "", "area": "Charlas y seminarios", "videos": sueltos})

    todo = cursos + colecciones
    (DATA / "inventario.json").write_text(json.dumps(todo, ensure_ascii=False, indent=1))
    n = sum(len(g["videos"]) for g in todo)
    h = sum(v["duracion"] for g in todo for v in g["videos"]) / 3600
    print(f"\n{len(cursos)} cursos, {len(colecciones)} colecciones, {n} videos, {h:.0f} horas")


if __name__ == "__main__":
    main()
