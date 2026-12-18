"""Día 22 (viernes 18/12): «¡La galleta se escapó!» — historia navideña 100 % original en la COCINA de Abu Tortu.
Versión 2 (16/12, aprobada por el usuario): se suma JENGIBRITO, una galleta de jengibre que cobra vida con la magia
de Navidad (la misma que despertó a Copito) y se escapa por la cocina porque tiene miedo de que se la coman.
Título: «¡La galleta se escapó! 🍪 Galletas de Navidad para Papá Noel | Bombolín y sus amigos» (83 caracteres).
Subnicho «ayudar en la cocina» (manos limpias, el horno quema y lo toca un adulto, las cosas ricas se esperan) +
«el miedo del otro» (Jengibrito corre porque tiene miedo; dejan de perseguirlo y le hablan). Una sola canción.

Estructura (≈11 min): acto 1 = cocinar (gags de Toto cada minuto, el niño se lava, amasa y grita ¡QUEMA, QUEMA!);
canción entera mientras esperan; giro en la mitad = la galleta cobra vida y se escapa (la promesa del título);
acto 2 = persecución por la cocina (debajo de la mesa, hacia el horno → ¡QUEMA, QUEMA!, la harina, el frasco),
lo arrinconan, tiene miedo, se hacen amigos y cuida el plato de Papá Noel. Se resuelve recién al final.
Cambios contra la versión 1: sin tanda quemada ni receta repetida (se sentía repetido), sin repaso «hoy aprendimos
tres cosas» (ahí se va la gente), la canción entra a los ~25 s y la regla del horno se explica cuando aparece el horno.
Regla nueva: ningún tramo de más de 40 s solo de diálogo (siempre música, persecución, golpe gracioso o algo que hace
el niño).

PLAN VISUAL («que quede PERFECTO», pedido del usuario el 16/12; nada de imágenes pegadas, cortes ni parpadeos):
1. Cocina = tema completo del mundo 3D `cocina_navidad` (3d/vistas.py), con profundidad y piso caminable: horno con
   puerta de vidrio y luz naranja, mesada con fregadero, mesa del medio (obstáculo alto ≈ 0,8 → `sobre="mesa"`,
   también mueble para rodearlo y para ESCONDERSE debajo), ventana con nieve (lugar `ventana`, por donde mira Copito),
   frasco de galletas, guirnaldas que titilan. Vistas: general, izq (fregadero), der (horno), detalle (la mesa de
   cerca, para amasar y decorar), ventana y `piso` (cámara baja, para la persecución a la altura de Jengibrito).
   Fondo de respaldo `$BOMBOLIN_BG3D/cocina_navidad_h.png`. Revisor independiente con hojas por vista.
2. TODOS los objetos renderizados dentro del escenario (preparar_escena.py): luz y sombra de la cocina, apoyados en la
   mesa de verdad (sin contorno pegado ni objetos flotando). Revisor para cada modelo (objetos22.py).
3. Jengibrito: modelo 3D con piernas y brazos + ciclo de correr de perfil (10 cuadros por lado) + poses de frente;
   el motor elige el cuadro del ciclo según la velocidad de la caminata (soporte nuevo para invitados con ciclo).
   Si no, un sprite deslizándose = «parece una imagen». Sombra de contacto y oclusión con la mesa.
4. Cambios de objeto (bandeja cruda → dorada, galleta quieta → viva) siempre tapados: puerta del horno que se
   cierra/abre, brillo de magia o nube; nunca un salto de un cuadro al otro.
5. Antes del render final: auditoria.py 0, revisar_acciones.py 0, revisar_objetos.py 0, hoja qa10 sin PISA, cuadros
   de cada persecución con cuadro.py, y detectar_saltos.py sobre el video (sin saltos fuera de canciones y zoom).

FALTA (nada hecho; el usuario avisa cuándo armar): tema 3D + fondo de respaldo; objetos22.py (MODULOS y props3d);
Jengibrito (invitados.py + ciclo de correr + voz JENGIBRITO en ElevenLabs + GUESTS + GUEST_SIZE); canción galletas
(musica, stt, alinear, ESCENAS_GALLETAS; _req.json listo, 100/100); registrar el día (EPS_C, staging, ORIGINAL,
MUSICA 22); voces. Miniatura: Toto con la boca muy abierta + Jengibrito grande corriendo, fondo de la cocina.
"""
import math

from vivos import OBJ

MU = dict(mode="mundo")
CO = dict(mode="theme", name="cocina_navidad")

# lugares de la cocina (coordenadas reales del tema cocina_navidad, 3d/cocina.py)
MESA = (0.0, 2.6)          # la mesa del medio (rect x −2,05..2,05, y 1,45..3,75; alto 0,94; mantel hasta 0,32)
HORNO = (7.4, 6.5)         # delante del horno
DENTRO_HORNO = (7.4, 8.3)  # adentro del horno: la profundidad lo tapa (la bandeja entra y sale sin cortes)
FREGADERO = (-5.0, 6.8)    # delante de la pileta de lavar
VENTANA = (2.6, 7.9)
PUERTA = (-9.6, 1.2)
MESA_RECT = (-2.05, 2.05, 1.45, 3.75)


def _fuera(p, margen=0.45):
    """Nadie se para DENTRO de la mesa: un punto que cae en la mesa pasa detrás (cocinan del otro lado, de frente a
    la cámara, como en un programa de cocina) o al costado si está cerca de una punta."""
    if not isinstance(p, tuple):
        return p
    x0, x1, y0, y1 = MESA_RECT
    x, y = p
    if x0 - margen < x < x1 + margen and y0 - margen < y < y1 + margen:
        if abs(x) > 1.7:
            return (math.copysign(x1 + margen + 0.05, x), min(max(y, y0), y1))
        return (x, y1 + margen + 0.05)
    return p

# objetos 3D que hay que modelar (3d/objetos22.py)
OBJ22 = ["flour22", "egg22", "bowl22", "dough22", "dough22_man", "rollpin22", "cutter22", "cutter22_man",
         "tray22_raw", "tray22_gold", "mitt22", "timer22", "icing22", "plate22", "milk22", "recipe22",
         "sparkle22"]  # sparkle22 = copito de nieve brillante (la magia que entra por la ventana)
# invitado nuevo: G:Jengibrito (galleta de jengibre viva, ~0,55 de alto de Bombolín). NO es un sprite quieto:
# se modela con piernas y brazos y se renderiza un ciclo de correr de perfil (izq/der, 10 cuadros) + poses de
# frente (quieto, miedo, contento, boca abierta/cerrada) para que corra de verdad (ver PLAN VISUAL).


def L(sp, es):
    return (sp, es, es)


def A(who, que, frm, **kw):
    return dict(mode="accion", who=who, que=que, frm=frm, **kw)


def SFX(name, frm, at="inicio"):
    return dict(mode="sfx", name=name, frm=frm, at=at)


def CAM(vista, frm=0, **kw):
    return dict(mode="cam", vista=vista, frm=frm, **kw)


def CARA(who, que, frm, hasta=None):
    return dict(mode="cara", who=who, emo=que, frm=frm, hasta=frm if hasta is None else hasta)


def _cast(*pares):
    return [dict(mode="pos", who=w, at=_fuera(a)) for w, a in pares]


def G(sp, at, alto, frm=0, hasta=None, **kw):
    d = dict(sp=sp, em="•", mode="ground", at=at, alto=alto, frm=frm, **kw)
    if hasta is not None:
        d["hasta"] = hasta
    return d


def M(sp, alto, frm=0, hasta=None, dx=0.0, **kw):
    """Un objeto apoyado sobre la mesa."""
    return G(sp, (MESA[0] + dx, MESA[1]), alto, frm, hasta, sobre="mesa", **kw)


def ON(sp, who, frm=0, hasta=None, at=(0.45, 0.55), w=0.4, **kw):
    d = dict(sp=sp, em="•", mode="on", who=who, at=at, w=w, frm=frm, **kw)
    if hasta is not None:
        d["hasta"] = hasta
    return d



J = "G:Jengibrito"

S22 = [
    # 0 · GANCHO (= primer cuadro): Toto enorme con la boca abierta delante de la masa
    ("room", ["🍪"], "TOTO ABU PIPO", [
        L("TOTO", "¡Uy, uy, uy! ¡Qué rica masa! ¡Ñam!"),
        L("ABU", "¡Toto, no! ¡La masa cruda no se come!"),
        L("PIPO", "¡Ja, ja! ¡Primero hay que hornearla!")]),
    # 1 · la promesa en los primeros 30 s: una galleta de jengibre… ¿cobrará vida?
    ("room", ["👵"], "PIPO ABU ZUMBI LULA TOTO", [
        L("PIPO", "¡Hola! ¡Soy Bombolín! ¡Hoy hacemos galletas para Papá Noel!"),
        L("ABU", "Y una galleta de jengibre muy especial."),
        L("ABU", "Dicen que en Navidad… ¡algunas cobran vida!"),
        L("TOTO", "¿¡Vida!? ¡Uy, uy, uy!"),
        L("LULA", "¡A cantar mientras cocinamos!")]),
    ("SONGCLIP", "galletas", 0.0, 12.0),
    # 3 · paso 1: las manos limpias (Toto salpica a Zumbi)
    ("room", ["🧼"], "ABU TOTO ZUMBI PIPO", [
        L("ABU", "Paso número uno: ¡lavarse las manos!"),
        L("PIPO", "¡Lávate las manos con nosotros! ¡Chas, chas, chas!"),
        L("TOTO", "¡Uy! ¡Yo no tengo manos! ¡Me lavo los cuernitos!"),
        L("TOTO", "¡Splash! ¡Uy, uy, uy! ¡Te mojé, Zumbi!"),
        L("ZUMBI", "¡Zzzí! ¡Ahora soy una abejita mojada! ¡Ja, ja!")]),
    # 4 · la harina (¡achú!)
    ("room", ["📖"], "ABU TOTO LULA PIPO", [
        L("ABU", "Mi receta: harina, huevo, mantequilla y azúcar."),
        L("TOTO", "¡Yo pongo la harina! ¡Fuuu!"),
        L("LULA", "¡Toto, no se sopla! ¡Ay, ay, ay!"),
        L("PIPO", "¡Achú! ¡Estamos todos blancos!"),
        L("LULA", "¡Toto parece un muñeco de nieve! ¡Ja, ja, ja!")]),
    # 5 · el huevo: primero se cae, después sale bien
    ("room", ["🥚"], "ZUMBI LULA ABU TOTO", [
        L("ZUMBI", "¡Zzzí! ¡Yo rompo el huevo! ¡Rapidito!"),
        L("ZUMBI", "¡Uy! ¡Crac! ¡Se me cayó al piso!"),
        L("LULA", "¡No pasa nada, Zumbi! ¡Prueba otra vez!"),
        L("ABU", "Despacito, en el borde del bol. Toc, toc…"),
        L("ZUMBI", "¡Crac! ¡Ahora sí! ¡Adentro del bol!")]),
    # 6 · mezclar: la masa vuela a la cabeza de Toto
    ("room", ["🥣"], "TOTO ABU PIPO ZUMBI", [
        L("TOTO", "¡Yo mezclo! ¡Rápido, rápido, rápido!"),
        L("ABU", "¡Más despacio, Toto!"),
        L("TOTO", "¡Uy, uy, uy! ¡La masa voló!"),
        L("PIPO", "¡Toto tiene masa en la cabeza! ¡Ja, ja, ja!"),
        L("ZUMBI", "¡Zzzí! ¡Un gorrito de masa!")]),
    # 7 · amasar (el niño amasa) y el rodillo
    ("room", ["👐"], "PIPO ABU LULA TOTO", [
        L("ABU", "Ahora se amasa. ¡Aprieto, doblo, aprieto!"),
        L("PIPO", "¡Amasa con nosotros! ¡Plas, plas, plas!"),
        L("TOTO", "¡Yo amaso con la panza! ¡Plof, plof!"),
        L("PIPO", "¡Y ahora el rodillo! Ruedo, ruedo… ¡qué plana!"),
        L("LULA", "¡Plana como una alfombra!")]),
    # 8 · los moldes (pregunta y respuesta enseguida) y el hombrecito de jengibre
    ("room", ["⭐"], "ABU LULA PIPO ZUMBI TOTO", [
        L("ABU", "¡Los moldes! ¿Qué forma es esta?"),
        L("LULA", "¡Una estrella! ¡Como la del árbol!"),
        L("ZUMBI", "¡Zzzí! ¡Y un arbolito y una campana!"),
        L("ABU", "Y este… ¡el hombrecito de jengibre!"),
        L("TOTO", "¡Tiene bracitos, piernitas y botones!"),
        L("PIPO", "¿Y de verdad puede cobrar vida?")]),
    # 9 · al horno: Toto quiere abrir la puerta → ¡QUEMA, QUEMA! (la regla, cuando aparece el horno)
    ("room", ["🔥"], "ABU TOTO PIPO LULA", [
        L("ABU", "Las galletas en la bandeja… ¡y al horno!"),
        L("TOTO", "¡Yo abro la puerta del horno!"),
        L("PIPO", "¡No, Toto! ¡El horno quema! ¡Lo toca Abu!"),
        L("LULA", "¡Grita con nosotros! ¡QUEMA, QUEMA!"),
        L("ABU", "Gracias, chicos. Yo uso mi guante. ¡Adentro!")]),
    # 10 · esperar diez minutos
    ("room", ["⏰"], "ABU ZUMBI TOTO PIPO", [
        L("ABU", "Ahora, a esperar. Diez minutos en el reloj."),
        L("ZUMBI", "¡Zzzí! ¿Ya están? ¿Ya están? ¿Ya están?"),
        L("TOTO", "¡Diez minutos es un montón!"),
        L("ABU", "Esperando, el tiempo pasa rápido si cantamos.")]),
    ("SONG", "galletas"),
    # 12 · Toto quiere espiar el horno antes de tiempo → ¡QUEMA, QUEMA! otra vez
    ("room", ["🌀"], "TOTO ZUMBI ABU", [
        L("TOTO", "¿Y si espío un poquito? ¡Abro la puerta!"),
        L("ZUMBI", "¡Zzzí! ¡Toto! ¡Quema, quema!"),
        L("TOTO", "¡Uy! ¡Es verdad! ¡Las cosas ricas se esperan!"),
        L("ABU", "¡Ding! ¡Ya pasaron los diez minutos!")]),
    # 13 · las galletas doradas (sopla con nosotros)
    ("room", ["🍪"], "ABU TOTO PIPO LULA ZUMBI", [
        L("ABU", "Con mi guante… ¡las saco!"),
        L("PIPO", "¡Están doradas! ¡Huelen riquísimo!"),
        L("TOTO", "¡Uy, uy, uy! ¡Quiero una ya!"),
        L("LULA", "¡Quema, quema, Toto! ¡Están calientes!"),
        L("PIPO", "¡Sopla con nosotros! ¡Fuuu, fuuu!")]),
    # 14 · toc, toc: Copito en la ventana… y la magia cae sobre la galleta de jengibre
    ("room", ["⛄"], "G:Copito LULA ZUMBI TOTO PIPO ABU", [
        L("LULA", "¡Toc, toc! ¿Quién golpea la ventana?"),
        L("G:Copito", "¡Hola, amigos! ¡Huele a Navidad!"),
        L("ZUMBI", "¡Zzzí! ¡Mira! ¡Entraron copitos que brillan!"),
        L("PIPO", "¡Caen sobre la galleta de jengibre!"),
        L("TOTO", "¿Esa galleta… se movió?")]),
    # 15 · ¡cobra vida! (el giro de la mitad)
    ("room", ["✨"], "G:Jengibrito TOTO LULA ZUMBI PIPO ABU G:Copito", [
        L(J, "¡Hola! ¡Uy! ¿Dónde estoy?"),
        L("LULA", "¡La galleta habla!"),
        L("G:Copito", "¡Es la magia de Navidad! ¡A mí también me pasó!"),
        L(J, "¡Soy Jengibrito! ¡Y tengo piernitas!"),
        L("TOTO", "¡Qué galleta tan rica! ¡Ñaaam!")]),
    # 16 · ¡se escapa! (la promesa del título)
    ("room", ["💨"], "G:Jengibrito TOTO PIPO ABU", [
        L(J, "¿¡Ñam!? ¡Ay, no! ¡No me coman!"),
        L(J, "¡Corre, corre! ¡No me atrapan!"),
        L("PIPO", "¡Jengibrito, espera!"),
        L("ABU", "¡Cuidado! ¡En la cocina no se corre!")]),
    # 17 · persecución 1: debajo de la mesa (Toto se golpea)
    ("room", ["🏃"], "G:Jengibrito TOTO PIPO ZUMBI", [
        L("PIPO", "¡Se metió debajo de la mesa!"),
        L("TOTO", "¡Yo lo atrapo! ¡Uy, uy, uy! ¡Pum!"),
        L("ZUMBI", "¡Zzzí! ¡Toto se dio en la cabeza!"),
        L(J, "¡Ji, ji! ¡Por aquí no!"),
        L("TOTO", "¡Uy! ¡Qué rápido corre!")]),
    # 18 · persecución 2: ¡corre hacia el horno! → el niño grita ¡QUEMA, QUEMA!
    ("room", ["🔥"], "G:Jengibrito LULA PIPO ABU", [
        L(J, "¡Me escondo junto a esa caja calentita!"),
        L("LULA", "¡No, Jengibrito! ¡Ese es el horno!"),
        L("PIPO", "¡Grita con nosotros! ¡QUEMA, QUEMA!"),
        L(J, "¿Quema? ¡Uy! ¡Gracias por avisarme!"),
        L("ABU", "¡Así se cuidan los amigos!")]),
    # 19 · persecución 3: la bolsa de harina (Toto queda blanco otra vez)
    ("room", ["🌫️"], "G:Jengibrito TOTO ZUMBI PIPO", [
        L("TOTO", "¡Ahora sí! ¡Salto sobre la harina!"),
        L("TOTO", "¡Puf! ¡Uy, uy, uy! ¡Otra vez blanco!"),
        L("ZUMBI", "¡Zzzí! ¿Dónde está? ¿Tú lo ves?"),
        L("PIPO", "¡Ahí! ¡Junto a la ventana!")]),
    ("SONGCLIP", "galletas", 60.0, 71.0),
    # 21 · lo arrinconan: Jengibrito tiembla de miedo; Bombolín frena a todos
    ("room", ["😨"], "G:Jengibrito PIPO TOTO LULA ZUMBI", [
        L(J, "¡Por favor, no me coman!"),
        L("PIPO", "¡Alto! ¡Nadie corre más!"),
        L("PIPO", "Jengibrito tiene miedo. Lo estamos asustando."),
        L("LULA", "Cuando alguien tiene miedo, nos acercamos despacito."),
        L("TOTO", "Perdón, Jengibrito. Dije «ñam» sin pensar.")]),
    # 22 · se hacen amigos
    ("room", ["💛"], "G:Jengibrito ABU TOTO LULA G:Copito PIPO", [
        L("ABU", "Nadie te va a comer. Eres nuestro invitado."),
        L(J, "¿De verdad? ¿Quieren ser mis amigos?"),
        L("LULA", "¡Claro que sí!"),
        L("G:Copito", "¡Bienvenido! ¡Somos amigos mágicos de Navidad!"),
        L("TOTO", "¡Yo te doy un abrazo! ¡Suavecito!"),
        L(J, "¡Ji, ji! ¡Me haces cosquillas!")]),
    # 23 · decorar: Jengibrito elige sus botones (Toto se pinta la cara)
    ("room", ["🎨"], "G:Jengibrito LULA ZUMBI TOTO ABU", [
        L("ABU", "¡Ahora, a decorar las galletas!"),
        L("LULA", "¡La estrella, amarilla como el sol!"),
        L("ZUMBI", "¡Zzzí! ¡Chispitas de colores al arbolito!"),
        L(J, "¿Y a mí? ¡Tres botones rojos, por favor!"),
        L("TOTO", "¡Yo pinto los botones! ¡Uy! ¡Y mi cara!"),
        L("LULA", "¡Ja, ja, ja! ¡Toto tiene bigotes rojos!")]),
    # 24 · el plato para Papá Noel (la promesa cumplida) y Jengibrito lo cuida
    ("room", ["🥛"], "ABU G:Copito PIPO TOTO G:Jengibrito", [
        L("PIPO", "¡Un plato con galletas y leche para Papá Noel!"),
        L(J, "¡Yo lo cuido hasta que llegue Papá Noel!"),
        L("ABU", "La primera galleta, para nuestro invitado."),
        L("G:Copito", "¿Para mí? ¡Ñam! ¡Fresquita y rica!"),
        L("TOTO", "¡Y una estrella para mí! ¡Ahora sí! ¡Ñam!"),
        L("ABU", "¡Las cosas ricas se esperan!")]),
    ("SONGCLIP", "galletas", 82.0, 96.0),
    # 26 · cierre
    ("room", ["🍪"], "PIPO LULA ZUMBI ABU TOTO G:Copito G:Jengibrito", [
        L("PIPO", "¿Y tú? ¿Qué galleta te gusta más?"),
        L("LULA", "¡A mí la estrella!"),
        L(J, "¡A mí… mis amigos nuevos!"),
        L("TOTO", "¡A mí todas! ¡Ja, ja, ja!"),
        L("PIPO", "¡Un, dos, tres, a descubrir otra vez!")]),
]

# lugares de la persecución (tema cocina_navidad)
BAJO_MESA = "bajo_mesa"        # (0, 2,7): debajo de la mesa, el mantel lo tapa
JUNTO_HORNO = "junto_horno"    # (5,6, 6,3)
HARINA = (-2.6, 5.0)
JUNTO_VENTANA = "junto_ventana"  # (1,1, 6,9)


def WALK(who, to, frm, **kw):
    return dict(mode="walk", who=who, to=to if kw.get("escondido") else _fuera(to), frm=frm, **kw)

STAGE22 = {
    # 0 · gancho = primer cuadro: Toto enorme con la boca abierta delante del bol (plano cercano)
    0: [MU, CO, CAM("detalle"),
        *_cast(("TOTO", (0.2, 0.6)), ("ABU", (2.4, 1.2)), ("PIPO", (-2.2, 0.8))),
        M("bowl22", 0.55, 0, mostrar=True),
        A("TOTO", "mirar_camara", 0), CARA("TOTO", "sorpresa", 0),
        A("ABU", "brazos_arriba", 1), A("PIPO", "senalar", 2, hacia="TOTO")],
    # 1 · la promesa
    1: [MU, CO, CAM("general"),
        *_cast(("PIPO", "frente"), ("ABU", (2.6, 1.4)), ("ZUMBI", (-2.0, 0.0)), ("LULA", (-3.4, 1.4)),
               ("TOTO", (1.2, -0.4))),
        ON("recipe22", "ABU", 1, 2, w=0.36),
        A("PIPO", "mirar_camara", 0), A("PIPO", "brazos_arriba", 0), A("ABU", "mirar_camara", 2),
        dict(mode="sparkle", who="ABU"), CARA("TOTO", "sorpresa", 3), A("TOTO", "saltar_alto", 3),
        A("LULA", "girar", 4)],
    # 3 · lavarse las manos
    3: [MU, CO, CAM("izq"),
        *_cast(("ABU", (-3.4, 4.6)), ("TOTO", (-5.0, 5.0)), ("ZUMBI", (-6.2, 4.2)), ("PIPO", (-2.0, 3.4))),
        A("ABU", "senalar", 0, hacia="fregadero"), A("PIPO", "mirar_camara", 1), A("PIPO", "brazos_arriba", 1),
        SFX("whoosh", 1), A("TOTO", "agacharse", 2), SFX("plop", 3), A("TOTO", "saltar_alto", 3),
        CARA("ZUMBI", "sorpresa", 3), A("ZUMBI", "temblar", 4)],
    # 4 · la harina
    4: [MU, CO, CAM("general"),
        *_cast(("ABU", (2.0, 1.6)), ("TOTO", (-0.6, 1.0)), ("LULA", (-2.6, 1.6)), ("PIPO", (1.0, -0.6))),
        ON("recipe22", "ABU", 0, 0, w=0.36), M("flour22", 0.6, 0, dx=-0.6, mostrar=True),
        A("TOTO", "brazos_arriba", 1), SFX("whoosh", 1, at="fin"), A("LULA", "temblar", 2),
        A("PIPO", "temblar", 3), dict(mode="sparkle", who="TOTO"), A("LULA", "senalar", 4, hacia="TOTO")],
    # 5 · el huevo
    5: [MU, CO, CAM("general"),
        *_cast(("ZUMBI", (0.4, 1.4)), ("LULA", (-2.0, 1.6)), ("ABU", (2.2, 1.6)), ("TOTO", (-0.8, -0.4))),
        M("bowl22", 0.55, 0), ON("egg22", "ZUMBI", 0, 0, w=0.25),
        A("ZUMBI", "girar", 0), A("ZUMBI", "caer", 1), SFX("crash", 1), CARA("ZUMBI", "sorpresa", 1),
        G("egg22", (0.6, 0.6), 0.25, 1, hasta=1),
        A("LULA", "abrazar", 2, hacia="ZUMBI"), ON("egg22", "ZUMBI", 3, 3, w=0.25),
        A("ABU", "senalar", 3, hacia="bowl22"), SFX("plop", 4), A("ZUMBI", "saltar_alto", 4)],
    # 6 · mezclar (la masa vuela a la cabeza de Toto)
    6: [MU, CO, CAM("detalle"),
        *_cast(("TOTO", (0.0, 1.0)), ("ABU", (2.2, 1.8)), ("PIPO", (-2.0, 0.6)), ("ZUMBI", (-1.2, 2.6))),
        M("bowl22", 0.55, 0, mostrar=True), A("TOTO", "temblar", 0), A("ABU", "brazos_arriba", 1),
        dict(sp="dough22", em="•", mode="vuela", frm=2, frases=1, size=0.06,
             pts=[dict(obj=(MESA[0], MESA[1], 1.2)), (0.5, 0.12), dict(who="TOTO", dy=-0.02)]),
        CARA("TOTO", "sorpresa", 2), SFX("whoosh", 2),
        ON("dough22", "TOTO", 3, at=(0.5, 0.04), w=0.34, mano=False, detras=False),
        A("PIPO", "senalar", 3, hacia="TOTO"), A("ZUMBI", "girar", 4)],
    # 7 · amasar y el rodillo
    7: [MU, CO, CAM("detalle", solo=True),
        *_cast(("PIPO", "frente"), ("ABU", (2.0, 1.6)), ("LULA", (-1.8, 1.0)), ("TOTO", (-3.0, 0.4))),
        M("dough22", 0.3, 0, mostrar=True), A("ABU", "agacharse", 0), A("PIPO", "mirar_camara", 1),
        A("PIPO", "brazos_arriba", 1), SFX("plop", 1, at="fin"), A("TOTO", "caer", 2), SFX("plop", 2),
        ON("rollpin22", "PIPO", 3, 4, w=0.4), A("LULA", "saltar_alto", 4)],
    # 8 · los moldes y el hombrecito de jengibre (la masa con forma de hombrecito queda grande en la mesa)
    8: [MU, CO, CAM("detalle"),
        *_cast(("ABU", (1.8, 1.6)), ("LULA", (-1.6, 1.8)), ("PIPO", (0.2, -0.4)), ("ZUMBI", (-2.8, 0.6)),
               ("TOTO", (-0.6, 0.6))),
        ON("cutter22", "ABU", 0, 2, w=0.3), A("ABU", "mirar_camara", 0), A("LULA", "brazos_arriba", 1),
        A("ZUMBI", "girar", 2), ON("cutter22_man", "ABU", 3, 3, w=0.32),
        M("dough22_man", 0.3, 3, mostrar=True, dx=0.4), dict(mode="sparkle", who="ABU"),
        CARA("TOTO", "sorpresa", 4), A("TOTO", "senalar", 4, hacia="dough22_man"), A("PIPO", "mirar_camara", 5)],
    # 9 · al horno: ¡QUEMA, QUEMA!
    9: [MU, CO, CAM("der"),
        *_cast(("ABU", (4.2, 4.6)), ("TOTO", (5.2, 3.8)), ("PIPO", (2.6, 3.0)), ("LULA", (3.4, 2.0))),
        ON("mitt22", "ABU", 0, w=0.3),
        OBJ("bandeja", "tray22_raw", en=(3.4, 4.4), alto=0.25, mostrar=True,
            pasa=[("agarra", "ABU", 0), ("suelta", DENTRO_HORNO, 4)]),
        WALK("TOTO", HORNO, 1), A("TOTO", "senalar", 1, hacia="horno"), CARA("PIPO", "sorpresa", 2),
        A("PIPO", "brazos_arriba", 2), A("LULA", "mirar_camara", 3), A("LULA", "brazos_arriba", 3),
        A("TOTO", "agacharse", 3), SFX("ding", 4, at="fin")],
    # 10 · esperar diez minutos
    10: [MU, CO, CAM("general"),
         *_cast(("ABU", (2.4, 1.8)), ("ZUMBI", (0.0, 1.0)), ("PIPO", (-1.6, 0.4)), ("TOTO", (1.4, -0.4))),
         M("timer22", 0.45, 0, mostrar=True), A("ABU", "senalar", 0, hacia="timer22"),
         A("ZUMBI", "temblar", 1), A("TOTO", "agacharse", 2), A("ABU", "brazos_arriba", 3)],
    # 12 · Toto quiere espiar el horno
    12: [MU, CO, CAM("der"),
         *_cast(("TOTO", (3.6, 3.4)), ("ZUMBI", (2.4, 2.4)), ("ABU", (1.8, 3.6))),
         A("TOTO", "mirar_camara", 0), WALK("TOTO", HORNO, 0), CARA("ZUMBI", "sorpresa", 1),
         A("ZUMBI", "brazos_arriba", 1), A("TOTO", "saltar_alto", 2), SFX("ding", 3), A("ABU", "brazos_arriba", 3)],
    # 13 · las galletas doradas (la puerta del horno tapa el cambio de bandeja)
    13: [MU, CO, CAM("der"),
         *_cast(("ABU", (4.4, 4.4)), ("TOTO", (2.8, 2.6)), ("PIPO", (1.8, 1.4)), ("LULA", (3.8, 1.6)),
                ("ZUMBI", (1.0, 3.2))),
         ON("mitt22", "ABU", 0, w=0.3),
         OBJ("doradas", "tray22_gold", en=DENTRO_HORNO, alto=0.25, frm=0, mostrar=True,
             pasa=[("agarra", "ABU", 0), ("suelta", MESA, 1)]),
         dict(mode="sparkle", who="ABU"), A("PIPO", "brazos_arriba", 1), A("TOTO", "saltar_alto", 2),
         A("LULA", "brazos_arriba", 3), A("PIPO", "mirar_camara", 4)],
    # 14 · Copito en la ventana; copitos que brillan caen sobre la galleta de jengibre
    14: [MU, CO, CAM("ventana"),
         *_cast(("G:Copito", "ventana"), ("LULA", (0.6, 3.6)), ("ZUMBI", (-1.0, 3.0)), ("TOTO", (1.6, 2.0)),
                ("PIPO", (-0.6, 1.4)), ("ABU", (2.6, 2.4))),
         M("tray22_gold", 0.25, 0, mostrar=True), SFX("ding", 0), A("LULA", "senalar", 0, hacia="ventana"),
         A("G:Copito", "brazos_arriba", 1),
         dict(sp="sparkle22", em="•", mode="vuela", frm=2, frases=2, size=0.04,
              pts=[(0.62, 0.18), (0.55, 0.35), dict(obj=(MESA[0], MESA[1], 0.9))]),
         A("ZUMBI", "senalar", 2, hacia="ventana"), A("PIPO", "senalar", 3, hacia="tray22_gold"),
         CAM("detalle", 4), CARA("TOTO", "sorpresa", 4), A("TOTO", "temblar", 4)],
    # 15 · ¡cobra vida! (nube de brillo tapa el cambio de galleta quieta a Jengibrito)
    15: [MU, CO, CAM("detalle"),
         *_cast((J, (0.4, 2.2)), ("TOTO", (-1.2, 1.0)), ("LULA", (-2.4, 1.8)), ("ZUMBI", (1.8, 0.8)),
                ("PIPO", (-0.2, -0.2)), ("ABU", (2.6, 1.8)), ("G:Copito", "ventana")),
         M("tray22_gold", 0.25, 0), dict(mode="sparkle", who=J), SFX("ding", 0),
         A(J, "estirarse", 0), CARA("LULA", "sorpresa", 1), A("LULA", "temblar", 1),
         A("G:Copito", "brazos_arriba", 2), A(J, "saltar_alto", 3), A(J, "mirar_camara", 3),
         CARA("TOTO", "sorpresa", 4), A("TOTO", "saltar_alto", 4)],
    # 16 · ¡se escapa!
    16: [MU, CO, CAM("general"),
         *_cast((J, (0.4, 2.2)), ("TOTO", (-1.2, 1.0)), ("PIPO", (-0.2, -0.2)), ("ABU", (2.6, 1.8))),
         CARA(J, "sorpresa", 0), A(J, "temblar", 0), SFX("whoosh", 1), WALK(J, (-3.4, 1.4), 1),
         A("PIPO", "senalar", 2, hacia=J), WALK("PIPO", (-1.6, 0.8), 2), A("ABU", "brazos_arriba", 3)],
    # 17 · debajo de la mesa (cámara baja)
    17: [MU, CO, CAM("piso"),
         *_cast((J, (-3.4, 1.4)), ("TOTO", (-1.6, 0.2)), ("PIPO", (-2.4, -0.4)), ("ZUMBI", (-0.4, 1.0))),
         WALK(J, BAJO_MESA, 0, escondido=True), A("PIPO", "senalar", 0, hacia="mesa"),
         WALK("TOTO", (-0.8, 0.85), 1), A("TOTO", "caer", 1), SFX("plop", 1, at="fin"), CARA("TOTO", "sorpresa", 1, 2),
         A("ZUMBI", "senalar", 2, hacia="TOTO"), WALK(J, (2.4, 3.0), 3), A(J, "saltar_alto", 3),
         A("TOTO", "temblar", 4)],
    # 18 · ¡hacia el horno! → ¡QUEMA, QUEMA!
    18: [MU, CO, CAM("der"),
         *_cast((J, (2.4, 3.0)), ("LULA", (1.8, 1.6)), ("PIPO", (0.8, 0.6)), ("ABU", (3.2, 1.6))),
         WALK(J, JUNTO_HORNO, 0), CARA("LULA", "sorpresa", 1), A("LULA", "brazos_arriba", 1),
         A("PIPO", "mirar_camara", 2), A("PIPO", "brazos_arriba", 2), A(J, "temblar", 3), CARA(J, "sorpresa", 3),
         WALK(J, (3.0, 3.4), 3), A("ABU", "abrazar", 4, hacia=J)],
    # 19 · la harina
    19: [MU, CO, CAM("general"),
         *_cast((J, (3.0, 3.4)), ("TOTO", (-0.6, 2.4)), ("ZUMBI", (0.6, 1.4)), ("PIPO", (-1.6, 0.6))),
         M("flour22", 0.6, 0, hasta=1, dx=-2.2, mostrar=True), WALK(J, JUNTO_VENTANA, 0),
         A("TOTO", "saltar_alto", 0), SFX("whoosh", 1), dict(mode="sparkle", who="TOTO"), A("TOTO", "caer", 1),
         CARA("TOTO", "sorpresa", 1), A("ZUMBI", "mirar_camara", 2), A("PIPO", "senalar", 3, hacia="ventana")],
    # 21 · arrinconado junto a la ventana: tiene miedo
    21: [MU, CO, CAM("ventana"),
         *_cast((J, JUNTO_VENTANA), ("PIPO", (1.2, 4.6)), ("TOTO", (3.4, 4.4)), ("LULA", (0.4, 5.4)),
                ("ZUMBI", (3.6, 5.6))),
         A(J, "temblar", 0), CARA(J, "triste", 0), A("PIPO", "brazos_arriba", 1), A("PIPO", "mirar_camara", 2),
         dict(mode="cara", who="LULA", emo="triste", frm=3, hasta=3), A("TOTO", "agacharse", 4), CARA("TOTO", "triste", 4)],
    # 22 · amigos (abrazo suavecito)
    22: [MU, CO, CAM("ventana"),
         *_cast((J, JUNTO_VENTANA), ("ABU", (1.0, 5.2)), ("TOTO", (3.4, 5.0)), ("LULA", (0.6, 4.2)),
                ("G:Copito", "ventana"), ("PIPO", (1.8, 4.4))),
         A("ABU", "mirar_camara", 0), A(J, "saltar_alto", 1), A("LULA", "brazos_arriba", 2),
         A("G:Copito", "brazos_arriba", 3), A("TOTO", "abrazar", 4, hacia=J), A(J, "girar", 5)],
    # 23 · decorar (vista detalle de la mesa)
    23: [MU, CO, CAM("detalle"),
         *_cast((J, (0.4, 2.2)), ("ABU", (2.2, 1.8)), ("LULA", (-1.4, 1.6)), ("ZUMBI", (-0.6, 2.8)),
                ("TOTO", (1.0, 0.4))),
         M("tray22_gold", 0.25, 0, mostrar=True, dx=-0.6), M("icing22", 0.4, 0, dx=0.9),
         A("ABU", "brazos_arriba", 0), dict(mode="sparkle", who="LULA"), A("ZUMBI", "girar", 2),
         A(J, "mirar_camara", 3), A("TOTO", "agacharse", 4), CARA("TOTO", "sorpresa", 4),
         A("LULA", "senalar", 5, hacia="TOTO")],
    # 24 · el plato para Papá Noel
    24: [MU, CO, CAM("general"),
         *_cast(("ABU", (1.6, 1.8)), ("G:Copito", (3.6, 3.4)), ("PIPO", (-0.8, 0.6)), ("TOTO", (-2.2, 1.4)),
                (J, (0.6, 2.2))),
         M("plate22", 0.3, 0, dx=-0.7, mostrar=True), M("milk22", 0.4, 0, dx=-1.2),
         A("PIPO", "senalar", 0, hacia="plate22"), A(J, "brazos_arriba", 1), A("ABU", "senalar", 2, hacia="G:Copito"),
         A("G:Copito", "saltar_alto", 3), A("TOTO", "saltar_alto", 4), A("ABU", "mirar_camara", 5)],
    # 26 · cierre
    26: [MU, CO, CAM("general"),
         *_cast(("PIPO", "frente"), ("LULA", (-2.2, 0.6)), ("ZUMBI", (2.2, -0.2)), ("ABU", (3.4, 1.4)),
                ("TOTO", (-3.4, 1.2)), ("G:Copito", "ventana"), (J, (1.0, 1.6))),
         M("plate22", 0.3, 0),
         A("PIPO", "mirar_camara", 0), A("LULA", "saltar_alto", 1), A(J, "girar", 2), A("TOTO", "girar", 3),
         A("PIPO", "brazos_arriba", 4)],
}


# ------------------------------------------------------------------ ajustes a la cocina real (16/12)
# En la vista «detalle» (la mesa de cerca) solo entra lo que está DETRÁS de la mesa: ahí cocinan del otro lado,
# de frente a la cámara, como en un programa de cocina. Jengibrito despierta parado ARRIBA de la mesa
# (lugar «sobre_mesa», alto 0,94: al bajarse salta).
_DETRAS = [(-2.9, 4.35), (-1.45, 4.5), (0.0, 4.35), (1.45, 4.5), (2.9, 4.35)]


def _detras_de_la_mesa(st):
    pos = [d for d in st if isinstance(d, dict) and d.get("mode") == "pos" and d["who"] != J]
    pos.sort(key=lambda d: d["at"][0] if isinstance(d["at"], tuple) else 0.0)
    slots = _DETRAS if len(pos) >= 4 else _DETRAS[1:4] if len(pos) == 3 else [(-1.0, 4.4), (1.0, 4.4)][:len(pos)]
    for d, p in zip(pos, slots):
        d["at"] = p


for _k, _st in STAGE22.items():
    _cam0 = next((d for d in _st if isinstance(d, dict) and d.get("mode") == "cam" and d.get("frm", 0) == 0), None)
    if _cam0 and _cam0["vista"] == "detalle":
        _detras_de_la_mesa(_st)
    for _d in _st:
        if isinstance(_d, dict) and _d.get("mode") == "pos" and _d["who"] == J and _d["at"] in ((0.4, 4.25), (0.4, 2.2)):
            _d["at"] = "sobre_mesa"
# escena 15: seis en cuadro; Abu va al costado derecho de la mesa (no delante, que en «detalle» queda afuera)
for _d in STAGE22[15]:
    if isinstance(_d, dict) and _d.get("mode") == "pos" and _d["who"] == "ABU":
        _d["at"] = (3.3, 3.3)


# ------------------------------------------------------------------ versión 3 (17/12): retención de los primeros 2 min
# Datos del día 20: la mitad se iba en los primeros 15 s (gancho hablado + cartel + «¡Hola, soy Bombolín!» +
# instrucciones), y la música retiene 3 veces más (recopilación de canciones 3:05 contra ~1:00 de los episodios).
# Cambios: (1) arranca con el estribillo cantado y bailado en la cocina (sin cartel: programa.py desde el día 22);
# (2) enseguida el gag de Toto con la promesa del título («¡algunas cobran vida!»), sin presentación ni «¡A cantar!»;
# (3) el estribillo vuelve después del huevo (~1:15): en los primeros 2 min nunca más de ~45 s sin música cantada.
# OJO al hacer ESCENAS_GALLETAS: el primer estribillo (Chorus#1) es el PRIMER CUADRO del video = la miniatura:
# cocina, Toto en primer plano con la boca muy abierta junto al bol y los demás amasando detrás (¡plas, plas, plas!).
_V2_S, _V2_ST = S22, STAGE22
_CORO = ("SONGCLIP", "galletas", 0.0, 12.0)
_gag = (_V2_S[0][0], _V2_S[0][1], "TOTO ABU PIPO", [
    L("TOTO", "¡Uy, uy, uy! ¡Qué rica masa! ¡Ñam!"),
    L("ABU", "¡Toto, no! ¡Es la masa de la galleta de jengibre!"),
    L("ABU", "Dicen que en Navidad… ¡algunas cobran vida!"),
    L("TOTO", "¿¡Vida!? ¡Uy, uy, uy!")])
# orden nuevo: índices de la versión 2 (la escena 1 de presentación sale; "CORO" = estribillo repetido)
_ORDEN = [2, "GAG", 3, 4, 5, "CORO"] + list(range(6, len(_V2_S)))
S22, STAGE22 = [], {}
for _k in _ORDEN:
    _i = len(S22)
    if _k == "GAG":
        S22.append(_gag)
        STAGE22[_i] = [d for d in _V2_ST[0] if not (isinstance(d, dict) and d.get("mode") == "accion"
                                                   and d.get("who") == "PIPO")] + [
            dict(mode="sparkle", who="ABU"), CARA("TOTO", "sorpresa", 3), A("TOTO", "saltar_alto", 3)]
    elif _k == "CORO":
        S22.append(_CORO)
    else:
        S22.append(_V2_S[_k])
        if _k in _V2_ST:
            STAGE22[_i] = _V2_ST[_k]

# ---- versión 4 (18/12): con voces reales dio 9:26 → dos escenas de acción nuevas (sin estirar las otras) ----
# (a) entre el horno y la harina: Zumbi lo persigue volando y Jengibrito hace zigzag (Zumbi se marea);
# (b) después de hacerse amigos: «¡corre en tu lugar como Jengibrito!» (el niño corre y se congela).
_ZIG = ("room", ["🐝"], "G:Jengibrito ZUMBI LULA TOTO", [
    L("ZUMBI", "¡Zzzí! ¡Yo vuelo más rápido que él!"),
    L(J, "¡Zigzag, zigzag! ¡No me alcanzas!"),
    L("ZUMBI", "¡Uy! ¡Me mareé! ¡Todo da vueltas!"),
    L("LULA", "¡Ja, ja! ¡Zumbi, aterriza despacito!"),
    L("TOTO", "¡Uy, uy, uy! ¡Esta galleta es un campeón!")])
_ZIG_ST = [MU, CO, CAM("general"),
           *_cast((J, (3.0, 3.4)), ("ZUMBI", (1.2, 0.2)), ("LULA", (-1.6, 0.4)), ("TOTO", (-3.0, 0.0))),
           A("ZUMBI", "brazos_arriba", 0), WALK(J, (4.4, 0.4), 1), SFX("whoosh", 1),
           A("ZUMBI", "girar", 2), CARA("ZUMBI", "sorpresa", 2), WALK(J, (3.0, 3.4), 2),
           A("LULA", "senalar", 3, hacia="ZUMBI"), A("TOTO", "brazos_arriba", 4)]
_TAP = ("room", ["👟"], "G:Jengibrito PIPO TOTO ZUMBI LULA", [
    L(J, "¿Quieren correr conmigo? ¡Pero sin chocar!"),
    L("PIPO", "¡Corre en tu lugar con nosotros! ¡Tap, tap, tap!"),
    L("TOTO", "¡Uy, uy, uy! ¡Mis patitas van solas!"),
    L("ZUMBI", "¡Zzzí! ¡Ahora más rápido! ¡Tap, tap, tap!"),
    L(J, "¡Y ahora… quietos como galletas!"),
    L("LULA", "¡Ja, ja, ja! ¡Toto se quedó en una pata!")])
_TAP_ST = [MU, CO, CAM("ventana"),
           *_cast((J, JUNTO_VENTANA), ("PIPO", (1.8, 4.4)), ("TOTO", (3.4, 5.0)), ("ZUMBI", (3.6, 5.8)),
                  ("LULA", (0.6, 4.2))),
           A(J, "mirar_camara", 0), A("PIPO", "mirar_camara", 1), A("PIPO", "saltar_alto", 1),
           A("TOTO", "saltar_alto", 2), A("ZUMBI", "girar", 3), A(J, "saltar_alto", 3), A(J, "brazos_arriba", 4),
           A("TOTO", "temblar", 5), A("LULA", "senalar", 5, hacia="TOTO")]


def _insertar(despues_de, esc, st):
    global S22, STAGE22
    k = despues_de + 1
    S22 = S22[:k] + [esc] + S22[k:]
    STAGE22 = {(i if i < k else i + 1): v for i, v in STAGE22.items()}
    STAGE22[k] = st


_insertar(22, _TAP, _TAP_ST)   # primero el de más atrás, así no cambia el índice del otro
_insertar(18, _ZIG, _ZIG_ST)

# ---- versión 5 (18/12, hoja de control): posiciones nuevas ----
# · la vista «ventana» tiene la cámara en (−0,6, 4,3): los que estaban en y≈4,4 quedaban encima de la cámara y la
#   escena caía a la vista general (todos detrás de la mesa y Jengibrito chiquito). Ahora se paran entre la cámara y
#   la ventana (y 6–7,7), cerca y grandes.
# · el horno se ve en la vista «ventana» (de cerca) en vez de «der» (de lejos).
# · el zigzag va en la vista «piso» (cámara baja, Jengibrito grande delante de la mesa).
# · el huevo: Toto estaba pegado a la cámara (cara cortada abajo).


def _rep(k, pos=None, walks=None, cam=None):
    st = STAGE22[k]
    if pos:
        st = [d for d in st if not (isinstance(d, dict) and d.get("mode") == "pos")] + \
             [dict(mode="pos", who=w, at=a) for w, a in pos.items()]
    if walks is not None:
        st = [d for d in st if not (isinstance(d, dict) and d.get("mode") == "walk")] + walks
    if cam:
        st = [d for d in st if not (isinstance(d, dict) and d.get("mode") == "cam")] + [CAM(cam)]
    STAGE22[k] = st


def _k(texto):
    return next(i for i, s in enumerate(S22) if s[0] not in ("SONG", "SONGCLIP") and s[3][0][1] == texto)


_rep(_k("¡Zzzí! ¡Yo rompo el huevo! ¡Rapidito!"), pos=dict(ZUMBI=(0.4, 4.25), LULA=(-2.55, 1.6), ABU=(2.55, 1.6),
                                                          TOTO=(-3.6, 0.6)))
_rep(_k("¡Me escondo junto a esa caja calentita!"), cam="ventana",
     pos={J: (2.0, 5.7), "LULA": (0.2, 7.6), "PIPO": (2.7, 7.3), "ABU": (3.7, 7.6)},
     walks=[WALK(J, JUNTO_HORNO, 0), WALK(J, (2.6, 5.9), 3)])
_rep(_k("¡Zzzí! ¡Yo vuelo más rápido que él!"), cam="piso",
     pos={J: (1.4, -0.6), "ZUMBI": (0.2, 0.6), "LULA": (-2.6, 1.0), "TOTO": (2.8, 1.0)},
     walks=[WALK(J, (-1.4, -0.5), 1), WALK(J, (1.2, -0.7), 2)])
_rep(_k("¡Ahora sí! ¡Salto sobre la harina!"), pos={J: (2.6, -0.4), "TOTO": (-0.6, 4.25), "ZUMBI": (0.6, 4.25),
                                                    "PIPO": (-1.6, 0.6)})
_rep(_k("¡Por favor, no me coman!"), pos={J: JUNTO_VENTANA, "PIPO": (2.5, 6.3), "TOTO": (4.0, 6.8),
                                         "LULA": (0.0, 7.7), "ZUMBI": (3.2, 7.8)})
_rep(_k("Nadie te va a comer. Eres nuestro invitado."),
     pos={J: JUNTO_VENTANA, "ABU": (2.7, 6.2), "TOTO": (4.1, 6.9), "LULA": (0.0, 7.7), "G:Copito": (3.3, 8.0),
          "PIPO": (1.9, 7.7)})
_rep(_k("¿Quieren correr conmigo? ¡Pero sin chocar!"),
     pos={J: JUNTO_VENTANA, "PIPO": (2.5, 6.3), "TOTO": (4.0, 6.8), "ZUMBI": (3.2, 7.8), "LULA": (0.0, 7.7)})
# ajuste de la segunda hoja: Lula iba pegada a la cámara (enorme a la izquierda) y Jengibrito cortado abajo; Copito
# fuera de la vista hacía caer la escena a la vista general.
_rep(_k("¡Me escondo junto a esa caja calentita!"), pos={J: (2.0, 6.0), "LULA": (4.7, 7.9), "PIPO": (2.7, 7.3),
                                                         "ABU": (3.6, 6.5)},
     walks=[WALK(J, JUNTO_HORNO, 0), WALK(J, (2.5, 6.9), 3)])
_rep(_k("¡Por favor, no me coman!"), pos={J: (1.6, 7.4), "PIPO": (2.5, 6.3), "TOTO": (4.0, 6.9),
                                         "LULA": (4.8, 7.9), "ZUMBI": (3.2, 7.9)})
_rep(_k("Nadie te va a comer. Eres nuestro invitado."),
     pos={J: (1.6, 7.4), "ABU": (3.3, 6.4), "TOTO": (4.2, 7.3), "LULA": (4.9, 8.0), "G:Copito": (2.5, 8.0),
          "PIPO": (2.3, 6.3)})
_rep(_k("¿Quieren correr conmigo? ¡Pero sin chocar!"),
     pos={J: (1.6, 7.4), "PIPO": (2.5, 6.3), "TOTO": (4.0, 6.9), "ZUMBI": (3.2, 7.9), "LULA": (4.8, 7.9)})
# controles (18/12): los que dicen «corre» corren de verdad; los cambios de objeto de la cocina son gags de dibujo
# animado (la masa vuela, el huevo se cae con nube de golpe) y se marcan con magia=True.


def _obj(k, sp, frm, **cambios):
    for d in STAGE22[k]:
        if isinstance(d, dict) and d.get("sp") == sp and d.get("frm", 0) == frm:
            for a, v in cambios.items():
                if v is None:
                    d.pop(a, None)
                else:
                    d[a] = v


def _walks(k, **kw):
    for d in STAGE22[k]:
        if isinstance(d, dict) and d.get("mode") == "walk" and d.get("who") == J:
            d.update(kw)


_k3, _k4 = _k("Mi receta: harina, huevo, mantequilla y azúcar."), _k("¡Zzzí! ¡Yo rompo el huevo! ¡Rapidito!")
_obj(_k3, "recipe22", 0, hasta=None)
_obj(_k4, "egg22", 0, magia=True)
_obj(_k4, "egg22", 1, magia=True)
_obj(_k4, "egg22", 3, magia=True)
STAGE22[_k4].append(dict(mode="rompe", obj=(0.6, 0.6, 0.25), frm=0, at="fin", dur=0.9, n=0))
_obj(_k("¡Yo mezclo! ¡Rápido, rápido, rápido!"), "dough22", 3, magia=True)
_k7 = _k("Ahora se amasa. ¡Aprieto, doblo, aprieto!")
_obj(_k7, "rollpin22", 3, hasta=None, magia=True)
_k8 = _k("¡Los moldes! ¿Qué forma es esta?")
_obj(_k8, "cutter22", 0, magia=True)
_obj(_k8, "cutter22_man", 3, magia=True)
_obj(_k8, "dough22_man", 3, magia=True)
_obj(_k("¡Ahora sí! ¡Salto sobre la harina!"), "flour22", 0, magia=True)
for _t in ("¿¡Ñam!? ¡Ay, no! ¡No me coman!", "¡Se metió debajo de la mesa!", "¡Me escondo junto a esa caja calentita!",
           "¡Zzzí! ¡Yo vuelo más rápido que él!", "¡Ahora sí! ¡Salto sobre la harina!"):
    _walks(_k(_t), correr=True)
STAGE22[_k("¡Se metió debajo de la mesa!")].append(WALK(J, (3.6, 1.0), 4, correr=True))
STAGE22[_k("¡Me escondo junto a esa caja calentita!")].append(A(J, "esconderse", 0))
_kmiedo = _k("¡Por favor, no me coman!")
_rep(_kmiedo, pos={J: (1.6, 7.4), "PIPO": (2.5, 6.3), "TOTO": (4.7, 7.5), "LULA": (4.8, 8.0), "ZUMBI": (3.2, 7.9)})
STAGE22[_kmiedo].append(WALK("TOTO", (4.0, 6.9), 1, correr=True))
STAGE22[_k("¿Quieren correr conmigo? ¡Pero sin chocar!")].append(WALK("PIPO", (2.9, 6.4), 1, correr=True))
# hoja 3: en «¿Y si espío…?» la vista detalle dejaba el mantel tapando a todos: la escena queda en la vista «der»
_rep(_k("¿Y si espío un poquito? ¡Abro la puerta!"), cam="der")
for _d in STAGE22[_k("¿Y si espío un poquito? ¡Abro la puerta!")]:
    if isinstance(_d, dict) and _d.get("mode") == "cam":
        _d["solo"] = True
