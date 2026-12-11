#!/usr/bin/env python3
"""Paso 4: genera los Markdown (markdown/) y los datos de la web (web/datos.js).

Se puede correr en cualquier momento: usa lo que haya en data/segmentos/ y marca como
"pendiente" lo que todavía no se procesó.
"""
import json
import re
import shutil
import unicodedata
from collections import defaultdict
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
DATA = RAIZ / "data"
MD = RAIZ / "markdown"
WEB = RAIZ / "web"

ORDEN_AREAS = [
    "Machine Learning", "Deep Learning", "LLMs y NLP", "Visión por computadora",
    "Modelos generativos", "Aprendizaje por refuerzo y control", "Agentes", "IA general",
    "Alineación y seguridad", "IA aplicada", "IA y sociedad", "Charlas y seminarios",
]
MESES = {"Invierno": 1, "Primavera": 4, "Verano": 7, "Otoño": 10}


def slug(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")[:60]


def fmt(seg):
    seg = int(seg)
    h, m, s = seg // 3600, seg % 3600 // 60, seg % 60
    return f"{h}:{m:02d}:{s:02d}" if h else f"{m:02d}:{s:02d}"


def dur_larga(seg):
    h, m = int(seg) // 3600, int(seg) % 3600 // 60
    return f"{h} h {m:02d} min" if h else f"{m} min"


def url(vid, t=0):
    return f"https://www.youtube.com/watch?v={vid}" + (f"&t={int(t)}s" if t else "")


def clave_edicion(g):
    años = re.findall(r"20\d\d", g["edicion"])
    año = int(años[0]) if años else 0
    mes = next((n for k, n in MESES.items() if k in g["edicion"]), 0)
    return -(año * 100 + mes)


def titulo_limpio(t, g):
    """Saca del título el prefijo repetido 'Stanford CS229 ... |' para que se lea la clase."""
    partes = [p.strip() for p in re.split(r"\s[|I]\s", t) if p.strip()]
    if g["tipo"] == "curso" and len(partes) > 1:
        utiles = [p for p in partes if not re.search(r"stanford|spring|autumn|winter|summer|20\d\d", p, re.I)]
        if utiles:
            return " · ".join(utiles)
    return t


def cargar():
    inv = json.loads((DATA / "inventario.json").read_text())
    sin = json.loads((DATA / "sin-subtitulos.json").read_text()) if (DATA / "sin-subtitulos.json").exists() else {}
    grupos = []
    for g in inv:
        gid = slug(f"{g['codigo']} {g['edicion']}" if g["tipo"] == "curso" else g["nombre"]) or slug(g["nombre"])
        clases = []
        for v in g["videos"]:
            if sin.get(v["id"]) == "no-disponible":  # privado o borrado
                continue
            f = DATA / "segmentos" / f"{v['id']}.json"
            seg = json.loads(f.read_text()) if f.exists() else None
            estado = "ok" if seg else ("sin-subtitulos" if v["id"] in sin else "pendiente")
            clases.append({**v, "titulo_corto": titulo_limpio(v["titulo"], g), "seg": seg, "estado": estado})
        grupos.append({**g, "gid": gid, "clases": clases})
    # gid único
    vistos = defaultdict(int)
    for g in grupos:
        vistos[g["gid"]] += 1
        if vistos[g["gid"]] > 1:
            g["gid"] += f"-{vistos[g['gid']]}"
    return grupos


def nombre_grupo(g):
    if g["tipo"] == "curso":
        return f"{g['codigo']} — {g['nombre']}" + (f" ({g['edicion']})" if g["edicion"] else "")
    return g["nombre"]


def md_clase(g, c, n):
    L = [f"# {c['titulo_corto']}", "",
         f"**{nombre_grupo(g)}** · Clase {c['orden']} de {n} · {dur_larga(c['duracion'])} · "
         f"[Ver en YouTube]({url(c['id'])})", ""]
    s = c["seg"]
    if not s:
        L += ["> Separador pendiente." if c["estado"] == "pendiente"
              else "> Este video no tiene subtítulos en inglés; no se pudo armar el separador.", ""]
        return "\n".join(L)
    L += ["## Resumen", "", s["resumen"], ""]
    if s.get("temas"):
        L += ["**Temas:** " + " · ".join(f"[{t}](../../temas/{slug(t)}.md)" for t in s["temas"]), ""]
    if s.get("conceptos"):
        L += ["**Conceptos:** " + ", ".join(s["conceptos"]), ""]
    L += ["## Separador por tema", "", "| Inicio | Tema | De qué se habla |", "|---|---|---|"]
    for sec in s["secciones"]:
        det = sec.get("detalle", "").replace("|", "\\|")
        L.append(f"| [{fmt(sec['inicio_s'])}]({url(c['id'], sec['inicio_s'])}) | **{sec['tema']}** | {det} |")
    return "\n".join(L) + "\n"


def nombre_archivo(c):
    return f"{c['orden']:02d}-{slug(c['titulo_corto'])[:50]}.md"


def generar_md(grupos):
    if MD.exists():
        shutil.rmtree(MD)
    (MD / "temas").mkdir(parents=True)
    por_tema = defaultdict(list)

    for g in grupos:
        base = "cursos" if g["tipo"] == "curso" else "charlas"
        d = MD / base / g["gid"]
        d.mkdir(parents=True)
        n = len(g["clases"])
        horas = sum(c["duracion"] for c in g["clases"]) / 3600
        L = [f"# {nombre_grupo(g)}", "", f"Área: **{g['area']}** · {n} videos · {horas:.0f} h"
             + (f" · [Playlist](https://www.youtube.com/playlist?list={g['playlist']})" if g["playlist"] else ""),
             "", "| # | Clase | Duración | Temas |", "|---|---|---|---|"]
        for c in g["clases"]:
            temas = ", ".join(c["seg"]["temas"][:2]) if c["seg"] else f"_{c['estado']}_"
            L.append(f"| {c['orden']} | [{c['titulo_corto']}]({nombre_archivo(c)}) | {fmt(c['duracion'])} | {temas} |")
            (d / nombre_archivo(c)).write_text(md_clase(g, c, n))
            for sec in (c["seg"] or {}).get("secciones", []):
                if sec.get("etiqueta"):
                    por_tema[sec["etiqueta"]].append((g, c, sec, f"../{base}/{g['gid']}/{nombre_archivo(c)}"))
        (d / "README.md").write_text("\n".join(L) + "\n")

    for tema, items in por_tema.items():
        L = [f"# {tema}", "", f"{len(items)} secciones en {len({i[1]['id'] for i in items})} videos.", ""]
        actual = None
        for g, c, sec, ruta in sorted(items, key=lambda i: (ORDEN_AREAS.index(i[0]["area"]), clave_edicion(i[0]), i[0]["gid"], i[1]["orden"], i[2]["inicio_s"])):
            if g["gid"] != actual:
                actual = g["gid"]
                L += ["", f"## {nombre_grupo(g)}", ""]
            L.append(f"- [{fmt(sec['inicio_s'])}]({url(c['id'], sec['inicio_s'])}) **{sec['tema']}** — "
                     f"[{c['titulo_corto']}]({ruta})")
        (MD / "temas" / f"{slug(tema)}.md").write_text("\n".join(L) + "\n")

    # Índice general
    total = sum(len(g["clases"]) for g in grupos)
    hechos = sum(1 for g in grupos for c in g["clases"] if c["seg"])
    L = ["# Stanford Online — videos de IA", "",
         f"{total} videos · {sum(c['duracion'] for g in grupos for c in g['clases']) / 3600:.0f} horas · "
         f"{hechos} con separador por tema.", "", "## Por tema", ""]
    for tema in sorted(por_tema, key=lambda t: -len(por_tema[t])):
        L.append(f"- [{tema}](temas/{slug(tema)}.md) ({len(por_tema[tema])} secciones)")
    for area in ORDEN_AREAS:
        gs = sorted([g for g in grupos if g["area"] == area], key=lambda g: (g["codigo"], clave_edicion(g)))
        if not gs:
            continue
        L += ["", f"## {area}", ""]
        for g in gs:
            base = "cursos" if g["tipo"] == "curso" else "charlas"
            L.append(f"- [{nombre_grupo(g)}]({base}/{g['gid']}/README.md) — {len(g['clases'])} videos")
    (MD / "README.md").write_text("\n".join(L) + "\n")
    return hechos, total


def generar_web(grupos):
    datos = {"areas": ORDEN_AREAS, "grupos": []}
    for g in sorted(grupos, key=lambda g: (ORDEN_AREAS.index(g["area"]), g["codigo"], clave_edicion(g))):
        datos["grupos"].append({
            "id": g["gid"], "tipo": g["tipo"], "codigo": g["codigo"], "nombre": g["nombre"],
            "edicion": g["edicion"], "area": g["area"], "playlist": g["playlist"],
            "clases": [{
                "id": c["id"], "n": c["orden"], "titulo": c["titulo_corto"], "dur": c["duracion"],
                "estado": c["estado"],
                **({"resumen": c["seg"]["resumen"], "temas": c["seg"].get("temas", []),
                    "conceptos": c["seg"].get("conceptos", []),
                    "secciones": [[s["inicio_s"], s["tema"], s.get("detalle", ""), s.get("etiqueta")]
                                  for s in c["seg"]["secciones"]]} if c["seg"] else {}),
            } for c in g["clases"]],
        })
    WEB.mkdir(exist_ok=True)
    (WEB / "datos.js").write_text("window.DATOS = " + json.dumps(datos, ensure_ascii=False, separators=(",", ":")) + ";\n")


if __name__ == "__main__":
    grupos = cargar()
    hechos, total = generar_md(grupos)
    generar_web(grupos)
    print(f"Markdown y web generados: {hechos}/{total} videos con separador.")
