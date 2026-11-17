# Proceso para generar el Build Package — explicación visual para revisión

> **Para qué sirve este documento.** Explicar, **en lenguaje llano y con diagramas**, el proceso completo que lleva de una idea a el *Build Package* —el documento de instrucciones con el que un desarrollador construye el sistema—, etapa por etapa y subetapa por subetapa. Está pensado para que una persona **lo verifique, lo valide y proponga cambios** en la estructura o la arquitectura, sin tener que leer los documentos técnicos.
>
> **Qué es y qué no es.** Para el interior de cada etapa es una **explicación**: no fija reglas, y cuando algo discrepe de la fuente normativa —`zz_Workflow.md`, las restricciones `RM-*` de `restricciones-motor-ctx00-ctx03.md` y las `R*` de `Restricciones_pipeline.md`, y los diseños `Diseno_Ctx00–03`—, manda la fuente. **Con una excepción:** las §7 a §10 son la **definición única** del Documento de Entrega de Etapa, de la puerta de aprobación, del ciclo de ajuste y de **los registros que deja el agente**. Ese mecanismo se define aquí y en ningún otro sitio; los cuatro diseños lo **instancian** sin repetir su justificación, y `Diseno_Entorno_Ejecucion.md` le da forma ejecutable. Sigue subordinado a `zz_Workflow.md` y a las restricciones `RM-*` y `R*`: donde este documento discrepe de ellas, manda la fuente y lo que escribimos queda como decisión abierta.
>
> Los nombres entre paréntesis (G1, Ctx 01…) son solo etiquetas para poder buscarlos en los documentos técnicos.
>
> **Versión:** 3.0 · 5 de noviembre de 2026
>
> **Qué cambia respecto de la versión anterior (2.0).** Se añade la §10, que define de forma central y única **los registros que deja el agente**, y con ella un recorte deliberado de todo lo demás. Tres cosas quedan y el resto se va: **tokens y tiempo** por etapa y por sub-etapa, el **historial de eventos** del flujo, y las **versiones rechazadas** de cada etapa. Para conseguirlo desaparecen los **informes de sub-etapa** —seis por etapa— y sus **revisiones ligeras**: el agente ya no se detiene seis veces por etapa, y el único punto de lectura humana es el DEE del cierre. Desaparece también el campo de **justificación en prosa** de los ítems `propuesto`: la marca de procedencia basta, porque es lo que las compuertas calculan. La regla del recorte, enunciada en §10.1, es que **se conserva lo que una compuerta consume o lo que la persona mira al decidir, y se elimina la prosa que solo explicaba**. Cambian en consecuencia la sección 1 y la sección 3 del DEE (§7.2), las comprobaciones D-2 y D-4 (§7.5), el registro de corrida (§7.6), el contrato de la skill de ajuste (§9.3) y el CHANGELOG (§9.7). Las secciones 10 y 11 de la versión anterior pasan a ser 11 y 12. No cambia ningún mecanismo interno de las etapas, ni la forma compartida P/D/X/C, ni las compuertas, ni la procedencia de tres valores.
>
> **Qué cambia respecto de la versión 1.0.** Se añadieron las §7, §8 y §9: el **Documento de Entrega de Etapa (DEE)**, un único documento legible de principio a fin con el que la persona decide al cerrar cada etapa y que incluye dentro de sí la evidencia del gate; la **puerta de aprobación** entre etapas, donde el agente se detiene y espera `APROBAR` o `AJUSTAR`; y el **ciclo de ajuste ligero**, que aplica un prompt de ajuste sin reejecutar la etapa entera y que no puede cruzar la frontera de una baseline congelada aguas arriba.

---

## Ruta rápida

1. §1 — qué es el Build Package y por qué importa.
2. §2 — el proceso completo en un diagrama (etapas, controles humanos y devoluciones).
3. §3–§6 — cada etapa con sus subetapas: diagrama + especificación de las subetapas clave.
4. **§7 — el documento con el que decides al final de cada etapa (el DEE).**
5. **§8 — la puerta de aprobación: aprobar o pedir ajustes.**
6. **§9 — qué pasa cuando pides ajustes: el ciclo de ajuste ligero.**
7. **§10 — qué registros queda, cuánto costó cada etapa y qué ya no se guarda.**
8. §11 — cómo se protege la calidad del resultado.
9. §12 — **qué queremos que verifiques** y cómo proponer cambios.

---

## 1. El resultado que buscamos

El **Build Package** es el **manual completo de construcción del sistema**: la especificación congelada con la que el desarrollador —humano o equipo— puede implementar el sistema **sin tener que inventar ni decidir nada de diseño**.

Piénsalo como el expediente que un arquitecto entrega para construir un edificio: los planos, las especificaciones de cada instalación, los materiales con sus medidas, qué hacer si algo falla, y la lista de inspecciones para saber si quedó bien. Nada de "el contratista decide en obra".

**¿Por qué es tan exigente?** Porque todo lo que quede implícito llega al desarrollador como **adivinanza o como defecto**. Y un defecto descubierto al construir cuesta mucho más que una frase bien escrita al especificar. La regla de oro del proceso entero es:

> Cada requisito llega al final convertido en una prueba que lo comprueba; cada decisión de diseño llega escrita, con su porqué; y **no queda ni un número, ni un procedimiento, a criterio de quien construye.**

---

## 2. El proceso completo

El camino tiene **cuatro etapas encadenadas**. Cada una recibe la salida de la anterior, produce un entregable con nombre, lo presenta en un **Documento de Entrega de Etapa** y pasa por un **punto de control humano** antes de seguir. La inteligencia artificial redacta y propone; el código comprueba lo que se puede comprobar sin juicio; **la persona decide** siempre.

```mermaid
flowchart LR
    IDEA(["Idea, objetivos<br/>o propuesta"]) --> E1["<b>Etapa 1</b><br/>Definir el problema<br/>(Ctx 00)"]
    E1 --> P1["DEE 00<br/>contenido + evidencia"]
    P1 --> C1{{"<b>Control 1</b><br/>APROBAR o AJUSTAR"}}
    C1 -. "AJUSTAR" .-> E1
    C1 --> E2["<b>Etapa 2</b><br/>Especificar requisitos<br/>(Ctx 01)"]
    E2 --> P2["DEE 01"]
    P2 --> C2{{"<b>Control 2</b><br/>APROBAR o AJUSTAR"}}
    C2 -. "AJUSTAR" .-> E2
    C2 --> E3["<b>Etapa 3</b><br/>Resolver la arquitectura<br/>(Ctx 02)"]
    E3 --> P3["DEE 02"]
    P3 --> C3{{"<b>Control 3</b><br/>APROBAR o AJUSTAR"}}
    C3 -. "AJUSTAR" .-> E3
    C3 --> E4["<b>Etapa 4</b><br/>Redactar el contrato<br/>(Ctx 03)"]
    E4 --> P4["DEE 03"]
    P4 --> C4{{"<b>Control 4</b><br/>APROBAR o AJUSTAR"}}
    C4 -. "AJUSTAR" .-> E4
    C4 --> BP(["<b>Build Package</b>"])
    BP -.-> DEV["Construcción del sistema<br/>(fuera de este proceso)"]
    DEV -. "defecto del problema o el alcance" .-> E1
    DEV -. "defecto de requisitos" .-> E2
    DEV -. "defecto de diseño" .-> E3
    DEV -. "defecto de especificación" .-> E4
```

**Cómo leer el diagrama:**

| Elemento | Significado |
|---|---|
| Cajas azules | Las cuatro etapas. Cada una termina en un entregable con nombre |
| Cajas «DEE» | El **Documento de Entrega de Etapa**: lo único que la persona tiene que leer para decidir (§7) |
| Rombos | Los **cuatro puntos de control humanos** (G1–G4): nadie avanza sin la persona |
| Flechas «AJUSTAR» | El **ciclo de ajuste ligero** (§9): la persona pide cambios, el agente toca solo lo afectado y vuelve con un DEE nuevo |
| Recuadro de la derecha | La construcción del sistema, que está **fuera** de este proceso |
| Flechas de trazos hacia la izquierda | Si algo falla después, el defecto **vuelve a la etapa que lo causó**, no a la última. Así se corrige la raíz, no el síntoma |

**Qué produce cada etapa** (esto es lo que se revisa en cada control):

| Etapa | Pregunta que responde | Entregable | Control humano |
|---|---|---|---|
| **1 · Definir el problema** | ¿Qué problema resolvemos, para quién y hasta dónde llegamos? | Problema acordado y **congelado** (alcance fijo) | **G1** — congelar el problema: ¿es este el problema correcto? |
| **2 · Especificar requisitos** | ¿Qué debe hacer el sistema, dentro de qué límites y cómo sabremos que funciona? | Requisitos medibles y **criterios de aceptación** | **G2** — autorizar arquitectura: ¿están los requisitos completos y comprobables? |
| **3 · Resolver la arquitectura** | ¿Cómo lo resolvemos, comparando alternativas de verdad? | Arquitectura elegida + plan de construcción | **G3** — resolver el diseño: ¿fue buena la comparación? |
| **4 · Redactar el contrato** | ¿Qué recibe el desarrollador para no decidir nada? | **Build Package** (manual de construcción) | **G4** — firmar la entrega: ¿está todo escrito? |

En los cuatro casos, lo que la persona lee para responder esa pregunta es el DEE de la etapa, y lo que responde es `APROBAR` o `AJUSTAR` (§8).

**Las tres reglas de oro del proceso:**

1. **La IA propone, la persona decide.** Ningún modelo aprueba su propia salida; los cuatro controles son humanos. El DEE termina pidiendo la decisión y **no la contiene**.
2. **El código comprueba lo mecánico.** Números, unidades, citas, cobertura y pruebas las verifica un programa, no una opinión. Lo que no se puede comprobar se deja a juicio de la persona, y se dice explícitamente. Las compuertas en verde son **condición necesaria, no suficiente**.
3. **Nada implícito llega al final.** Lo que no se escribe, el desarrollador lo adivinará o lo devolverá como defecto. Por eso cada etapa busca lo que **falta**, no solo lo que está mal.

---

## 3. Etapa 1 · Definir el problema (Ctx 00)

**Objetivo en una frase:** ponerse de acuerdo en **qué problema resolvemos, para quién y hasta dónde llega el sistema** —antes de hablar de soluciones— y congelar ese acuerdo.

**Una regla que la gobierna:** aquí **no se nombra ninguna solución** (ni tecnología, ni algoritmo, ni producto). Si la idea de partida ya trae una solución, se registra aparte como sugerencia, pero no se cuela en la definición del problema. Motivo: quién ve una solución pronto tiende a aferrarse a ella y deja de explorar mejores opciones.

```mermaid
flowchart TD
    IN(["Material de entrada:<br/>idea, objetivos o propuesta"]) --> S1["1 · Ordenar el material<br/>declaraciones numeradas y citables"]
    S1 --> S2["2 · Problema, objetivo<br/>y medida de éxito"]
    S2 --> S3["3 · Interesados y entorno<br/>¿a quién afecta? ¿dónde opera?"]
    S3 --> S4["4 · Frontera y alcance<br/>qué entra y qué queda fuera"]
    S4 --> S5["5 · Fuentes técnicas y normativas<br/>qué reglas gobiernan el proyecto"]
    S5 --> S6["6 · Cierre: supuestos pendientes,<br/>DEE y congelamiento"]
    S6 --> OUT(["Salida: problema acordado<br/>y congelado"])
    S3 -. "aparece un afectado<br/>que revela un objetivo" .-> S2
    S5 -. "una norma obliga<br/>a mover la frontera" .-> S4
    S6 -. "quedan preguntas abiertas" .-> S2
```

**Especificación de las subetapas clave:**

| Subetapa | Qué hace (en criollo) | Qué sale | Cómo se comprueba |
|---|---|---|---|
| **1. Ordenar el material** | Convierte lo que trae la persona —sea un correo, un documento o una idea— en frases numeradas que se pueden citar. Nada se pierde: todo termina clasificado o descartado con motivo | Frases numeradas + lista de lo que falta | Que el 100 % del material original esté clasificado o descartado con motivo |
| **2. Problema y objetivo** | Escribe el problema en una frase y los objetivos: qué se observa, qué decisión operativa habilita y **cómo se mide el éxito** (qué se mide, en qué unidad). Sin cifras de exigencia todavía: eso es trabajo de la Etapa 2 | Un problema + objetivos con su medida de éxito | Que cada objetivo tenga medida y decisión nombrada; que no aparezca ninguna solución |
| **4. Frontera y alcance** | Dibuja la línea: qué queda dentro del sistema y qué fuera, quién interactúa con él y **qué queda explícitamente excluido** | Frontera + lista de exclusiones | Que la lista de excluidos **no esté vacía** (un alcance sin exclusiones no está examinado) |
| **5. Fuentes y obligaciones** | Cataloga las normas y fuentes técnicas que gobiernan el proyecto, con copia local verificable. Cada obligación que aplique queda identificada | Lista de fuentes + obligaciones aplicables | Que cada obligación se resuelva o quede marcada como pendiente; que toda cita textual exista de verdad en la copia local |
| **6. Cierre y congelamiento** | Busca lo que falta (con una **revisión independiente**: otro modelo que no ve el borrador y enumera lo que esperaría encontrar), resuelve o registra los pendientes con responsable y criterio de cierre, **emite el DEE** y, con la aprobación, **congela** el alcance | DEE 00 y, tras aprobar, problema congelado | Sin preguntas abiertas; todo candidato de omisión atendido; decisión humana registrada |

**Qué no sale de esta etapa** (y por qué importa): ni requisitos, ni cifras de desempeño, ni tecnología. El problema se congela aquí; reabrirlo después es un **cambio controlado**, no un detalle.

---

## 4. Etapa 2 · Especificar requisitos (Ctx 01)

**Objetivo en una frase:** convertir el problema congelado en **requisitos medibles**: qué debe hacer el sistema, dentro de qué límites físicos y normativos, y **cómo sabremos que funciona** (criterios de aceptación).

**El corazón de la etapa es el criterio de aceptación:** un requisito solo sirve si se puede comprobar. Cada criterio dice **qué se mide, contra qué cifra, en qué unidad, con qué método y bajo qué circunstancias**. Sin eso, "funciona" es una opinión.

```mermaid
flowchart TD
    IN(["Problema congelado<br/>+ material trasladado"]) --> S1["1 · Admisión<br/>¿es la versión vigente y completa?"]
    S1 --> S2["2 · Disposición del material<br/>lo que ya dijo la persona<br/>pasa a requisito o se descarta con motivo"]
    S2 --> S3["3 · Restricciones y límites<br/>qué exige la norma y qué permite el hardware"]
    S3 --> S4["4 · Requisitos<br/>qué debe hacer el sistema"]
    S4 --> S5["5 · Criterios de aceptación<br/>cómo se comprueba cada requisito"]
    S5 --> S6["6 · Búsqueda de huecos<br/>cobertura + revisión independiente"]
    S6 --> S7["7 · Cierre, DEE y Control 2"]
    S7 --> OUT(["Salida: requisitos medibles<br/>y verificables"])
    S4 -. "el requisito exige más<br/>de lo que permite el límite" .-> S3
    S5 -. "la cifra de exigencia<br/>no cabe en el límite" .-> S4
    S6 -. "falta un requisito<br/>o un criterio" .-> S3
```

**Especificación de las subetapas clave:**

| Subetapa | Qué hace (en criollo) | Qué sale | Cómo se comprueba |
|---|---|---|---|
| **2. Disposición del material** | Toma lo que la persona ya dijo y lo reescribe como requisito bien formado, **sin inventar cifras**: si la cifra no está en lo que dijo la persona, no se cuela como "dicho"; se marca como propuesta o como pendiente | Requisitos con origen trazable | Que cada requisito apunte a la frase de origen; que ninguna cifra nueva aparezca bajo una cita vieja |
| **3. Restricciones y límites** | Convierte las obligaciones normativas en requisitos de restricción, y los hechos del hardware y del entorno en **límites con número y unidad** (qué permite el receptor, la plataforma, el canal). Un límite sin fuente citada no existe: es un pendiente | Restricciones + límites físicos | Que todo límite tenga valor, unidad, sentido (máximo o mínimo) y fuente citada |
| **4. Requisitos** | Escribe qué debe hacer el sistema (funcional) y con qué calidad (desempeño), acotando con valor, unidad y operador lo que sea cuantitativo. Todo requisito traza a un objetivo del problema o a una obligación | Requisitos funcionales y de desempeño | Que todo objetivo y todo elemento de alcance tenga al menos un requisito o una exclusión aprobada |
| **5. Criterios de aceptación** | Convierte cada requisito obligatorio en un criterio comprobable (medida + cifra + método + condiciones). **Si una cifra justa no se puede justificar, no se inventa:** se propone con motivación y aprobación explícita, o queda como **pendiente acordado** con rango admisible, responsable y criterio de cierre | Criterios de aceptación | Que todo requisito obligatorio tenga criterio; que la cifra exigida sea posible dentro de los límites; que todo pendiente tenga sus cuatro datos |
| **6. Búsqueda de huecos** | Calcula la cobertura (qué objetivo quedó sin requisito) y una **revisión independiente** con otro modelo que, sin ver el borrador, lista lo que esperaría encontrar | Huecos detectados y atendidos | Que ningún hueco quede sin atender (añadir el ítem o rechazarlo con motivo) |
| **7. Cierre y Control 2** | Consolida, reaplica todas las comprobaciones, **emite el DEE** y presenta a la persona los puntos donde se requiere juicio | DEE 01 y, tras aprobar, requisitos congelados | Tres salidas de aprobación: seguir · seguir con pendientes acordados · ajustar |

**La figura del pendiente acordado.** No todo puede cerrarse aquí —por ejemplo, una exigencia que solo una medición real puede fijar—. Eso no se tapa con un número inventado: queda como **pendiente** con el requisito al que afecta, quién lo cierra, **qué hecho objetivo lo cierra** y el rango dentro del cual caerá el valor. Es lo que permite avanzar sin renegar la calidad.

---

## 5. Etapa 3 · Resolver la arquitectura (Ctx 02)

**Objetivo en una frase:** decidir **cómo** se resuelve el problema **comparando alternativas reales** —no a ojo—, y trazar el plan de construcción.

**El corazón de la etapa es el estudio comparativo.** Para cada decisión de diseño importante se comparan alternativas con criterios **derivados de los requisitos**, y la elección pasa tres filtros:

1. **Filtro eliminatorio:** una alternativa que viola un requisito obligatorio queda fuera, por muy bien que puntúe en otras cosas. (Nada de "compensa" un incumplimiento.)
2. **Suma ponderada:** entre las supervivientes, un orden según los criterios y pesos que la persona fijó **antes** de ver los resultados (para no amañar el juego).
3. **Prueba de robustez:** si moviendo un poco los pesos o un valor pendiente cambia el ganador, la decisión **no está cerrada por el número**: la elige la persona.

```mermaid
flowchart TD
    IN(["Requisitos medibles<br/>+ pendientes con su rango"]) --> S1["1 · Admisión<br/>catálogo de lo que hay que decidir"]
    S1 --> S2["2 · Alternativas<br/>opciones reales por cada decisión"]
    S2 --> S3["3 · Criterios y pesos<br/>se congelan ANTES de comparar"]
    S3 --> S4["4 · Estudio comparativo<br/>filtro → orden → robustez"]
    S4 --> S5["5 · Componentes, partición<br/>y plan de construcción"]
    S5 --> S6["6 · Búsqueda de huecos<br/>cobertura + revisión independiente"]
    S6 --> S7["7 · Cierre, DEE y Control 3"]
    S7 --> OUT(["Salida: arquitectura elegida<br/>+ plan de construcción"])
    S4 -. "ninguna alternativa<br/>es viable" .-> S2
    S4 -. "un pendiente resulta<br/>cambiar la decisión" .-> IN
```

**Especificación de las subetapas clave:**

| Subetapa | Qué hace (en criollo) | Qué sale | Cómo se comprueba |
|---|---|---|---|
| **2. Alternativas** | Para cada decisión (tipo de detección, de clasificación, partición hardware/software…), lista alternativas **reales y citadas**, con una regla: los bloques experimentales siempre se comparan contra la alternativa clásica equivalente | Alternativas por decisión | Que cada decisión tenga alternativas (o exclusión justificada) y que la alternativa clásica esté donde corresponda |
| **3. Criterios y pesos** | Deriva los criterios de comparación **de los requisitos** (no del aire), separa los que son eliminatorios, y **congela criterios, pesos y escalas antes de la primera comparación** | Criterios congelados | Que todo criterio cite el requisito del que nace; que el sello de congelado sea **anterior** a cualquier puntuación |
| **4. Estudio comparativo** | La IA ubica la evidencia (qué fuente sostiene cada dato); **el código calcula** el filtro, el orden y la robustez; la persona decide lo que el número no cierra | Decisiones con su comparación y porqué | Que el ganador cumpla todos los eliminatorios; que cada decisión cite su evidencia; que las no robustas queden listadas para la persona |
| **5. Componentes y plan** | Materializa las decisiones en componentes (con su parte hardware y software), sus conexiones y el **orden de construcción** | Componentes + plan | Que ningún componente sea "de adorno" (sin requisito que lo justifique) y que el grafo de dependencias no tenga ciclos |
| **7. Cierre y Control 3** | Consolida, **emite el DEE** y presenta a la persona las decisiones que quedaron a su juicio | DEE 02 y, tras aprobar, arquitectura congelada | Todas las decisiones críticas resueltas; sin pendientes que cambien la comparación |

---

## 6. Etapa 4 · Redactar el contrato ejecutable (Ctx 03)

**Objetivo en una frase:** escribir, **ya congelado**, todo lo que el desarrollador necesita: qué hace cada pieza, cómo se conectan, con qué parámetros, qué pasa cuando algo falla y cómo se prueba. **Esta etapa no decide nada:** registra las decisiones ya tomadas y comprueba que no se le haya colado ninguna nueva.

**El corazón de la etapa es el molde.** El motor construye de antemano todos los huecos que la arquitectura implica —un contrato por pieza, una interfaz por conexión, un parámetro por valor, un comportamiento por error, una prueba por requisito— y el redactor los llena. Lo que queda vacío es una **omisión visible**, no un silencio.

```mermaid
flowchart TD
    IN(["Arquitectura elegida<br/>+ plan + requisitos"]) --> S1["1 · Admisión y molde<br/>huecos deducibles de la arquitectura"]
    S1 --> S2["2 · Contratos e interfaces<br/>qué hace cada pieza y cómo se conectan"]
    S2 --> S3["3 · Parámetros y secuencia<br/>valores con unidad y rango"]
    S3 --> S4["4 · Comportamiento ante errores<br/>muestra perdida, saturación, sintonía"]
    S4 --> S5["5 · Pruebas y vectores<br/>una prueba por criterio de aceptación"]
    S5 --> S6["6 · Cobertura, auditoría<br/>y prueba de consumo"]
    S6 --> S7["7 · Cierre, DEE y firma"]
    S7 --> OUT(["Salida: Build Package<br/>manual de construcción"])
    S2 -. "hace falta una decisión<br/>que no existe" .-> DEV["Devuelta a la etapa<br/>que la causa"]
    S5 -. "falta una prueba" .-> S5
```

**Especificación de las subetapas clave:**

| Subetapa | Qué hace (en criollo) | Qué sale | Cómo se comprueba |
|---|---|---|---|
| **1. Molde** | Crea de antemano todos los huecos que el paquete debe contener, deducidos de la arquitectura y los requisitos | Molde con huecos vacíos | Que cada hueco tenga un origen del que colgar; si un requisito no tiene hueco, se devuelve a la etapa que lo causó |
| **2. Contratos e interfaces** | Escribe por cada pieza: qué entra, qué sale, qué garantiza (y qué no). Por cada conexión: qué dato viaja y con qué estructura. **Con la regla de autosuficiencia:** el contrato registra el valor decidido, no dice "ver la decisión de diseño" | Contratos + interfaces + estructuras de datos versionadas | Que todo esté escrito en el paquete mismo (no remita a otro documento); que las estructuras de datos tengan versión y reglas de compatibilidad |
| **3. Parámetros y secuencia** | Fija cada parámetro con **valor, unidad, rango y origen** —citando la decisión que lo fijó o el límite que lo acota— y el orden de procesamiento (heredado del plan) | Parámetros + secuencia | Que ningún parámetro esté inventado: si su valor no viene de una decisión, un requisito o un límite, **es una decisión nueva y se devuelve** |
| **4. Comportamiento ante errores** | Define qué hace el sistema ante cada fallo típico del dominio (muestra perdida, saturación del receptor, retardo de sintonía): qué detecta, qué hace, a qué estado pasa | Comportamientos de error | Que cada estado obligatorio tenga comportamiento definido y con origen |
| **5. Pruebas** | Convierte cada criterio de aceptación en **una prueba** con sus casos (nominal, error, extremo), sus vectores y la cifra **idéntica** a la del criterio | Pruebas unitarias, de integración y de aceptación | **Igualdad exacta** entre la cifra del criterio y la de su prueba (así no se relaja ni se endurece el criterio al volverlo prueba); cada prueba declara qué la haría fallar |
| **6. Cobertura y auditoría** | Comprueba que nada falta (todo componente con contrato, todo criterio con prueba), audita las pruebas con un **segundo modelo independiente** y mide la consumibilidad con un modelo que solo ve el paquete | Cobertura al 100 % + auditoría | Que ningún hueco quede; que ninguna prueba "pase sin comprobar"; las preguntas del consumidor se cuentan como huecos |
| **7. Cierre y firma** | Arma el manifiesto (lista de archivos con su sello de integridad y las versiones de las que parte), **emite el DEE**, deja visibles los pendientes que viajan al desarrollador, y la persona **firma** | DEE 03 y, tras firmar, el **Build Package** | Todas las comprobaciones verdes; cero decisiones nuevas; cero preguntas abiertas |

---

## 7. El Documento de Entrega de Etapa (DEE)

Esta sección y las dos siguientes son la **definición única** del mecanismo. Los cuatro diseños lo instancian sin repetir esta justificación, igual que ya hacen con la forma compartida P/D/X/C.

### 7.1 Por qué un solo documento

Antes, al cerrar una etapa quedaban varias cosas sueltas: los registros internos de ítems, la baseline con su hash, el informe de la subetapa de cierre, y la lista de candidatos y pendientes. Para decidir, la persona tenía que juntarlas. Eso tiene dos problemas y los dos están medidos: la revisión es el cuello de botella del proceso, y una revisión repartida entre artefactos es exactamente donde la plausibilidad superficial pasa sin que nadie la mire.

La respuesta es una **unidad de revisión acotada**: al cerrar cada etapa, el agente produce **un** documento formal —el **Documento de Entrega de Etapa**, `DEE`— legible de principio a fin por una persona, que ella lee completo para decidir. Un control, un documento.

El DEE **no sustituye** a los artefactos internos: los registros tipados, la baseline con hash y el registro de aplazamientos siguen existiendo y siguen siendo la fuente de verdad del motor. El DEE es la **interfaz de salida** de la etapa hacia la persona, y se genera **desde** esos artefactos, no en paralelo a ellos.

### 7.2 Las seis secciones fijas

El orden es fijo, y las seis secciones son obligatorias. Una sección vacía es un defecto del documento, no un silencio.

| # | Sección | Qué contiene | De dónde sale |
|---|---|---|---|
| **1** | **Resumen de la etapa** | A qué se llegó, en una página. Incluye el **recuento de compuertas** —cuántas en verde, cuántas en rojo y cuáles— para que el primer barrido sea un checklist y no una lectura de prosa; y el **coste de la etapa**: tokens y tiempo totales, su reparto por sub-etapa, y cuántas rondas de ajuste van (§10) | Motor, desde el historial |
| **2** | **Contenido de la etapa** | Todo el contenido, legible, **sin obligar a abrir archivos**. Cada ítem con su identificador, su **procedencia visible** (declarado / derivado / propuesto) y su **cita de origen** | Registro de ítems de la etapa |
| **3** | **Lo que decidió el agente** | Un **índice, no contenido nuevo**: la lista de identificadores que el motor marcó `propuesto`, más los umbrales sin ancla, las clasificaciones dudosas y los descartes con su código. Es una vista filtrada de la sección 2, calculada; **no lleva la justificación del agente** (§10.1) | Calculado desde las marcas del motor |
| **4** | **Lo que queda abierto** | Las preguntas abiertas, los supuestos y los aplazamientos, cada uno con **responsable, criterio de cierre y horquilla** | Registro + registro de aplazamientos |
| **5** | **Resultado del gate** | El veredicto de **cada compuerta dura, con su ID**, en verde o en rojo, y **la evidencia que lo sostiene**: qué se comprobó, sobre qué ítems, con qué resultado. Más los **avisos** | Motor |
| **6** | **Decisión pendiente del humano** | Las preguntas de juicio que ninguna regla responde, y la petición explícita de una de dos respuestas: **APROBAR** o **AJUSTAR** | Plantilla fija de la etapa |

En un DEE de la segunda ronda o posterior se añade, **antes de la sección 1**, un **CHANGELOG** (§9.7).

**Por qué el recuento de compuertas va en la sección 1 y la evidencia en la sección 5.** La revisión eficaz se hace en dos pasadas: primero el checklist contra los criterios, después la lectura profunda de lo que falló y de una muestra. Si la evidencia completa estuviera al principio, la primera pasada costaría lo mismo que la segunda. El recuento arriba y la evidencia abajo es lo que permite las dos pasadas en un solo documento.

### 7.3 La sección de gate calcula y expone; no decide

La sección 5 es la pieza nueva y la más fácil de malinterpretar. **El gate no es un veredicto sobre la etapa: es una tabla de evidencia.** Por cada compuerta dura dice su ID, qué comprobó, sobre qué ítems, qué encontró, y si pasó. Nada más.

Tres consecuencias de forma:

- **Veredicto por criterio, no impresión global.** No existe la línea "la etapa se ve bien". Existe "G01-3: verde · 14 requisitos numéricos comparados contra el límite que citan · ninguno excede".
- **Evidencia, no confianza.** El DEE no muestra puntajes de confianza ni autoevaluaciones del modelo en ningún sitio. Un número que el modelo se pone a sí mismo no es evidencia.
- **El rojo no detiene el documento.** Una compuerta en rojo no impide emitir el DEE: lo que impide es `APROBAR`. El DEE con una compuerta en rojo es información válida y va a la persona igual, con la ruta de reentrada que el motor calculó.

### 7.4 Ningún modelo aprueba su propia salida

Es el punto que no se negocia. **Las compuertas en verde son condición necesaria, no suficiente.** Que las seis u ocho comprobaciones de código pasen no significa que la etapa esté bien: significa que no se detectó ninguno de los defectos que el código sabe detectar. Lo que ninguna compuerta puede decir es si el problema es el correcto, si el requisito es necesario, si la decisión de diseño es acertada o si el contrato dice lo que debía decir.

Por eso:

- el DEE **termina pidiendo** la decisión y **no la contiene**;
- la sección 6 presenta primero las preguntas de juicio de la etapa, con los datos que las apoyan, y solo después pide `APROBAR` o `AJUSTAR`;
- la persona puede responder `AJUSTAR` **con todas las compuertas en verde**, y eso no es una anomalía: es el caso que justifica que exista el ciclo. Mirar el contenido y la evidencia y no quedar convencido ya es el hallazgo.

El riesgo inverso también está declarado y no resuelto: un informe que llega con todo en verde empuja a aprobar. El DEE lo mitiga con la forma —criterios con ID, evidencia por criterio, firma rastreable— pero **ninguno de estos mecanismos está medido en este motor**, y la pregunta de si el revisor humano aporta juicio independiente sigue abierta en todas las etapas.

### 7.5 Qué comprueba el motor sobre el DEE

El DEE es un artefacto, así que tiene sus propias comprobaciones. Son comprobaciones **sobre el documento**, no sobre el contenido de la etapa, y **no aprueban nada**: se limitan a impedir que llegue a la persona un documento incompleto o infiel. Se cuentan entre las comprobaciones de coste casi nulo de la subetapa de cierre y no son compuertas nuevas de la etapa.

| ID | Comprobación | Por qué se gana su sitio |
|---|---|---|
| **D-1** | Las seis secciones presentes y no vacías; todo ítem del registro de la etapa aparece en la sección 2 con procedencia y cita | Un DEE al que le falta contenido traslada a la persona la carga de descubrir qué no está |
| **D-2** | Fidelidad: cada veredicto de la sección 5 coincide con la salida del motor para esa compuerta; el índice de la sección 3 y la lista de la sección 4 coinciden **exactamente** con lo que el motor marcó, sin añadir ni omitir | Es la única comprobación que impide que el documento sea una narración favorable del registro. Con la sección 3 reducida a un índice calculado, la comprobación es una comparación de conjuntos de identificadores |
| **D-3** | En un DEE de ronda n>1: cada entrada del CHANGELOG cita un ítem de cambio del prompt de ajuste, y cada ítem de cambio está atendido —aplicado, rechazado con código, o escalado con su ruta— | Sin ella, un ajuste puede desaparecer entre rondas sin que nadie se entere |
| **D-4** | Versión y hash propios del DEE; hashes de las baselines de contexto; hash de la baseline candidata que presenta; registro de corrida; y el **coste de la sección 1 reconciliado contra el historial** —la suma de los eventos de la etapa tiene que dar la cifra que el documento muestra | Es lo que permite saber qué versión se aprobó y reproducir cómo se generó. La reconciliación del coste impide que la cifra sea una estimación del agente en vez de la suma de los eventos |
| **D-5** | El DEE no contiene veredicto de aprobación, ni confianza ni puntaje autodeclarado del modelo, y termina en la petición de decisión | Es la forma ejecutable de «ningún modelo aprueba su propia salida» |

### 7.6 Versión, hash y registro de corrida

El DEE se versiona como cualquier artefacto del motor: versión semántica y hash. La ronda de ajuste sube la versión (§9.7). El DEE lleva además:

- el **hash de la baseline candidata** que presenta —el contenido consolidado que la aprobación congelaría—;
- los **hashes de las baselines de contexto** aguas arriba sobre las que se construyó, para que se pueda saber contra qué versión se trabajó;
- el **registro de corrida** de lo que redactó el agente: modelo, versión, temperatura, hash del prompt y del paquete de contexto, marca de tiempo, y **tokens y duración** (§10.3);
- el **coste de la etapa** y el **número de ronda**, calculados desde el historial de eventos y mostrados en la sección 1.

**El DEE no es la baseline.** La baseline se congela o se firma **al aprobar**, no al emitir el documento. El DEE presenta la baseline *candidata* con su hash ya calculado; `APROBAR` cambia su estado a congelada; `AJUSTAR` produce una candidata nueva con otro hash. Así el hash que se aprueba es exactamente el que se leyó.

### 7.7 Qué no es el DEE

| No es | Es, o dónde está |
|---|---|
| El historial de eventos | El historial (§10.3) es la traza completa del flujo, con el coste de cada paso. El DEE presenta **el resultado**; el historial, **cómo se llegó**. El DEE toma del historial solo las cifras agregadas de su sección 1 |
| Un informe de subetapa | **Ya no existen.** El DEE es el único documento que el agente redacta para la persona en toda la etapa; las sub-etapas las cierra el motor con sus comprobaciones y dejan su paso en el historial (§10.1) |
| La baseline | La baseline es el registro tipado y congelado. El DEE la presenta |
| Una decisión | Termina pidiéndola. No la toma ni la insinúa |
| Un resumen | La sección 2 es el contenido completo y legible, no un extracto. Un DEE que obligue a abrir archivos para entender un ítem no cumple su función |
| Un artefacto que el agente pueda cerrar | Lo cierra el motor con D-1 a D-5, y lo resuelve la persona con la decisión |

---

## 8. La puerta de aprobación entre etapas

### 8.1 El agente se detiene

Emitido el DEE, **el agente se detiene y espera**. No empieza la etapa siguiente, no adelanta trabajo de ella, no reescribe la etapa que acaba de cerrar. La espera es parte del diseño: el invariante «las reentradas van hacia atrás, nunca hacia adelante» prohíbe adelantar trabajo de una etapa posterior, y sin una parada efectiva ese invariante es una aspiración.

### 8.2 APROBAR

`APROBAR` significa: **la etapa se congela o se firma tal cual y se habilita la siguiente.** Lo que se congela es exactamente la baseline candidata cuyo hash venía en el DEE. La aprobación queda registrada con firma, fecha y la versión del DEE aprobado.

Cada etapa tiene su forma de aprobar, heredada de su conector y no modificada aquí:

| Etapa | Formas de `APROBAR` | Qué autoriza |
|---|---|---|
| **Ctx 00** | Congelar el problema | Trabajo de requisitos. El alcance solo se reabre después por cambio controlado |
| **Ctx 01** | `SEGUIR`, o `SEGUIR CON APLAZAMIENTO` | Solo trabajo de arquitectura. La segunda variante lleva adjunta la lista de aplazamientos y la marca que impide representar como aceptada ninguna capacidad que dependa de uno abierto |
| **Ctx 02** | `SEGUIR` | Solo registro congelado en Ctx 03. Incluye la elección explícita de las decisiones no robustas |
| **Ctx 03** | Firma sobre el manifiesto | La entrega a la construcción, reconociendo las obligaciones abiertas que viajan con el paquete |

`SEGUIR CON APLAZAMIENTO` **no es una aprobación degradada**: es la salida normal de Ctx 01 en un proyecto real, y tratarla como excepción es lo que empuja a cerrar en falso inventando los números que faltan.

### 8.3 AJUSTAR y el prompt de ajuste

`AJUSTAR` significa: **la persona escribe un prompt de ajuste** que enumera los cambios que quiere. Puede escribirlos de dos maneras, y las dos valen:

- como **especificación**: «el umbral del criterio AC-04 es 0,9, no 0,85»; «quita SCP-IN-07 del alcance»;
- como **tópico de mejora**: «la frontera me parece demasiado estrecha»; «esta decisión no me convence»; «faltan afectados».

**No hace falta fundamentación técnica.** Si algo no se entiende o no convence, eso ya es el hallazgo. Un tópico sin especificación es una entrada legítima, y el ciclo está diseñado para procesarlo (§9.4, paso A2).

El prompt de ajuste **no es una conversación: es un artefacto**. Se guarda con su hash, se segmenta en ítems de cambio numerados y citables, y pasa a ser la **base de citación** de todo lo que la persona aportó en esa ronda, igual que el material de entrada lo es en la Etapa 1. Es lo que permite que un valor que la persona declara en un ajuste quede con procedencia `declarado` y cita verificable, en vez de aparecer como un número sin origen (§9.6).

### 8.4 Cómo se corresponde con lo que ya había

`APROBAR` y `AJUSTAR` **no son salidas nuevas**: son el nombre uniforme de las que cada conector ya tenía, más la especificación —que antes no existía— de qué ocurre cuando la respuesta no es aprobar.

| Etapa | Salida que ya existía | Nombre uniforme |
|---|---|---|
| Ctx 00 | Congelar / «no: devolver con brechas» | `APROBAR` / `AJUSTAR` |
| Ctx 01 | `SEGUIR` · `SEGUIR CON APLAZAMIENTO` / `REVISAR` con nota | `APROBAR` (dos variantes) / `AJUSTAR` |
| Ctx 02 | `SEGUIR` / `RESOLVER` con nota | `APROBAR` / `AJUSTAR` |
| Ctx 03 | Firma del manifiesto / «corregir con nota» | `APROBAR` / `AJUSTAR` |

La nota de rechazo sigue siendo lo que era: **una entrada, no un veredicto**. El prompt de ajuste es su forma estructurada.

Y los caminos de retorno entre etapas siguen siendo los que eran. `AJUSTAR` es el ciclo **dentro** de la etapa que se está cerrando; un cambio que toque una etapa anterior ya congelada no es un ajuste, es un retorno R0, R1 o R2, y la skill de ajuste no puede ejecutarlo por su cuenta (§9.5).

---

## 9. El ciclo de ajuste ligero

### 9.1 Por qué no se reejecuta la etapa

Cuando llega un prompt de ajuste, el resultado vigente **ya es una base de trabajo**: pasó sus compuertas, tiene sus citas verificadas y la persona lo leyó entero. Reejecutar la etapa desde cero tiraría todo eso y traería tres costos concretos:

1. **Pérdida de lo que ya estaba bien.** Una segunda corrida completa de la etapa no reproduce la anterior: en una etapa generativa, lo que no se tocaba cambiaría igual, y la persona tendría que volver a revisar lo que ya había aprobado mentalmente.
2. **Pérdida de la trazabilidad del cambio.** Si todo se rehace, no hay forma de decir qué cambió por el ajuste y qué cambió por casualidad. El CHANGELOG sería imposible de escribir con honestidad.
3. **Coste sin ganancia.** La parte caras de la etapa —la elicitación, la verificación de citas contra instantáneas, el trade study— se repetiría para cambiar tres ítems.

Así que el ajuste **toca solo lo afectado**. Lo que no cambia conserva su estado y su cita. Pero —y esto es lo que hace honesto el atajo— **las compuertas se reejecutan completas**, no solo sobre lo que cambió, porque es la única forma de detectar el daño colateral y porque son baratas (§9.4, paso A5).

### 9.2 Una sola skill, y por qué

**El ajuste pasa por una sola skill con pasos internos**, no por un conjunto de skills encadenadas. La skill se llama `adjust-stage` y sus pasos son A1 a A6.

La razón es la misma economía que gobierna el resto del motor —la que redujo los tipos de ítem de ocho a seis en una etapa y de seis a cinco en otra, y la que decidió no hacer subetapa propia al contrato de adquisición del SDR—: **un artefacto de traspaso solo se justifica si alguien lo verifica por separado**. Los seis pasos del ajuste comparten un único estado —el DEE vigente, el prompt de ajuste segmentado y el conjunto de impacto— y ninguno de los traspasos intermedios tiene una comprobación propia que valga una revisión. Partirlos en skills multiplicaría los artefactos intermedios y los registros de corrida sin añadir ninguna comprobación.

Hay dos condiciones que mantienen esa decisión honesta y que, si se rompen, la reabren:

- **El paso A1 es el único con juicio libre.** Segmentar y clasificar un prompt de ajuste escrito en lenguaje natural es la misma clase de tarea que normalizar el material de entrada en la Etapa 1, y allí se decidió que la numeración la hiciera el código y la clasificación el modelo, con verificación de que nada se pierda. Aquí se hace igual. Si la calibración muestra que A1 necesita aislamiento o una familia de modelo distinta, **A1 se separa** y el resto sigue siendo una skill.
- **Los pasos A2, A3 y A5 son enteramente del motor.** Localizar el impacto por el grafo `deriva_de`, clasificar si el cambio cruza una frontera congelada y reejecutar las compuertas son operaciones deterministas. Si alguna necesitara juicio, el reparto estaría mal y la decisión de una sola skill habría que revisarla.

Queda registrado como decisión abierta (`C-DEE-04`).

### 9.3 El contrato de la skill de ajuste

| | |
|---|---|
| **Qué recibe** | El **DEE vigente** con su versión y su hash · el **prompt de ajuste** con su hash · las **baselines de contexto** aguas arriba con sus hashes · el **registro de ítems** de la etapa y su grafo `deriva_de` · el **registro de aplazamientos** · los **catálogos y léxicos** de la etapa con su hash · el registro de corrida |
| **Qué entrega** | El **DEE actualizado**, con versión y hash nuevos y con CHANGELOG · el **registro de cambios** de la ronda: cada ítem de cambio del prompt con su tipo, su radio de impacto, su disposición y su cita · el **registro de ítems actualizado** de la etapa, con las procedencias reasignadas · el **resultado de todas las compuertas duras** reejecutadas completas · las **líneas del historial de eventos** de la ronda, con sus tokens y su duración (§10.3) · y el **DEE anterior retenido** como versión rechazada (§10.5) |
| **Qué la obliga a escalar** | Que el conjunto de impacto alcance **cualquier ítem con estado congelado de una baseline aguas arriba**; que el cambio exija una **decisión que la etapa no puede tomar**; que el cambio **relaje un requisito sembrado**; que el cambio pida **información que la persona no dio y el agente no puede derivar**. En todos esos casos la skill **no aplica el cambio**: lo registra, lo clasifica con su ruta y lo presenta (§9.5) |
| **Qué no puede hacer nunca** | Aprobar. Escribir sobre una baseline congelada. Crear un aplazamiento en la subetapa de cierre. Cambiar una compuerta para que el ajuste pase. Adelantar trabajo de una etapa posterior |

La última fila merece una línea. **Cuando una comprobación falla, se corrige el registro, nunca la regla.** El ciclo de ajuste es el sitio donde esa tentación es máxima, porque la persona acaba de pedir un cambio y la compuerta se interpone. La regla no se toca: si la compuerta estorba y tiene razón, el cambio se escala; si estorba y no tiene razón, eso es un defecto del diseño de la etapa y se registra como tal, no se parchea en la ronda.

### 9.4 Los seis pasos

```mermaid
flowchart TD
    IN(["DEE vigente v_n + prompt de ajuste<br/>+ baselines de contexto"]) --> A1
    A1["<b>A1 · Admisión del ajuste</b><br/>segmenta el prompt en ítems de cambio<br/>cada uno con tipo y radio de impacto"]
    A1 --> A2["<b>A2 · Localización del impacto</b><br/>mapea cada cambio a su subetapa y sus ítems<br/>por el grafo deriva_de → conjunto de impacto"]
    A2 --> A3{"<b>A3 · Clasificación</b><br/>¿toca una baseline<br/>congelada aguas arriba?"}
    A3 -- "sí" --> ESC(["<b>ESCALA</b><br/>no es ajuste: es R0, R1 o R2<br/>la skill lo registra y lo presenta"])
    A3 -- "no: ajuste local" --> A4["<b>A4 · Implementación</b><br/>aplica los cambios en la subetapa de reentrada<br/>y reasigna la procedencia"]
    A4 --> A5["<b>A5 · Reverificación</b><br/>compuertas del conjunto de impacto<br/>+ TODAS las compuertas duras completas"]
    A5 -- "rojo" --> A4
    A5 --> A6["<b>A6 · Re-presentación</b><br/>regenera el DEE con CHANGELOG al inicio<br/>sube versión y hash"]
    ESC --> A6
    A6 --> OUT(["DEE v_n+1 → vuelve a la puerta<br/>APROBAR o AJUSTAR"])
```

**A1 · Admisión del ajuste.** El prompt se guarda con su hash y se segmenta en **ítems de cambio discretos y numerados**. El código numera —igual que numera las declaraciones del material de entrada en 00.1, y por la misma razón: la numeración es el ancla de toda cita posterior—; el modelo propone para cada ítem dos clasificaciones:

| Clasificación | Valores |
|---|---|
| **Tipo de cambio** | corrección de contenido · cambio de umbral o de alcance · adición · reclasificación · descarte |
| **Radio de impacto** | un ítem · una subetapa · varias subetapas de la etapa · cruza la frontera de la etapa |

Más una marca de **forma**: `especificado` (el prompt dice qué poner) o `tópico` (el prompt dice que algo no convence). La condición de salida del paso es la misma que la de 00.1: **cobertura del prompt al 100 %**, cada ítem de cambio clasificado o descartado con código. Un ajuste no se puede perder en silencio.

**A2 · Localización del impacto.** El motor mapea cada ítem de cambio a su **subetapa de reentrada** y a los **ítems afectados**, y recorre el grafo `deriva_de` hacia abajo para calcular el **conjunto de impacto**: todo lo que depende de un ítem que cambia. Solo se toca lo que está en ese conjunto.

Un ítem de cambio marcado `tópico` se localiza al conjunto más pequeño de ítems que nombra. Si el conjunto queda **vacío** o abarca **la etapa entera**, la skill **no adivina**: registra el ítem como «no localizable», aplica el resto de la ronda, y la sección 6 del DEE nuevo pide una aclaración concreta sobre ese punto. Es la misma regla que gobierna la elicitación en la Etapa 1: nada se inventa; o hay fuente, o hay supuesto declarado, o hay pregunta.

**A3 · Clasificación de reejecución.** Dos caminos y solo dos:

- **Ajuste local** — el conjunto de impacto queda **dentro de la etapa** y no alcanza ningún ítem congelado aguas arriba. Se aplica directo.
- **Escalamiento** — el conjunto de impacto alcanza una baseline congelada aguas arriba. **No es un reajuste**: es un cambio R0, R1 o R2 y se enruta por su camino de retorno. **La skill no puede saltarse esa frontera** (§9.5).

Una ronda puede tener de las dos clases a la vez: lo local se aplica, lo que escala se registra y se presenta. No se bloquea la ronda entera por un ítem que escala.

**A4 · Implementación.** Se aplican los cambios **en la subetapa de reentrada que les corresponde**, no en la subetapa de cierre. Esto importa: hay reglas que viven en las subetapas de contenido —que un aplazamiento no puede nacer en el cierre, que un límite no puede tener procedencia propuesta, que un criterio de comparación tiene que derivar de un requisito— y aplicar un cambio directamente en el cierre las esquivaría. La procedencia se reasigna según §9.6.

**A5 · Reverificación.** Dos pasadas, y las dos son obligatorias:

1. las compuertas **del conjunto de impacto**, para cerrar el ciclo de corrección sobre lo que se tocó;
2. al consolidar, **todas las compuertas duras completas**, exactamente igual que en el cierre normal de la etapa.

La segunda pasada es la que atrapa el **daño colateral**: un ajuste que cambia un límite puede volver infactible un requisito que ya había pasado; uno que cambia un ganador de trade study puede dejar un requisito sin componente; uno que cambia un parámetro puede dejar una prueba con un umbral que ya no coincide. Recalcular solo por el conjunto de impacto dejaría pasar justo eso, y las compuertas son baratas.

**A6 · Re-presentación.** Se regenera el DEE completo —las seis secciones, no un parche— con el CHANGELOG al inicio (§9.7), y se sube la versión y el hash. El DEE nuevo vuelve a la puerta de aprobación.

### 9.5 La frontera que la skill no puede cruzar

Es el límite que hace que el ciclo de ajuste no se convierta en una puerta trasera al control de cambios. Un ajuste que invalidaría una baseline congelada aguas arriba **no es un ajuste**.

```mermaid
flowchart LR
    AJ["Ítem de cambio"] --> Q{"¿El conjunto de impacto<br/>alcanza un ítem congelado<br/>aguas arriba?"}
    Q -- "no" --> L(["Ajuste local<br/>se aplica en su subetapa"])
    Q -- "sí: alcance, objetivos,<br/>interesados o frontera" --> R0(["R0 · Ctx 00<br/>exige autorización humana<br/>y marca obsoleto lo de abajo"])
    Q -- "sí: requisito, límite<br/>o criterio de aceptación" --> R1(["R1 · Ctx 01"])
    Q -- "sí: decisión de diseño,<br/>componente o plan" --> R2(["R2 · Ctx 02"])
```

Cómo se comporta la skill cuando detecta el cruce:

1. **No aplica el cambio.** Ni una versión parcial, ni una aproximación «dentro de lo que sí puede tocar». Una aproximación es peor que no hacer nada, porque deja el registro diciendo que el ajuste se atendió.
2. **Lo registra como defecto con su esquema completo:** la clase (R0, R1 o R2), el identificador del ítem afectado, el criterio o el invariante que lo impide, y la evidencia —el ítem de cambio del prompt y el ítem congelado que alcanza—. Añade la capa de origen: si el cambio nace del contexto, de lo generado o del criterio.
3. **Lo presenta en el DEE nuevo**, en la sección 4 como pendiente y en el CHANGELOG como «escalado, no aplicado», con la ruta propuesta.
4. **La ruta la confirma la persona**, no el motor ni el modelo. El motor emite el candidato con su cita; la persona decide si se abre el retorno.
5. **El retorno entra por la subetapa de admisión** de la etapa destino —00.1, 01.1, 02.1 o 03.1—, con el defecto como entrada adicional, para que se reejecuten la verificación de integridad, la siembra y la instanciación del catálogo o del molde, y el conjunto de impacto se recalcule sobre la versión vigente.
6. **R0 es siempre control de cambios.** Reabrir el alcance exige autorización humana explícita, crea una versión mayor y marca como obsoleto todo lo de aguas abajo.

### 9.6 La procedencia de lo que trae el prompt de ajuste

El prompt de ajuste es una fuente citable, y eso basta para resolver la procedencia sin inventar un cuarto valor:

| Lo que ocurre | Procedencia | Cita |
|---|---|---|
| La persona **da el valor** en el prompt de ajuste | `declarado` | El ítem de cambio del prompt, verificable literal contra su copia con hash |
| El agente **lo calcula** a partir de material citado, sin elegir nada | `derivado` | El material de origen, más de qué operación sale |
| El agente **lo elige** porque nada lo determinaba | `propuesto` | Ninguna. Queda **marcado**, y su identificador aparece en el índice de la sección 3 del DEE exigiendo aprobación explícita. No lleva justificación escrita (§10.1) |

**Un valor que la persona declara no puede saltarse la regla de la etapa.** Es la parte que más fácil se pierde de vista: que la persona lo haya escrito no lo hace admisible en cualquier casilla. Si una etapa exige que cierto tipo de ítem tenga su valor en la instantánea de una fuente, o en una decisión de diseño registrada, un valor declarado en el prompt de ajuste no cumple ese requisito por el solo hecho de venir de la persona; cumple el de procedencia, no el de la casilla. Lo que pasa entonces es un escalamiento, y cada diseño dice cuál (§9.5 y la sección de instanciación de cada etapa).

Y la regla de reescritura sigue aplicando sin cambios: **un valor, una unidad o un operador que no aparece en la cita no es `declarado`.** Vale para el prompt de ajuste igual que para el material de entrada.

### 9.7 El CHANGELOG y el versionado de rondas

El DEE de la ronda n>1 empieza con un **CHANGELOG** antes de la sección 1. Contiene, por cada ítem de cambio del prompt de ajuste:

| Campo | Contenido |
|---|---|
| **Qué cambió** | Los identificadores de los ítems afectados, con su valor antes y después |
| **Por qué** | La cita al ítem de cambio del prompt de ajuste que lo pidió |
| **Disposición** | Aplicado · rechazado con código y razón · escalado con su ruta · no localizable, con la aclaración que se pide |
| **Qué se reevaluó** | Qué compuertas se reejecutaron y con qué resultado, distinguiendo las del conjunto de impacto de la pasada completa |
| **Daño colateral** | Los ítems que cambiaron de veredicto **sin** haber sido nombrados en el prompt. Es la línea más informativa del CHANGELOG y por eso va aparte |
| **Coste de la ronda** | Tokens y tiempo consumidos entre la llegada del prompt de ajuste y la emisión de este DEE, calculados desde el historial (§10.4) |

Y en cabecera: la versión y el hash del DEE anterior, los del nuevo, y el hash del prompt de ajuste de la ronda.

**El ciclo puede repetirse varias rondas, y cada ronda produce un DEE nuevo versionado.** La cadena de versiones con sus CHANGELOG es el registro de cómo se llegó a lo que se aprobó, y es lo que permite ver si una ronda deshizo lo que hizo la anterior.

### 9.8 Cuándo parar de ajustar

No hay un número fijo de rondas, y esa ausencia es deliberada: un presupuesto de rondas fijo está empíricamente invalidado —en la medición disponible, cinco rondas fijas degradaron la validez de 0,700 a 0,116—. La regla es de **ganancia marginal**: se itera mientras cada ronda mejore algo observable, y se conserva la mejor versión.

**Y ahora la ganancia marginal es medible, no una impresión.** El historial de eventos da, por ronda, el coste en tokens y tiempo; el recuento de compuertas da la mejora. Una ronda que cuesta lo mismo que la anterior y no mueve ninguna compuerta ni cierra ningún `propuesto` es una ronda que no ganó nada, y eso se ve en dos cifras en vez de deducirse.

Tres señales obligan a parar y escalar en vez de seguir ajustando:

- **Oscilación** — un cambio aplicado en una ronda se deshace en otra, o aparece un defecto sobre ítems que nadie tocó.
- **Regresión** — el recuento de compuertas empeora respecto de la mejor versión.
- **Relajación** — el ajuste consigue el verde bajando una exigencia. Un umbral que se debilita tras un fallo se marca como relajación y exige decisión humana explícita; lo aceptado tras revisión pesa menos que lo que se sostuvo a la primera.

### 9.9 Decisiones abiertas del mecanismo

| ID | Decisión | Dónde incide |
|---|---|---|
| `C-DEE-01` | El tope de tamaño del DEE, y cómo se respeta la unidad de revisión acotada en Ctx 03, cuya sección 2 presenta un paquete entero. Propuesto: tabla de inventario con procedencia y cita en la sección 2, y la prosa de contratos y pruebas en anexos del mismo documento | §7.2, instanciación en Ctx 03 |
| `C-DEE-02` | Si un ítem de cambio marcado `tópico` y no localizable detiene la ronda o se aplica el resto y se pide aclaración. Este documento adopta lo segundo | §9.4, paso A2 |
| `C-DEE-03` | Conjuntos cerrados de códigos del ciclo: tipo de cambio, radio de impacto, rechazo de ítem de cambio y disposición del CHANGELOG | §9.4, §9.7 |
| `C-DEE-04` | Si el paso A1 se separa en una skill propia con aislamiento y familia de modelo distinta. Este documento mantiene una sola skill y declara la condición que reabriría la decisión | §9.2 |
| `C-DEE-05` | Si la persona puede aprobar con una compuerta dura en rojo, y con qué registro. Propaga las decisiones abiertas equivalentes de las cuatro etapas | §7.3, §8.2 |
| `C-DEE-06` | **Resuelta en §10.3:** la telemetría de la ronda es el historial de eventos, y sus cifras se calculan en vez de almacenarse. Lo que queda abierto es si se añade algún evento más al vocabulario cerrado | §10.3 |
| `C-DEE-07` | Si el DEE se genera con varias corridas del agente y se reporta el perfil de variación, como el resto de las salidas que alimentan un control, o si al ser una presentación de registros ya fijados basta una. Con el coste ahora medido, la pregunta tiene un precio visible | §7.6, §10.4 |
| `C-DEE-08` | Cómo se calibra el mecanismo: sembrar un defecto en un DEE correcto y medir si el revisor lo detecta; sembrar un ajuste que cruza la frontera y comprobar que la skill escala en vez de aplicar. **Ninguna de las dos está medida** | §7.4, §9.5 |
| `C-DEE-09` | La retención de las versiones rechazadas: íntegras mientras el proyecto viva, o podadas tras N rondas conservando el CHANGELOG. Propuesto: íntegras, y nunca podar las de una etapa congelada | §10.5 |
| `C-DEE-10` | Si sobreviven al recorte las dos piezas de prosa que quedaron —el `rationale` de cada decisión de diseño y la razón escrita de cada descarte— o si también se reducen a su código. Hoy se conservan porque una comprobación las consume; si eso cambia, el criterio de §10.1 las dejaría fuera | §10.1 |
| `C-DEE-11` | Si la desaparición de los informes de sub-etapa necesita un contrapeso: por ejemplo, que el historial avise cuando una misma sub-etapa acumula N intentos del ciclo de error, que es la señal de que ahí hacía falta un lector | §10.7 |

---

## 10. Los registros que deja el agente

Esta sección es, como las tres anteriores, la **definición única**. Los cuatro diseños la instancian; `Diseno_Entorno_Ejecucion.md` le da forma ejecutable —esquemas de archivo, retención y comandos—.

### 10.1 La regla del recorte

El motor acumulaba registros de dos naturalezas distintas y los trataba igual. Separarlas es lo que permite recortar sin perder nada que importe:

> **Se conserva lo que una compuerta consume o lo que la persona mira al decidir. Se elimina la prosa que solo explicaba.**

La persona revisa **la eficacia del resultado** y de ahí saca sus sugerencias de corrección; el porqué de una decisión del agente no entra en ese juicio. De modo que el porqué deja de escribirse.

| Se conserva | Por qué |
|---|---|
| La **marca de procedencia** —`declarado`, `derivado`, `propuesto`— | No es una explicación: es el dato que varias compuertas calculan. En Ctx 03, «cero ítems `propuesto`» **es** una compuerta |
| La **cita** y el campo `deriva_de` | Es la verificación literal, que es N0 en todo el motor, y el grafo de trazabilidad se calcula de ahí |
| El **registro de aplazamientos** | Existe por una razón mecánica, no narrativa: el estado de un aplazamiento no puede vivir en la baseline sin romper su hash |
| Las **baselines, instantáneas y catálogos con hash** | Son el contrato y la base de citación. Sin ellos no hay nada que verificar |
| El **rationale** de cada decisión de diseño y la **razón** de cada descarte | Son las dos piezas de prosa que sobreviven, y sobreviven porque una comprobación las consume: el rationale debe citar filas de evidencia que existen, y el descarte, un código de un conjunto cerrado. Si eso dejara de ser así, el criterio de arriba las dejaría fuera (`C-DEE-10`) |

| Se elimina | Qué se pierde |
|---|---|
| El campo de **justificación en prosa** de todo ítem `propuesto` | Se pierde el porqué de un número elegido. Para aprobar basta la marca; para auditar meses después, no. Declarado en §10.7 |
| Los **informes de sub-etapa** —seis por etapa— y sus **revisiones ligeras** | Se pierden seis puntos de lectura humana por etapa. Es el recorte más grande y el más consecuente; §10.7 dice qué riesgo deja |
| La **telemetría separada** | No se pierde nada: queda absorbida por el historial de eventos, que la contiene con menos piezas |

**Lo que no cambia.** La forma compartida P/D/X/C, los cinco invariantes, las compuertas duras de cada etapa, la procedencia de tres valores y el principio de que el agente propone, el código comprueba y la persona decide. El recorte es de registros, no de mecanismos.

**Una consecuencia de forma que conviene nombrar:** al desaparecer los informes de sub-etapa, **el DEE es el único documento que el agente redacta para una persona en toda la etapa**. Las sub-etapas las sigue cerrando el motor con sus comprobaciones —el tercer invariante no cambia: el agente no cierra ninguna—, pero ya no se detienen a esperar a nadie. El ciclo de corrección de errores dentro de una sub-etapa sigue existiendo y sigue siendo del motor.

### 10.2 Tres registros, dos artefactos

Lo que hay que guardar son tres cosas. No hacen falta tres archivos:

| Lo que se guarda | Dónde vive |
|---|---|
| **Tokens y tiempo** por etapa y por sub-etapa | Son **campos de cada evento** del historial. Los agregados se **calculan**, no se almacenan |
| **El historial del flujo**: qué entregó el agente, qué etapas cerró, dónde se aprobó y dónde se ajustó, cuántas veces | El **historial de eventos** |
| **Las versiones rechazadas** del resultado de cada etapa | La **cadena de DEE retenidos**: el DEE que una ronda deja atrás **es** la versión rechazada |

Dos artefactos, por la misma economía que rige el resto del motor: un registro aparte solo se justifica si alguien lo consulta por separado. Un archivo de costes separado del historial sería la misma información con dos sitios donde desincronizarse, y una carpeta de «versiones rechazadas» sería una copia de documentos que ya existen con su versión y su hash.

### 10.3 El historial de eventos

Un archivo por proyecto, **append-only**, una línea por evento. Nada se reescribe y nada se borra: es la única forma de que el historial sea evidencia y no un resumen.

**Vocabulario cerrado de eventos.** Cerrado, como todos los conjuntos de códigos del motor: un evento que no está en la lista no se registra, y añadir uno es una decisión del proyecto.

| Evento | Cuándo se emite | Qué referencia |
|---|---|---|
| `ETAPA_INICIO` | Al admitir la entrada de la etapa | Etapa · hashes de las baselines de contexto |
| `SUBETAPA_INICIO` / `SUBETAPA_FIN` | Al entrar y salir de cada sub-etapa | Sub-etapa |
| `LLAMADA_MODELO` | Una por invocación de un modelo | Rol · modelo · familia · semilla · hash del paquete de contexto |
| `COMPUERTA` | Una por compuerta evaluada | ID de la compuerta · veredicto |
| `CICLO_ERROR` | Cuando el motor devuelve el registro para corregirlo | Sub-etapa · número de intento |
| `DEE_EMITIDO` | Al cerrar la etapa o una ronda | Versión y hash del DEE |
| `DECISION_HUMANA` | En la puerta de aprobación | `APROBAR` · `APROBAR_CON_APLAZAMIENTO` · `AJUSTAR` |
| `AJUSTE_RECIBIDO` | Al llegar un prompt de ajuste | Hash del prompt · número de ítems de cambio |
| `AJUSTE_ESCALADO` | Cuando la skill no puede aplicar un cambio | Clase R0/R1/R2 · ítem afectado |
| `RETORNO_RECIBIDO` | Cuando entra un defecto de aguas abajo | Clase R0–R3 · ítem afectado |
| `ETAPA_CONGELADA` | Tras `APROBAR` | Versión y hash de la baseline |

**Campos de toda línea**, los mismos para cualquier evento: marca de tiempo, evento, etapa, sub-etapa, ronda, tokens de entrada, tokens de salida, duración, y la referencia que la tabla pide. **Ninguna línea lleva prosa.** Un evento que necesitara una frase para entenderse está mal tipado, y la frase sería justo lo que esta sección quita.

Nótese que el registro de corrida —modelo, versión, temperatura, hashes, marca de tiempo— no es un artefacto aparte: es el evento `LLAMADA_MODELO`, con los tokens y la duración añadidos. Esa fusión es la que convierte una exigencia enunciada en todas las etapas en un solo archivo.

### 10.4 Lo que se calcula desde el historial

Nada de esto se almacena. Es el mismo patrón que el grafo de trazabilidad, el plan de implementación, la secuencia de procesamiento y la marca «no aceptable hasta el cierre»: **lo que se deduce de la estructura lo calcula el motor.**

| Pregunta | Cómo se calcula |
|---|---|
| Tokens y tiempo de una **sub-etapa** | Suma de los eventos con esa sub-etapa |
| Tokens y tiempo de una **etapa** | Suma de los eventos de la etapa, incluidas todas sus rondas |
| **Cuántos feedbacks** hubo por etapa | Conteo de `DECISION_HUMANA` con valor `AJUSTAR` |
| En qué etapas se **aprobó directo** | Etapas con exactamente un `DEE_EMITIDO` y un `DECISION_HUMANA` de aprobación |
| Coste de **una ronda de ajuste** | Suma entre un `AJUSTE_RECIBIDO` y el `DEE_EMITIDO` siguiente |
| **Dónde se está gastando** el presupuesto | Tokens agrupados por rol en los eventos `LLAMADA_MODELO` |
| Qué sub-etapa es **la más cara** | El mismo agregado, ordenado |
| Cuántos **intentos** del ciclo de error acumuló una sub-etapa | Conteo de `CICLO_ERROR` por sub-etapa |
| La **tasa de escalamiento** de los ajustes | `AJUSTE_ESCALADO` sobre ítems de cambio recibidos |

**El agregado por rol es el que vale el ejercicio.** El gasto de este motor no está en la prosa que acabamos de quitar: está en las n corridas de cada salida de gate, en la sonda ciega de otra familia que corre en cada etapa, en la auditoría del segundo par, en la prueba de consumo y en la reejecución completa de compuertas en cada ronda. Hasta ahora esos cinco se decidían por criterio; con los tokens agrupados por rol se pueden decidir con la cifra delante. El recorte de registros hace el proceso más barato en lectura humana; **esta tabla es la que puede hacerlo más barato en tokens.**

### 10.5 Las versiones rechazadas

Cada vez que la persona responde `AJUSTAR`, el DEE vigente queda atrás con su versión y su hash. **Ese DEE es la versión rechazada**, y se retiene íntegro.

No hace falta un artefacto aparte, y es importante ver por qué: la sección 2 del DEE contiene el contenido completo de la etapa, legible sin abrir archivos. Retener el DEE superado **es** retener el resultado rechazado. Lo que se guarda por etapa es, entonces:

- la **cadena** `DEE v0.1 … v0.n`, íntegra;
- el **prompt de ajuste** de cada ronda, con su hash;
- el **CHANGELOG** de cada versión, que ya vive dentro del DEE correspondiente.

Con esas tres cosas se reconstruye, sin una línea de prosa del agente, qué se rechazó, qué se pidió y qué cambió. La retención concreta queda abierta (`C-DEE-09`), con la propuesta de conservarlas íntegras mientras el proyecto viva y de no podar nunca las de una etapa ya congelada.

### 10.6 Qué puede ver la persona, y de dónde sale

| Lo que pregunta | De dónde sale |
|---|---|
| «¿Cuánto costó la etapa 2?» | Sección 1 del DEE, calculada del historial |
| «¿Cuántas veces rechacé esta etapa?» | Conteo de `AJUSTAR` en el historial, también en la sección 1 |
| «¿Qué cambió desde la versión que rechacé?» | CHANGELOG del DEE vigente |
| «¿Qué le propuso el agente sin respaldo?» | Índice de la sección 3 del DEE: identificadores, sin explicación |
| «¿Qué quedó abierto?» | Sección 4 del DEE |
| «¿Pasaron las comprobaciones, y con qué evidencia?» | Sección 5 del DEE |
| «¿En qué se está gastando el presupuesto?» | Agregado por rol del historial |

### 10.7 Lo que ya no existe, y el riesgo que deja

Declararlo es parte del diseño.

**Seis puntos de lectura humana menos por etapa.** Antes, un error del agente en una sub-etapa de contenido lo veía una persona en la revisión ligera de esa sub-etapa. Ahora nadie lo ve hasta el DEE del cierre. Lo que sigue en pie es el motor: las comprobaciones de cada sub-etapa siguen corriendo, el ciclo de corrección sigue devolviendo el registro, y la reverificación completa al consolidar sigue atrapando el daño colateral. Lo que se pierde es el juicio humano temprano, y con él la posibilidad de cortar una deriva en 01.3 antes de que llegue a 01.5.

El contrapeso disponible es el propio historial: **si una etapa vuelve del gate con rondas repetidas que tocan siempre la misma sub-etapa, eso es la medida de que ahí hacía falta un lector.** Antes esa señal no se recogía; ahora se calcula. Si convertirla en un aviso automático merece la pena queda abierto (`C-DEE-11`).

**Un `propuesto` queda marcado pero no explicado.** Para aprobar o ajustar basta, porque la decisión se toma sobre el resultado. Para reconstruir meses después por qué un umbral quedó en una cifra y no en otra, no basta, y el historial no lo suple: registra que hubo una llamada, no qué se razonó en ella.

**El historial mide; no juzga.** Un consumo alto en una sub-etapa no es un defecto y no bloquea nada. Ninguna compuerta se calcula sobre tokens ni sobre tiempo, y añadir una sería meter por la puerta de atrás una capa de decisión automática que este documento evita en todas partes.

---

## 11. Cómo se protege la calidad del resultado

Sin jerga, los mecanismos son seis:

| Mecanismo | Qué evita |
|---|---|
| **Todo con origen citado** | Que se cuele una cifra o una afirmación inventada |
| **Búsqueda activa de huecos** (cobertura + revisión independiente) | Que algo importante no se haya escrito |
| **Comprobación por código** de lo mecánico | Que una opinión disfrazada de regla "apruebe" un error |
| **Un solo documento de entrega por etapa, con la evidencia dentro** | Que la revisión se reparta entre artefactos y nadie mire el conjunto |
| **Controles humanos en 4 puntos + excepciones** | Que nadie —ni el modelo— apruebe su propia salida |
| **Devoluciones a la etapa que causó el defecto** | Que se corrija el síntoma y quede la raíz |

**Y uno que se quitó, dicho sin adornos.** Hasta la versión anterior había un séptimo: seis revisiones ligeras por etapa, una por sub-etapa. Ya no están (§10.1). Lo que protegía —que un error se viera temprano, antes de propagarse— ahora lo cubre solo el motor, y el juicio humano toca el trabajo una vez por etapa en vez de siete. Es un cambio de garantía, no una simplificación neutra, y §10.7 dice qué riesgo deja y cuál es el contrapeso.

Y el criterio final, que resume todo: **si el desarrollador necesita preguntar "¿y esto qué significa?" o "¿esto lo decido yo?", el proceso falló** — esa pregunta es un hueco que tendría que haberse cerrado en alguna de las cuatro etapas.

---

## 12. Qué queremos que verifiques

Este documento existe para tu revisión. Concretamente, ¿qué te pedimos mirar y decidir?

### Checklist de revisión

- [ ] **El resultado esperado está bien definido.** ¿El Build Package como "manual de construcción sin decisiones abiertas" es lo que quieres, o quieres más (por ejemplo, código esqueleto) o menos?
- [ ] **La frontera entre etapas tiene sentido.** ¿Problema → requisitos → diseño → contrato es la partición correcta, o moverías algo de etapa?
- [ ] **Los cuatro controles humanos están en el lugar correcto.** ¿Falta algún punto de decisión tuyo? ¿Sobra alguno que te haga perder tiempo?
- [ ] **El Documento de Entrega de Etapa es lo que necesitas para decidir.** ¿Sus seis secciones te alcanzan, o sobra o falta alguna? ¿El contenido completo en la sección 2 es legible, o preferirías un resumen con enlaces?
- [ ] **La evidencia del gate dentro del mismo documento** te sirve, o preferirías el veredicto solo y la evidencia aparte.
- [ ] **Dos respuestas —APROBAR o AJUSTAR— son suficientes**, o quieres una tercera (por ejemplo, "aprobar con observaciones que no bloquean").
- [ ] **El ciclo de ajuste ligero** —tocar solo lo afectado y reejecutar todas las compuertas— es como quieres que se procesen tus observaciones, o prefieres que la etapa se rehaga entera.
- [ ] **La frontera de escalamiento** —que un ajuste que toque una etapa ya congelada no se aplique, sino que se escale y lo autorices tú— te parece bien puesta, o demasiado rígida.
- [ ] **La regla de "nada de soluciones en la Etapa 1"** te parece acertada, o prefieres que las soluciones propuestas pesen desde el inicio.
- [ ] **El mecanismo de pendientes acordados** (avanzar con cosas abiertas, pero con responsable, criterio de cierre y rango) es aceptable, o quieres que todo esté cerrado antes de pasar de etapa.
- [ ] **La comparación de alternativas** con filtro eliminatorio + orden ponderado + prueba de robustez refleja cómo quieres que se decida el diseño.
- [ ] **Las devoluciones a la etapa que causó el defecto** (y no a la última) coinciden con cómo quieres manejar los problemas que aparezcan al construir.
- [ ] **Los tres registros te alcanzan.** Tokens y tiempo por etapa y sub-etapa, el historial del flujo, y las versiones rechazadas: ¿falta algo que vayas a querer mirar, o sobra algo de eso?
- [ ] **Quitar las seis revisiones ligeras por etapa** es el recorte correcto, o quieres recuperar alguna —por ejemplo, una sola mirada intermedia en la sub-etapa más cara de cada etapa.
- [ ] **Perder el porqué de un `propuesto`** te parece aceptable, sabiendo que dentro de unos meses la marca dirá que el agente eligió ese número pero no por qué.
- [ ] **Con el coste medido por rol**, ¿quieres revisar los cinco mecanismos caros —n corridas, sonda ciega, auditoría del segundo par, prueba de consumo, reejecución completa de compuertas— cuando tengas las primeras cifras?
- [ ] **Algo te huele a sobre-ingeniería** —¿qué recortarías sin perder garantías?— o **a hueco** —¿qué falta?

### Cómo proponer cambios

Cualquier observación es válida —de estructura, de orden, de exigencia, de lo que sobra o falta—. Se registra como decisión del proyecto y, si cambia la estructura, se refleja en los documentos técnicos (`Diseno_Ctx00–03` y el plan general) vía el ciclo de planificación. **No hace falta fundamentación técnica:** si algo no se entiende o no te convence, eso ya es el hallazgo.

Sobre este documento, además, tus observaciones entran por el mismo mecanismo que define: si estás revisando el DEE de una etapa, basta escribir el prompt de ajuste.

---

## Para profundizar (documentos técnicos)

| Tema | Documento |
|---|---|
| Metodología de referencia completa | `zz_Workflow.md` |
| Restricciones de diseño del motor y niveles de rigor | `restricciones-motor-ctx00-ctx03.md`, `Restricciones_pipeline.md` |
| Diseño interno de cada etapa | `Diseno_Ctx00…03` |
| Instanciación del DEE, del ciclo de ajuste y de los registros por etapa | `Diseno_Ctx00` §8 · `Diseno_Ctx01` §10 · `Diseno_Ctx02` §10 · `Diseno_Ctx03` §11 |
| Forma ejecutable de los registros: esquemas, retención, comandos | `Diseno_Entorno_Ejecucion.md` |
| Coherencia entre etapas y correcciones | `Coherencia_Ctx00_Ctx01_Ctx02.md` |
| Plan de trabajo y avance | `../03_metodologia-trabajo/planificacion/plan_general.md`, `../03_metodologia-trabajo/avance/status.md` |
