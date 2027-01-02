"""Lo que hacen los que no hablan (2/1/2027): se sientan, se esconden detrás de alguien y se asoman, se apoyan, se tapan
la cara, se ríen… Puesto a mano, escena por escena, para los capítulos 34 y 35. Clave: (día, escena) como en STAGE.
reacciones.sumar() lo agrega a la escena antes de poner las reacciones solas. En los capítulos nuevos se escribe directo en el guion."""


def a(who, que, frm, hasta=None, **k):
    return [dict(mode="accion", who=who, que=que, frm=frm, hasta=frm if hasta is None else hasta, **k)]


def cara(who, emo, frm, hasta=None):
    return [dict(mode="cara", who=who, emo=emo, frm=frm, hasta=frm if hasta is None else hasta)]


def tapa(who, frm, hasta=None):  # las manos en la cabeza, con miedo: «¡no quiero mirar!»
    return a(who, "taparse", frm, hasta) + cara(who, "miedo", frm, hasta)


def va(who, to, frm):
    return [dict(mode="walk", who=who, to=to, frm=frm)]


def escondido(who, detras, lugar, frm, hasta, asoma=None):
    """Corre a «lugar» (al lado y un poco más atrás de «detras»), se esconde y después espía."""
    x = va(who, lugar, frm) + a(who, "esconderse", frm + 1, hasta, hacia=detras) + cara(who, "miedo", frm, asoma or hasta)
    return x + (a(who, "asomarse", hasta + 1, asoma, hacia=detras) if asoma else [])


ME, GA, BA, CA, RO = "G:Melchor", "G:Gaspar", "G:Baltasar", "G:Camilo", "G:Rosaura"
USO = {
    (34, 3): a("PIPO", "carcajada", 3) + a("ZUMBI", "carcajada", 3),
    (34, 6): escondido(GA, ME, (-3.2, 0.75), 4, 5, 6),
    (34, 7): a("PIPO", "sentarse", 3, 5) + a("PIPO", "respingo", 6, hacia=CA) + a("PIPO", "carcajada", 7),
    (34, 9): a("PIPO", "carcajada", 5),
    (34, 10): a("PIPO", "asomarse", 1, 2, hacia="TOTO") + a("PIPO", "carcajada", 7) + a("ABU", "asombro", 1, hacia="TOTO") + a("ABU", "carcajada", 7),
    (34, 11): a("PIPO", "asombro", 7, hacia=CA) + a("TOTO", "asombro", 7, hacia=CA) + a("ZUMBI", "asombro", 7, hacia=CA),
    (34, 12): a("PIPO", "carcajada", 1) + a("PIPO", "carcajada", 3),
    (34, 13): a("PIPO", "carcajada", 3) + a("ABU", "decir_no", 1),
    (34, 14): a("PIPO", "asomarse", 1, lado=-1) + a("PIPO", "asomarse", 4, lado=1) + a("TOTO", "sentarse", 5, 7),
    (34, 17): escondido(GA, "TOTO", (-3.05, 0.6), 2, 4, 6) + a("TOTO", "asomarse", 3, 4, hacia="PIPO") + a("ZUMBI", "carcajada", 6),
    (34, 18): a(GA, "carcajada", 3) + a(GA, "carcajada", 5),
    (34, 20): a("PIPO", "sentarse", 1, 2) + a(BA, "sentarse", 1, 2),
    (34, 21): a("PIPO", "asombro", 3, hacia="TOTO") + a("ABU", "respingo", 5, hacia="TOTO", fuerza=0.45) + a("PIPO", "respingo", 5, hacia="TOTO"),
    (34, 26): a(GA, "puchero", 3, 5) + a(BA, "puchero", 5),
    (34, 27): a("PIPO", "sentarse", 0, 5) + a("PIPO", "carcajada", 1) + a(BA, "carcajada", 1) + a("TOTO", "respingo", 4, hacia=CA, delay=0.9),
    (34, 30): a("PIPO", "asombro", 5, hacia="LULA") + a("TOTO", "asombro", 5, hacia="LULA"),
    (34, 32): a(ME, "decir_si", 2),
    (34, 33): a(ME, "asomarse", 1, 2, hacia="PIPO") + a("TOTO", "asombro", 5, 6) + a(ME, "asombro", 4, hacia="PIPO"),
    (34, 36): a("ABU", "saludar", 7) + a("ABU", "carcajada", 6),
    (35, 1): a(ME, "asomarse", 3, hacia="TOTO") + tapa("PIPO", 3),
    (35, 4): a("TOTO", "asomarse", 1, 2, hacia=CA),
    (35, 5): a("PIPO", "sentarse", 3, 5) + a("ZUMBI", "carcajada", 3),
    (35, 7): a("PIPO", "saludar", 2) + tapa("PIPO", 3, 4) + a("PIPO", "carcajada", 6) + a("ZUMBI", "respingo", 5, hacia="TOTO"),
    (35, 9): a("PIPO", "carcajada", 7) + a(CA, "carcajada", 7) + a(ME, "carcajada", 6),
    (35, 13): a("ABU", "escuchar", 3, 4, hacia=CA) + a("PIPO", "brazos_arriba", 1),
    (35, 14): tapa("PIPO", 4) + a(BA, "asombro", 4, hacia="TOTO"),
    (35, 15): a("TOTO", "asomarse", 4, hacia=CA) + a("TOTO", "respingo", 6, hacia=CA),
    (35, 16): a("PIPO", "brazos_arriba", 3) + a("PIPO", "respingo", 4, hacia=CA),
    (35, 17): a("PIPO", "sentarse", 0, 2) + a("PIPO", "pensar", 4, 5),
    (35, 19): a("PIPO", "asombro", 2, hacia="TOTO") + tapa("PIPO", 5) + a(CA, "carcajada", 6),
    (35, 20): tapa("PIPO", 6) + a("PIPO", "carcajada", 8),
    (35, 21): tapa("PIPO", 4, 6) + a("PIPO", "puchero", 7),
    (35, 22): a("PIPO", "sentarse", 3, 8) + a("TOTO", "sentarse", 5, 8),
    (35, 24): a("PIPO", "asco", 2, hacia="TOTO") + a("ZUMBI", "asco", 2, hacia="TOTO"),
    (35, 25): a("TOTO", "puchero", 3, 4),
    (35, 27): a("TOTO", "asomarse", 0, hacia=CA) + a("PIPO", "respingo", 1, hacia=CA) + a("TOTO", "puchero", 5),
    (35, 28): tapa("PIPO", 3) + a("PIPO", "respingo", 1, hacia=CA) + a("ABU", "aplaudir", 6) + a("TOTO", "saltitos", 6),
    (35, 30): va("PIPO", (4.95, 0.0), 2) + a("PIPO", "apoyarse", 3, 4, hacia=CA),
    (35, 33): tapa(ME, 5) + a("PIPO", "carcajada", 6),
    (35, 34): tapa(ME, 3) + a(ME, "respingo", 4, hacia=RO),
    (35, 35): a(BA, "aplaudir", 3),
    (35, 36): a(CA, "carcajada", 5) + a("ZUMBI", "saltitos", 1),
    (35, 38): a("ABU", "saludar", 6) + a(ME, "brazos_arriba", 3) + a(CA, "saltitos", 3),
}
