"""Boca de Lula ENOJADA (2/1): el modelo rojo tenía la sonrisa de siempre. Le borra la sonrisa y le pone la boca hacia abajo de Lula triste
(mismo lugar, mismo trazo), en todos los ángulos y tamaños. Solo la boca cerrada (m0); la abierta ya estaba bien. Sin Blender, un minuto.
Uso: python3 boca_enojo_lula.py CARPETA_RIG/LULA SALIDA     (SALIDA = la misma carpeta para reemplazar)"""
import os
import sys
import cv2
import numpy as np

ent, sal = sys.argv[1:3]


def trazo(im):
    """Máscara de la boca: la mancha oscura más baja del cuerpo (las pestañas están arriba de los ojos)."""
    b = im[..., :3].max(2)
    m = ((b < 125) & (im[..., 3] > 200)).astype(np.uint8)
    n, lab, st, ce = cv2.connectedComponentsWithStats(m, connectivity=8)
    N = im.shape[0]
    c = [i for i in range(1, n) if st[i, 4] > (N / 900) ** 2 * 60 and st[i, 2] < 0.09 * N]
    if not c:
        return None
    i = max(c, key=lambda k: ce[k][1])
    return (lab == i).astype(np.uint8)


hechos = 0
for o in ("", "leve", "tres4", "perfil"):
    for h in ("", "hd"):
        for c in (0, 1):
            a, t = (os.path.join(o, h, f"body_{x}_m0_c{c}.png") for x in ("angry", "sad"))
            if not (os.path.exists(os.path.join(ent, a)) and os.path.exists(os.path.join(ent, t))):
                continue
            A, T = (cv2.imread(os.path.join(ent, f), cv2.IMREAD_UNCHANGED) for f in (a, t))
            ma, mt = trazo(A), trazo(T)
            if ma is None or mt is None:
                print("sin boca:", a)
                continue
            g = max(3, round(A.shape[0] / 900 * 7)) | 1
            K = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (g, g))
            piel = cv2.inpaint(A[..., :3], cv2.dilate(ma, K), g, cv2.INPAINT_TELEA)
            ft = cv2.inpaint(T[..., :3], cv2.dilate(mt, K), g, cv2.INPAINT_TELEA).astype(np.float32)
            zona = cv2.dilate(mt, K)[..., None].astype(np.float32)
            k = np.clip((ft - T[..., :3]).max(2) / max(1.0, float((ft - T[..., :3])[mt > 0].max())), 0, 1)[..., None] * zona  # cuánto tapa el trazo
            tinta = T[..., :3][cv2.erode(mt, np.ones((3, 3), np.uint8)) > 0].mean(0)
            A[..., :3] = np.clip(piel * (1 - k) + tinta * k, 0, 255).astype(np.uint8)
            f = os.path.join(sal, a)
            os.makedirs(os.path.dirname(f), exist_ok=True)
            cv2.imwrite(f + ".tmp.png", A)
            os.replace(f + ".tmp.png", f)
            hechos += 1
print("bocas de enojo:", hechos)
