#!/usr/bin/env python3
"""Genera docs/mapurito-metodologia.html con diagramas SVG (sin dependencias)."""
from html import escape
import os

PITCH = 104
TOP = 24
LH = 17  # line height


class Dia:
    def __init__(self, name, cols, width, lane_x=62):
        self.name, self.cols, self.width, self.lane_x = name, cols, width, lane_x
        self.nodes, self.edges, self.extra = {}, [], []
        self.row_h = {}

    def node(self, nid, kind, col, row, lines, dy=0, x=None, w=None, h=None):
        cx, cw = self.cols[col]
        if x is not None: cx = x
        if w is not None: cw = w
        h = h or max(52, 16 + LH * len(lines))
        self.nodes[nid] = dict(kind=kind, x=cx, w=cw, h=h, row=row, lines=lines, dy=dy, row_=row)
        self.nodes[nid]["row"] = row

    def y(self, n):
        return TOP + n["row"] * PITCH + n["dy"]

    def cy(self, n):
        return self.y(n) + PITCH / 2 - 8

    def edge(self, a, b, kind="n", label=None, route="auto", lane=None, lw=112):
        self.edges.append(dict(a=a, b=b, kind=kind, label=label, route=route, lane=lane, lw=lw))

    def render(self):
        body, labels = [], []
        maxrow = max(n["row"] for n in self.nodes.values())
        height = TOP + (maxrow + 1) * PITCH
        for nid, n in self.nodes.items():
            n["cy"] = self.cy(n)
        # edges first
        for e in self.edges:
            a, b = self.nodes[e["a"]], self.nodes[e["b"]]
            k = e["kind"]
            r = e["route"]
            if r == "auto":
                r = "right" if a["row"] == b["row"] else "down"
            if r == "down":
                x = a["x"] + a["w"] / 2
                y1 = a["cy"] + a["h"] / 2
                y2 = b["cy"] - b["h"] / 2
                pts = [(x, y1), (x, y2)]
                lp = (x + 8, (y1 + y2) / 2 + 4, "start")
            elif r == "right":
                y = a["cy"]
                x1, x2 = a["x"] + a["w"], b["x"]
                pts = [(x1, y), (x2, y)]
                lp = ((x1 + x2) / 2, y - 6, "middle")
            elif r == "lane":
                lx = e["lane"] or self.lane_x
                y1, y2 = a["cy"], b["cy"]
                pts = [(a["x"], y1), (lx, y1), (lx, y2), (b["x"], y2)]
                lp = None
                if e["label"]:
                    lines = e["label"]
                    bh = 10 + 15 * len(lines)
                    my = (y1 + y2) / 2
                    w = e["lw"]
                    labels.append(
                        f'<rect class="lane-box k-{k}" x="{lx - w/2:.0f}" y="{my - bh/2:.0f}" width="{w}" height="{bh}" rx="6"/>'
                        + "".join(
                            f'<text class="lane-t" x="{lx:.0f}" y="{my - bh/2 + 18 + 15*i:.0f}" text-anchor="middle">{escape(t)}</text>'
                            for i, t in enumerate(lines)
                        )
                    )
            d = "M" + " L".join(f"{x:.0f},{y:.0f}" for x, y in pts)
            body.append(f'<path class="e e-{k}" d="{d}" marker-end="url(#ar-{self.name}-{k})"/>')
            if e["label"] and r != "lane":
                labels.append(
                    f'<text class="el el-{k}" x="{lp[0]:.0f}" y="{lp[1]:.0f}" text-anchor="{lp[2]}">{escape(e["label"])}</text>'
                )
        # nodes
        for nid, n in self.nodes.items():
            x, w, h, cy = n["x"], n["w"], n["h"], n["cy"]
            y = cy - h / 2
            k = n["kind"]
            rx = 22 if k == "end" else 8
            body.append(f'<g class="n n-{k}"><rect x="{x:.0f}" y="{y:.0f}" width="{w}" height="{h}" rx="{rx}"/>')
            ty = y + 8 + 13
            for i, t in enumerate(n["lines"]):
                cls = "t1" if i == 0 else "t2"
                body.append(f'<text class="{cls}" x="{x + w/2:.0f}" y="{ty + LH*i:.0f}" text-anchor="middle">{escape(t)}</text>')
            body.append("</g>")
        for ex in self.extra:
            body.append(ex)
        markers = "".join(
            f'<marker id="ar-{self.name}-{k}" viewBox="0 0 10 10" refX="9" refY="5" markerUnits="userSpaceOnUse" markerWidth="10" markerHeight="10" orient="auto-start-reverse"><path class="m m-{k}" d="M0,0 L10,5 L0,10 z"/></marker>'
            for k in ("n", "h", "s", "c")
        )
        return (
            f'<svg class="dia" viewBox="0 0 {self.width} {height:.0f}" role="img" aria-label="{escape(self.name)}" xmlns="http://www.w3.org/2000/svg">'
            f"<defs>{markers}</defs>" + "".join(body) + "".join(labels) + "</svg>"
        )


row = 0  # placeholder to satisfy node() signature


def N(d, nid, kind, col, r, lines, **kw):
    global row
    row = r
    d.node(nid, kind, col, r, lines, **kw)


def chain_down(d, ids, label="pasa ✓", skip=()):
    for a, b in zip(ids, ids[1:]):
        d.edge(a, b, "n", None if (a, b) in skip else label)


# ---------------------------------------------------------------- GENERAL
def general():
    d = Dia("general", {"M": (60, 420), "R": (560, 480)}, 1100)
    # harness band (y fixed near top via rows 0)
    bx = [20, 300, 580, 860]
    hl = [
        ("n", ["CLAUDE.md → AGENTS.md", "principios · orden · disparadores"]),
        ("n", ["skills mapurito-claude → mapurito", "inspeccionan estado, eligen inputs", "activan la guardia de la sesión"]),
        ("n", ["hooks · .claude/settings.json", "UserPromptSubmit · PreToolUse", "se ejecutan antes de cada escritura"]),
        ("c", ["✓ runtime/policy.mjs", "relee state, events y hashes", "elige perfil ctx00…ctx03"]),
    ]
    for i, (k, ln) in enumerate(hl):
        d.node(f"h{i}", k, "M", 0, ln, x=bx[i], w=240, dy=0)
    for i in range(3):
        d.edge(f"h{i}", f"h{i+1}", "n")
    d.extra.append('<text class="band" x="20" y="14">ARNÉS</text>')
    return d


def build_general():
    d = Dia("general", {"M": (60, 420), "R": (560, 500)}, 1100)
    bx = [20, 290, 560, 830]
    hl = [
        ("step", ["CLAUDE.md → AGENTS.md", "principios · orden · disparadores"]),
        ("step", ["skills mapurito-claude → mapurito", "inspeccionan estado, eligen inputs", "activan la guardia de la sesión"]),
        ("step", ["hooks · .claude/settings.json", "UserPromptSubmit · PreToolUse", "corren antes de cada escritura"]),
        ("check", ["✓ runtime/policy.mjs", "relee state, events y hashes", "elige perfil ctx00…ctx03"]),
    ]
    for i, (k, ln) in enumerate(hl):
        N(d, f"h{i}", k, "M", 0, ln, x=bx[i], w=235)
    for i in range(3):
        d.edge(f"h{i}", f"h{i+1}", "n")
    d.extra.append('<text class="band" x="20" y="124">ARNÉS ACTIVO EN CADA ESCRITURA: SOLO SE ESCRIBE EN results/ctxNN/ DE LA ETAPA ACTIVA</text>')
    # pipeline rows 1..
    N(d, "in", "end", "M", 1, ["inputs/doc.md"], dy=-6, h=40)
    stages = [
        ("s0", "ctx00 · define-problem", ["dp-* · 7 pasos", "→ problem-baseline.json"],
         ["✓ GREEN antes de presentar", "citas · consistencia · huecos"],
         ["PERSONA · APROBAR", "una sola revisión · hasta 3 rondas"],
         ["✗ not_approved", "reinicio con input corregido"]),
        ("s1", "ctx01 · specify-requirements", ["sr-* · hasta 6 salidas", "→ requirements-baseline.json"],
         ["✓ 7 gates G01 + revisión ciega", "hash · cotas · aceptación · cobertura"],
         ["PERSONA · APROBAR / AJUSTAR", "DEE de cada salida O1…O6"],
         ["✗ DETENER → stopped", ""]),
        ("s2", "ctx02 · resolve-architecture-v2", ["ra-* · hardware V1, diseño V2", "→ architecture-baseline.json"],
         ["✓ gates G02-1…8", "criterios antes · cobertura · tsort"],
         ["PERSONA · V1 hardware, V2 diseño", "AJUSTAR · APROBAR · CERRAR_FORZADO"],
         ["✗ escalate R0 / R1", "returned_upstream"]),
        ("s3", "ctx03 · compile-build-package-v2", ["cb-* · hardware V1, spec V2", "→ build-package-baseline.json"],
         ["✓ gates G03-1…12", "presupuesto · tests · consumidor ciego"],
         ["PERSONA · V1 hardware, V2 spec", "mismas decisiones"],
         ["✗ escalate V1 / R0–R2", "returned_upstream"]),
    ]
    r = 2
    d.edge("in", "s0", "n", "Markdown o texto")
    prev_gate = None
    for i, (sid, t, sub, chk, hum, stop) in enumerate(stages):
        N(d, sid, "step", "M", r, [t] + sub, dy=0)
        N(d, sid + "c", "check", "R", r, chk, dy=0)
        d.edge(sid, sid + "c", "c")
        hr = r + 1
        N(d, sid + "h", "human", "M", hr, hum, dy=-8, h=56)
        N(d, sid + "x", "stop", "R", hr, [x for x in stop if x], dy=-8, h=52)
        d.edge(sid, sid + "h", "n", "gates en verde")
        d.edge(sid + "h", sid + "x", "s", "DETENER")
        if prev_gate:
            d.edge(prev_gate, sid, "h", f"APROBAR · CONTEXT-ctx0{i-1}.md + sha256sum -c ✓")
        prev_gate = sid + "h"
        r += 2
    N(d, "out", "end", "M", r, ["results/ctx03/final-spec.md", "+ build-package-baseline.json + .sha256"], dy=-8, h=60)
    d.edge(prev_gate, "out", "h", "APROBAR · V1 + V2")
    # fix stage-to-previous-gate arrows: gates sit in the row below each stage; arrows go gate->next stage (down)
    return d


# ---------------------------------------------------------------- CTX00
def build_ctx00():
    d = Dia("ctx00", {"A": (160, 340), "B": (580, 340)}, 940)
    rows = [
        ("a0", ["Admisión", "inputs elegidos · intake.md inmutable"], ["✓ formato Markdown o texto", "un PDF sin copia en texto no arranca"]),
        ("a1", ["1 · dp-order-material", "numera los enunciados STM · clasifica"], ["✓ consistency A", "conteo = N · sin duplicados"]),
        ("a2", ["2 · dp-problem-objectives", "problema · objetivos · medidas"], ["✓ verify-citations + gap-search", "cita literal · sin solución ni umbral"]),
        ("a3", ["3 · dp-stakeholders-environment", "actores y condiciones del entorno"], ["✓ gap-search", "≥1 stakeholder y ≥1 condición, citados"]),
        ("a4", ["4 · dp-boundary-scope", "dentro · fuera · entidades externas"], ["✓ consistency A + B", "nada dentro y fuera a la vez"]),
        ("a5", ["5 · dp-normative-sources", "copias SRC-nn · búsqueda web"], ["✓ citations + gap-search", "fuente verificada o con pregunta"]),
        ("a6", ["6 · dp-close-feedback", "consolida · sección 8: preguntas abiertas"], ["✓ citations + consistency A,B,C", "estructura + gap-search completo", "informe GREEN"]),
    ]
    for i, (nid, a, b) in enumerate(rows):
        N(d, nid, "step", "A", i, a)
        N(d, nid + "c", "check", "B", i, b)
        d.edge(nid, nid + "c", "c")
    N(d, "hum", "human", "A", 7, ["PERSONA", "responde cada pregunta o cierra por fuerza", "decide: APROBAR + nombre"], h=72)
    N(d, "stop", "stop", "B", 7, ["✗ not_approved", "3 rondas sin limpiar, o DETENER", "CONTEXT con motivo · sin baseline"], h=72)
    N(d, "frz", "step", "A", 8, ["7 · dp-freeze-handoff", "problem-baseline.json · .sha256 · CONTEXT"])
    N(d, "frzc", "check", "B", 8, ["✓ grep · jq · sha256sum", "el JSON equivale al documento"])
    N(d, "end", "end", "A", 9, ["Alto · no arranca ctx01"], h=40, dy=-6)
    d.edge("frz", "frzc", "c")
    ids = [r[0] for r in rows]
    chain_down(d, ids)
    d.edge("a6", "hum", "n", "GREEN")
    d.edge("hum", "stop", "s", "DETENER")
    d.edge("hum", "frz", "h", "APROBAR")
    d.edge("frz", "end", "n", None)
    d.edge("hum", "a6", "h", route="lane", label=["feedback", "máx. 3 rondas", "gap-search solo", "tras rondas 1 y 2"])
    return d


# ---------------------------------------------------------------- CTX01
def build_ctx01():
    d = Dia("ctx01", {"A": (160, 320), "B": (560, 340), "C": (950, 220)}, 1190)
    N(d, "a0", "step", "A", 0, ["01.1 Admisión", "CONTEXT-ctx00 → JSON → intake → sources"])
    N(d, "b0", "check", "B", 0, ["✓ sha256sum -c · status frozen", "APROBAR firmado · OQ cerradas", "hash del documento y de guardrails"])
    N(d, "c0", "stop", "C", 0, ["✗ falla de contenido", "R0: vuelve a ctx00"])
    N(d, "a1", "step", "A", 1, ["sr-gap-questions", "huecos reales · 3 pruebas anti-sesgo"])
    N(d, "b1", "check", "B", 1, ["✓ tope de 8 preguntas por corrida", "el resto pasa a not_asked"])
    N(d, "a2", "step", "A", 2, ["01.2–01.5 sr-draft-items", "disposición → LIM → REQ → AC / DFR"])
    N(d, "b2", "check", "B", 2, ["✓ orden de dependencia", "LIM antes de REQ, REQ antes de AC", "requisitos sembrados nunca se borran"])
    N(d, "a3", "step", "A", 3, ["01.6 sr-coverage-contrast", "cobertura hacia atrás"])
    N(d, "b3", "check", "B", 3, ["✓ revisión ciega", "solo ve la entrada · busca omisiones"])
    N(d, "a4", "step", "A", 4, ["01.7 sr-gate-check", "siete gates · tabla de evidencia"])
    N(d, "b4", "check", "B", 4, ["✓ G01-1 integridad · G01-2 cotas", "G01-3 factibilidad · G01-4 aceptación", "G01-5 cobertura · G01-6 y G01-7"])
    N(d, "a5", "step", "A", 5, ["sr-dee-report", "DEE + formulario de respuesta"])
    N(d, "n5", "note", "C", 5, ["O1, O2: preguntas nuevas", "O3: cierre forzado", "O4–O6: solo mejoras"], h=70)
    N(d, "hum", "human", "A", 6, ["PERSONA revisa el DEE", "APROBAR · AJUSTAR · DETENER"], h=60)
    N(d, "x6", "stop", "C", 6, ["✗ DETENER", "stopped"], h=52)
    N(d, "a7", "step", "A", 7, ["Congelar", "baseline.json · .sha256 · .md · CONTEXT"])
    N(d, "b7", "check", "B", 7, ["✓ cero OQ · gates verdes · firmante", "sha256sum -c · DFR visibles al firmante"])
    N(d, "end", "end", "A", 8, ["Alto · listo para ctx02"], h=40, dy=-6)
    d.edge("a0", "b0", "c")
    d.edge("b0", "c0", "s", "falla")
    for i in (1, 2, 3, 4):
        d.edge(f"a{i}", f"b{i}", "c")
    d.edge("a7", "b7", "c")
    chain_down(d, ["a0", "a1", "a2", "a3", "a4", "a5"])
    d.edge("a5", "hum", "n", None)
    d.edge("hum", "x6", "s", "DETENER", route="right")
    d.edge("hum", "a7", "h", "APROBAR")
    d.edge("a7", "end", "n")
    d.edge("hum", "a2", "h", route="lane", label=["AJUSTAR", "sr-feedback-cycle", "+ improvement-plan", "→ salida O(n+1)", "máx. 6 salidas"], lw=124)
    return d


# ---------------------------------------------------------------- CTX02
def build_ctx02():
    d = Dia("ctx02", {"A": (160, 330), "B": (570, 340), "C": (960, 230)}, 1200, lane_x=70)
    N(d, "a0", "step", "A", 0, ["02.1 ra-admit-inputs", "STAGE_START · disposición de cada REQ/LIM/DFR"])
    N(d, "b0", "check", "B", 0, ["✓ G02-1 sha256sum -c · estado", "ctx00 sin preguntas abiertas"])
    N(d, "c0", "stop", "C", 0, ["✗ admisión falla", "para antes de cerrar 02.1"])
    N(d, "a1", "step", "A", 1, ["02.2 + 02.3 ra-design-flow", "flujo base mínimo · camino RF · fichas"])
    N(d, "b1", "check", "B", 1, ["✓ G02-4 MVP", "cada componente cita un REQ", "nada que fabricar · respeta SCP-OUT"])
    N(d, "a2", "step", "A", 2, ["02.4 ra-hardware-options", "criterios primero · filtro eliminatorio", "1–3 opciones + datasheet"])
    N(d, "b2", "check", "B", 2, ["✓ G02-2 criterios guardados antes", "G02-3 evidencia por celda", "G02-5 sin parámetros de ctx03"])
    N(d, "c2", "stop", "C", 2, ["✗ sin opción comprable", "escalate R1 / R0"])
    N(d, "a3", "step", "A", 3, ["ra-gap-questions (design)", "ra-gate-check V1 → validation-report V1"])
    N(d, "b3", "check", "B", 3, ["✓ G02-1…6 en verde", "ninguna pregunta bloqueante abierta"])
    N(d, "h1", "human", "A", 4, ["V1 · PERSONA · hardware", "AJUSTAR · APROBAR · DETENER", "CERRAR_FORZADO · R1–R4"], h=72)
    N(d, "bl", "stop", "B", 4, ["⏸ blocked", "pregunta abierta o gate FAIL", "no se acepta APROBAR"], h=72)
    N(d, "a5", "step", "A", 5, ["02.5 ra-sw-architecture", "tipos de procedimiento, algoritmo, proceso"])
    N(d, "b5", "check", "B", 5, ["✓ G02-5 frontera con ctx03", "hardware aprobado en V1: sin cambios"])
    N(d, "a6", "step", "A", 6, ["02.6 ra-components-plan", "CMP · DEP · plan con tsort"])
    N(d, "b6", "check", "B", 6, ["✓ G02-8 grafo acíclico", "plan = orden de tsort"])
    N(d, "a7", "step", "A", 7, ["02.7 ra-coverage-contrast", "cobertura en ambos sentidos · DFR"])
    N(d, "b7", "check", "B", 7, ["✓ G02-7 cobertura bidireccional", "DFR de ctx02 cerrados · revisión ciega"])
    N(d, "a8", "step", "A", 8, ["ra-gap-questions (design)", "ra-gate-check V2 → validation-report V2"])
    N(d, "b8", "check", "B", 8, ["✓ G02-1…8 en verde", "ninguna pregunta bloqueante abierta"])
    N(d, "h2", "human", "A", 9, ["V2 · PERSONA · diseño final", "AJUSTAR · APROBAR · DETENER", "CERRAR_FORZADO · R1–R4"], h=72)
    N(d, "b9", "stop", "B", 9, ["↩ toca el hardware aprobado", "escalate V1: gasta una ronda de V1"], h=60)
    N(d, "a10", "step", "A", 10, ["Congelar", "architecture-baseline · .sha256 · final-design", "CONTEXT-ctx02.md"])
    N(d, "b10", "check", "B", 10, ["✓ V1 y V2 aprobados", "sha256sum -c · STAGE_APPROVED"])
    N(d, "end", "end", "A", 11, ["Alto · listo para ctx03"], h=40, dy=-6)
    for i in (0, 1, 2, 3, 5, 6, 7, 8, 10):
        d.edge(f"a{i}", f"b{i}", "c")
    d.edge("b0", "c0", "s", "falla")
    d.edge("b2", "c2", "s", "falla")
    chain_down(d, ["a0", "a1", "a2", "a3"])
    d.edge("a3", "h1", "n", "gates verdes")
    d.edge("h1", "bl", "s", "bloqueo")
    d.edge("h1", "a5", "h", "APROBAR · bloquea hardware (hash V1)")
    d.edge("a5", "a6", "n", "pasa ✓")
    d.edge("a6", "a7", "n", "pasa ✓")
    d.edge("a7", "a8", "n", "pasa ✓")
    d.edge("a8", "h2", "n", "gates verdes")
    d.edge("h2", "b9", "s", "toca V1")
    d.edge("h2", "a10", "h", "APROBAR")
    d.edge("a10", "end", "n")
    d.edge("h1", "a1", "h", route="lane", lane=70, label=["AJUSTAR", "integration.md", "reentra en el", "subpaso dueño"], lw=112)
    d.edge("h2", "a5", "h", route="lane", lane=70, label=["AJUSTAR", "integration.md", "reentra desde 02.5"], lw=112)
    return d


# ---------------------------------------------------------------- CTX03
def build_ctx03():
    d = Dia("ctx03", {"A": (160, 330), "B": (570, 340), "C": (960, 230)}, 1200, lane_x=70)
    N(d, "a0", "step", "A", 0, ["03.1 cb-admit-analyze", "STAGE_START · spec-register.json"])
    N(d, "b0", "check", "B", 0, ["✓ G03-1 dos hashes (ctx02 y ctx01)", "disposición de todo REQ/LIM/AC/DFR"])
    N(d, "c0", "stop", "C", 0, ["✗ admisión falla", "para antes de cerrar 03.1"])
    N(d, "a1", "step", "A", 1, ["03.2 cb-hardware-options", "criterios primero · ≤2 opciones", "web solo para datasheets"])
    N(d, "b1", "check", "B", 1, ["✓ G03-2 criterios antes · G03-3 evidencia", "compatibilidad entre vecinos"])
    N(d, "c1", "stop", "C", 1, ["✗ sin opción comprable", "escalate R1 / R2"])
    N(d, "a2", "step", "A", 2, ["cb-resource-budget (provisional)", "cb-gate-check V1 → validation-report V1"])
    N(d, "b2", "check", "B", 2, ["✓ G03-7 margen provisional", "G03-4 sin bloqueo · G03-9 sin código"])
    N(d, "h1", "human", "A", 3, ["V1 · PERSONA · hardware", "AJUSTAR · APROBAR · DETENER", "CERRAR_FORZADO · R1–R4"], h=72)
    N(d, "bl", "stop", "B", 3, ["⏸ blocked", "pregunta abierta o gate FAIL", "no se acepta APROBAR"], h=72)
    N(d, "a4", "step", "A", 4, ["03.3 cb-spec-module", "un SPEC por vez, en orden del registro", "↻ hasta que todo SPEC esté done"])
    N(d, "b4", "check", "B", 4, ["✓ autocomprobación por módulo", "algorithm · procedure · interface · nfr", "dato humano faltante → provisional"])
    N(d, "a5", "step", "A", 5, ["03.4 cb-test-design", "un TST por AC · 3 casos · fails_if"])
    N(d, "b5", "check", "B", 5, ["✓ G03-8 umbral idéntico al AC", "cada REQ y LIM cubierto · revisión ciega"])
    N(d, "a6", "step", "A", 6, ["03.5 cb-coverage-consistency", "consistencia · presupuesto final · cierres"])
    N(d, "b6", "check", "B", 6, ["✓ G03-6 parámetros sin TBD", "G03-7 presupuesto final con margen"])
    N(d, "a7", "step", "A", 7, ["03.6 cb-assemble-spec", "candidato final-spec.md · sin info nueva"])
    N(d, "b7", "check", "B", 7, ["✓ G03-12 todo id presente", "G03-11 consumidor ciego sin preguntas"])
    N(d, "a8", "step", "A", 8, ["cb-gap-questions (design)", "cb-gate-check V2 → validation-report V2"])
    N(d, "b8", "check", "B", 8, ["✓ G03-1…12 en verde", "v2-review.md + candidato"])
    N(d, "h2", "human", "A", 9, ["V2 · PERSONA · especificación", "lee el review y el candidato", "R1–R4 · mismas decisiones"], h=72)
    N(d, "b9", "stop", "B", 9, ["↩ escalate V1 / R0 / R1 / R2", "returned_upstream"], h=60)
    N(d, "a10", "step", "A", 10, ["Congelar", "reensambla · idéntico byte a byte", "final-spec.md · baseline · .sha256 · CONTEXT"])
    N(d, "b10", "check", "B", 10, ["✓ candidato revisado = documento final", "sha256sum -c · STAGE_APPROVED"])
    N(d, "end", "end", "A", 11, ["Entrega: final-spec.md"], h=40, dy=-6)
    for i in (0, 1, 2, 4, 5, 6, 7, 8, 10):
        d.edge(f"a{i}", f"b{i}", "c")
    d.edge("b0", "c0", "s", "falla")
    d.edge("b1", "c1", "s", "falla")
    d.edge("a0", "a1", "n", "pasa ✓")
    d.edge("a1", "a2", "n", "pasa ✓")
    d.edge("a2", "h1", "n", "gates verdes")
    d.edge("h1", "bl", "s", "bloqueo")
    d.edge("h1", "a4", "h", "APROBAR · bloquea hardware")
    for a, b in (("a4", "a5"), ("a5", "a6"), ("a6", "a7"), ("a7", "a8")):
        d.edge(a, b, "n", "pasa ✓")
    d.edge("a8", "h2", "n", "gates verdes")
    d.edge("h2", "b9", "s", "escalada")
    d.edge("h2", "a10", "h", "APROBAR")
    d.edge("a10", "end", "n")
    d.edge("h1", "a1", "h", route="lane", lane=70, label=["AJUSTAR", "integration.md", "reentra en el", "subpaso dueño"], lw=112)
    d.edge("h2", "a4", "h", route="lane", lane=70, label=["AJUSTAR", "reabre módulos", "y dependientes;", "rehace 03.6"], lw=112)
    return d


CSS = r"""
/* Layout: lectura corta; el diagrama es el contenido. */
:root{
  --bg:#f6f7f4; --surface:#ffffff; --fg:#17201c; --muted:#56635c; --line:#d5dbd4;
  --accent:#0b6e5c; --accent-soft:#dff0eb; --gate:#c2410c; --gate-soft:#fdebe0; --stop:#9f1239;
  --code-bg:#eceee9;
  --f-display:'Space Grotesk',system-ui,sans-serif; --f-body:'Inter',system-ui,sans-serif; --f-mono:'IBM Plex Mono',ui-monospace,monospace;
}
@media (prefers-color-scheme: dark){:root:not([data-theme="light"]){
  --bg:#0f1512; --surface:#171f1b; --fg:#e6ece8; --muted:#9aa89f; --line:#2c3832;
  --accent:#4fd1b3; --accent-soft:#16332c; --gate:#fb923c; --gate-soft:#3a2415; --stop:#fb7185; --code-bg:#1d2722; color-scheme:dark}}
:root[data-theme="dark"]{
  --bg:#0f1512; --surface:#171f1b; --fg:#e6ece8; --muted:#9aa89f; --line:#2c3832;
  --accent:#4fd1b3; --accent-soft:#16332c; --gate:#fb923c; --gate-soft:#3a2415; --stop:#fb7185; --code-bg:#1d2722; color-scheme:dark}
*{box-sizing:border-box}
body{background:var(--bg);color:var(--fg);font:16px/1.55 var(--f-body);margin:0;
  padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px))}
.wrap{max-width:1180px;margin:0 auto;padding-block:32px 80px}
h1,h2{font-family:var(--f-display);line-height:1.12;text-wrap:balance;margin:0}
h1{font-size:clamp(34px,6vw,54px);letter-spacing:-.02em}
h2{font-size:28px;margin-top:56px;padding-top:22px;border-top:1px solid var(--line)}
p{max-width:70ch;margin:8px 0}
.lead{font-size:18px;color:var(--muted)}
.eyebrow{font:500 12px var(--f-mono);letter-spacing:.1em;text-transform:uppercase;color:var(--accent)}
code{font:13px var(--f-mono);background:var(--code-bg);padding:1px 5px;border-radius:3px;overflow-wrap:anywhere}
nav{display:flex;flex-wrap:wrap;gap:6px 14px;margin:18px 0 0;font:500 13px var(--f-mono)}
nav a{color:var(--accent);text-decoration:none}nav a:hover{text-decoration:underline}
.legend{display:flex;flex-wrap:wrap;gap:8px 20px;font-size:13px;margin:14px 0 4px}
.legend span{display:inline-flex;align-items:center;gap:7px}
.legend i{display:inline-block;width:26px;height:16px;border-radius:4px;border:1.5px solid var(--fg);background:var(--surface)}
.legend i.c{border-color:var(--accent);background:var(--accent-soft)}
.legend i.h{border:3px solid var(--gate);background:var(--gate-soft)}
.legend i.s{border:1.5px dashed var(--stop);background:var(--bg)}
figure{margin:16px 0;background:var(--surface);border:1px solid var(--line);border-radius:8px;padding:12px}
.scroll{overflow-x:auto}
svg.dia{display:block;width:100%;min-width:860px;height:auto;font-family:var(--f-body)}
figcaption{font-size:13.5px;color:var(--muted);margin-top:8px}
.tags{display:flex;flex-wrap:wrap;gap:8px;margin:12px 0;padding:0;list-style:none}
.tags li{font-size:14px;border:1px solid var(--line);background:var(--surface);padding:5px 12px;border-radius:999px}
.tbl{overflow-x:auto}
table{border-collapse:collapse;width:100%;font-size:14px;min-width:520px}
th,td{text-align:left;vertical-align:top;padding:7px 12px;border-bottom:1px solid var(--line)}
th{font:500 12px var(--f-mono);letter-spacing:.06em;text-transform:uppercase;color:var(--muted)}
ul.tight{margin:8px 0;padding-left:20px;max-width:70ch;font-size:15px} ul.tight li{margin:4px 0}
/* diagram marks */
.n rect{stroke-width:1.5}
.n-step rect{fill:var(--surface);stroke:var(--fg)}
.n-check rect{fill:var(--accent-soft);stroke:var(--accent)}
.n-human rect{fill:var(--gate-soft);stroke:var(--gate);stroke-width:3}
.n-stop rect{fill:var(--bg);stroke:var(--stop);stroke-dasharray:6 4}
.n-end rect{fill:var(--accent);stroke:var(--accent)}
.n-note rect{fill:none;stroke:var(--muted);stroke-dasharray:2 3}
.t1{font-size:13px;font-weight:600;fill:var(--fg)}
.t2{font-size:12px;fill:var(--muted)}
.n-check .t1{fill:var(--accent)} .n-check .t2{fill:var(--fg)}
.n-human .t1{fill:var(--gate)} .n-human .t2{fill:var(--fg)}
.n-stop .t1{fill:var(--stop)} .n-stop .t2{fill:var(--fg)}
.n-end .t1,.n-end .t2{fill:var(--bg)}
.band{font:500 11px var(--f-mono);letter-spacing:.1em;fill:var(--muted)}
.e{fill:none;stroke-width:1.5}
.e-n{stroke:var(--fg)} .e-c{stroke:var(--accent)} .e-h{stroke:var(--gate);stroke-width:2.5} .e-s{stroke:var(--stop);stroke-dasharray:6 4}
.m-n{fill:var(--fg)} .m-c{fill:var(--accent)} .m-h{fill:var(--gate)} .m-s{fill:var(--stop)}
.el{font-size:11.5px;fill:var(--fg);paint-order:stroke;stroke:var(--surface);stroke-width:4px;stroke-linejoin:round}
.el-h{fill:var(--gate);font-weight:600} .el-s{fill:var(--stop)} .el-c{fill:var(--accent)}
.lane-box{fill:var(--gate-soft);stroke:var(--gate);stroke-width:1.5}
.lane-t{font-size:11.5px;fill:var(--fg)}
@media (max-width:820px){h2{font-size:24px}}
"""

LEGEND = '''<div class="legend"><span><i></i>paso del agente</span><span><i class="c"></i>verificación (debe pasar)</span><span><i class="h"></i>decisión de la persona</span><span><i class="s"></i>parada o bloqueo</span></div>'''


def fig(d, cap):
    return f'<figure><div class="scroll">{d.render()}</div><figcaption>{cap}</figcaption></figure>'


def main():
    out = []
    out.append(f"""<title>Mapurito Metodología</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500&family=Inter:wght@400;500;600&family=Space+Grotesk:wght@500;700&display=swap">
<style>{CSS}</style>
<div class="wrap">
<header>
<div class="eyebrow">Metodología agéntica · SDR · Build Package</div>
<h1>Mapurito</h1>
<p class="lead">Cuatro etapas. El agente redacta y comprueba; la persona decide cada puerta. Salida final: <code>final-spec.md</code>.</p>
<nav><a href="#flujo">Flujo general</a><a href="#ctx00">ctx00</a><a href="#ctx01">ctx01</a><a href="#ctx02">ctx02</a><a href="#ctx03">ctx03</a><a href="#base">Base</a></nav>
</header>
<ul class="tags">
<li>La persona decide</li><li>Nunca inventar</li><li>Upstream solo lectura</li><li>Hashes encadenan etapas</li><li>Sin evals ni legacy</li><li>Artefactos en inglés</li><li>Solo comandos de una línea</li><li>Congelar = cierre verificado</li>
</ul>
{LEGEND}
<h2 id="flujo">Flujo general · arnés, skills y etapas</h2>
{fig(build_general(), "El arnés limita dónde se escribe; cada etapa solo avanza con verificaciones en verde y una decisión humana. Entre etapas pasan únicamente CONTEXT y hash.")}
<h2 id="ctx00">ctx00 · Definir el problema</h2>
{fig(build_ctx00(), "Una sola validación humana, al final. Una verificación en FAIL se corrige (máx. 3 intentos) antes de avanzar.")}
<h2 id="ctx01">ctx01 · Requisitos y restricciones</h2>
{fig(build_ctx01(), "Hasta seis salidas. Los gates se re-ejecutan completos en cada ronda; los DFR abiertos viajan a ctx02.")}
<h2 id="ctx02">ctx02 · Arquitectura y hardware</h2>
{fig(build_ctx02(), "V1 fija el hardware. Tras aprobarlo, tocarlo desde V2 es una escalada. Hasta 3 ajustes por validación, máx. 8 preguntas nuevas por corrida.")}
<h2 id="ctx03">ctx03 · Especificación</h2>
{fig(build_ctx03(), "El bucle 03.3 corre un SPEC por vez. El documento final se ensambla y debe ser idéntico byte a byte al candidato que la persona revisó.")}
<h2 id="base">Instrucciones y arnés base</h2>
<div class="tbl"><table>
<tr><th>Pieza</th><th>Archivo</th><th>Función</th></tr>
<tr><td>Instrucción raíz</td><td><code>CLAUDE.md</code> → <code>AGENTS.md</code></td><td>Principios, orden, disparadores, modos por etapa y completo</td></tr>
<tr><td>Rutas y hashes</td><td><code>pipeline-layout/</code></td><td>Árbol <code>results/</code>, reglas de hash, guardrails</td></tr>
<tr><td>Entrada del agente</td><td><code>mapurito-claude</code> → <code>mapurito</code></td><td>Inspecciona estado, elige inputs, activa la guardia</td></tr>
<tr><td>Contratos</td><td><code>.agents/mapurito/contracts/</code></td><td>execution · routing · handoff · permissions · input-selection</td></tr>
<tr><td>Aplicación</td><td><code>.claude/settings.json</code> + <code>runtime/</code></td><td>Hooks y <code>policy.mjs</code>: deny fuera de la etapa activa</td></tr>
<tr><td>Skills de etapa</td><td><code>dp-*</code> 10 · <code>sr-*</code> 7 · <code>ra-*</code> 10 · <code>cb-*</code> 15</td><td>Cada <code>SKILL.md</code> de etapa carga una subskill a la vez</td></tr>
</table></div>
<h2>Límites</h2>
<ul class="tight">
<li>Los hooks protegen herramientas de archivo; no son un sandbox del sistema operativo.</li>
<li><code>Agent</code> está denegado: las revisiones ciegas corren en línea, con menos independencia.</li>
<li>De los siete gates de ctx01 se detallan los cinco leídos (G01-1 a G01-5).</li>
<li>Este diseño se leyó, no se ejecutó: no se corrió ninguna etapa ni <code>runtime.test.mjs</code>.</li>
</ul>
</div>
""")
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "mapurito-metodologia.html"), "w", encoding="utf-8") as f:
        f.write("".join(out))


if __name__ == "__main__":
    main()
