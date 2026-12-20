"""Revisión «que se haga lo que se dice»: busca en cada frase del guion las acciones que se describen (dormir,
caerse, saltar, señalar, colgarse cabeza abajo...) y comprueba que la puesta en escena tenga la acción que lo
muestra (dict(mode="accion", ...), o una caminata / carrera para caminar y correr) para esa frase y ese personaje.

Lo usa auditoria.py; también se puede correr solo: python3 revisar_acciones.py DIA

Reglas (lista curada a propósito, para no llenar de falsos avisos):
- Solo cuentan los verbos conjugados que DESCRIBEN lo que pasa (presente o pasado: «me caigo», «se durmió», «salta»,
  «estoy temblando»). Infinitivos («vamos a dormir», «hora de saltar»), preguntas («¿saltamos?», «¿me ayudas a
  buscar?»), negaciones («no me caigo») e imperativos al chico («¡salta conmigo!») no exigen nada.
- Quién lo tiene que hacer: en 1.ª persona, el que habla; en 3.ª persona, el personaje nombrado en la frase (si no
  se nombra a nadie, alcanza con que lo haga cualquiera de la escena).
- La acción tiene que cubrir esa frase (frm <= frase <= hasta) o empezar en la frase anterior y seguir.
"""
import re
import unicodedata

NOMBRES = {"bombolín": "PIPO", "bombolin": "PIPO", "toto": "TOTO", "lula": "LULA", "zumbi": "ZUMBI",
           "abu": "ABU", "tortu": "ABU"}

# (expresión, persona: "1" = el que habla, "3" = otro (nombrado o cualquiera), acciones que la cubren, texto corto)
_W = r"(?<![\wáéíóúñ])"
_E = r"(?![\wáéíóúñ])"
REGLAS = [
    (r"cabeza abajo|de cabeza" + _E, "?", {"cabeza_abajo"}, "cabeza abajo"),
    (_W + r"(colgad[oa]s?|me cuelgo|se cuelga|se cuelgan|nos colgamos|colgando)" + _E, "?", {"cabeza_abajo"},
     "colgado"),
    (_W + r"(doy|da|dan|damos|di|dio|dieron) (una |la |otra )?vuelt(a|ita)" + _E, "?", {"girar"}, "da una vuelta"),
    (_W + r"(giro|gira|giran|giramos|giró|giré|girando)" + _E, "?", {"girar"}, "gira"),
    (_W + r"(señalo|señala|señalan|señalamos|señaló|señalé|apunto|apunta|apuntan|apuntó)" + _E, "?", {"senalar"},
     "señala"),
    (_W + r"mir(a|en|á|ad)[,!]? (allá|ahí arriba|allá arriba|arriba)" + _E, "1", {"senalar"}, "mira allá"),
    (_W + r"(brazos arriba|manos arriba|levanto los brazos|levanta los brazos|levantan los brazos)" + _E, "?",
     {"brazos_arriba", "estirarse"}, "brazos arriba"),
    (_W + r"(me estiro|se estira|se estiran|nos estiramos|me estiré|se estiró|estirándo(me|se))" + _E, "?",
     {"estirarse"}, "se estira"),
    (_W + r"(bostezo|bosteza|bostezan|bostezamos|bostezó|bostecé|bostezando|aaa+h+ ?\.\.\.|aaauh)" + _E, "?",
     {"bostezar"}, "bosteza"),
    (_W + r"(duerme|duermen|me duermo|se durmió|se durmieron|me dormí|está dormid[oa]|están dormid[oa]s|"
     r"dormidit[oa]s?|ronca|roncan|roncando|durmiendo|zzz+)" + _E, "?", {"dormir"}, "duerme"),
    (_W + r"(abrazo|abraza|abrazan|abrazamos|abrazó|abracé|abrazando|abrazote|abracito)" + _E, "?", {"abrazar"},
     "abraza"),
    (_W + r"(me agacho|se agacha|se agachan|nos agachamos|agachad[oa]s?|agachándo(me|se))" + _E, "?",
     {"agacharse", "esconderse"}, "se agacha"),
    (_W + r"(me escondo|se esconde|se esconden|nos escondemos|se escondió|me escondí|escondid[oa]s?|"
     r"escondiéndo(me|se))" + _E, "?", {"esconderse"}, "se esconde"),
    (_W + r"(tiemblo|tiembla|tiemblan|temblamos|temblando|tiritando|tirito)" + _E, "?", {"temblar"}, "tiembla"),
    (_W + r"(me caigo|se cae|se caen|me caí|se cayó|se cayeron|nos caímos|resbalo|resbalé|"
     r"me resbalo|se resbala|me resbalé|se resbaló|resbalando|cayéndo(me|se))" + _E, "?", {"caer"}, "se cae"),
    (_W + r"(salto|salta|saltan|saltamos|saltó|salté|saltando|boing)" + _E, "?", {"saltar_alto"}, "salta"),
    (_W + r"(corro|corre|corren|corremos|corrió|corrí|corriendo)" + _E, "?", {"correr"}, "corre"),
    (_W + r"(camino|camina|caminan|caminamos|caminó|caminé|caminando)" + _E, "?", {"caminar", "correr"},
     "camina"),
    # trabajos con las manos (20/12, trabajos.py): lo que se hace sobre un objeto se tiene que VER
    (_W + r"(amaso|amasa|amasan|amasamos|amasando|amasó|amasé)" + _E, "?", {"amasar"}, "amasa"),
    (_W + r"(estiro la masa|estira la masa|ruedo el rodillo|paso el rodillo|pasa el rodillo|con el rodillo)" + _E,
     "?", {"rodillo"}, "estira con el rodillo"),
    (_W + r"(recorto|recorta|recortan|recortamos|recortando|recortó|recorté|corto|corta|cortamos|cortando|tris,? tras)"
     + _E, "?", {"recortar", "cortar", "morder"}, "recorta"),
    (_W + r"(muerdo|muerde|mordiendo|ñam,? ñam)" + _E, "?", {"morder"}, "muerde"),
    (_W + r"(pinto|pinta|pintan|pintamos|pintando|pintó|pinté)" + _E, "?", {"pintar"}, "pinta"),
    (_W + r"(pego|pega|pegan|pegamos|pegando|pegó|pegué)" + _E, "?", {"pegar"}, "pega"),
    (_W + r"(echo brillantina|echa brillantina|brillantina por todos lados)" + _E, "?", {"brillantina"},
     "echa brillantina"),
    (_W + r"(mezclo|mezcla|mezclan|mezclamos|mezclando|revuelvo|revuelve|revolvemos|revolviendo)" + _E, "?",
     {"mezclar"}, "mezcla"),
    (_W + r"(escribo|escribe|escriben|escribimos|escribiendo)" + _E, "?", {"escribir"}, "escribe"),
    (_W + r"(me lavo|se lava|nos lavamos|lavándo(me|se|nos)|me froto|se frota|frotamos)" + _E, "?", {"frotar"},
     "se lava / se frota"),
    (_W + r"(lo cuelgo|la cuelgo|lo colgamos|la colgamos|lo cuelga|la cuelga|cuelgo el|cuelgo la)" + _E, "?",
     {"colgar"}, "cuelga un adorno"),
    (_W + r"(ato|ata|atamos|atando|amarro|amarra|envuelvo|envuelve|envolvemos|envolviendo)" + _E, "?",
     {"atar"}, "ata / envuelve"),
]
_RE = [(re.compile(rx, re.I), per, ok, txt) for rx, per, ok, txt in REGLAS]
PRIMERA = re.compile(_W + r"(me|yo|nos|nosotros|estoy|estamos)" + _E, re.I)
VERBO_1 = re.compile(r"(o|é|í|amos|emos|imos|ándome|iéndome)$", re.I)


def _frases(texto):
    """Partes de la línea con su tipo: (texto, es_pregunta)."""
    out, i = [], 0
    for m in re.finditer(r"¿[^?]*\?", texto):
        if m.start() > i:
            out.append((texto[i:m.start()], False))
        out.append((m.group(0), True))
        i = m.end()
    if i < len(texto):
        out.append((texto[i:], False))
    return out


def _persona(match_txt, frase):
    v = match_txt.lower().split()[-1] if match_txt.split() else ""
    if match_txt.lower() == "boing":
        return "1"
    if match_txt.lower().startswith(("me ", "nos ")) or VERBO_1.search(v) and not v.endswith(("ando", "iendo")):
        return "1"
    if v.endswith(("ando", "iendo")) and PRIMERA.search(frase):
        return "1"
    return "3"


def exigencias(texto):
    """[(acciones que lo cubren, texto corto, persona)] de lo que una línea dice que pasa en escena."""
    out = []
    for parte, preg in _frases(texto):
        if preg:
            continue
        low = parte.lower()
        for rx, per, ok, txt in _RE:
            for m in rx.finditer(low):
                if re.search(_W + r"(no|ni|nunca|casi|estaba|estaban|estabas)\s+(me\s+|se\s+|nos\s+)?$", low[:m.start()]):
                    continue  # negación, «casi» o lo que pasaba antes: no exige
                if m.group(0) in ("salto", "camino", "giro", "abrazo", "bostezo", "abracito", "abrazote") and \
                        re.search(_W + r"(un|una|el|la|otro|ese|este|mi|tu|su|con|de|del|gran)\s+$", low[:m.start()]):
                    continue  # sustantivo: «el camino», «un salto», «fue un bostezo», «cuento con abrazo»
                if re.search(_W + r"(que|si|cuando)\s+$", low[:m.start()]):
                    continue  # relativa o condicional: «plantitas que se esconden», «si se esconde la luna»
                out.append((ok, m.group(0), per if per != "?" else _persona(m.group(0), low)))
    vistos, uno = set(), []
    for ok, d, p in out:  # una sola vez cada acción por persona («¡Boing, boing, boing!» es un salto)
        if (frozenset(ok), p) not in vistos:
            vistos.add((frozenset(ok), p))
            uno.append((ok, d, p))
    return uno


def nombrado(texto, quienes):
    low = unicodedata.normalize("NFC", texto.lower())
    for n, w in NOMBRES.items():
        if re.search(_W + n + _E, low) and w in quienes:
            return w
    for w in quienes:
        if w.startswith("G:") and w[2:].lower() in low:
            return w
    return None


def cubre(stage, mundo, race, k, who, ok):
    """¿Alguna acción de la puesta en escena muestra eso en la frase k (por who, o por cualquiera si who es None)?"""
    for it in stage or []:
        if it.get("mode") != "accion" or it.get("que") not in ok:
            continue
        a = it.get("frm", 0)
        b = it.get("hasta", a) if isinstance(it.get("hasta", a), int) else a
        if a - 1 <= k <= b + (1 if it.get("que") in ("caer", "saltar_alto", "girar", "bostezar") else 0) and \
                (who is None or it.get("who") == who):
            if a - 1 == k and it.get("que") not in ("caer", "saltar_alto", "girar", "bostezar"):
                continue
            return True
    if ok & {"caminar", "correr"}:
        if race:
            return True
        for w in (mundo or {}).get("walk", []):
            if w.get("frm", 0) in (k, k - 1, k + 1) and (who is None or w.get("who") == who) and \
                    ("caminar" in ok or w.get("correr")):
                return True
    return False


def revisar(segs):
    """Mensajes de error de las frases que describen una acción que nadie hace."""
    errores = []
    for si, sg in enumerate(segs):
        if sg.get("kind") != "scene" or sg.get("clip") or sg.get("dance"):
            continue
        quienes = list(sg.get("chars", [])) + ["G:" + g for g in sg.get("guests", [])]
        key = sg.get("key") or sg.get("_clave") or f"n.º {si}"
        for k, (sp, txt) in enumerate(sg.get("lines", [])):
            if txt in ("♪",):
                continue
            for ok, dice, per in exigencias(txt):
                if per == "1":
                    who = sp if sp in quienes else (None if sp == "ALL" else sp)
                else:
                    who = nombrado(txt, [w for w in quienes if w != sp]) or None
                if who is not None and who not in quienes and per == "1":
                    who = None
                if not cubre(sg.get("stage"), sg.get("mundo"), sg.get("race"), k, who, ok):
                    falta = " o ".join(sorted(ok))
                    quien = f"{who} no hace" if who else "nadie hace"
                    errores.append(f"ACCION: escena {key}, frase {k} ({sp}): dice «{dice}» y {quien} {falta} "
                                   f"(«{txt[:70]}»)")
    return errores


if __name__ == "__main__":
    import sys
    import programa as P
    for d in sys.argv[1:]:
        n = int(d)  # (sin voces: alcanza con el guion y la puesta en escena)
        segs = []
        for i, sc in enumerate(P.story(n)):
            if sc[0] not in ("SONG", "SONGCLIP"):
                segs.append(dict(P.scene_seg(sc, (n, i)), _clave=(n, i)))
        er = revisar(segs)
        print(f"== Día {d}: {len(er)} frases con acciones que no se ven")
        for e in er:
            print("  " + e)
