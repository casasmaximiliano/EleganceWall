"""Puesta en escena: dónde y cómo aparece cada objeto de la historia (no flotando en el cielo, sino en la escena).

STAGE[(día, escena)] = lista de objetos. Cada objeto es un dict con "em" (emoji) y "mode":
- "on":     pegado al cuerpo de un personaje ("who"); "at" = (dx, dy) en fracciones de su ancho/alto
            desde el centro horizontal y la parte de arriba; "size" en fracción de su alto; "rot" en grados.
- "ground": apoyado en el piso con sombra; "x" en fracción del ancho; "size" en fracción del alto de la imagen.
- "front":  delante de un personaje (bañera, cama); "hide" = cuánto se hunde el personaje detrás.
- "orbit":  vuela alrededor de la cabeza de un personaje ("n" copias).
- "rise":   burbujas que suben por toda la escena ("n" copias).
- "puddle": charco de barro o agua en el piso ("x", "w", "col").
- "river":  un río que cruza el piso.
- "sparkle": brillitos alrededor de un personaje.
Todos aceptan "from" (número de frase de la escena desde la que aparece; por defecto 0).
- "guest":  suma un invitado 3D a la escena aunque no hable ("name").
Si una escena tiene puesta en escena, sus emojis «sueltos» no se dibujan.

Mundo 3D (episodios/mundo.py, contrato en mundo3d.md); solo si el tema tiene vistas en BOMBOLIN_VISTAS:
- "mundo":  la escena usa el mundo 3D (personajes parados en el piso, tapados por los muebles, varias cámaras).
- "pos":    dónde arranca alguien: dict(mode="pos", who="TOTO", at="cama") o at=(x, y) en el mundo. Los que no
            tienen "pos" se reparten solos en el piso visible sin taparse.
- "walk":   camina hasta un lugar cuando empieza la frase "frm": dict(mode="walk", who="TOTO", to="cama", frm=1)
            (opcionales: "dur" en segundos, "vel" en alturas por segundo, "delay"). Esquiva salir del piso.
- "cam":    desde la frase "frm" se ve desde otra vista: dict(mode="cam", vista="izq", frm=2) (general, izq, der,
            detalle); "trans" = "circulo" (por defecto) o "corte".
- Los "ground" en una escena del mundo se apoyan en su punto del piso (o en at="lugar"); "on", "front" y "orbit"
  siguen al personaje y los tapa lo mismo que a él.
- "escondido=True" en "pos" o "walk": está escondido a propósito (detrás de la cama); alcanza con que se le vean
  los ojos y no se lo busca como el que escucha. "solo=True" en "cam": plano de uno solo a propósito.

- "walk" con correr=True: va corriendo (más rápido y con el ciclo de correr si están las capas de costado).
- "race3d": carrera por los carriles de la pista 3D (tema «pista»); ver mundo3d.md. Si la pista no está, se usa el
  dict(mode="race") de la escena. "solo3d=True" / "solo25d=True": el objeto va solo en uno de los dos modos.
- "on" con detras=True (o False): el objeto va detrás del cuerpo (un mástil que sostiene); si no se dice, se decide
  solo (un objeto largo que cruza el cuerpo va detrás). Los objetos pegados se dibujan con su personaje: el de
  adelante los tapa, y si atravesarían a otro personaje pasan a la otra mano.

Reglas de puesta en escena en el mundo 3D (el motor elige vista y plano por frase y avisa con «AVISO mundo» lo que
no puede resolver; auditoria.py los cuenta):
- Las frases importantes de los personajes chicos (Lula, Zumbi) van en la vista donde estén cerca de la cámara, o
  se los acerca antes de hablar (un "walk" en la frase anterior). Lejos (en la ventana, al fondo) quedan chiquitos
  y el primer plano no llega a su meta.
- Evitar que un personaje grande (Bombolín, Abu Tortu, Toto) quede entre la cámara y el que habla: tapa la escena y
  parece que habla él. Ubicar al que habla adelante o a un costado.
- Diálogos largos, mejor con los que hablan cerca entre sí (entran juntos en un plano medio) y no en los dos
  extremos del cuarto.
"""

MUD = (120, 78, 40)
# Lo de Toto sucio: fideos con salsa sobre la cabeza y una media pegada al costado
SPAG = dict(sp="spaghetti", em="🍝", mode="on", who="TOTO", at=(0.06, 0.16), w=0.55, rot=-8, anchor="bottom")
SOCK = dict(sp="sock", em="🧦", mode="on", who="TOTO", at=(0.47, 0.50), w=0.26, rot=-35)
# Toto metido en la bañera llena de espuma
TUB = dict(sp="bathtub", em="🛁", mode="front", who="TOTO", w=1.45, size=0.62, hide=-0.38)  # Toto sentado adentro

# Variantes 3D de Toto (3d/variantes.py): el personaje y sus objetos modelados juntos, con la misma luz
SUCIO = dict(mode="variant", who="TOTO", name="sucio")
BANERA = dict(mode="variant", who="TOTO", name="banera")
CAMA = dict(mode="variant", who="TOTO", name="cama")
LIMPIO = dict(mode="variant", who="TOTO", name="limpio")

# Bombolín sostiene la cometa que vuela arriba a su derecha
KITE = dict(sp="kite", em="🪁", mode="on", who="PIPO", at=(0.95, -0.55), w=0.75, rot=-12)

STAGE = {
    # Día 2: ¡Toto no quiere bañarse!  ("sp" = objeto 3D de 3d/objetos.py; "em" = emoji de respaldo)
    (2, 0): [dict(sp="sponge", em="🧽", mode="ground", x=0.22, size=0.11),
             dict(em="🫧", mode="rise", n=6), dict(CAMA, frm=1)],
    (2, 1): [SUCIO],
    (2, 2): [SUCIO, dict(sp="fly", em="🪰", mode="orbit", who="TOTO", n=3, size=0.07)],
    (2, 3): [SUCIO, dict(sp="fly", em="🪰", mode="orbit", who="TOTO", n=2, size=0.07),
             dict(em="💦", mode="orbit", who="G:Pájaro", n=3, size=0.09, frm=2)],
    (2, 4): [SUCIO, dict(mode="puddle", x=0.38, w=0.22, col=MUD, back=True),
             dict(em="🐷", mode="ground", x=0.38, size=0.17, back=True)],
    (2, 5): [SUCIO, dict(mode="river"), dict(em="🌴", mode="ground", x=0.92, size=0.42, back=True)],
    (2, 6): [SUCIO, dict(mode="puddle", x=0.83, w=0.30, col=MUD),
             dict(sp="mudball", em="🟤", mode="orbit", who="G:Elefante", n=4, size=0.05, frm=2),
             dict(em="💦", mode="orbit", who="G:Elefante", n=2, size=0.09, frm=2)],
    (2, 8): [SUCIO, dict(em="🫧", mode="rise", n=6),
             dict(sp="soap", em="🧼", mode="ground", x=0.5, size=0.10)],
    (2, 9): [BANERA, dict(mode="theme", name="bath"), dict(em="🫧", mode="rise", n=6)],
    (2, 10): [BANERA, dict(mode="theme", name="bath"),
              dict(em="🫧", mode="on", size=0.20, who="TOTO", at=(0.0, 0.42), frm=2),
              dict(em="🫧", mode="rise", n=6)],
    (2, 11): [LIMPIO, dict(mode="theme", name="bath"),
              dict(sp="lotion", em="🧴", mode="ground", x=0.12, size=0.16),
              dict(sp="comb", em="🪮", mode="on", who="TOTO", at=(0.18, 0.06), w=0.36, rot=25, anchor="bottom")],
    (2, 12): [LIMPIO, dict(sp="sock", em="🧦", mode="ground", x=0.86, size=0.16, frm=1)],

    # Día 3: Lula tiene miedo de la tormenta
    (3, 0): [KITE],
    (3, 1): [KITE, dict(sp="raincloud", em="🌧️", mode="sky", x=0.82, y=0.16, size=0.18),
             dict(sp="raincloud", em="🌧️", mode="sky", x=0.64, y=0.10, size=0.13)],
    (3, 2): [dict(sp="raincloud", em="🌧️", mode="sky", x=0.5, y=0.26, size=0.30), dict(mode="rain", n=70),
             dict(mode="flash", lines=[0, 2])],
    (3, 3): [dict(mode="rain", n=40), dict(sp="teddy", em="🧸", mode="ground", x=0.9, size=0.17)],
    (3, 4): [dict(mode="dark", alpha=175), dict(sp="flashlight", em="🔦", mode="on", who="TOTO", at=(0.62, 0.48), w=0.85, frm=1),
             dict(sp="book", em="📖", mode="ground", x=0.1, size=0.12, frm=1)],
    (3, 5): [dict(mode="dark", alpha=120), dict(sp="teddy", em="🧸", mode="on", who="PIPO", at=(0.05, 0.62), w=0.55, frm=2)],
    (3, 6): [dict(mode="flash", lines=[0, 2]), dict(sp="teddy", em="🧸", mode="ground", x=0.9, size=0.15)],
    (3, 8): [dict(mode="flash", lines=[0]), dict(sp="teddy", em="🧸", mode="on", who="LULA", at=(0.0, 0.75), w=0.4)],
    (3, 9): [dict(mode="rain", n=25), dict(sp="umbrella", em="☂️", mode="ground", x=0.08, size=0.22)],
    (3, 10): [dict(sp="rainbow", em="🌈", mode="sky", x=0.5, y=0.2, size=0.32, frm=1), dict(mode="sparkle", who="LULA", frm=2)],
    (3, 11): [dict(sp="rainbow", em="🌈", mode="sky", x=0.5, y=0.2, size=0.32), KITE],
    (3, 12): [dict(mode="puddle", x=0.30, w=0.20, col=(80, 160, 240)), dict(mode="puddle", x=0.72, w=0.24, col=(80, 160, 240)),
              dict(em="💦", mode="orbit", who="ZUMBI", n=3, size=0.06, frm=1),
              dict(sp="rainbow", em="🌈", mode="sky", x=0.5, y=0.16, size=0.24)],

    # Día 4: La gran carrera de Zumbi — en la pista que se mueve (mode="race": v = velocidad de cada frase, en
    # pantallas por segundo; lead = corrimiento de cada corredor; world = objeto pegado a la pista)
    (4, 0): [dict(mode="race", v=[0.0]),
             dict(sp="start_line", em="🏁", mode="ground", x=0.5, size=0.1),
             dict(sp="flower_big", em="🌸", mode="ground", x=0.1, size=0.2)],
    (4, 1): [dict(mode="race", v=[0.0]),
             dict(sp="sneakers", em="👟", mode="ground", x=0.14, size=0.1),
             dict(sp="banana", em="🍌", mode="on", who="ZUMBI", at=(0.0, 0.5), w=0.45, rot=-20, frm=2)],
    (4, 2): [dict(mode="race", v=[0.0], lead=dict(ZUMBI=[0.0, 0.32, 0.32, 0.0])),
             dict(sp="start_line", em="🏁", mode="ground", x=0.5, size=0.1),
             dict(sp="flag", em="🚩", mode="on", who="ABU", at=(0.2, -0.05), w=0.45, rot=10, detras=True)],
    # (4,3), (4,4) y (4,11): en la pista 3D (race3d: corren de verdad por sus carriles, la cámara los sigue y cambia
    # de ángulo; carril 0 = el más cercano a la cámara de costado). Si la pista no está, queda el dict(mode="race").
    (4, 3): [dict(mode="mundo"),
             dict(mode="race3d", v0=0.0, v=[0.0, 5.0], tramo=(0.052, 0.30), corredores=["PIPO", "ZUMBI", "TOTO"],
                  carril={"ZUMBI": 0, "PIPO": 1, "TOTO": 2}, lead=dict(TOTO=[0.0, -2.5], ZUMBI=[0.0, 0.6]),
                  vuelo={"ZUMBI": 0.35}),
             # la largada de 3/4 de frente (en «seguimiento» el poste cercano de la largada cruza las caras al
             # arrancar, y en «largada» se los vería de espalda: esas capas todavía no están)
             dict(mode="cam", vista="izq", frm=0),
             dict(mode="pos", who="ABU", at=(-21.5, 5.8), libre=True),  # da la largada del otro lado: no tapa
             dict(mode="race", v=[0.0, 0.32], lead=dict(TOTO=[0.0, -0.06], ZUMBI=[0.0, 0.06])),
             dict(sp="start_line", em="🏁", mode="ground", x=0.5, size=0.1, world="start", solo25d=True),
             dict(sp="flag", em="🚩", mode="on", who="ABU", at=(0.2, -0.05), w=0.45, rot=10, detras=True)],
    (4, 4): [dict(mode="mundo"),
             dict(mode="race3d", v0=5.0, v=[6.0, 5.0, 5.0], tramo=(0.30, 0.62),
                  corredores=["PIPO", "ZUMBI", "G:Guepardo"], carril={"ZUMBI": 0, "PIPO": 1, "G:Guepardo": 2},
                  lead={"G:Guepardo": [3.0, 2.2, 1.8]}, vuelo={"ZUMBI": 0.35}),
             dict(mode="race", v0=0.35, v=[0.45, 0.35, 0.35], lead={"G:Guepardo": [0.0]}),
             dict(sp="wind", em="💨", mode="sky", x=0.2, y=0.45, size=0.16, solo25d=True)],
    (4, 5): [dict(mode="race", v0=0.32, v=[0.32]),
             dict(sp="flower_big", em="🌸", mode="ground", x=0.08, size=0.18, back=True, world="start")],
    (4, 6): [dict(sp="car", em="🚗", mode="ground", x=0.8, size=0.16, frm=0)],
    (4, 7): [dict(mode="race", v0=0.4, v=[0.45, 0.0, 0.0], lead={"G:Mariquita": [1.2, 0.0, 0.0]}),
             dict(mode="guest", name="Mariquita")],
    (4, 8): [dict(mode="race", v=[0.0]),
             dict(sp="water_bottle", em="💧", mode="on", who="PIPO", at=(0.42, 0.45), w=0.28, rot=-10)],
    (4, 9): [dict(mode="race", v=[0.0, 0.1, 0.14]),
             dict(sp="leaves", em="🍃", mode="ground", x=0.12, size=0.1, world="start")],
    (4, 10): [dict(mode="race", v0=0.14, v=[0.14], lead=dict(TOTO=[-0.45, 0.0, 0.0]))],
    (4, 11): [dict(mode="mundo"),
              dict(mode="race3d", v0=5.0, stop_at=2.6, tramo=(0.80, 0.955),
                   corredores=["PIPO", "ZUMBI", "ABU", "TOTO"], carril={"ZUMBI": 0, "PIPO": 1, "TOTO": 2, "ABU": 3},
                   vuelo={"ZUMBI": 0.35}),
              dict(mode="pos", who="LULA", at=(21.0, -4.6), libre=True),  # antes de la meta: se la ve desde la llegada
              dict(mode="race", v0=0.8, stop_at=1.4),
              dict(sp="finish", em="🏁", mode="ground", x=0.5, size=0.42, back=True, world="end", solo25d=True),
              dict(sp="confetti", em="🎉", mode="sky", x=0.5, y=0.2, size=0.3, frm=0),
              dict(sp="medal", em="🏅", mode="on", who="ZUMBI", at=(0.0, 0.55), w=0.3, frm=1)],
    # Día 5: ¿Dónde está el cepillo de Toto? — en el mundo 3D (la casa como una habitación: caminan y cambia la cámara)
    (5, 0): [dict(mode="mundo"), dict(mode="pos", who="PIPO", at="puerta"), dict(mode="pos", who="TOTO", at="cama"),
             dict(mode="walk", who="PIPO", to="alfombra", frm=0), dict(mode="walk", who="TOTO", to="frente", frm=1),
             dict(sp="toothbrush", em="🪥", mode="on", who="PIPO", at=(0.42, 0.45), w=0.35, rot=-20)],
    (5, 1): [dict(mode="mundo"), dict(mode="pos", who="PIPO", at="alfombra"), dict(mode="pos", who="TOTO", at="frente"),
             dict(mode="walk", who="TOTO", to="juguetes", frm=0), dict(mode="cam", vista="izq", frm=1),
             dict(sp="teddy", em="🧸", mode="ground", at="juguetes", alto=0.9, frm=1, mostrar=True),
             dict(sp="car", em="🚗", mode="ground", at="baul", alto=0.6, frm=1, mostrar=True),
             dict(sp="sock", em="🧦", mode="ground", at="detras_puf", alto=0.5, frm=1, mostrar=True)],
    (5, 2): [dict(mode="mundo"), dict(mode="pos", who="PIPO", at="alfombra"), dict(mode="pos", who="TOTO", at="juguetes"),
             dict(mode="pos", who="ZUMBI", at="frente"),
             dict(mode="walk", who="TOTO", to="cama", frm=0), dict(mode="cam", vista="detalle", frm=1),
             dict(sp="sock", em="🧦", mode="ground", at="cabecera", alto=0.75, frm=1, mostrar=True),
             dict(sp="apple", em="🍎", mode="ground", at="cama", alto=0.75, frm=1, mostrar=True),
             dict(mode="walk", who="PIPO", to="lampara", frm=1)],
    (5, 3): [dict(mode="mundo"), dict(mode="pos", who="PIPO", at="alfombra"), dict(mode="pos", who="TOTO", at="cama"),
             dict(mode="walk", who="TOTO", to="puerta", frm=0), dict(mode="cam", vista="izq", frm=1),
             dict(sp="cookie", em="🍪", mode="on", who="TOTO", at=(0.42, 0.5), w=0.3, frm=1)],
    (5, 4): [dict(mode="mundo"), dict(mode="guest", name="Perrito"),
             dict(sp="bone", em="🦴", mode="ground", at="camino", alto=0.5, frm=2, mostrar=True)],
    (5, 5): [dict(mode="mundo"), dict(mode="pos", who="ABU", at="puerta"), dict(mode="pos", who="PIPO", at="alfombra"),
             dict(mode="pos", who="TOTO", at="centro"), dict(mode="walk", who="ABU", to="frente", frm=0),
             dict(sp="tooth", em="🦷", mode="sky", x=0.5, y=0.22, size=0.16, frm=2)],
    (5, 8): [dict(mode="mundo"), dict(mode="pos", who="PIPO", at="alfombra"), dict(mode="pos", who="TOTO", at="centro"),
             dict(sp="toothbrush", em="🪥", mode="on", who="TOTO", at=(0.15, 0.02), w=0.35, rot=60),
             dict(sp="sock", em="🧦", mode="on", who="TOTO", at=(-0.2, 0.05), w=0.25, rot=-20)],
    (5, 9): [dict(mode="mundo"), dict(mode="theme", name="bath"), dict(mode="pos", who="PIPO", at="lavabo"),
             dict(mode="pos", who="TOTO", at="banquito"), dict(mode="cam", vista="detalle", frm=0),
             dict(sp="toothbrush", em="🪥", mode="on", who="PIPO", at=(0.42, 0.45), w=0.35, rot=-20),
             dict(sp="toothbrush", em="🪥", mode="on", who="TOTO", at=(0.42, 0.5), w=0.3, rot=-20),
             dict(sp="bubble", em="🫧", mode="rise", n=10, frm=1)],
    (5, 10): [dict(mode="sparkle", who="TOTO"), dict(sp="toothbrush", em="🪥", mode="ground", x=0.85, size=0.14, frm=1)],
    (5, 11): [dict(mode="variant", who="TOTO", name="cama"), dict(sp="moon", em="🌙", mode="sky", x=0.82, y=0.18, size=0.16)],
    # Día 10: el reno perdido en Nochebuena — en la nieve del mundo 3D
    (10, 0): [dict(mode="mundo"), dict(mode="theme", name="snow"), dict(mode="pos", who="PIPO", at="izquierda"), dict(mode="pos", who="LULA", at="frente"),
              dict(mode="walk", who="PIPO", to="centro", frm=0, correr=True),
              dict(sp="xmas_tree", em="🎄", mode="ground", at="junto_iglu", alto=3.4)],
    (10, 1): [dict(mode="mundo"), dict(mode="theme", name="snow"), dict(mode="cam", vista="lago", frm=0), dict(mode="pos", who="G:Reno", at="orilla_lago"),
              dict(mode="pos", who="PIPO", at="junto_pinguino"), dict(mode="pos", who="LULA", at="pinguinos"),
              dict(mode="walk", who="G:Reno", to="pinguino", frm=0)],
    (10, 2): [dict(mode="mundo"), dict(mode="theme", name="snow"), dict(mode="cam", vista="der", frm=0), dict(mode="pos", who="G:Reno", at="centro"),
              dict(mode="pos", who="PIPO", at="izquierda"), dict(mode="pos", who="LULA", at="frente")],
    (10, 4): [dict(mode="mundo"), dict(mode="theme", name="snow"), dict(mode="cam", vista="detalle", frm=0), dict(mode="pos", who="G:Reno", at="abajo_loma"),
              dict(mode="pos", who="PIPO", at="detras_monton"), dict(mode="pos", who="LULA", at="mitad_loma"),
              dict(sp="leaf", em="🌿", mode="ground", at="abajo_loma", alto=0.4, mostrar=True),
              dict(mode="walk", who="G:Reno", to="mitad_loma", frm=1, correr=True)],
    (10, 5): [dict(mode="mundo"), dict(mode="theme", name="snow"), dict(mode="pos", who="TOTO", at="frente"), dict(mode="pos", who="G:Reno", at="centro"),
              dict(mode="pos", who="ZUMBI", at="izquierda"), dict(mode="pos", who="PIPO", at="derecha"),
              dict(mode="pos", who="ABU", at="junto_iglu"), dict(mode="pos", who="LULA", at="fondo"),
              dict(sp="plate", em="🍽", mode="ground", at="frente", alto=0.35, frm=2, mostrar=True),
              dict(sp="cookie", em="🍪", mode="on", who="ZUMBI", at=(0.0, 0.85), w=0.3, frm=2)],
    (10, 6): [dict(mode="mundo"), dict(mode="theme", name="snow"), dict(mode="pos", who="ABU", at="centro"), dict(mode="pos", who="G:Reno", at="frente"),
              dict(mode="pos", who="TOTO", at="derecha"), dict(mode="pos", who="ZUMBI", at="izquierda"),
              dict(mode="pos", who="PIPO", at="junto_iglu"), dict(mode="pos", who="LULA", at="fondo"),
              dict(sp="xmas_tree", em="🎄", mode="ground", at="junto_pinguino", alto=3.4),
              dict(sp="confetti", em="🎉", mode="sky", x=0.5, y=0.2, size=0.3, frm=1)],
    (10, 7): [dict(mode="mundo"), dict(mode="pos", who="G:Reno", at="camino"), dict(mode="pos", who="PIPO", at="centro"),
              dict(mode="pos", who="LULA", at="izquierda"), dict(mode="walk", who="G:Reno", to="lejos", frm=1)],
    # Día 9: ¡Ya llega la Navidad! — en la nieve del mundo 3D, con el árbol de Navidad en el centro
    (9, 0): [dict(mode="mundo"), dict(mode="theme", name="snow"), dict(mode="pos", who="PIPO", at="izquierda"), dict(mode="pos", who="TOTO", at="derecha"),
             dict(sp="xmas_tree", em="🎄", mode="ground", at="centro", alto=3.4, mostrar=True),
             dict(mode="walk", who="PIPO", to="frente", frm=0, correr=True)],
    (9, 1): [dict(mode="mundo"), dict(mode="theme", name="snow"), dict(mode="pos", who="PIPO", at="frente"), dict(mode="pos", who="TOTO", at="derecha"),
             dict(mode="pos", who="ZUMBI", at="izquierda"),
             dict(sp="xmas_tree", em="🎄", mode="ground", at="centro", alto=3.4, mostrar=True),
             dict(sp="star", em="⭐", mode="on", who="ZUMBI", at=(0.0, 0.85), w=0.4, frm=0),
             dict(sp="ornament", em="🔴", mode="on", who="PIPO", at=(0.42, 0.45), w=0.25, frm=1)],
    (9, 2): [dict(mode="mundo"), dict(mode="theme", name="snow"), dict(mode="pos", who="LULA", at="frente"), dict(mode="pos", who="TOTO", at="derecha"),
             dict(mode="pos", who="PIPO", at="izquierda"),
             dict(sp="xmas_tree", em="🎄", mode="ground", at="centro", alto=3.4),
             dict(sp="gift", em="🎁", mode="ground", at="frente", alto=0.45, mostrar=True)],
    (9, 4): [dict(mode="mundo"), dict(mode="theme", name="snow"), dict(mode="pos", who="PIPO", at="frente"), dict(mode="pos", who="ZUMBI", at="izquierda"),
             dict(mode="pos", who="LULA", at="derecha"), dict(mode="pos", who="TOTO", at="centro"),
             dict(sp="paints", em="🎨", mode="ground", at="frente", alto=0.35, mostrar=True),
             dict(sp="scissors", em="✂", mode="on", who="PIPO", at=(0.42, 0.45), w=0.3, frm=0)],
    (9, 5): [dict(mode="mundo"), dict(mode="theme", name="snow"), dict(mode="pos", who="ABU", at="centro"), dict(mode="pos", who="PIPO", at="frente"),
             dict(mode="pos", who="TOTO", at="derecha"), dict(mode="pos", who="ZUMBI", at="izquierda"),
             dict(mode="pos", who="LULA", at="fondo"),
             dict(sp="gift", em="🎁", mode="on", who="PIPO", at=(0.42, 0.45), w=0.35, frm=0)],
    (9, 6): [dict(mode="mundo"), dict(mode="theme", name="snow"), dict(mode="pos", who="ABU", at="centro"), dict(mode="pos", who="PIPO", at="frente"),
             dict(mode="pos", who="TOTO", at="derecha"), dict(mode="pos", who="ZUMBI", at="izquierda"),
             dict(mode="pos", who="LULA", at="fondo"),
             dict(sp="xmas_tree", em="🎄", mode="ground", at="junto_iglu", alto=3.4),
             dict(sp="confetti", em="🎉", mode="sky", x=0.5, y=0.2, size=0.3, frm=0)],
    # Día 8: la cueva del eco (la cueva todavía no tiene mundo 3D: escenas en 2.5D)
    (8, 0): [dict(sp="flashlight", em="🔦", mode="on", who="PIPO", at=(0.42, 0.45), w=0.32, rot=-20)],
    (8, 1): [dict(sp="flashlight", em="🔦", mode="on", who="PIPO", at=(0.42, 0.45), w=0.32, rot=-20),
             dict(mode="sparkle", who="TOTO")],
    (8, 2): [dict(sp="flashlight", em="🔦", mode="on", who="PIPO", at=(0.42, 0.45), w=0.32, rot=-20)],
    (8, 3): [dict(sp="flashlight", em="🔦", mode="on", who="PIPO", at=(0.42, 0.45), w=0.32, rot=-20)],
    (8, 7): [dict(sp="crystal", em="💎", mode="ground", x=0.85, size=0.16, back=True)],
    (8, 10): [dict(sp="flashlight", em="🔦", mode="on", who="PIPO", at=(0.42, 0.45), w=0.32, rot=-20)],
    (8, 4): [dict(sp="flashlight", em="🔦", mode="on", who="PIPO", at=(0.42, 0.45), w=0.32, rot=-20, frm=2)],
    (8, 6): [dict(sp="drop", em="💧", mode="on", who="TOTO", at=(0.0, -0.12), w=0.14, frm=0)],
    (8, 8): [dict(mode="sparkle", who="PIPO")],
    (8, 9): [dict(sp="flashlight", em="🔦", mode="on", who="PIPO", at=(0.42, 0.45), w=0.32, rot=-20)],
    (8, 11): [dict(mode="sparkle", who="G:Murciélago")],  # el fondo de noche ya tiene luna
    # Día 7: ¡Feliz cumple, Abu Tortu! — fiesta sorpresa (pradera y habitación del mundo 3D)
    (7, 0): [dict(mode="mundo"), dict(mode="pos", who="PIPO", at="centro"), dict(mode="pos", who="TOTO", at="derecha"),
             dict(mode="pos", who="ZUMBI", at="frente"), dict(mode="pos", who="LULA", at="izquierda"),
             dict(sp="balloon", em="🎈", mode="on", who="PIPO", at=(0.42, 0.40), w=0.35, frm=0)],
    (7, 1): [dict(mode="mundo"), dict(mode="pos", who="PIPO", at="centro"), dict(mode="pos", who="TOTO", at="derecha"),
             dict(mode="pos", who="ZUMBI", at="frente"), dict(mode="pos", who="LULA", at="izquierda"),
             dict(sp="list", em="📝", mode="on", who="PIPO", at=(0.42, 0.45), w=0.35, frm=0),
             dict(mode="walk", who="ZUMBI", to="junto_arbol", frm=1),
             dict(sp="music_notes", em="🎵", mode="orbit", who="LULA", n=2, size=0.08, frm=2)],
    (7, 3): [dict(mode="mundo"), dict(mode="pos", who="PIPO", at="alfombra"), dict(mode="pos", who="TOTO", at="centro"),
             dict(mode="walk", who="TOTO", to="cama", frm=0),
             dict(sp="garland", em="🎊", mode="sky", x=0.5, y=0.12, size=0.14, frm=0),
             dict(sp="balloon", em="🎈", mode="ground", at="mesita", alto=0.9, frm=0, mostrar=True),
             dict(sp="sock", em="🧦", mode="on", who="TOTO", at=(0.42, 0.45), w=0.28, rot=-20, frm=1)],
    (7, 4): [dict(mode="mundo"), dict(mode="pos", who="LULA", at="frente"), dict(mode="pos", who="PIPO", at="alfombra"),
             dict(mode="pos", who="ZUMBI", at="centro"),
             dict(sp="keyboard", em="🎹", mode="ground", at="frente", alto=0.45, frm=0, mostrar=True),
             dict(sp="music_notes", em="🎵", mode="orbit", who="LULA", n=2, size=0.08, frm=0)],
    (7, 5): [dict(mode="mundo"), dict(mode="pos", who="PIPO", at="alfombra"), dict(mode="pos", who="TOTO", at="centro"),
             dict(mode="pos", who="G:Pájaro", at="frente"),
             dict(sp="balloon_blue", em="🔵", mode="ground", at="mesita", alto=0.9, frm=1, mostrar=True),
             dict(sp="balloon_blue", em="🔵", mode="ground", at="juguetes", alto=0.9, frm=1)],
    (7, 6): [dict(mode="mundo"), dict(mode="pos", who="LULA", at="mesita"), dict(mode="pos", who="PIPO", at="alfombra"),
             dict(sp="cake_wet", em="🎂", mode="ground", at="mesita", alto=0.85, frm=0, mostrar=True)],
    (7, 7): [dict(mode="mundo"), dict(mode="pos", who="PIPO", at="alfombra"), dict(mode="pos", who="LULA", at="izquierda"),
             dict(mode="pos", who="TOTO", at="centro"),
             dict(sp="fruit_cake", em="🎂", mode="ground", at="mesita", alto=0.85, frm=0, mostrar=True),
             dict(sp="strawberry", em="🍓", mode="on", who="TOTO", at=(0.42, 0.45), w=0.22, frm=1)],
    (7, 8): [dict(mode="mundo"), dict(mode="pos", who="ZUMBI", at="frente"), dict(mode="pos", who="PIPO", at="alfombra"),
             dict(sp="paints", em="🎨", mode="ground", at="frente", alto=0.35, frm=0, mostrar=True),
             dict(sp="painted_rock", em="🪨", mode="on", who="ZUMBI", at=(0.0, 0.85), w=0.35, frm=0)],
    (7, 9): [dict(mode="mundo"), dict(mode="pos", who="ZUMBI", at="lejos"), dict(mode="pos", who="PIPO", at="centro"),
             dict(mode="walk", who="ZUMBI", to="frente", frm=0, correr=True),
             dict(mode="walk", who="PIPO", to="izquierda", frm=1, correr=True)],
    (7, 10): [dict(mode="mundo"), dict(mode="pos", who="ABU", at="puerta"), dict(mode="pos", who="PIPO", at="alfombra"),
              dict(mode="pos", who="TOTO", at="derecha"), dict(mode="pos", who="ZUMBI", at="frente"),
              dict(mode="pos", who="LULA", at="izquierda"), dict(mode="walk", who="ABU", to="centro", frm=0),
              dict(sp="confetti", em="🎉", mode="sky", x=0.5, y=0.2, size=0.3, frm=0),
              dict(sp="fruit_cake", em="🎂", mode="ground", at="mesita", alto=0.85, frm=0),
              dict(sp="painted_rock", em="🪨", mode="on", who="ZUMBI", at=(0.0, 0.85), w=0.35, frm=2)],
    (7, 11): [dict(mode="mundo"), dict(mode="pos", who="ABU", at="centro"), dict(mode="pos", who="PIPO", at="alfombra"),
              dict(mode="pos", who="TOTO", at="juguetes"), dict(mode="pos", who="ZUMBI", at="puf"),
              dict(mode="pos", who="LULA", at="izquierda"),
              dict(sp="fruit_cake", em="🎂", mode="ground", at="mesita", alto=0.85, frm=1),
              dict(sp="painted_rock", em="🪨", mode="on", who="ABU", at=(0.4, 0.45), w=0.3, frm=2)],
    # Día 6: Bombolín conoce a los pingüinos — en la nieve del mundo 3D (iglú, trineo, loma con tobogán y lago)
    (6, 0): [dict(mode="mundo"), dict(mode="pos", who="PIPO", at="izquierda"), dict(mode="pos", who="ZUMBI", at="frente"),
             dict(mode="walk", who="PIPO", to="centro", frm=0, correr=True),
             dict(sp="snowflake", em="❄", mode="orbit", who="ZUMBI", n=3, size=0.06, frm=1)],
    (6, 1): [dict(mode="mundo"), dict(mode="pos", who="PIPO", at="centro"), dict(mode="pos", who="TOTO", at="derecha"),
             dict(mode="pos", who="ZUMBI", at="frente"), dict(mode="pos", who="LULA", at="fila_1"),
             dict(mode="walk", who="TOTO", to="muneco", frm=0), dict(mode="walk", who="PIPO", to="ronda", frm=1),
             dict(sp="snowman", em="⛄", mode="ground", at="muneco", alto=1.3, frm=1, mostrar=True),
             dict(sp="carrot", em="🥕", mode="on", who="PIPO", at=(0.42, 0.45), w=0.3, rot=-20, frm=2),
             dict(sp="scarf", em="🧣", mode="on", who="ZUMBI", at=(0.0, 0.55), w=0.5, frm=3)],
    (6, 2): [dict(mode="mundo"), dict(mode="pos", who="PIPO", at="centro"), dict(mode="pos", who="ABU", at="junto_iglu"),
             dict(mode="pos", who="ZUMBI", at="frente"), dict(mode="walk", who="ABU", to="ronda", frm=0),
             dict(sp="snowflake", em="❄", mode="on", who="PIPO", at=(0.42, 0.45), w=0.22, frm=0),
             dict(sp="magnifier", em="🔍", mode="on", who="ABU", at=(0.4, 0.45), w=0.3, rot=-15, frm=1)],
    (6, 3): [dict(mode="mundo"), dict(mode="pos", who="PIPO", at="centro"), dict(mode="pos", who="TOTO", at="izquierda"),
             dict(mode="pos", who="ZUMBI", at="frente"), dict(mode="cam", vista="izq", frm=0),
             dict(mode="walk", who="TOTO", to="trineo", frm=0), dict(mode="walk", who="ZUMBI", to="trineo", frm=1, correr=True),
             dict(sp="sled", em="🛷", mode="ground", at="fila_3", alto=0.5, mostrar=True)],
    (6, 4): [dict(mode="mundo"), dict(mode="cam", vista="izq", frm=0), dict(mode="pos", who="TOTO", at="fila_2"),
             dict(mode="pos", who="ZUMBI", at="trineo"), dict(mode="pos", who="PIPO", at="centro"),
             dict(mode="walk", who="PIPO", to="fila_1", frm=1),
             dict(sp="sled", em="🛷", mode="ground", at="fila_3", alto=0.5)],
    (6, 5): [dict(mode="mundo"), dict(mode="cam", vista="der", frm=0), dict(mode="pos", who="G:Pingüino", at="orilla_lago"),
             dict(mode="pos", who="PIPO", at="centro"), dict(mode="pos", who="ZUMBI", at="derecha"),
             dict(mode="walk", who="G:Pingüino", to="pinguino", frm=0)],
    (6, 7): [dict(mode="mundo"), dict(mode="cam", vista="lago", frm=0), dict(mode="pos", who="G:Pingüino", at="pinguinos"),
             dict(mode="pos", who="PIPO", at="junto_pinguino"), dict(mode="pos", who="ZUMBI", at="orilla_lago"),
             dict(sp="egg", em="🥚", mode="on", who="G:Pingüino", at=(0.0, 0.85), w=0.35, frm=0)],
    (6, 8): [dict(mode="mundo"), dict(mode="cam", vista="detalle", frm=1), dict(mode="pos", who="TOTO", at="mitad_loma"),
             dict(mode="pos", who="ZUMBI", at="detras_monton"), dict(mode="pos", who="PIPO", at="orilla_lago"),
             dict(mode="walk", who="TOTO", to="arriba_loma", frm=1),
             dict(mode="walk", who="TOTO", to="abajo_loma", frm=2, correr=True),
             dict(sp="sled", em="🛷", mode="on", who="TOTO", at=(0.0, 0.92), w=1.15, detras=False, frm=1)],  # se tira en trineo
    (6, 9): [dict(mode="mundo"), dict(mode="cam", vista="detalle", frm=0), dict(mode="pos", who="PIPO", at="arriba_loma"),
             dict(mode="pos", who="TOTO", at="orilla_lago"), dict(mode="pos", who="ZUMBI", at="detras_monton"),
             dict(mode="walk", who="PIPO", to="abajo_loma", frm=0, correr=True),
             dict(sp="sled", em="🛷", mode="on", who="PIPO", at=(0.0, 0.92), w=1.15, detras=False)],
    (6, 10): [dict(mode="mundo"), dict(mode="pos", who="G:Pingüino", at="ronda"), dict(mode="pos", who="PIPO", at="centro"),
              dict(mode="pos", who="TOTO", at="derecha"), dict(mode="pos", who="ZUMBI", at="frente"),
              dict(mode="walk", who="PIPO", to="ronda", frm=0), dict(mode="walk", who="TOTO", to="ronda", frm=0),
              dict(sp="heart", em="💛", mode="sky", x=0.5, y=0.2, size=0.14, frm=1)],
    (6, 11): [dict(mode="mundo"), dict(mode="pos", who="PIPO", at="alfombra"), dict(mode="pos", who="TOTO", at="centro"),
              dict(mode="pos", who="ZUMBI", at="frente"), dict(mode="pos", who="LULA", at="izquierda"),
              dict(sp="mug", em="☕", mode="on", who="TOTO", at=(0.42, 0.5), w=0.3, frm=1),
              dict(sp="mug", em="☕", mode="on", who="PIPO", at=(0.42, 0.45), w=0.3, frm=1),
              dict(sp="scarf", em="🧣", mode="on", who="ZUMBI", at=(0.0, 0.55), w=0.5, frm=0)],

}


# Día 10 rehecho el 5/12: «Ramito, el reno perdido», historia larga y original (eps_10_nuevo.py)
from eps_10_nuevo import STAGE10 as _S10  # noqa: E402
for _k in [k for k in STAGE if k[0] == 10]:
    del STAGE[_k]
STAGE.update({(10, i): v for i, v in _S10.items()})

# Día 11 rehecho el 5/12: «Bombolín no tiene sueño» (eps_11_nuevo.py)
from eps_11_nuevo import STAGE11 as _S11  # noqa: E402
for _k in [k for k in STAGE if k[0] == 11]:
    del STAGE[_k]
STAGE.update({(11, i): v for i, v in _S11.items()})

# Día 12 rehecho el 6/12: «¡Toto no quiere ordenar!» (eps_12_nuevo.py)
from eps_12_nuevo import STAGE12 as _S12  # noqa: E402
for _k in [k for k in STAGE if k[0] == 12]:
    del STAGE[_k]
STAGE.update({(12, i): v for i, v in _S12.items()})

# Día 13 rehecho el 7/12: «¡Zumbi no puede esperar!» (eps_13_nuevo.py)
from eps_13_nuevo import STAGE13 as _S13  # noqa: E402
for _k in [k for k in STAGE if k[0] == 13]:
    del STAGE[_k]
STAGE.update({(13, i): v for i, v in _S13.items()})

# Día 14 (9/12): «¡La pelota es MÍA!» (eps_14_nuevo.py)
from eps_14_nuevo import STAGE14 as _S14  # noqa: E402
for _k in [k for k in STAGE if k[0] == 14]:
    del STAGE[_k]
STAGE.update({(14, i): v for i, v in _S14.items()})

# Día 15 (10/12): «¡Lula está MUY enojada!» (eps_15_nuevo.py)
from eps_15_nuevo import STAGE15 as _S15  # noqa: E402
for _k in [k for k in STAGE if k[0] == 15]:
    del STAGE[_k]
STAGE.update({(15, i): v for i, v in _S15.items()})

# Día 16 (11/12): «¡La figurita se voló!» (eps_16_nuevo.py)
from eps_16_nuevo import STAGE16 as _S16  # noqa: E402
for _k in [k for k in STAGE if k[0] == 16]:
    del STAGE[_k]
STAGE.update({(16, i): v for i, v in _S16.items()})

# Día 17 (12/12): «¡Toto rompió el jarrón!» (eps_17_nuevo.py), el primer episodio largo en dos actos
from eps_17_nuevo import STAGE17 as _S17  # noqa: E402
for _k in [k for k in STAGE if k[0] == 17]:
    del STAGE[_k]
STAGE.update({(17, i): v for i, v in _S17.items()})

# Día 19 (14/12): «¡El muñeco de nieve se movió!» (eps_19_nuevo.py)
from eps_19_nuevo import STAGE19 as _S19  # noqa: E402
for _k in [k for k in STAGE if k[0] == 19]:
    del STAGE[_k]
STAGE.update({(19, i): v for i, v in _S19.items()})

# Día 20 (15/12): «¡Toto quiere TODOS los regalos!» (eps_20_nuevo.py)
from eps_20_nuevo import STAGE20 as _S20  # noqa: E402
for _k in [k for k in STAGE if k[0] == 20]:
    del STAGE[_k]
STAGE.update({(20, i): v for i, v in _S20.items()})

# Día 21 (17/12): «¡Se apagaron las luces del árbol!» (eps_21_nuevo.py)
from eps_21_nuevo import STAGE21 as _S21  # noqa: E402
for _k in [k for k in STAGE if k[0] == 21]:
    del STAGE[_k]
STAGE.update({(21, i): v for i, v in _S21.items()})

# Día 22 (18/12): «¡La galleta se escapó!» (eps_22_nuevo.py)
from eps_22_nuevo import STAGE22 as _S22  # noqa: E402
for _k in [k for k in STAGE if k[0] == 22]:
    del STAGE[_k]
STAGE.update({(22, i): v for i, v in _S22.items()})

# Día 23 (19/12): «¡Ramito tiene miedo de volar!» (eps_23_nuevo.py)
from eps_23_nuevo import STAGE23 as _S23  # noqa: E402
for _k in [k for k in STAGE if k[0] == 23]:
    del STAGE[_k]
STAGE.update({(23, i): v for i, v in _S23.items()})

# Día 24 (21/12): «¡La estrella de Toto quedó chueca!» (eps_24_nuevo.py) — primer episodio con trabajos con las manos
from eps_24_nuevo import STAGE24 as _S24  # noqa: E402
for _k in [k for k in STAGE if k[0] == 24]:
    del STAGE[_k]
STAGE.update({(24, i): v for i, v in _S24.items()})

# Día 25 (22/12): «¡Lula le tiene miedo a Papá Noel!» (eps_25_nuevo.py)
from eps_25_nuevo import STAGE25 as _S25  # noqa: E402
for _k in [k for k in STAGE if k[0] == 25]:
    del STAGE[_k]
STAGE.update({(25, i): v for i, v in _S25.items()})

# Día 26 (23/12): «¡Papá Noel se enfermó!» (eps_26_nuevo.py)
from eps_26_nuevo import STAGE26 as _S26  # noqa: E402
for _k in [k for k in STAGE if k[0] == 26]:
    del STAGE[_k]
STAGE.update({(26, i): v for i, v in _S26.items()})

# Día 27 (25/12): «Hay un MONSTRUO en el regalo» (eps_27_nuevo.py)
from eps_27_nuevo import STAGE27 as _S27  # noqa: E402
for _k in [k for k in STAGE if k[0] == 27]:
    del STAGE[_k]
STAGE.update({(27, i): v for i, v in _S27.items()})

# Día 28 (26/12): «¡SHHH! No despiertes al T-REX» (eps_28_nuevo.py)
from eps_28_nuevo import STAGE28 as _S28  # noqa: E402
for _k in [k for k in STAGE if k[0] == 28]:
    del STAGE[_k]
STAGE.update({(28, i): v for i, v in _S28.items()})

# Día 29 (28/12): «Zumbi oyó un RUIDO en la oscuridad» (eps_29_nuevo.py)
from eps_29_nuevo import STAGE29 as _S29  # noqa: E402
for _k in [k for k in STAGE if k[0] == 29]:
    del STAGE[_k]
STAGE.update({(29, i): v for i, v in _S29.items()})

# Día 30 (29/12): «Toto no se anima al TOBOGÁN gigante» (eps_30_nuevo.py)
from eps_30_nuevo import STAGE30 as _S30  # noqa: E402
for _k in [k for k in STAGE if k[0] == 30]:
    del STAGE[_k]
STAGE.update({(30, i): v for i, v in _S30.items()})

# Día 31 (31/12): especial «Se ESCAPÓ el Año Nuevo» (eps_31_nuevo.py)
from eps_31_nuevo import STAGE31 as _S31  # noqa: E402
for _k in [k for k in STAGE if k[0] == 31]:
    del STAGE[_k]
STAGE.update({(31, i): v for i, v in _S31.items()})

# Día 32 (viernes 1/1): «El bebé T-REX no comparte su HELADO» (eps_32_nuevo.py)
from eps_32_nuevo import STAGE32 as _S32  # noqa: E402
for _k in [k for k in STAGE if k[0] == 32]:
    del STAGE[_k]
STAGE.update({(32, i): v for i, v in _S32.items()})

# Día 33 (sábado 2/1): canción nueva «¡Ay, me lastimé!» (eps_33_nuevo.py)
from eps_33_nuevo import STAGE33 as _S33  # noqa: E402
for _k in [k for k in STAGE if k[0] == 33]:
    del STAGE[_k]
STAGE.update({(33, i): v for i, v in _S33.items()})

# Día 34 (lunes 4/1): «Los Reyes Magos perdieron un REGALO» (eps_34_nuevo.py)
from eps_34_nuevo import STAGE34 as _S34  # noqa: E402
for _k in [k for k in STAGE if k[0] == 34]:
    del STAGE[_k]
STAGE.update({(34, i): v for i, v in _S34.items()})

# Día 35 (martes 5/1): «El camello de los Reyes NO quiere caminar» (eps_35_nuevo.py)
from eps_35_nuevo import STAGE35 as _S35  # noqa: E402
for _k in [k for k in STAGE if k[0] == 35]:
    del STAGE[_k]
STAGE.update({(35, i): v for i, v in _S35.items()})
