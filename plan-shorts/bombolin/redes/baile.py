"""Reels de baile (estilo de los Reels de referencia del 17/12): UN personaje solo, de cuerpo entero, en el centro,
mirando a cámara y bailando el estribillo de una canción nuestra, con la cámara quieta y sin diálogo. 1080x1920 a
60 fps, 20-30 s (estribillo + primera estrofa), pensado para verse en bucle. No gasta ElevenLabs: usa la canción
ya grabada (canciones/<id>/cancion.mp3) y el motor de cancion.py.

Uso: python3 baile.py NOMBRE SALIDA.mp4 [--cuadros 1,5,10]   (NOMBRE = clave de BAILES)
"""
import argparse
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "episodios"))
import cancion as C  # noqa: E402
import episode as E  # noqa: E402

# Coreografía: un paso por renglón de la letra, que se repite (simple y fácil de imitar)
PASOS = ["brazos_arriba", "girar", "aplaudir", "saltar_alto"]


def _escena(tema, who, pasos, pos="centro", vista="general", extra=()):
    """Una escena con uno o varios personajes (who = "TOTO" o "PIPO TOTO ZUMBI"), de frente y con la cámara general
    quieta en cuerpo entero. pos: un lugar o (x, y) para uno solo, o {personaje: lugar} para el grupo. Todos hacen
    el mismo paso a la vez (como en los Reels de baile de referencia)."""
    nombres = [w.replace("_", " ") if w.startswith("G:") else w.split(":")[0] for w in who.split()]
    if not isinstance(pos, dict):
        if len(nombres) == 1:
            pos = {nombres[0]: pos}
        else:  # en fila, a 1,9 de distancia, alrededor del lugar pedido
            x0, y0 = pos if isinstance(pos, tuple) else (0.0, 1.5)
            n = len(nombres)
            pos = {w: (x0 + (i - (n - 1) / 2) * 1.9, y0 + (0.3 if i % 2 else 0.0)) for i, w in enumerate(nombres)}
    if "ESTRELLA25" in extra:  # la estrella de Toto en la punta del árbol de la plaza (como en el día 25)
        import eps_25_nuevo as E25
        extra = [E25.ESTRELLA if x == "ESTRELLA25" else x for x in extra]
    st = [dict(mode="mundo", tema=tema), *[dict(mode="pos", who=w, at=at) for w, at in pos.items()],
          dict(mode="cam", vista=vista, frm=0, solo=True, cuerpo=True), *extra]
    for j, q in enumerate((pasos * 12)[:48]):
        for w in nombres:
            st.append(dict(mode="accion", who=w, que=q, frm=j))
    return ("room", who, st)


BAILES = {
    # Toto con la cumbia navideña en la plaza (a la derecha del poste: el motor corre a quien queda detrás de un poste)
    "regalos_toto": dict(cancion="regalos", tema="pueblo_navidad", who="TOTO", hasta=27.0, pos=(1.5, 1.6)),
    # Bombolín con el merengue de la nieve
    "muneco_pipo": dict(cancion="muneco", tema="pueblo_navidad", who="PIPO", hasta=27.0, pos=(1.5, 1.6)),
    # Zumbi en la cocina de Abu con «¡Galletita, galletita!»
    "galletas_zumbi": dict(cancion="galletas", tema="cocina_navidad", who="ZUMBI", hasta=24.0, pos=(0.6, 6.9), vista="ventana"),
    # Lula (que brilla) en el cuarto de Navidad con «¡Cinco, cuatro, tres… luz!»
    "luces_lula": dict(cancion="luces", tema="cuarto_navidad", who="LULA:happy", hasta=24.0, pos=(-2.6, 1.0)),
    # en grupo (pedido del usuario, 18/12): todos el mismo paso a la vez
    "regalos_grupo": dict(cancion="regalos", tema="pueblo_navidad", who="PIPO TOTO", hasta=27.0,
                          pos=dict(PIPO=(0.9, 2.4), TOTO=(2.7, 2.7))),
    "muneco_grupo": dict(cancion="muneco", tema="pueblo_navidad", who="PIPO LULA:happy", hasta=27.0,
                         pos=dict(PIPO=(0.9, 2.6), LULA=(2.7, 2.3))),
    # villancico «Navidad, Navidad» (19/12): Bombolín y Abu Tortu en la plaza; estribillo + estrofa de la campana
    "navidad_grupo": dict(cancion="navidad", tema="pueblo_navidad", who="PIPO ABU", hasta=24.0,
                          pos=dict(PIPO=(0.9, 2.4), ABU=(2.8, 2.7))),
    # domingo 20/12: Toto y Zumbi en la cocina de Abu con «¡Galletita, galletita!»; vista general, delante de la mesa
    # (en la vista ventana el piso libre empieza en x≈1 y Toto quedaba detrás del mueble)
    "galletas_grupo": dict(cancion="galletas", tema="cocina_navidad", who="TOTO ZUMBI", hasta=24.0,
                           pos=dict(TOTO=(-0.9, -0.4), ZUMBI=(0.9, -0.6))),
    "luces_grupo": dict(cancion="luces", tema="cuarto_navidad", who="LULA:happy TOTO", hasta=24.0,
                        pos=dict(LULA=(-2.9, 1.2), TOTO=(-1.2, 1.4))),
    # short de Navidad (21/12): el trineo baja del cielo en la intro de «¡Jo, jo, jo! ¿Quién llegó?», aterriza con
    # una nube de nieve justo en «¿Quién llegó?» y de la nube sale Papá Noel a bailar con Bombolín
    "noel_trineo": dict(cancion="noel", tema="pueblo_sinestrella", who="PIPO G:Papá_Noel", hasta=36.3,
                        pos={"PIPO": (1.2, 1.1), "G:Papá Noel": (3.0, 1.5)}, extra=[
                            dict(sp="sleigh25_vuelo", em="•", mode="vuela", frm=0, size=0.17, t0=0.15, t1=5.55,
                                 t_fin=5.75, quieta=True,
                                 pts=[(1.15, 0.02), (0.75, 0.08), (0.45, 0.13), (0.97, 0.30),
                                      dict(obj=(2.9, 3.4, 0.6))]),
                            dict(sp="sleigh25", em="•", mode="ground", at=(2.9, 3.4), alto=1.15, frm=0, magia=True,
                                 aparece_t=5.6),
                            dict(mode="rompe", obj=(3.0, 2.4, 2.6), frm=0, t=5.55, dur=1.1, sp="snowball19", n=6),
                            dict(mode="aparece", who="G:Papá Noel", t=5.6), "ESTRELLA25"]),
}


def una_escena(segs, events, hasta):
    """Todo el baile en UNA escena continua (sin cortes ni entradas nuevas en cada sección de la canción): las
    frases de las escenas siguientes se pasan a la primera."""
    s0 = segs[0]
    s0["sin_entrada"] = True  # el primer cuadro ya con todos bailando en su lugar (sin entrar saltando)
    for k, sg in enumerate(segs[1:], 1):
        if sg["t0"] >= hasta:
            break
        base = len(s0["lines"])
        s0["lines"] = s0["lines"] + sg["lines"]
        s0["t1"] = sg["t1"]
        for ev in events:
            if ev["seg"] == k:
                ev["seg"] = 0
    keep = [s0] + [sg for sg in segs[1:] if sg["t0"] >= hasta]
    ren = {id(sg): i for i, sg in enumerate(keep)}
    viejo = {i: ren.get(id(sg)) for i, sg in enumerate(segs)}
    for ev in events:
        if ev["seg"] != 0:
            ev["seg"] = viejo[ev["seg"]] if viejo[ev["seg"]] is not None else 0
    return keep, events


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("nombre")
    ap.add_argument("out")
    ap.add_argument("--cuadros", default=None)
    ap.add_argument("--pasos", default=None, help="pasos separados por coma (por defecto PASOS)")
    a = ap.parse_args()
    b = BAILES[a.nombre]
    E.FPS = 60
    cfg = C.SONGS[b["cancion"]]
    pasos = a.pasos.split(",") if a.pasos else PASOS
    plan, song, align = C.load_song(b["cancion"])
    nombres = {s["section_name"] for s in plan["composition_plan"]["sections"]}
    esc = {n: [_escena(b["tema"], b["who"], pasos, b.get("pos", "centro"), b.get("vista", "general"), b.get("extra", ()))]
           for n in nombres | {"Chorus"}}
    segs, events, total = C.build(plan, song, align, esc, cfg["bpm"], False, cfg.get("letra"), gestos=False)
    segs, events = una_escena(segs, events, b["hasta"])
    W, H = 1080, 1920
    ep = dict(E.EPISODES[3])
    hasta = b["hasta"]
    nf = int(total * E.FPS) + 1
    Pn = C.SongPainter(W, H, ep, "es", segs, events, nf, True)
    if a.cuadros:
        os.makedirs(a.out, exist_ok=True)
        for x in a.cuadros.split(","):
            Pn.frame(int(float(x) * E.FPS), None).convert("RGB").save(os.path.join(a.out, f"{a.nombre}_{float(x):05.1f}.png"))
        print("OK cuadros", a.out)
        return
    f1 = int(hasta * E.FPS)
    mp3 = os.path.join(C.CANC, b["cancion"], "cancion.mp3")
    # el audio se apaga en los últimos 0,4 s para que el bucle no corte en seco
    cmd = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(E.FPS),
           "-i", "-", "-t", str(hasta), "-i", mp3, "-af", f"afade=t=out:st={hasta - 0.4}:d=0.4",
           "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-g", "120", "-pix_fmt", "yuv420p",
           "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest", "-movflags", "+faststart", a.out]
    pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for fi in range(f1):
        pr.stdin.write(Pn.frame(fi, None).convert("RGB").tobytes())
    pr.stdin.close()
    pr.wait()
    print("OK", a.out, hasta)


if __name__ == "__main__":
    main()
