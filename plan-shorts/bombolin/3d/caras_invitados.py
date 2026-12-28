"""Caras de los INVITADOS (28/12): body_<cara>_m{0,1}.png en cada costado y <Invitado>_<cara>_{0,1}.png de frente. Antes solo tenían dos bocas
(cerrada y abierta): CARA("G:…", "miedo") no cambiaba nada en pantalla y el control lo daba por bueno.
Uso: BOMBOLIN_HD=160 python3 caras_invitados.py CARPETA_RIG "Añito" leve,tres4,perfil miedo,risa,sorpresa     (saltea lo que ya existe)
Las piernas, los brazos y las medidas son los del rig de siempre: solo cambia la boca."""
import os
import sys

rig, who, orients, emos = sys.argv[1:5]
sys.argv = [sys.argv[0], rig, who, "--orient", orients]
import perfiles as F  # noqa: E402

for ori in orients.split(","):
    d = os.path.join(rig, who, ori)
    for e in emos.split(","):
        for m in (0, 1):
            p = os.path.join(d, f"body_{e}_m{m}.png")
            if os.path.exists(p):
                continue
            F.M.EMO = e
            sc = F.scene(who, ori, m, 0, None)
            F.ojo_cercano(sc)
            F.render_pass(sc, p, lambda o: not F.mov_kind(who, o) and not F.is_foot(who, o), shadow=lambda o: F.mov_kind(who, o) is not None)
            print("OK", p, flush=True)
