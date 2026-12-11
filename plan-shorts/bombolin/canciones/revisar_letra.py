"""Revisa la letra de una canción antes de gastar una generación en ElevenLabs Music.

Uso:
  python3 revisar_letra.py ID [ID ...]      (lee canciones/ID/_req.json o plan.json)
  python3 revisar_letra.py --todas          (tabla con la nota de todas las canciones)

Reglas (ver «Reglas de canciones» en CLAUDE.md):
  1. Arranca con el estribillo y el estribillo suena 4 veces o más, siempre igual.
  2. Cada estrofa de 4 versos rima (AABB o ABAB; como mínimo ABCB). Las de 2 versos riman entre sí.
  3. Versos parejos: dentro de una estrofa, la diferencia de sílabas métricas es de 3 como máximo,
     y ningún verso pasa de 12 sílabas (si no, la cantante corre o se come palabras).
  4. Tiene onomatopeyas o sonidos para imitar (¡pum!, ¡fiuuu!, ¡plas, plas!).
  5. El puente es pregunta y respuesta o una cuenta, cortito.
  6. Las estrofas no cuentan la historia del episodio con nombres y detalles: el niño que llega
     desde otra canción no conoce la historia. Máximo 2 nombres de personajes por estrofa.
Devuelve código 1 si la canción no aprueba (nota < 80).
"""
import json
import os
import re
import sys
import unicodedata

D = os.path.dirname(os.path.abspath(__file__))
FUERTES = set("aeoáéíóú")
DEBILES = set("iuü")
VOC = FUERTES | DEBILES
ACENT = dict(á="a", é="e", í="i", ó="o", ú="u", ü="u")
NOMBRES = {"bombolín", "toto", "lula", "zumbi", "abu", "tortu", "koki", "ramito", "chispi", "pipo"}
ONOMA = re.compile(r"\b(\w)\1*\b|(\w{1,4})(,? \2){1,}|(.)\4{2,}|\b(pum|plas|plic|ploc|zum|zzz\w*|fiu+|fuu+|bum|boing|"
                   r"clic|clac|chap|tip|tap|flap|hop|shh+|uy|wii+|aah+|uuh+|mmm+|chiki|tilín|gluglú|brr+|ja)\b",
                   re.I)


def limpiar(t):
    t = t.lower().replace("«", " ").replace("»", " ")
    return re.sub(r"[^a-záéíóúüñ' ]+", " ", t)


def silabas_palabra(p):
    """Núcleos vocálicos (diptongos y triptongos juntos; hiato entre fuertes o con débil acentuada)."""
    p = re.sub(r"([qg])u([eéií])", r"\1\2", p)  # que, gui: la u no suena
    p = re.sub(r"y$", "i", p)  # hoy, muy, rey
    n, prev = 0, None
    for ch in p:
        if ch in VOC:
            if prev is None:
                n += 1
            else:
                hiato = (prev in FUERTES and ch in FUERTES) or prev in "íú" or ch in "íú"
                if hiato:
                    n += 1
            prev = ch
        else:
            prev = None
    return max(1, n), p


def tonica(p):
    """Índice (desde el final, 0 = última) de la sílaba tónica."""
    n, q = silabas_palabra(p)
    if any(c in "áéíóú" for c in q):
        # contar sílabas desde el final hasta la tilde
        nucleos, prev = [], None
        for i, ch in enumerate(q):
            if ch in VOC:
                if prev is None or (prev in FUERTES and ch in FUERTES) or prev in "íú" or ch in "íú":
                    nucleos.append([i])
                else:
                    nucleos[-1].append(i)
                prev = ch
            else:
                prev = None
        for k, nu in enumerate(nucleos):
            if any(q[i] in "áéíóú" for i in nu):
                return len(nucleos) - 1 - k
    if n == 1:
        return 0
    return 1 if q[-1] in "aeiouns" else 0


def metrica(verso):
    pal = limpiar(verso).split()
    if not pal:
        return 0
    n = sum(silabas_palabra(w)[0] for w in pal)
    for a, b in zip(pal, pal[1:]):  # sinalefa
        b2 = b[1:] if b.startswith("h") else b
        if a[-1] in VOC | {"y"} and b2 and b2[0] in VOC:
            n -= 1
    t = tonica(pal[-1])
    return n + (1 if t == 0 else -1 if t >= 2 else 0)


def rima(verso):
    """(consonante, asonante) de la última palabra, desde la vocal tónica."""
    pal = limpiar(verso).split()
    if not pal:
        return "", ""
    w = pal[-1]
    _, q = silabas_palabra(w)
    t = tonica(w)
    # posiciones de núcleos
    nucleos, prev = [], None
    for i, ch in enumerate(q):
        if ch in VOC:
            if prev is None or (prev in FUERTES and ch in FUERTES) or prev in "íú" or ch in "íú":
                nucleos.append([i])
            else:
                nucleos[-1].append(i)
            prev = ch
        else:
            prev = None
    if not nucleos:
        return q, q
    k = len(nucleos) - 1 - min(t, len(nucleos) - 1)
    nu = nucleos[k]
    # vocal tónica = la fuerte del núcleo (o la acentuada)
    tv = next((i for i in nu if q[i] in "áéíóú"), None)
    if tv is None:
        tv = next((i for i in nu if q[i] in FUERTES), nu[-1])
    cola = "".join(ACENT.get(c, c) for c in q[tv:])
    vocs = [ACENT.get(q[tv], q[tv])]
    if k < len(nucleos) - 1:
        ult = nucleos[-1]
        v = next((q[i] for i in ult if q[i] in FUERTES), q[ult[-1]])
        vocs.append(ACENT.get(v, v))
    return cola, "".join(vocs)


def riman(a, b):
    ca, aa = rima(a)
    cb, ab = rima(b)
    if not ca or not cb:
        return 0
    if ca == cb and limpiar(a).split()[-1] == limpiar(b).split()[-1]:
        return 1  # misma palabra: vale a medias (repetición, no rima)
    if ca == cb:
        return 2
    return 2 if aa == ab else 0


def esquema(versos):
    letras, base = [], []
    for v in versos:
        for j, b in enumerate(base):
            if riman(v, b):
                letras.append("ABCDEFG"[j])
                break
        else:
            base.append(v)
            letras.append("ABCDEFG"[len(base) - 1])
    return "".join(letras)


def cargar(sid):
    for f in ("_req.json", "plan.json"):
        p = os.path.join(D, sid, f)
        if os.path.exists(p):
            j = json.load(open(p))
            return j.get("composition_plan", j)["sections"], bool(j.get("mecanica")) or f == "plan.json"
    raise SystemExit(f"no encuentro la letra de {sid}")


def revisar(secciones, ver=True, mecanica=True):
    pts, notas = 100, []
    if not mecanica:
        pts -= 5
        notas.append("falta «mecanica» en _req.json: ¿a qué juega el niño mientras canta? (-5)")
    con = [s for s in secciones if s.get("lines")]
    coros = [s for s in con if "chorus" in s["section_name"].lower()]
    if not con or "chorus" not in con[0]["section_name"].lower():
        pts -= 10
        notas.append("no arranca con el estribillo (-10)")
    if len(coros) < 4:
        pts -= 10
        notas.append(f"el estribillo suena {len(coros)} veces (pedimos 4) (-10)")
    if coros and len({tuple(c['lines']) for c in coros}) > 1:
        pts -= 3
        notas.append("el estribillo cambia entre repeticiones (cuesta aprenderlo) (-3)")
    vistos = set()
    todo = " ".join(l for s in con for l in s["lines"])
    if len(ONOMA.findall(todo)) < 3:
        pts -= 8
        notas.append("casi no tiene onomatopeyas ni sonidos para imitar (-8)")
    for s in con:
        clave = tuple(s["lines"])
        if clave in vistos:
            continue
        vistos.add(clave)
        L = s["lines"]
        nom = s["section_name"]
        sil = [metrica(l) for l in L]
        esq = esquema(L)
        if ver:
            print(f"  [{nom}]  esquema {esq}")
            for l, n in zip(L, sil):
                print(f"     {n:>2}  {l}   ({rima(l)[1]})")
        puente = "bridge" in nom.lower() or "outro" in nom.lower() or "intro" in nom.lower()
        if len(L) == 4 and not puente:
            par = [riman(L[0], L[1]), riman(L[2], L[3]), riman(L[0], L[2]), riman(L[1], L[3])]
            aabb = min(par[0], par[1])
            abab = min(par[2], par[3])
            ok = max(aabb, abab)
            if ok == 0:
                if par[3] or par[1]:
                    pts -= 4
                    notas.append(f"{nom}: rima solo a medias ({esq}) (-4)")
                else:
                    pts -= 12
                    notas.append(f"{nom}: los versos no riman ({esq}) (-12)")
            elif ok == 1:
                pts -= 3
                notas.append(f"{nom}: rima repitiendo la misma palabra (-3)")
        elif len(L) == 2 and not puente and not riman(L[0], L[1]):
            pts -= 5
            notas.append(f"{nom}: los 2 versos no riman (-5)")
        if sil and max(sil) > 12 and not puente:
            pts -= 4
            notas.append(f"{nom}: verso de {max(sil)} sílabas (más de 12: la cantante corre) (-4)")
        if len(sil) > 1 and max(sil) - min(sil) > 3 and not puente:
            pts -= 3
            notas.append(f"{nom}: versos disparejos ({min(sil)} a {max(sil)} sílabas) (-3)")
        if "chorus" not in nom.lower():
            n = sum(1 for w in limpiar(" ".join(L)).split() if w in NOMBRES)
            if n > 2:
                pts -= 3
                notas.append(f"{nom}: cuenta la historia con {n} nombres (el niño nuevo no la conoce) (-3)")
    return max(0, pts), notas


def main():
    args = sys.argv[1:]
    todas = args == ["--todas"]
    if todas:
        args = sorted(d for d in os.listdir(D) if os.path.isdir(os.path.join(D, d)) and not d.startswith("_")
                      and any(os.path.exists(os.path.join(D, d, f)) for f in ("plan.json", "_req.json")))
    peor = 100
    for sid in args:
        if not todas:
            print(f"=== {sid}")
        sec, mec = cargar(sid)
        p, notas = revisar(sec, ver=not todas, mecanica=mec)
        peor = min(peor, p)
        if todas:
            print(f"{sid:10s} {p:>3}/100  " + ("; ".join(notas) if notas else "OK"))
        else:
            print(f"  NOTA {p}/100 {'APRUEBA' if p >= 80 else 'NO APRUEBA'}")
            for n in notas:
                print("   -", n)
    sys.exit(0 if peor >= 80 else 1)


if __name__ == "__main__":
    main()
