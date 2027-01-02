"""Mira videos COMPLETOS de YouTube por tramos de 3 minutos (Gemini) y mide el oficio: escenario, contacto, reacciones, cámara, sonido y guion.
Uso: python3 mirar_completo.py CARPETA ID:SEGUNDOS [ID:SEGUNDOS…]   → CARPETA/c_ID.json. Lo ya mirado no se repite."""
import json, os, sys, time
from concurrent.futures import ThreadPoolExecutor as T
from mirar_videos import ver, num, tx, ent, mmss
ev = lambda d: dict(type="ARRAY", description=d, items=dict(type="OBJECT", properties=dict(s=mmss, que=tx), required=["s", "que"]))  # noqa: E731
E = dict(type="OBJECT", properties=dict(
    historia=ev("los pasos de la historia: qué quiere, qué sale mal, qué prueba, cómo se resuelve"),
    usa_el_lugar=ev("un personaje toca, pisa, empuja, trepa, abre, rompe, moja, se apoya o se esconde en algo DEL ESCENARIO (no un objeto en la mano)"),
    el_lugar_responde=ev("el escenario reacciona: hojas que se mueven, agua que salpica, polvo, huella, algo que tiembla, se hunde, cae o rebota por lo que hizo el personaje"),
    reacciones=ev("otro personaje que NO habla reacciona con cuerpo y cara a lo que pasó"),
    contacto=ev("dos personajes se tocan: abrazo, empujón, mano, choque, cargar"),
    camara=ev("movimientos de cámara o encuadres especiales: sigue, se acerca, gira, tiembla, punto de vista, desde abajo, detalle de un objeto"),
    fondo_vivo=ev("cosas del fondo que se mueven solas: nubes, plantas, animales, agua, luces"),
    sonidos=ev("efectos de sonido y ambiente (no música ni voz), y a qué movimiento corresponden"),
    exageracion=ev("aplastarse, estirarse, ojos enormes, temblar, salir volando, quedarse congelado antes de caer, transformaciones"),
    defectos=ev("errores o pobrezas visibles: pies que resbalan, personajes flotando o quietos como estatuas, cosas que se atraviesan, fondo vacío o borroso, boca que no coincide, cortes raros"),
    planos_cerca_pct=num, planos_medios_pct=num, planos_generales_pct=num, cortes=dict(type="INTEGER"),
    segundos_sin_nada_nuevo=dict(type="NUMBER", description="tramo más largo, en segundos, sin nada visual nuevo"),
    nota_escenario=ent, nota_movimiento=ent, nota_expresiones=ent, nota_integracion=dict(type="INTEGER", description="0 a 10: los personajes parecen estar DENTRO del lugar (pies, sombras, luz, tapados por cosas)"), nota_sonido=ent, nota_camara=ent, nota_guion=ent,
    por_que_notas=tx, truco_para_imitar=tx), )
E["required"] = list(E["properties"])
P = ("Eres director de animación infantil, muy exigente y exacto. Mira y escucha este tramo completo (niños de 2 a 6 años). Anota con tiempo MM:SS del video todo lo pedido, en español y en pocas palabras. "
     "Las notas van de 0 a 10 comparando con las mejores series (Bluey, Masha y el Oso): 10 es ese nivel, 5 es aceptable. No inventes: si no lo ves, no lo pongas.")


def tramo(a):
    i, t0, t1 = a
    for k in range(9):
        r, tk = ver("https://www.youtube.com/watch?v=" + i, P, t0, t1, ("gemini-3.5-flash", "gemini-3.5-flash", "gemini-3-flash-preview")[k % 3], esquema=E, t=290)
        try:
            d = json.loads(r); d.update(t0=t0, t1=t1, tk=tk); return i, d
        except Exception:
            err = r[:160]; time.sleep(25 if "429" in r or "503" in r else 4)
    print("SIN DATOS", i, t0, err, flush=True); return i, None


if __name__ == "__main__":
    c = sys.argv[1]; os.makedirs(c, exist_ok=True); tareas, res = [], {}
    for x in sys.argv[2:]:
        i, d = x.rsplit(":", 1); f = f"{c}/c_{i}.json"; res[i] = json.load(open(f)) if os.path.exists(f) else []
        ya = {r["t0"] for r in res[i]}; tareas += [(i, a, min(a + 180, int(d))) for a in range(0, int(d) - 20, 180) if a not in ya]
    print(len(tareas), "tramos", flush=True)
    with T(5) as p:
        for i, d in p.map(tramo, tareas):
            if d:
                res[i] = sorted(res[i] + [d], key=lambda r: r["t0"]); json.dump(res[i], open(f"{c}/c_{i}.json", "w"), ensure_ascii=False); print(i, d["t0"], d["tk"], flush=True)
