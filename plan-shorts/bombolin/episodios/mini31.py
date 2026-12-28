"""Miniatura del especial (31/12): Rosaura, enorme, persigue a Añito que se escapa en el valle de noche, con los fuegos
artificiales del capítulo (mismo motor, escenario, luz y fuegos). Uso: mini_escena.py mini31 CACHE SALIDA.jpg 20 1.6"""
from eps_26_nuevo import CAM, CARA, L, _cast
from eps_31_nuevo import FUEGO, RS, VAL, WALK, Y
MINI = ("valle_noche", ["🎆"], f"{RS} {Y}", [L(Y, "¡TIC, TAC! ¡Me escapo!")])
R0, Y0 = (3.45, 0.3), (-0.9, -3.3)
MINI_STAGE = [*VAL, CAM("abajo", 0, fija=True, abierto=True), *_cast((RS, (R0[0] + 0.8, R0[1])), (Y, Y0)),
              WALK(RS, R0, 0, dur=2.4, libre=True), CARA(Y, "sorpresa", 0),
              *[FUEGO(t, 0, col=c, col2=d, x=x, z=z, r=r) for t, c, d, x, z, r in [("flor","celeste","blanco",9.4,15.8,3.0),("flor","rosa","dorado",4.0,12.2,3.8),("corazon","rosa","dorado",23.6,16.2,3.6)]]]
ZOOM = (0.05, 0.12, 0.85, 0.92)
