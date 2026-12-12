# -*- coding: utf-8 -*-
"""
parse_caces.py - SCRIPT TEMPORAL (JLDynamics - Simulador ENF)

Extrae el banco CACES de Enfermeria (PDF) a portafolio/paginas_web/simulador/preguntas.json

Uso (PowerShell, desde la raiz del repo):
    python parse_caces.py              # genera preguntas.json
    python parse_caces.py --validar    # valida el JSON generado y reporta anomalias
    python parse_caces.py --auditoria  # genera tools/auditoria_claves.md (30 preguntas, semilla fija)

Requisitos: Python 3.9+ y pypdf. Reproducible: mismo PDF -> mismo JSON.
Se borra cuando el usuario valide el JSON (ver contexto.md).
"""
import json
import random
import re
import sys
from collections import Counter
from pathlib import Path

RAIZ = Path(__file__).resolve().parent
PDF = RAIZ / "portafolio" / "paginas_web" / "BANCO DE PREGUNTAS ENFERMERIA CACES (1) 2023.pdf"
SALIDA = RAIZ / "portafolio" / "paginas_web" / "simulador" / "preguntas.json"
AUDITORIA = RAIZ / "tools" / "auditoria_claves.md"

TOTAL_ESPERADO = 1200
JUSTIFICACION = "Sin justificación disponible en el banco."
SEMILLA_AUDITORIA = 2023
CAMPOS = ["id", "pagina", "enunciado", "items", "opciones", "tipo", "respuesta_correcta",
          "clave_estado", "justificacion", "negativa", "requiere_imagen", "revision"]
TIPOS = {"simple", "combinacion", "relacion", "completar", "orden"}

# ------------------------------------------------------------------ patrones
RE_RUIDO_1 = re.compile(r"^Este documento se encuentra sujeto")
RE_RUIDO_2 = re.compile(r"^consentimiento informado\.?$", re.I)
RE_FIN_CONFIDENCIALIDAD = re.compile(r"2023\)\.[\"\u201d]?\s*$")
RE_HUERFANA = re.compile(r"^([0-9]{1,2}|[a-hA-H])\.$")   # "1." "a." solos en su linea
RE_VINETA = re.compile(r"^- ")
TOK = r"(?:[0-9]{1,2}[a-h]{0,6}|[a-hA-H])"
RE_COMBINACION = re.compile(rf"^{TOK}(?:\s*(?:,|y|-)\s*{TOK})+\.?$")
RE_RELACION_OPC = re.compile(r"^[0-9][a-h]{1,6}(?:\s*,\s*[0-9][a-h]{1,6})+\.?$")
RE_NEGATIVA = re.compile(r"\b(EXCEPTO|NO)\b")
# Solo instrucciones que remiten a un recurso visual ausente ("Observe...", "la siguiente imagen").
# "estudio de imagen" o "forma grafica" NO cuentan.
RE_IMAGEN = re.compile(r"\bobserve\b|\b(siguiente|esta) (imagen|figura|gr[aá]fic[oa]|ilustraci[oó]n)\b", re.I)
RE_COMPLETAR = re.compile(r"_{3,}|\.{4,}|…{2,}")
RE_RELACIONE = re.compile(r"\brelacione\b", re.I)
FIN_FRASE = (".", "?", ":", "!", ")", ";")
CONECTORES = {"de", "la", "el", "y", "a", "con", "en", "del", "por", "para", "los", "las",
              "que", "o", "e", "su", "sus", "al", "un", "una"}
CENSURA = ("Este documento se encuentra sujeto", "Acuerdo de Confidencialidad")


def limpiar(s):
    """Normaliza espacios (incluye NBSP) y recorta."""
    return re.sub(r"[ \t\u00a0]+", " ", s).strip()


# ------------------------------------------------------------------ extraccion
def leer_lineas():
    """Devuelve ([(pagina, linea)], stats, paginas_con_imagen) sin ruido ni numeracion huerfana."""
    try:
        import pypdf
    except ImportError:
        sys.exit("Falta pypdf: pip install pypdf (preferible en un venv local)")
    lector = pypdf.PdfReader(str(PDF))
    # Nota: TODAS las paginas traen una imagen incrustada (marca de agua/logo), por lo que
    # requiere_imagen se decide solo por el texto del enunciado (RE_IMAGEN).
    crudas, paginas_con_imagen = [], set()
    for num, pag in enumerate(lector.pages, 1):
        for ln in (pag.extract_text() or "").split("\n"):
            crudas.append((num, ln))

    inicio = 0  # saltar bloque inicial de confidencialidad (termina en '2023).')
    for i, (_, ln) in enumerate(crudas):
        if RE_FIN_CONFIDENCIALIDAD.search(ln.strip()):
            inicio = i + 1
            break

    stats = Counter()
    lineas, saltar_sig = [], False
    for num, ln in crudas[inicio:]:
        s = limpiar(ln)
        if saltar_sig:
            saltar_sig = False
            if RE_RUIDO_2.match(s):
                stats["ruido_linea2"] += 1
                continue
        if RE_RUIDO_1.match(s):
            stats["ruido_linea1"] += 1
            saltar_sig = True
            continue
        if RE_HUERFANA.match(s):
            stats["numeracion_huerfana"] += 1
            continue
        if s:
            lineas.append((num, s))
    return lineas, stats, paginas_con_imagen


def segmentar(lineas):
    """
    ENUNCIADO -> 'Respuestas:' -> exactamente 4 vinetas -> ENUNCIADO de N+1.
    Las lineas sin '- ' tras una vineta son continuacion de esa vineta hasta tener 4.
    Tras la 4a vineta se unen lineas (max. 4) SOLO si la 4a quedo claramente cortada:
    no termina en puntuacion y (la siguiente empieza en minuscula, o las vinetas 1-3 si
    terminan en puntuacion). Se deja de unir en cuanto la 4a cierra con puntuacion.
    """
    bloques, pre, pre_pag, opciones, unidas_4a = [], [], None, None, []
    uniones = 0
    for num, s in lineas:
        if s.startswith("Respuestas:"):
            b = {"pagina": pre_pag, "pre": pre, "opciones": [], "extra": []}
            resto = limpiar(s[len("Respuestas:"):])
            if resto:
                b["extra"].append(resto)
            bloques.append(b)
            pre, pre_pag, opciones, uniones = [], None, b["opciones"], 0
            continue
        if opciones is not None and len(opciones) < 4:
            if RE_VINETA.match(s):
                opciones.append(limpiar(s[2:]))
            elif opciones:
                opciones[-1] = limpiar(opciones[-1] + " " + s)
            else:
                bloques[-1]["extra"].append(s)
            continue
        if opciones is not None:  # ya hay 4 vinetas: el bloque N esta cerrado
            cortada = not opciones[-1].endswith(FIN_FRASE)
            estilo = all(o.endswith(FIN_FRASE) for o in opciones[:3])
            if not pre and cortada and uniones < 4 and (s[:1].islower() or estilo):
                opciones[-1] = limpiar(opciones[-1] + " " + s)
                uniones += 1
                if len(bloques) not in unidas_4a:
                    unidas_4a.append(len(bloques))
                continue
            opciones = None
        if pre_pag is None:
            pre_pag = num
        pre.append(s)
    return bloques, pre, unidas_4a


# ------------------------------------------------------------------ clasificacion
def es_orden(opciones):
    """Todas las opciones son permutaciones de 1..n (n>=3)."""
    conj = set()
    for o in opciones:
        if re.search(r"[a-hA-H]", o):
            return False
        conj.add(tuple(sorted(re.findall(r"[0-9]{1,2}", o), key=int)))
    if len(conj) != 1:
        return False
    t = conj.pop()
    return len(t) >= 3 and t == tuple(str(i) for i in range(1, len(t) + 1))


def referencia_max(opciones):
    """Mayor numero o letra (a=1) referenciado en las opciones."""
    m = 0
    for o in opciones:
        for t in re.findall(r"[0-9]{1,2}|[a-hA-H]", o):
            m = max(m, int(t) if t.isdigit() else ord(t.lower()) - 96)
    return m


def separar_items(pre):
    """
    Corta en la ULTIMA linea (no final) que termina en ':' o '?'. Lo posterior son items.
    Une lineas de item partidas. Devuelve (cabecera, items, seguro).
    """
    corte = next((i for i in range(len(pre) - 2, -1, -1) if pre[i].endswith((":", "?"))), None)
    if corte is None:
        return pre, [], False
    items = []
    for ln in pre[corte + 1:]:
        if items and (ln[:1].islower() or not items[-1].endswith(FIN_FRASE)):
            items[-1] = limpiar(items[-1] + " " + ln)
        else:
            items.append(ln)
    seguro = all(it.endswith(FIN_FRASE) for it in items)
    return pre[: corte + 1], items, seguro


def construir(bloques, paginas_con_imagen):
    out = []
    for idx, b in enumerate(bloques, 1):
        pre, opciones, revision = list(b["pre"]), b["opciones"], False
        if b["extra"]:
            revision = True
            pre += b["extra"]
        plano = " ".join(pre)
        items = []
        if RE_RELACIONE.search(plano) or all(RE_RELACION_OPC.match(o) for o in opciones):
            tipo, enunciado, revision = "relacion", "\n".join(pre), True
        elif all(RE_COMBINACION.match(o) for o in opciones):
            tipo = "orden" if es_orden(opciones) else "combinacion"
            cab, its, seguro = separar_items(pre)
            if its and seguro and len(its) >= referencia_max(opciones):
                enunciado, items = " ".join(cab), its
            else:
                enunciado, revision = "\n".join(pre), True
        else:
            tipo = "completar" if RE_COMPLETAR.search(plano) else "simple"
            enunciado = plano
        if len(opciones) != 4 or not enunciado.strip():
            revision = True
        if len(set(o.lower() for o in opciones)) < len(opciones):
            revision = True  # opcion duplicada en el propio PDF (p. ej. id 1127)
        out.append({
            "id": idx,
            "pagina": b["pagina"],
            "enunciado": enunciado.strip(),
            "items": items,
            "opciones": opciones,
            "tipo": tipo,
            "respuesta_correcta": 0,
            "clave_estado": "hipotesis_orden_pdf",
            "justificacion": JUSTIFICACION,
            "negativa": bool(RE_NEGATIVA.search(plano)),
            "requiere_imagen": bool(RE_IMAGEN.search(plano)),
            "revision": revision,
        })
    return out


# ------------------------------------------------------------------ generacion
def escribir_json(preguntas):
    """JSON valido UTF-8 (sin BOM), una pregunta por linea (legible en diffs)."""
    SALIDA.parent.mkdir(parents=True, exist_ok=True)
    cuerpo = ",\n".join(json.dumps(q, ensure_ascii=False, separators=(",", ":")) for q in preguntas)
    SALIDA.write_text("[\n" + cuerpo + "\n]\n", encoding="utf-8", newline="\n")


def generar():
    lineas, stats, pags_img = leer_lineas()
    bloques, sobrante, unidas_4a = segmentar(lineas)
    preguntas = construir(bloques, pags_img)
    escribir_json(preguntas)
    print(f"Lineas utiles: {len(lineas)} | ruido eliminado: {dict(stats)}")
    print(f"Preguntas generadas: {len(preguntas)} -> {SALIDA.relative_to(RAIZ)}")
    print(f"4a vineta unida con 1 linea siguiente (cortada): ids {unidas_4a}")
    if sobrante:
        print(f"AVISO: texto tras la ultima pregunta ({len(sobrante)} lineas): {sobrante[:3]}")


# ------------------------------------------------------------------ validacion
def cargar():
    with open(SALIDA, encoding="utf-8") as f:
        return json.load(f)


def validar():
    datos = cargar()
    errores, avisos = [], []
    if not isinstance(datos, list):
        sys.exit("ERROR: la raiz del JSON no es una lista")
    print(f"Total: {len(datos)} (esperado {TOTAL_ESPERADO})")
    if len(datos) != TOTAL_ESPERADO:
        errores.append("total distinto de 1200")
    ids = [q.get("id") for q in datos]
    if ids != list(range(1, len(datos) + 1)):
        errores.append("ids no consecutivos 1..N")
    dup_opc, cortas, largas, rotas, sospechosas_4a = [], [], [], [], []
    for q in datos:
        i = q.get("id")
        if list(q.keys()) != CAMPOS:
            errores.append(f"id {i}: campos distintos del esquema")
        ops = q.get("opciones")
        if not (isinstance(ops, list) and len(ops) == 4 and all(isinstance(o, str) and o.strip() for o in ops)):
            errores.append(f"id {i}: no tiene 4 opciones no vacias")
            continue
        if q.get("tipo") not in TIPOS:
            errores.append(f"id {i}: tipo invalido")
        if not isinstance(q.get("respuesta_correcta"), int) or not 0 <= q["respuesta_correcta"] <= 3:
            errores.append(f"id {i}: respuesta_correcta fuera de rango")
        en = q.get("enunciado", "")
        if not en.strip():
            errores.append(f"id {i}: enunciado vacio")
        textos = [en] + ops + q.get("items", [])
        if any(c in t for t in textos for c in CENSURA):
            errores.append(f"id {i}: contiene texto de confidencialidad")
        if len(set(o.lower() for o in ops)) < 4:
            dup_opc.append(i)
        if len(en) < 15:
            cortas.append(i)
        if len(en) > 900:
            largas.append(i)
        for k, o in enumerate(ops):
            if RE_COMBINACION.match(o):
                continue  # 'a, c, d, e' no es un final roto
            ultima = o.rstrip(" .").split(" ")[-1].lower()
            if o.endswith((",", "-", "/")) or (not o.endswith(FIN_FRASE) and ultima in CONECTORES):
                (sospechosas_4a if k == 3 else rotas).append(i)
        if q.get("tipo") == "simple" and en[:1].islower():
            avisos.append(f"id {i}: enunciado empieza en minuscula (posible arrastre)")
    tipos = Counter(q.get("tipo") for q in datos)
    print("Conteo por tipo:", dict(tipos))
    print("Con items:", sum(1 for q in datos if q.get("items")))
    print("negativa=true:", sum(1 for q in datos if q.get("negativa")))
    rev = [q["id"] for q in datos if q.get("revision")]
    img = [q["id"] for q in datos if q.get("requiere_imagen")]
    print(f"revision=true ({len(rev)}):", rev)
    print(f"requiere_imagen=true ({len(img)}):", img)
    print(f"Opciones duplicadas en la misma pregunta ({len(dup_opc)}):", dup_opc)
    print(f"Enunciado <15 chars ({len(cortas)}):", cortas)
    print(f"Enunciado >900 chars ({len(largas)}):", largas)
    print(f"Vinetas 1-3 con final roto ({len(rotas)}):", sorted(set(rotas)))
    print(f"4a vineta con final roto ({len(sospechosas_4a)}):", sorted(set(sospechosas_4a)))
    for a in avisos[:20]:
        print("AVISO", a)
    if len(avisos) > 20:
        print(f"... y {len(avisos) - 20} avisos mas")
    print("RESULTADO:", "OK" if not errores else f"{len(errores)} ERRORES")
    for e in errores[:30]:
        print("ERROR", e)
    return not errores


# ------------------------------------------------------------------ auditoria
RE_CALCULO = re.compile(r"goteo|gotas|microgotas|\bdosis\b|\bmg\b|\bml\b|ml/h|mcg|calcule", re.I)


def auditoria():
    """30 preguntas con semilla fija: 24 estratificadas por todo el banco + 6 de calculo."""
    datos = cargar()
    rnd = random.Random(SEMILLA_AUDITORIA)
    calculo = [q["id"] for q in datos if RE_CALCULO.search(q["enunciado"])]
    elegidos = set(rnd.sample(calculo, min(6, len(calculo))))
    tramo = len(datos) / 24
    for k in range(24):
        lo, hi = int(k * tramo) + 1, int((k + 1) * tramo)
        candidatos = [i for i in range(lo, hi + 1) if i not in elegidos]
        elegidos.add(rnd.choice(candidatos))
    por_id = {q["id"]: q for q in datos}
    L = ["# Auditoria de clave (TEMPORAL - no versionar)", "",
         f"Semilla: {SEMILLA_AUDITORIA}. 24 preguntas estratificadas + 6 de calculo (goteo/dosis).",
         "Hipotesis: la opcion **A** (primera del PDF) es la correcta.",
         "Marca en cada una: [x] coincide / [ ] no coincide (y cual seria).", ""]
    for n, i in enumerate(sorted(elegidos), 1):
        q = por_id[i]
        en = q["enunciado"].replace("\n", " ")
        en = en if len(en) <= 260 else en[:257] + "..."
        L.append(f"## {n}. id {i} (pag. {q['pagina']}, tipo {q['tipo']}){' [calculo]' if i in calculo else ''}")
        L.append("")
        L.append(en)
        for j, it in enumerate(q["items"], 1):
            L.append(f"    {j}. {it}")
        L.append("")
        for j, o in enumerate(q["opciones"]):
            marca = " **<- hipotesis**" if j == q["respuesta_correcta"] else ""
            L.append(f"- {'ABCD'[j]}) {o}{marca}")
        L.append("")
        L.append("- [ ] Coincide con la clave real")
        L.append("")
    AUDITORIA.parent.mkdir(parents=True, exist_ok=True)
    AUDITORIA.write_text("\n".join(L), encoding="utf-8", newline="\n")
    print(f"Auditoria: {len(elegidos)} preguntas -> {AUDITORIA.relative_to(RAIZ)} (calculo disponibles: {len(calculo)})")


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if "--validar" in sys.argv:
        sys.exit(0 if validar() else 1)
    elif "--auditoria" in sys.argv:
        auditoria()
    else:
        generar()
