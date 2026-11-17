#!/usr/bin/env python3
"""Genera docs/mapurito-comparacion-versiones.html (reusa el motor de build_diagrams)."""
import os
from html import escape
import build_diagrams as bd
from build_diagrams import Dia, N

EXTRA_CSS = r"""
.v1{--vc:#7c5a10}.v2{--vc:#0b6e5c}.v3{--vc:#1d4ed8}
.vt{display:inline-block;font:500 12px var(--f-mono);padding:2px 10px;border-radius:999px;border:1.5px solid var(--fg)}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:14px;margin:16px 0}
.card{background:var(--surface);border:1px solid var(--line);border-radius:8px;padding:14px 16px;font-size:14.5px}
.card h3{font:600 17px var(--f-display);margin:0 0 6px}
.card ul{margin:6px 0 0;padding-left:18px}.card li{margin:3px 0}
.card .meta{font:12px var(--f-mono);color:var(--muted)}
.why{background:var(--accent-soft);border-left:4px solid var(--accent);padding:10px 14px;border-radius:0 6px 6px 0;margin:12px 0;font-size:14.5px;max-width:90ch}
.why b{color:var(--accent)}
.legend i.x{border:1.5px dashed var(--stop);background:var(--bg)}
td.num,th.num{text-align:right;font-variant-numeric:tabular-nums}
"""

# ---------- diagrams ----------
def evolucion():
    d = Dia("evolucion", {"A": (20, 340), "B": (440, 370), "C": (870, 320)}, 1210)
    N(d, "a0", "step", "A", 0, ["① methodology_04", "40 skills · sin AGENTS.md ni pipeline-layout", "rutas stages/, upstream/, output/"])
    N(d, "b0", "note", "B", 0, ["Punto de partida", "ctx00 sin JSON ni hash propio", "ctx02 v1 (motor Python) y v2 (agente)", "ctx03 ya idéntico al de main"])
    N(d, "a1", "step", "A", 1, ["② main · 3a0a0af (12 nov)", "41 skills · AGENTS.md de 202 líneas", "árbol único results/ctxNN/"])
    N(d, "b1", "check", "B", 1, ["Se añade", "results/ctxNN/ plano, un solo árbol", "hash en .sha256 + sha256sum -c", "ctx00 congela JSON · CONTEXT por etapa"])
    N(d, "c1", "stop", "C", 1, ["Se quita", "stages/, upstream/ y output/", "hash embebido dentro del JSON", "ctx02 v1 (motor Python) y calibration/"])
    N(d, "a2", "step", "A", 2, ["③ main · hasta 2364f64 (13 nov)", "42 skills · gates G03-1…12"])
    N(d, "b2", "check", "B", 2, ["Se añade", "ctx00: state.json y events.jsonl", "ctx03: cb-assemble-spec (03.6) y G03-12", "final-spec.md ensamblado, no escrito"])
    N(d, "c2", "stop", "C", 2, ["Se quita", "build-package-baseline.md", "proceso-build-package.md (pasa al README)", "revisión de consumidor dentro de 03.5"])
    N(d, "a3", "step", "A", 3, ["④ feat/agent-harness-base · 3b31c41", "44 skills (2 de entrada) · 45 archivos", "+2106 / −96 líneas respecto a 2364f64"])
    N(d, "b3", "check", "B", 3, ["Se añade", ".agents/ .claude/ .opencode/ y hooks", "policy.mjs · 17 pruebas documentadas", "enrutamiento, recuperación, input-selection"])
    N(d, "c3", "stop", "C", 3, ["Se quita o unifica", "APROBAR_CON_APLAZAMIENTO", "una sola decisión APROBAR (DFR visibles)", ".atl/ y especificacion-desarrollo.zip"])
    d.edge("a0", "a1", "n", "layout y hashes")
    d.edge("a1", "a2", "n", "ctx00 con registros, ctx03 ensamblado")
    d.edge("a2", "a3", "n", "arnés para el agente")
    for i in (1, 2, 3):
        d.edge(f"a{i}", f"b{i}", "c")
        d.edge(f"b{i}", f"c{i}", "s", "reemplaza")
    d.edge("a0", "b0", "n")
    return d


def ctx00():
    d = Dia("ctx00c", {"A": (20, 310), "B": (360, 310), "C": (700, 310)}, 1030)
    for c, t in (("A", "① methodology_04"), ("B", "② main inicial"), ("C", "④ rama actual")):
        N(d, f"h{c}", "end", c, 0, [t], h=40, dy=-6)
    cells = {
        "A": [("step", ["6 pasos dp-*", "sin dp-freeze-handoff"]),
              ("human", ["PERSONA · APROBAR", "aprueba el documento, sin JSON"]),
              ("check", ["✓ sección 10 del documento", "contadores y veredictos; sin hash"]),
              ("step", ["Salida", "problem-definition.md"])],
        "B": [("step", ["7 pasos dp-*", "+ dp-freeze-handoff"]),
              ("human", ["PERSONA · APROBAR + nombre", "la decisión queda en la sección 11"]),
              ("check", ["✓ grep · jq · sha256sum", "el JSON equivale al documento"]),
              ("step", ["Salida", "baseline.json + .sha256 + CONTEXT"])],
        "C": [("step", ["7 pasos dp-*", "igual que main, más registros"]),
              ("human", ["PERSONA · APROBAR + nombre", "una aprobación verificada no se repite"]),
              ("check", ["✓ state.json + events.jsonl", "estado, eventos, decisión y hash coinciden"]),
              ("step", ["Salida", "igual, y el cierre se puede reanudar"])],
    }
    for c, rows in cells.items():
        for i, (k, ln) in enumerate(rows, start=1):
            N(d, f"{c}{i}", k, c, i, ln)
        d.edge(f"h{c}", f"{c}1", "n")
        for i in range(1, 4):
            d.edge(f"{c}{i}", f"{c}{i+1}", "h" if i == 2 else "n", "APROBAR" if i == 1 else ("pasa ✓" if i == 3 else None))
    N(d, "x", "stop", "A", 5, ["✗ ctx01 espera problem-baseline.json", "que ctx00 no producía (nota V2-04)"], h=56)
    d.edge("A4", "x", "s", "ctx01 no admite")
    return d


def ctx02():
    d = Dia("ctx02c", {"A": (20, 440), "B": (520, 440)}, 980)
    N(d, "hA", "end", "A", 0, ["ctx02 v1 · motor Python (methodology_04)"], h=40, dy=-6)
    N(d, "hB", "end", "B", 0, ["ctx02 v2 · agente (main y rama actual)"], h=40, dy=-6)
    A = [("step", ["02.1 admit", "motor: hash y catálogo de clases"]),
         ("step", ["02.2 alternativas", "el modelo propone, ≥2 en las críticas"]),
         ("human", ["02.3 PERSONA fija pesos y escalas", "freeze-criteria congela antes de puntuar"]),
         ("check", ["02.4 trade-study en el motor", "filtro, suma ponderada, sensibilidad"]),
         ("step", ["02.5 graph", "componentes y orden topológico"]),
         ("check", ["02.6 coverage en el motor", "K1a, K1b, K2, K3"]),
         ("human", ["02.7 PERSONA · gate 2", "gate y freeze del motor (rules_engine.py)"])]
    B = [("step", ["02.1 ra-admit-inputs", "agente + jq · sha256sum -c"]),
         ("step", ["02.2–02.3 flujo y camino RF", "arquitectura base mínima · fichas"]),
         ("check", ["02.4 criterios antes de comparar", "hash de criterios citado (G02-2)"]),
         ("human", ["V1 · PERSONA · hardware", "AJUSTAR · APROBAR · CERRAR_FORZADO"]),
         ("step", ["02.5 sw-architecture · 02.6 plan", "tipos de algoritmo · orden con tsort"]),
         ("check", ["02.7 cobertura en ambos sentidos", "DFR cerrados · revisión ciega"]),
         ("human", ["V2 · PERSONA · diseño final", "AJUSTAR · APROBAR · escalate V1"])]
    for col, rows, h in (("A", A, "hA"), ("B", B, "hB")):
        for i, (k, ln) in enumerate(rows, start=1):
            N(d, f"{col}{i}", k, col, i, ln)
        d.edge(h, f"{col}1", "n")
        for i in range(1, 7):
            d.edge(f"{col}{i}", f"{col}{i+1}", "n", "pasa ✓" if rows[i - 1][0] != "human" else None)
    return d


def ctx03():
    d = Dia("ctx03c", {"A": (20, 440), "B": (520, 440)}, 980)
    N(d, "hA", "end", "A", 0, ["ctx03 antes · methodology_04 y main 3a0a0af"], h=40, dy=-6)
    N(d, "hB", "end", "B", 0, ["ctx03 actual · desde 2364f64"], h=40, dy=-6)
    A = [("step", ["03.4 cb-test-design", "un TST por AC"]),
         ("step", ["03.5 cb-coverage-consistency", "consistencia, presupuesto final, cierres"]),
         ("check", ["revisión ciega y de consumidor", "todo dentro de 03.5"]),
         ("step", ["cb-gap-questions → gate V2 (G03-1…11)", "cb-validation-report"]),
         ("human", ["V2 · PERSONA", "revisa el informe de validación"]),
         ("step", ["APROBAR escribe final-spec.md", "+ baseline.json, .sha256 y .md"]),
         ("stop", ["Sin identidad byte a byte", "con lo que la persona revisó"])]
    B = [("step", ["03.4 cb-test-design", "un TST por AC"]),
         ("step", ["03.5 cb-coverage-consistency", "revisión ciega solo de disposiciones"]),
         ("check", ["03.6 cb-assemble-spec (nuevo)", "ensambla desde ctx01, ctx02 y ctx03 · G03-12"]),
         ("check", ["prueba de consumidor sobre el documento", "G03-11: lector ciego sin preguntas de diseño"]),
         ("step", ["gap-questions → gate V2 (G03-1…12)", "v2-review.md apunta al candidato"]),
         ("human", ["V2 · PERSONA", "lee el review y el candidato"]),
         ("check", ["APROBAR: reensambla y compara", "idéntico byte a byte al candidato revisado"])]
    for col, rows, h in (("A", A, "hA"), ("B", B, "hB")):
        for i, (k, ln) in enumerate(rows, start=1):
            N(d, f"{col}{i}", k, col, i, ln)
        d.edge(h, f"{col}1", "n")
        for i in range(1, 7):
            kind = "s" if rows[i][0] == "stop" else "n"
            d.edge(f"{col}{i}", f"{col}{i+1}", kind, "pasa ✓" if rows[i - 1][0] not in ("human",) and kind == "n" else None)
    return d


def harness():
    d = Dia("harnessc", {"A": (20, 440), "B": (520, 440)}, 980)
    N(d, "hA", "end", "A", 0, ["Sin arnés · main"], h=40, dy=-6)
    N(d, "hB", "end", "B", 0, ["Con arnés · rama actual"], h=40, dy=-6)
    A = [("step", ["Usuario pide una etapa", "Run ctx01 · Continue"]),
         ("step", ["El agente lee AGENTS.md §7", "decide por la tabla de progreso"]),
         ("step", ["Entrada: referencia explícita", "si no hay, el agente la pide"]),
         ("stop", ["Escribe donde quiera", "solo lo frena la regla escrita"]),
         ("stop", ["Cierre por presencia de archivos", "baseline + .sha256 = etapa hecha"]),
         ("human", ["PERSONA decide cada puerta", ""])]
    B = [("step", ["Usuario pide una etapa", "Start with @inputs/doc.md"]),
         ("check", ["Hook UserPromptSubmit", "informa etapa y estado desde results/"]),
         ("check", ["skill mapurito · input-selection", "0 archivos pide, 1 elige, varios pregunta"]),
         ("check", ["Hook PreToolUse + policy.mjs", "solo results/ctxNN/ de la etapa activa"]),
         ("check", ["handoff.md", "estado, eventos, decisión y hash deben coincidir"]),
         ("human", ["PERSONA decide cada puerta", "el arnés no aprueba nada"])]
    for col, rows, h in (("A", A, "hA"), ("B", B, "hB")):
        for i, (k, ln) in enumerate(rows, start=1):
            N(d, f"{col}{i}", k, col, i, [x for x in ln if x])
        d.edge(h, f"{col}1", "n")
        for i in range(1, 6):
            d.edge(f"{col}{i}", f"{col}{i+1}", "n")
    return d


def fig(d, cap):
    return f'<figure><div class="scroll">{d.render()}</div><figcaption>{cap}</figcaption></figure>'


def main():
    css = bd.CSS + EXTRA_CSS
    legend = '<div class="legend"><span><i></i>paso o versión</span><span><i class="c"></i>verificación o lo que se añade</span><span><i class="h"></i>decisión de la persona</span><span><i class="s"></i>parada, riesgo o lo que se quita</span></div>'
    page = f"""<title>Mapurito Tres Versiones</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500&family=Inter:wght@400;500;600&family=Space+Grotesk:wght@500;700&display=swap">
<style>{css}</style>
<div class="wrap">
<header>
<div class="eyebrow">Comparación de versiones · estructura, flujo e implementación</div>
<h1>Tres versiones de Mapurito</h1>
<p class="lead">De <code>methodology_04</code> al <code>main</code> inicial y a la rama <code>feat/agent-harness-base</code>: qué cambió y por qué.</p>
<nav><a href="#resumen">Resumen</a><a href="#evolucion">Evolución</a><a href="#ctx00">ctx00</a><a href="#ctx02">ctx02</a><a href="#ctx03">ctx03</a><a href="#arnes">Arnés</a><a href="#tabla">Cifras</a><a href="#porque">Justificación</a></nav>
</header>
{legend}
<h2 id="resumen">Las tres versiones</h2>
<div class="cards">
<div class="card v1"><span class="vt">① methodology_04</span><h3>Transición</h3>
<div class="meta">local, sin versionar · archivos del 10 al 12 nov</div>
<ul><li>Solo las carpetas de metodología, sin AGENTS.md ni pipeline-layout</li><li>Rutas <code>stages/</code>, <code>upstream/</code>, <code>output/</code></li><li>ctx02 v1 con motor Python junto a ctx02 v2</li><li>ctx00 sin JSON ni hash</li></ul></div>
<div class="card v2"><span class="vt">② main inicial</span><h3>Metodología de agente</h3>
<div class="meta">3a0a0af · 12 nov · <code>main</code> hoy llega a 2364f64</div>
<ul><li>AGENTS.md y pipeline-layout con árbol único <code>results/</code></li><li>Hash en <code>.sha256</code> y cadena entre etapas</li><li>ctx00 congela baseline JSON</li><li>Sin motor de código: solo skills y comandos de shell</li></ul></div>
<div class="card v3"><span class="vt">④ rama actual</span><h3>Con arnés</h3>
<div class="meta">3b31c41 · 13 nov · feat/agent-harness-base</div>
<ul><li>Entradas <code>mapurito</code> y <code>mapurito-claude</code>, hooks y <code>policy.mjs</code></li><li>Selección de inputs, enrutamiento y recuperación</li><li>Una sola decisión humana en ctx01</li><li>Mismo flujo interno de las etapas</li></ul></div>
</div>
<h2 id="evolucion">Evolución</h2>
{fig(evolucion(), "Cada fila agrega y quita lo mostrado a la derecha. Entre ② y ④ hay dos pasos de main (ba50bef y 2364f64) que mejoran ctx00 y ctx03.")}
<h2 id="ctx00">ctx00 · cierre y registros</h2>
{fig(ctx00(), "En methodology_04 ctx00 no entregaba el JSON que ctx01 declaraba esperar. main lo congela y la rama actual lo hace reanudable.")}
<h2 id="ctx02">ctx02 · del motor al agente</h2>
{fig(ctx02(), "En v1 el modelo nunca elegía: lo hacía el motor con pesos fijados por la persona. En v2 el agente propone con criterios guardados antes y la persona decide en V1 y V2. v2 es la que usan main y la rama actual.")}
<h2 id="ctx03">ctx03 · el documento final</h2>
{fig(ctx03(), "El contenido de ctx03 en methodology_04 y en el main inicial es idéntico. El cambio llega en 2364f64: el documento se ensambla y el cierre exige identidad byte a byte.")}
<h2 id="arnes">Lo que añade la rama actual</h2>
{fig(harness(), "No cambia el flujo interno de las etapas. Añade quién decide la etapa, qué se puede escribir y cómo se retoma un cierre interrumpido.")}
<h2 id="tabla">Cifras verificadas</h2>
<div class="tbl"><table>
<tr><th>Medida</th><th class="num">① methodology_04</th><th class="num">② main 3a0a0af</th><th class="num">④ 3b31c41</th></tr>
<tr><td>Skills de etapa</td><td class="num">40</td><td class="num">41</td><td class="num">42</td></tr>
<tr><td>Skills de entrada del agente</td><td class="num">0</td><td class="num">0</td><td class="num">2</td></tr>
<tr><td>dp-* · sr-* · ra-* · cb-*</td><td class="num">9 · 7 · 10 · 14</td><td class="num">10 · 7 · 10 · 14</td><td class="num">10 · 7 · 10 · 15</td></tr>
<tr><td>Gates de ctx03</td><td class="num">11</td><td class="num">11</td><td class="num">12</td></tr>
<tr><td>AGENTS.md (líneas)</td><td class="num">no existe</td><td class="num">202</td><td class="num">238</td></tr>
<tr><td>Archivos de arnés (<code>.agents</code>, <code>.claude</code>, <code>.opencode</code>)</td><td class="num">0</td><td class="num">0</td><td class="num">25</td></tr>
<tr><td>Decisión humana de ctx01</td><td class="num" colspan="2" style="text-align:center">APROBAR_CON_APLAZAMIENTO si hay DFR abierto</td><td class="num">APROBAR</td></tr>
</table></div>
<h2 id="porque">Justificación de los cambios</h2>
<div class="tbl"><table>
<tr><th>Cambio</th><th>Justificación encontrada</th><th>Fuente</th></tr>
<tr><td>Se retira el motor de código</td><td>El agente ejecuta skills y comprueba con <code>sha256sum</code>, <code>jq</code>, <code>grep</code> y <code>tsort</code>; no se escribe ni conserva ningún script.</td><td>README (v4.0 frente a v3.0), AGENTS.md principio 7</td></tr>
<tr><td>Árbol único <code>results/</code> y hash en <code>.sha256</code></td><td>Todas las rutas se escriben completas desde la raíz y ningún JSON lleva su propio hash.</td><td><code>pipeline-layout</code> reglas 1 y 4</td></tr>
<tr><td>ctx00 congela JSON y hash</td><td>ctx01 lo declaraba como contrato de entrada y pedía confirmar que coincidía con la salida real de ctx00.</td><td>nota V2-04 en <code>specify-requirements</code></td></tr>
<tr><td>state.json y events.jsonl en ctx00</td><td>Retomar tras una interrupción desde los registros, como ya hacían las otras etapas.</td><td>commit ba50bef, <code>record-schema</code></td></tr>
<tr><td>ctx03: documento ensamblado</td><td>El constructor recibe un solo documento sin información nueva ni material de proceso, y lo congelado es lo que la persona revisó.</td><td><code>implementation-doc.md</code>, commit 2364f64</td></tr>
<tr><td>Arnés y recuperación</td><td>Cuatro discrepancias de contrato (D1 a D4) y la petición de arrancar con <code>opencode</code> o <code>claude</code> normal.</td><td><code>AGENT-HARNESS-IMPLEMENTATION-PLAN.md</code></td></tr>
<tr><td>Una sola decisión APROBAR en ctx01</td><td>Un aplazamiento controlado no es una aprobación distinta; el veredicto calculado deja de confundirse con la decisión humana.</td><td>plan del arnés, D2</td></tr>
</table></div>
<div class="why"><b>Alcance de la evidencia.</b> Los mensajes de commit son breves ("update files"). Las razones salen de los documentos del repo, no de una declaración del autor para cada cambio. Para methodology_04 revisé solo carpetas y documentos de las cuatro metodologías, sin sus resultados ni <code>evals/</code> y <code>legacy/</code>. No ejecuté ninguna versión ni las 17 pruebas del runtime.</div>
</div>
"""
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "mapurito-comparacion-versiones.html"), "w", encoding="utf-8") as f:
        f.write(page)


if __name__ == "__main__":
    main()
