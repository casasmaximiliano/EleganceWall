"""Control «nada aparece ni desaparece por arte de magia» (fase 1 del plan de objetos, 13/12/2026).

En las escenas del mundo 3D marca:
- OBJETO DESAPARECE: un objeto del piso o de la mano («ground» / «on») con hasta=frase: se borra de golpe. Tiene que
  ser un objeto vivo (vivos.OBJ) que alguien guarda, se lleva, tira o rompe.
- OBJETO APARECE: un objeto «ground» / «on» que aparece desde una frase (frm > 0) sin que nadie lo traiga.
- OBJETO NO SE VE: la frase dice que alguien guarda, agarra, patea, tira, da, saca, deja o levanta algo, y en esa
  frase (o la anterior) ningún objeto vivo de la escena tiene ese verbo; o dice que algo se rompe o se cae y no hay
  un vivos.MOMENTO (física) ni un mode="rompe" en esa frase o la anterior.
Excepciones: magia=True en el objeto (aparece con chispas a propósito) o los efectos que no son objetos (estrellas
de la misión, viento, chispas, corazones, notas).

Lo usa auditoria.py desde el día DESDE (los programas viejos no se corrigen). Solo: python3 revisar_objetos.py DIA
"""
import re
import unicodedata

DESDE = 20
EFECTOS = {"star", "wind", "sparkle", "heart", "note", "notes", "zzz", "bubble", "bubbles", "confetti", "rainbow",
           "sparkles", "shine", "dust", "puff", "snowflake", "raindrop", "music"}
_W = r"(?<![\wáéíóúñ])"
_E = r"(?![\wáéíóúñ])"
# verbo conjugado (no infinitivo) → verbos de vivos.py que lo muestran
VERBOS = [
    (_W + r"(guardo|guarda|guardan|guardamos|guardé|guardó|guardaron|meto|mete|metemos|metí|metió)" + _E,
     {"guarda"}, "guarda"),
    (_W + r"(agarro|agarra|agarran|agarré|agarró|tomo|toma|tomé|tomó|levanto|levanta|levanté|levantó|recojo|recoge|"
          r"recogí|recogió)" + _E, {"agarra", "saca"}, "agarra"),
    (_W + r"(saco|saca|sacamos|saqué|sacó)" + _E, {"saca"}, "saca"),
    (_W + r"(?<!me )(?<!te )(?<!se )(?:)(pateo|patea|pateé|pateó|tiro|tira|tiré|tiró|lanzo|lanza|lancé|lanzó)" + _E, {"tira", "patea"}, "tira"),
    (_W + r"(te doy|le doy|te lo doy|se lo doy|te la doy|se la doy|te paso|le paso|le da|te da|le dio|te di|le di)"
          + _E, {"da"}, "da"),
    (_W + r"(dejo|deja|dejé|dejó|suelto|suelta|solté|soltó)" + _E, {"suelta", "guarda", "da"}, "deja"),
    (_W + r"(rompo|rompe|rompí|rompió|rompiste|rompieron|se rompe|se rompió|se cae|se cayó|crash)" + _E,
     {"momento", "rompe"}, "rompe"),
]


def _norm(t):
    return unicodedata.normalize("NFC", t.lower())


def _frases(sg):
    return [ln[1] if isinstance(ln, (tuple, list)) else str(ln) for ln in sg.get("lines", [])]


def revisar(segs, dia):
    """Lista de avisos «OBJETO ...» (vacía si el día es anterior a DESDE)."""
    out = []
    if dia < DESDE:
        return out
    for sg in segs:
        if sg.get("kind") != "scene" or not sg.get("mundo"):
            continue
        key = sg.get("key", "?")
        st = sg.get("stage") or []
        for it in st:
            if dia >= 30:  # desde el 2/1/2027 el motor anima solo toda aparición y salida (episode._aparicion)
                break
            if it.get("mode") not in ("ground", "on") or it.get("magia") or it.get("_trab") or it.get("sp") in EFECTOS:
                continue
            nombre = it.get("sp") or it.get("em", "?")
            if it.get("hasta") is not None:
                out.append(f"OBJETO DESAPARECE: escena {key}, frase {it['hasta']}: «{nombre}» se borra de golpe "
                           f"(usar vivos.OBJ con guarda/da/tira, o magia=True)")
            if it.get("frm", 0) > 0:
                out.append(f"OBJETO APARECE: escena {key}, frase {it['frm']}: «{nombre}» aparece de la nada "
                           f"(usar vivos.OBJ con saca/da, o magia=True)")
        hechos = {}  # frase → verbos de los objetos vivos (y los momentos con física y las roturas)
        for it in st:
            if it.get("mode") == "momento":
                hechos.setdefault(int(it["frase"]), set()).add("momento")
            if it.get("mode") == "rompe":
                hechos.setdefault(int(it.get("frm", 0)), set()).add("rompe")
        for it in st:
            if it.get("mode") == "vivo":
                for e in it.get("pasa", []):
                    hechos.setdefault(int(e[2]), set()).add(e[0])
        for it in st:  # hecho a mano (día 32): un objeto que sale volando en esa frase se tira o se cae; uno que pasa a manos de alguien, se agarra o se saca
            if it.get("mode") == "vuela":
                for f_ in range(max(0, int(it.get("frm", 0)) - 2), int(it.get("frm", 0)) + 1):  # «¡Lo tiro alto!» (uno, dos, tres) y sale volando
                    hechos.setdefault(f_, set()).update(("tira", "rompe", "cae"))
            if it.get("mode") == "accion" and it.get("que") in ("caer", "alcanzar"):  # se tropieza con él; estira el brazo para sacarlo
                hechos.setdefault(int(it.get("frm", 0)), set()).update(("rompe",) if it["que"] == "caer" else ("saca",))
            if it.get("mode") == "on" and it.get("who") and it.get("adelante") is not None:
                hechos.setdefault(int(it.get("frm", 0)), set()).update(("da", "agarra", "saca"))
        for i, txt in enumerate(_frases(sg)):
            t = _norm(txt)
            if "sacó" in txt or "?" in t:  # «lo sacó»: cuenta algo que ya pasó
                continue
            for rx, cubre, corto in VERBOS:
                if re.search(rx, t) and not (cubre & (hechos.get(i, set()) | hechos.get(i - 1, set()))):
                    out.append(f"OBJETO NO SE VE: escena {key}, frase {i}: dice «{corto}» y ningún objeto vivo lo hace "
                               f"(«{txt.strip()[:60]}»)")
    return out


if __name__ == "__main__":
    import os
    import sys
    import programa as P
    S = os.environ.get("BOMBOLIN_SCRATCH", ".")
    P.R.set_lang("es")
    for d in sys.argv[1:]:
        segs, events, _ = P.build_program(int(d), os.path.join(S, "voices"), os.environ.get("BOMBOLIN_CACHE") or os.path.join(S, "audit_cache"))
        av = revisar(segs, int(d) if int(d) >= DESDE else DESDE)
        print(f"== Día {d}: {len(av)} avisos de objetos")
        for a in av:
            print("  " + a)
