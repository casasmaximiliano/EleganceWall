"""Objetos de la recopilación del 27/12: farol30_0 … farol30_3, el farol de los recuerdos con 0 a 3 estrellitas prendidas
(mismo lienzo: se cambia de uno a otro sin saltos). Uso: python3 objetos30.py CARPETA [objeto ...]"""
import math
import os

import bpy

import modelos as M
from modelos import cone, cyl, mat, sphere, torus
from objetos import cam, setup
from objetos4 import fit

COL = [(255, 214, 70), (255, 130, 170), (110, 220, 255)]


def estrella(x, y, z, r, m):
    vs, fs = [], []
    for k in range(10):
        a = math.pi / 2 + k * math.pi / 5
        q = r if k % 2 == 0 else r * 0.52
        vs.append((q * math.cos(a), 0, q * math.sin(a)))
    n = len(vs)
    vs += [(0, -r * 0.36, 0), (0, r * 0.36, 0)]
    for k in range(n):
        fs += [(k, (k + 1) % n, n), ((k + 1) % n, k, n + 1)]
    me = bpy.data.meshes.new("est")
    me.from_pydata(vs, [], fs)
    o = bpy.data.objects.new("est", me)
    bpy.context.scene.collection.objects.link(o)
    o.location = (x, y, z)
    me.materials.append(m)
    b = o.modifiers.new("b", "BEVEL")
    b.width, b.segments = r * 0.13, 4
    for f in me.polygons:
        f.use_smooth = True
    return o


def farol(n):
    sc = setup()
    V, O = mat("violeta30", (150, 105, 225), 0.35), mat("oro30", (255, 200, 70), 0.3, metal=0.3)
    cyl((0, 0, 0.07), 0.5, 0.14, V, name="base")
    torus((0, 0, 0.15), 0.47, 0.045, O, name="aro")
    vid = mat(f"vidrio30{n}", (255, 246, 214) if n else (214, 228, 250), 0.08, alpha=0.07 + 0.03 * n, emis=0.12 * n)
    cyl((0, 0, 0.66), 0.42, 0.98, vid, name="vidrio")
    for k in range(4):
        a = math.radians(45 + 90 * k)
        cyl((0.45 * math.cos(a), 0.45 * math.sin(a), 0.66), 0.028, 1.0, O, name="varilla")
    torus((0, 0, 1.16), 0.47, 0.045, O, name="aro")
    cone((0, 0, 1.33), 0.52, 0.13, 0.32, V, name="techo")
    sphere((0, 0, 1.52), (0.1, 0.1, 0.09), O, name="bola")
    torus((0, 0, 1.68), 0.16, 0.03, O, rot=(math.radians(90), 0, 0), name="asa")
    for k, (x, z, r) in enumerate([(-0.15, 0.4, 0.22), (0.02, 0.69, 0.22), (-0.14, 0.97, 0.2)]):
        on = k < n
        m = mat(f"e30{k}{on}", COL[k] if on else (92, 98, 130), 0.4, emis=0.75 if on else 0.0)
        estrella(x, -0.16, z, r, m)
        if on:
            L = bpy.data.lights.new("l", "POINT")
            L.energy, L.color, L.shadow_soft_size = 5, tuple(c / 255 for c in COL[k]), 0.2
            o = bpy.data.objects.new("l", L)
            sc.collection.objects.link(o)
            o.location = (x, -0.3, z)
    cam(sc, (0, 0, 0.9), 2.1, height=1.5)
    return sc


OBJS = {f"farol30_{k}": (lambda k=k: farol(k)) for k in range(4)}

if __name__ == "__main__":
    for name, fn in OBJS.items():
        if M.ONLY and name not in M.ONLY:
            continue
        p = os.path.join(M.OUT, name + ".png")
        if os.path.exists(p):
            continue
        sc = fn()
        fit(sc, 0.05)
        M.render(sc, p)
        print("OK", name, flush=True)
