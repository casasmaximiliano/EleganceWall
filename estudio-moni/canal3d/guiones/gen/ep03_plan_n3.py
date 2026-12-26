# EP03 (laundromat, Columbus) · plan de tomas y HUD de las secciones 7–10:
# 7 HIDDEN COST #3: PASSIVE · 8 LEVEL 7 THE DECISION · 9 YEAR ONE THE REAL P&L · 10 CLOSE.
# Genera guiones/ep03_plan_n3.json. Montos: guiones/ep03_numeros.py (se corre y se compara). Duraciones y textos: voz/ep03/lineas.json (se leen siempre:
# si cambian los cortes de voz, alcanza con volver a correr este archivo). Tomas: escenas/ep03_n3.js (e3c_*).
# p.ev = segundos desde el inicio de la toma hasta la palabra (evento físico sincronizado).
import json, os, re, subprocess, sys
AQ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hora_pausas import reloj
SAL = subprocess.run([sys.executable, f'{AQ}/guiones/ep03_numeros.py'], capture_output=True, text=True, check=True).stdout   # imprime solo si corre como programa
LIN = {f"s{r['sec']:02d}_l{r['n']:02d}": r for r in json.load(open(f'{AQ}/voz/ep03/lineas.json')) if r['sec'] >= 7}

# ---------- números: los del guion, comprobados contra la salida de ep03_numeros.py
AHORRO, OFERTA, SALDO, CORREDOR, NETO = 60000, 450000, 392822, 27000, 30178
CAJA = {'Oct': 11231, 'Nov': 16603, 'Dec': 21878, 'Jan': 30344, 'Feb': 37452}
SI_VENDE, MAS, RENTA9, SDE, SDE_FRANK, NETO_ANUAL, CUOTAS, CAPITAL = 67630, 7630, 570700, 75324, 124852, 8952, 66372, 25678
GAN = {m: int(g) for m, g in re.findall(r'^([A-Z][a-z]{2}) vueltas.*?ebitda\s+-?\d+ g\s+(-?\d+) caja', SAL, re.M)}
CAJ = {m: int(g) for m, g in re.findall(r'^([A-Z][a-z]{2}) vueltas.*? caja\s+(-?\d+)', SAL, re.M)}
MESES = ['Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec', 'Jan', 'Feb']
assert [GAN[m] for m in MESES[7:]] == [5713, 5372, 5275, 8466, 7108] and abs(sum(GAN.values()) - NETO_ANUAL) <= 1
assert all(CAJ[m] == v for m, v in CAJA.items())
assert OFERTA - SALDO - CORREDOR == NETO and CAJA['Feb'] + NETO == SI_VENDE and SI_VENDE - AHORRO == MAS and SDE - CUOTAS == NETO_ANUAL
for x in ('wash-dry-fold: ingreso 35240', 'feb wdf 9520', 'margen/lb 1.33', f'saldo {SALDO}', f'corredor {CORREDOR}', f'neto {NETO}', f'(9 años) {RENTA9}', 'facturación 299678', 'lavados 44073',
          f'SDE tuyo {SDE}', f'vendedor {SDE_FRANK}', f'capital pagado {CAPITAL}', 'tu sueldo por hora 3.63 con capital 14.05', 'Denise 16.78', 'horas sin cubrir 72', 'tus horas prom 48 año 2465'):
    assert x in SAL, x
INTERES = CUOTAS - CAPITAL; assert INTERES == 40694

AZ, ORO, VERDE, ROJO, NARANJA = '#5AA9E6', '#F5B83D', '#2FAE74', '#E4513F', '#FF7A1A'
def usd(v): return ('−' if v < 0 else '') + f'${abs(round(v)):,}'
def sub(en, es): return {"en": en, "es": es}
def et(ing, esp, v=None, icon="calendar", at=None, **kw): return {"c": "etiqueta", "mode": "lower", "name": sub(ing, esp), "icon": icon, "color": AZ, **({"sub": v} if v is not None else {}), "at": at or {"x": 1330, "y": 40}, "hasta": "fin", **kw}
def quien(ing, esp, icon, hasta="fin", y=690, **kw): return {"c": "etiqueta", "mode": "lower", "name": sub(ing, esp), "icon": icon, "en": 0, "hasta": hasta, "at": {"x": 90, "y": y}, **kw}
def co(palabra, x, y, dx, dy, icon, text=None, hasta="fin", **kw):
    return {"c": "callout", "palabra": palabra, "hasta": hasta, "at": {"x": x, "y": y}, "dx": dx, "dy": dy, "icon": icon, **({"text": text} if text is not None else {}), **kw}
def sfx(s, palabra=None, gan=-12, **kw): return {"s": s, "gan": gan, **({"palabra": palabra} if palabra else {}), **kw}
def pos(k, w):
    r = LIN[k]; i = r['texto'].lower().find(w.lower())
    if i < 0: raise SystemExit(f'{k}: no encuentro «{w}»')
    return r['dur'] * i / len(r['texto'])
segp = reloj(LIN, f'{AQ}/voz/ep03')   # hora por las pausas reales del .wav: manda en subtítulos, globos, etiquetas y caja; pos() queda para los cortes de toma y sus eventos 3D
def SUBS(k, *ps): return [{**sub(en, es), 'desde': round(max(0, segp(k, w) - .05) / LIN[k]['dur'], 4)} for w, en, es in ps]   # subtítulo por partes
def entre(k, a, b): return round(pos(k, b) - pos(k, a), 2)   # segundos entre dos palabras
def fr(k, w, menos=.12): return round(max(.01, (pos(k, w) - menos) / LIN[k]['dur']), 3)   # fracción de la línea justo antes de la palabra
def ev(k, w, en=0): return round(max(.15, pos(k, w) - (LIN[k]['dur'] * en if en else -.12)), 2)   # segundos desde el inicio de la toma (corta en `en`) hasta la palabra
def T(k, en=0, **p): return {"k": k, "p": p, "en": en}
def V(k, vista, en=0, **p): return T(k, en, vista=vista, **p)
OCU = [{"n": 1, "t": 0, "icon": "repair"}, {"n": 2, "t": 0, "icon": "key"}]   # #1 las máquinas, #2 el robo (ya destapados en las secciones 4 y 5)

L = {}
# ===== 7 · HIDDEN COST #3: PASSIVE
k = "s07_l00"
L[k] = {"toma": [T("e3c_semana", ev1=ev(k, "Denise"), ev2=99), T("e3c_semana", fr(k, "Seventy-two"), ev1=-2, ev2=.15, cerca=True), V("e3c_noche", "trapea", fr(k, "somebody has")), V("e3c_noche", "echa", fr(k, "unjam"))],
        "sub": sub("112 h open − 40 h Denise = 72 h", "112 h abierto − 40 h de Denise = 72 h"), "sub_w": "Seventy-two",
        "hud": [co("a hundred twelve", 640, 330, 330, -170, "clock", sub("112 h a week", "112 h por semana"), color=AZ, hasta=entre(k, "a hundred twelve", "Seventy-two")),
                co("Seventy-two", 1010, 420, 300, -190, "question", "72 h = ?", color=NARANJA, hasta=entre(k, "Seventy-two", "somebody has"))],
        "sfx": [sfx("pop", "Denise covers"), sfx("pop", "Seventy-two"), sfx("golpe_grave", "kick out", -14)]}
# #3 se destapa: la valla PASSIVE INCOME se cae y atrás estás vos (evento físico) + stinger_costo
k = "s07_l01"
L[k] = {"toma": V("e3c_poster", "cae", ev=ev(k, "is you")), "pausa": 1.3, "sub": sub("Hidden cost #3: you.", "Costo oculto #3: vos."), "sub_w": "is you",
        "hud": [{"c": "ocultos", "en": 0, "hasta": round(LIN[k]['dur'] + 1.1, 2), "ts": [0, 0, 0], "y": 60, "revela": OCU + [{"n": 3, "linea": k, "palabra": "is you", "icon": "you"}]}],
        "sfx": [sfx("golpe_grave", en=0, mas=1.32, gan=-5), sfx("stinger_costo", en=0, mas=1.32, gan=-4)]}
k = "s07_l02"
L[k] = {"toma": [V("e3c_domingo", "piso"), V("e3c_domingo", "celular", fr(k, "Frank walks")), V("e3c_domingo", "frank", fr(k, "He doesn't"))],
        "hud": [et("SUNDAY · 9:40 PM", "DOMINGO · 21:40", icon="clock", en=0, at={"x": 1120, "y": 40}, hasta=round(pos(k, "Frank walks"), 2)), quien("FRANK · ON SPEAKER", "FRANK · EN ALTAVOZ", "repair", y=830, en=fr(k, "He doesn't"))],
        "sfx": [sfx("golpe_grave", "wrench", -16)]}
L["s07_l03"] = {"toma": V("e3c_denise", "sienta"), "hud": [et("OCTOBER", "OCTUBRE", icon="leaf", en=0)], "sfx": [sfx("puerta_campanita", en=0, gan=-17)], "fondo_gan": [{"en": 0, "dur": "fin", "gan": -7, "rampa": .15}]}
k = "s07_l04"
L[k] = {"toma": [V("e3c_denise", "habla"), V("e3c_denise", "habla2", fr(k, "if we do"))], "hud": [quien("DENISE", "DENISE", "staff", y=830)]}
k = "s07_l05"
L[k] = {"toma": [V("e3c_jordan", "llega"), V("e3c_jordan", "cartel", fr(k, "And you start"))],
        "hud": [quien("JORDAN · 28 H A WEEK", "JORDAN · 28 H POR SEMANA", "staff", y=830, hasta=round(pos(k, "And you start"), 2))], "sfx": [sfx("pop", "Jordan"), sfx("ding", "Two dollars")]}
k = "s07_l06"; a = fr(k, "After their")
L[k] = {"toma": [V("e3c_libra", "balanza"), V("e3c_libra", "corte", a, ev=ev(k, "a dollar thirty", a))],
        "sub": sub("You keep $1.33 a pound", "Te quedan $1.33 por libra"), "sub_w": "a dollar thirty",
        "hud": [co("thirty-three pounds", 760, 420, -260, -200, "clock", sub("33 lb per hour", "33 lb por hora"), color=AZ, hasta=entre(k, "thirty-three pounds", "After their"))],
        "sfx": [sfx("drain", "the soap", -15), sfx("ka_ching", "a dollar thirty", -11)]}
k = "s07_l07"
L[k] = {"toma": [V("e3c_bolsas", "estante", de=6, a=10), V("e3c_bolsas", "etiquetas", fr(k, "By February"))], "sub": sub("60 → 170 lb a day", "60 → 170 lb por día"), "sub_w": "a hundred seventy",
        "hud": [co("sixty pounds", 760, 470, -260, -230, "supplies", sub("60 lb a day", "60 lb por día"), color=AZ, hasta=entre(k, "sixty pounds", "By February")), co("a hundred seventy", 1150, 420, 260, -240, "up", sub("170 lb a day", "170 lb por día"), color=VERDE)],
        "sfx": [sfx("pop", "sixty pounds"), sfx("pop", "a hundred seventy")]}
k = "s07_l08"
L[k] = {"toma": [V("e3c_jordan", "dobla"), V("e3c_bolsas", "estante", fr(k, "thirty-five", .3), de=10, a=18), V("e3c_bolsas", "entrega", fr(k, "In February"))],
        "sub": sub("Wash-dry-fold, 5 months: $35,240", "Lavado y doblado, 5 meses: $35,240"), "sub_w": "thirty-five",
        "hud": [co("nine thousand", 860, 400, -230, -200, "calendar", sub("February: $9,520", "Febrero: $9,520"), color=VERDE)], "sfx": [sfx("ka_ching", "thirty-five", -8), sfx("ka_ching", "nine thousand", -11)]}
k = "s07_l09"; mm = [("Oct", "October", "OCTOBER", "OCTUBRE", "five thousand seven", "leaf"), ("Nov", "November", "NOVEMBER", "NOVIEMBRE", "five thousand three", "rain"), ("Dec", "December", "DECEMBER", "DICIEMBRE", "five thousand two", "snow"), ("Jan", "January", "JANUARY", "ENERO", "eight thousand", "cold")]
sig = [pos(k, m[1]) for m in mm[1:]] + [LIN[k]['dur']]
L[k] = {"toma": [T("e3c_mes", fr(k, m[1]) if i else 0, mes=['oct', 'nov', 'dic', 'ene'][i]) for i, m in enumerate(mm)],
        "caja": [{"v": CAJA[m[0]], "palabra": m[4]} for m in mm],
        "hud": [et(m[2], m[3], GAN[m[0]], icon=m[5], palabra=m[4], color=ORO, hasta=round(s - pos(k, m[4]) - .1, 2)) for m, s in zip(mm, sig)],
        "sfx": [sfx("ka_ching", m[4], -11) for m in mm]}
k = "s07_l10"
L[k] = {"toma": [T("e3c_dobla"), T("e3c_equipo", fr(k, "It's a laundry service"))], "pausa": .7,
        "sub": sub("Not a laundromat. A laundry service.", "No es un lavadero. Es un servicio."), "sub_w": "It's a laundry service", "sfx": [sfx("pop", "With employees"), sfx("golpe_grave", "And you", -12)]}
k = "s07_l11"; a = fr(k, "In industry"); b = fr(k, "Passive was")
L[k] = {"toma": [T("e3c_semana", modo="tu48", ev1=-2, ev2=ev(k, "forty-eight")), T("e3c_duenos", a, ev=ev(k, "over forty", a)), V("e3c_poster", "piso", b)], "sub": sub("Passive was the ad.", "Lo pasivo era el aviso."), "sub_w": "It was the ad",
        "hud": [co("forty-eight", 1010, 420, 300, -190, "you", sub("You: 48 h a week", "Vos: 48 h por semana"), color=NARANJA, hasta=entre(k, "forty-eight", "In industry")),
                {"c": "fuentes", "palabra": "In industry", "hasta": entre(k, "In industry", "Passive was"), "bottom": 170, "text": sub("Source: American Coin-Op · 1 in 3 owners, 40+ h a week", "Fuente: American Coin-Op · 1 de cada 3 dueños, 40+ h por semana")}],
        "sfx": [sfx("tic_tac", en=0, gan=-15, hasta=2), sfx("pop", "over forty"), sfx("golpe_grave", "It was the ad", -9)]}

# ===== 8 · LEVEL 7 · THE DECISION
k = "s08_l00"
L[k] = {"toma": [V("e3c_marcus", "camina"), V("e3c_marcus", "puerta", fr(k, "opening doors"))], "hud": [et("FEBRUARY", "FEBRERO", icon="cold", en=0)], "sfx": [sfx("puerta_campanita", en=0, gan=-13), sfx("pop", "doors", -13)]}
k = "s08_l01"
L[k] = {"toma": [V("e3c_marcus", "habla"), V("e3c_marcus", "cheque", fr(k, "Four hundred", .35))],
        "sub": sub("Marcus offers $450,000", "Marcus ofrece $450,000"), "sub_w": "Four hundred", "hud": [quien("MARCUS · OWNS 5 LAUNDROMATS", "MARCUS · TIENE 5 LAVADEROS", "business", y=830, hasta=round(pos(k, "Four hundred") - .5, 2))],
        "sfx": [sfx("monedas", "Four hundred", -9)]}
# la oferta repartida: torre proporcional (los montos aparecen en 3D con la palabra)
k = "s08_l02"; b = fr(k, "You'd walk", .25); c = fr(k, "Brokers")
def partes(o): return [{"v": SALDO, "txt": "BANK", "monto": usd(SALDO), "ev": o[0]}, {"v": CORREDOR, "txt": "BROKER + LAWYERS", "monto": usd(CORREDOR), "ev": o[1]}, {"v": NETO, "txt": "YOU", "monto": usd(NETO), "ev": o[2], "colTxt": VERDE}]
L[k] = {"toma": [T("e3c_torre", total=OFERTA, txt=f"OFFER {usd(OFERTA)}", partes=partes([ev(k, "three hundred"), 99, 99])),
                 V("e3c_torre", "lado", c, total=OFERTA, txt=f"OFFER {usd(OFERTA)}", partes=partes([-3, ev(k, "twenty-seven", c), 99])),
                 V("e3c_torre", "resto", b, total=OFERTA, txt=f"OFFER {usd(OFERTA)}", partes=partes([-3, -2, ev(k, "thirty thousand", b)]))],
        "sub": sub(f"{usd(OFERTA)} − {usd(SALDO)} − {usd(CORREDOR)} = {usd(NETO)}", f"{usd(OFERTA)} − {usd(SALDO)} − {usd(CORREDOR)} = {usd(NETO)}"), "sub_w": "thirty thousand",
        "voz_gan": [{"en": 0, "dur": .15, "gan": 8, "rampa": .04}], "fondo_gan": [{"en": 0, "dur": .3, "gan": -12, "rampa": .15}],
        "sfx": [sfx("drain", "three hundred", -9), sfx("drain", "twenty-seven", -13), sfx("ka_ching", "thirty thousand", -10)]}
k = "s08_l03"
L[k] = {"toma": [V("e3c_cuenta", "mesa"), T("e3c_decision", fr(k, "Sixty-seven"), lado="a"), T("e3c_decision", fr(k, " Seven thousand", .1), lado="ambos")], "sub": sub(f"{usd(CAJA['Feb'])} + {usd(NETO)} = {usd(SI_VENDE)}", f"{usd(CAJA['Feb'])} + {usd(NETO)} = {usd(SI_VENDE)}"), "sub_w": "Sixty-seven", "caja": [{"v": CAJA['Feb'], "palabra": "thirty-seven"}],
        "hud": [co("thirty-seven", 480, 660, -90, -300, "bank", value=CAJA['Feb'], sign=False, hasta=entre(k, "thirty-seven", "Sixty-seven")),
                co(" Seven thousand", 470, 640, 330, -390, "piggy", sub(f"+{usd(MAS)} vs your savings", f"+{usd(MAS)} contra tus ahorros"), color=VERDE)],
        "sfx": [sfx("ka_ching", "Sixty-seven", -8), sfx("ding", " Seven thousand")]}
k = "s08_l04"; a = fr(k, "And Columbus")
L[k] = {"toma": [V("e3c_alquiler", "anios"), V("e3c_alquiler", "agua", a, ev=ev(k, "eighteen", a))],
        "sub": sub(f"9 more years of rent: {usd(RENTA9)}", f"9 años más de alquiler: {usd(RENTA9)}"), "sub_w": "five hundred",
        "sfx": [sfx("golpe_grave", "nine more", -13), sfx("drain", "five hundred", -11), sfx("pop", "eighteen")]}
k = "s08_l05"
L[k] = {"toma": [V("e3c_crece", "pasillo"), V("e3c_crece", "estudiantes", fr(k, "The students"))], "sub": sub("The worst year is behind you.", "Lo peor ya pasó."), "sub_w": "The worst year",
        "hud": [{"c": "linea", "en": 0, "hasta": round(pos(k, "The students") + .7, 2), "data": [GAN[x] for x in MESES[:11]], "start": 3, "letters": True, "icon": "up", "total": False, "x": 1430, "y": 330, "w": 860, "h": 480}],
        "sfx": [sfx("whoosh", en=0, gan=-13)]}
k = "s08_l06"
L[k] = {"toma": [V("e3c_clientas", "martes"), V("e3c_clientas", "uniformes", fr(k, "and which ones"))], "sfx": [sfx("puerta_campanita", "customers", -14)]}
L["s08_l07"] = {"toma": T("e3c_no"), "pausa": .8, "sub": sub("You say no.", "Decís que no."), "sfx": [sfx("golpe_grave", en=0, gan=-10, mas=.62)], "fondo_gan": [{"en": 0, "dur": .56, "gan": -8, "rampa": .12}]}
k = "s08_l08"
L[k] = {"toma": V("e3c_cuenta", "feb", ev=ev(k, "seven thousand")), "sub": sub(f"February: +{usd(GAN['Feb'])}", f"Febrero: +{usd(GAN['Feb'])}"), "sub_w": "seven thousand",
        "hud": [et("FEBRUARY", "FEBRERO", GAN['Feb'], icon="cold", palabra="seven thousand", color=ORO)], "sfx": [sfx("ka_ching", "seven thousand", -8)]}

# ===== 9 · YEAR ONE · THE REAL P&L
# recibo: primero las ventas; los gastos se imprimen seguidos hasta "seventy-five thousand" (TOTAL $75,324 antes del préstamo) y la cuota baja el TOTAL a $8,952.
pl = dict(self=264438, wdf=35240, rent=-54540, water=-11730, gas=-45024, staff=-58176, rep=-30015, rob=-4700, app=-7650, ins=-4404, otros=-8115, loan=-CUOTAS)   # otros: −$1 de redondeo mensual
assert sum(pl.values()) == NETO_ANUAL and sum(pl.values()) + CUOTAS == SDE
gastos = [("key", "Rent", "Alquiler", 'rent'), ("rain", "Water & sewer", "Agua y cloaca", 'water'), ("power", "Gas & electric", "Gas y luz", 'gas'), ("staff", "Staff", "Sueldos", 'staff'), ("repair", "Repairs", "Reparaciones", 'rep'),
          ("alert", "Break-in", "Robo", 'rob'), ("cash", "App readers & fees", "Lectores y app", 'app'), ("business", "Insurance", "Seguro", 'ins'), ("supplies", "Other & supplies", "Otros e insumos", 'otros')]
def rl(icon, ing, esp, v, **w): return {"c": "recibo_linea", "id": "pyl", "icon": icon, "label": sub(ing, esp), "amount": v, **w}
k = "s09_l00"; k1 = "s09_l01"; w = "Two hundred ninety-nine"; D0 = LIN[k]['dur']; D1 = LIN[k1]['dur']
fin0 = segp(k, w) + 1.0; lim1 = pos(k1, "seventy-five") - .25; paso = (D0 - fin0 + lim1) / 9; ts = [fin0 + j * paso for j in range(9)]   # segundos desde el inicio de l00 (sin la pausa)
g0 = [(g, t / D0) for g, t in zip(gastos, ts) if t < D0]; g1 = [(g, (t - D0) / D1) for g, t in zip(gastos, ts) if t >= D0]
def filas(gs): return [rl(i, a_, b_, pl[c], en=round(x, 3)) for (i, a_, b_, c), x in gs]
L[k] = {"toma": [V("e3c_pyl", "orbita"), V("e3c_crece", "pasillo", fr(k, w))], "sub": SUBS(k, ("Forty-four", "44,073 washes", "44.073 lavados"), (w, "44,073 washes · $299,678 in sales", "44.073 lavados · $299,678 en ventas")),
        "hud": [co("Forty-four", 700, 520, -220, -260, "store", sub("44,073 washes", "44.073 lavados"), color=AZ, hasta=entre(k, "Forty-four", w)),
                {"c": "recibo", "id": "pyl", "palabra": w, "hasta": "linea:s09_l03", "icon": "receipt", "no": "0365", "max": 12, "width": 760, "title": sub("YEAR ONE", "AÑO UNO"),
                 "states": [{"linea": k, "palabra": w, "mode": "big", "x": 1500, "y": 30, "s": .68}, {"linea": "s09_l02", "en": 0, "mode": "small", "s": .5, "y": 30}]},
                rl("income", "Self-service", "Autoservicio", pl['self'], en=round(segp(k, w) / D0, 3)), rl("income", "Wash-dry-fold", "Lavado y doblado", pl['wdf'], en=round((segp(k, w) + .4) / D0, 3))] + filas(g0),
        "sfx": [sfx("ka_ching", en=round(segp(k, w) / D0, 3), gan=-9), sfx("impresora", "in sales", -11)]}
k = k1
L[k] = {"toma": [V("e3c_pyl", "baja"), V("e3c_pyl", "alta", fr(k, "Frank's made")), V("e3c_domingo", "antes", fr(k, "The difference"))], "sub": sub(f"Yours {usd(SDE)} · Frank's {usd(SDE_FRANK)}", f"Vos {usd(SDE)} · Frank {usd(SDE_FRANK)}"), "sub_w": "a hundred twenty-four",
        "hud": filas(g1) + [co("seventy-five", 700, 480, -170, -210, "you", usd(SDE), color=ORO, hasta=entre(k, "seventy-five", "Frank's made")),
                {"c": "barras", "palabra": "a hundred twenty-four", "hasta": entre(k, "a hundred twenty-four", "The difference"), "x": 560, "y": 470, "w": 760, "h": 600,
                 "items": [{"v": SDE, "icon": "you", "color": ORO, "label": sub("You", "Vos")}, {"v": SDE_FRANK, "icon": "repair", "label": sub("Frank", "Frank")}]}],
        "sfx": [sfx("impresora", en=0, gan=-12), sfx("ding", "seventy-five"), sfx("pop", "a hundred twenty-four")]}
k = "s09_l02"
L[k] = {"toma": T("e3c_torre", solo=True, total=SDE, txt=f"YOUR STORE {usd(SDE)}", pared="#ffd9a8", partes=[{"v": CUOTAS, "txt": "BANK", "monto": usd(CUOTAS), "ev": ev(k, "bank")}, {"v": NETO_ANUAL, "txt": "YOU KEEP", "monto": usd(NETO_ANUAL), "ev": ev(k, "eight thousand"), "colTxt": VERDE}]),
        "sub": sub(f"After the loan: {usd(NETO_ANUAL)}", f"Después del préstamo: {usd(NETO_ANUAL)}"), "sub_w": "eight thousand",
        "hud": [rl("loan", "SBA loan", "Préstamo", pl['loan'], en=round((pos(k, "eight thousand") - .3) / LIN[k]['dur'], 3))], "sfx": [sfx("drain", "bank", -9), sfx("stinger_nivel", "eight thousand", -9)]}
k = "s09_l03"; e = ev(k, "twenty-five")
L[k] = {"toma": [T("e3c_torre", total=CUOTAS, txt=f"LOAN PAYMENTS {usd(CUOTAS)}", expr="feliz", pared="#bfe3cf", partes=[{"v": INTERES, "txt": "INTEREST", "monto": usd(INTERES), "ev": round(max(.3, e - .7), 2)}, {"v": CAPITAL, "txt": "PAID DOWN", "monto": usd(CAPITAL), "ev": e, "colTxt": VERDE}]),
                 V("e3c_marzo", "frente", fr(k, "That part is"))], "sub": sub(f"Principal paid down: {usd(CAPITAL)}", f"Capital ya pagado: {usd(CAPITAL)}"), "sub_w": "twenty-five", "sfx": [sfx("monedas", "twenty-five", -10)]}
k = "s09_l04"; a = fr(k, "That's three", .35); b = fr(k, "Denise makes", .3)
L[k] = {"toma": [V("e3c_noche", "reloj"), V("e3c_hora", "ancho", a, evs=[ev(k, "three dollars", a), ev(k, "fourteen", a), 99]), V("e3c_hora", "denise", b, evs=[-3, -3, ev(k, "sixteen", b)])],
        "sub": sub("You $3.63/h · Denise $16.78/h", "Vos $3.63/h · Denise $16.78/h"), "sub_w": "sixteen",
        "hud": [co("two thousand", 1180, 720, 20, -370, "clock", sub("2,465 h in one year", "2.465 h en un año"), color=NARANJA, hasta=entre(k, "two thousand", "That's three"))],
        "sfx": [sfx("tic_tac", en=0, gan=-14, hasta=2), sfx("monedas", "three dollars"), sfx("monedas", "fourteen", -13), sfx("ding", "sixteen")]}
k = "s09_l05"
L[k] = {"toma": [V("e3c_noche", "final"), V("e3c_noche", "final2", fr(k, "It did"))], "pausa": .9, "sub": sub("It worked for you. So did you.", "La plata trabajó. Vos también."), "sub_w": "So did you", "sfx": [sfx("click_luz", "So did you", -10)]}

# ===== 10 · CLOSE
k = "s10_l00"
L[k] = {"toma": [V("e3c_marzo", "persiana"), V("e3c_marzo", "cafe", fr(k, "Denise"))], "hud": [et("MARCH · 6 AM", "MARZO · 6 AM", icon="flower", en=0, at={"x": 1180, "y": 40})], "sfx": [sfx("click_luz", "You open"), sfx("puerta_campanita", "Denise", -13)]}
L["s10_l01"] = {"toma": V("e3c_marzo", "nombres"), "sfx": [sfx("pop", "names")]}
k = "s10_l02"
L[k] = {"toma": [V("e3c_marcus", "espera"), V("e3c_marzo", "todas", fr(k, "and you walk")), V("e3c_pyl", "baja", fr(k, "Would you"))],
        "hud": [co("Four hundred", 1250, 740, 150, -430, "cash", usd(OFERTA), color=VERDE, mas=-.25, hasta=round(entre(k, "Four hundred", "and you walk") + .25, 2)),
                co("seven thousand", 1260, 560, 260, -330, "piggy", sub(f"+{usd(MAS)}", f"+{usd(MAS)}"), color=VERDE, hasta=entre(k, "seven thousand", "Would you")),
                {"c": "pregunta", "palabra": "Would you", "hasta": "fin", "amount": OFERTA, "icon": "store", "q": sub("Would you sell?", "¿Lo venderías?")}],
        "sfx": [sfx("monedas", "Four hundred"), sfx("ding", "One for yes", -10)]}
k = "s10_l03"
L[k] = {"toma": [V("e3c_teaser", "grua", ev=ev(k, "a gym")), V("e3c_teaser", "cinta", fr(k, "your members")), V("e3c_teaser", "enero", fr(k, "and January"))], "sub": sub("Next: you open a gym.", "Próximo: abrís un gimnasio."), "sub_w": "you open", "sfx": [sfx("whoosh", en=.02, gan=-10), sfx("click_luz", "a gym", -9)]}

SEC = {
 "7": {"musica": "tema_tension", "antes": {"dur": 2.8, "toma": "e3c_noche", "p": {"vista": "vacio"}, "hud": [{"c": "nivel", "n": 6, "icon": "clock", "sub": sub("HIDDEN COST #3", "COSTO OCULTO #3"), "of": 7, "color": NARANJA}], "sfx": [{"s": "whoosh", "mas": .4}, {"s": "stinger_nivel", "mas": .5}]}},
 "8": {"musica": "tema_invierno", "antes": {"dur": 2.6, "toma": "e3c_marcus", "p": {"vista": "nieve"}, "hud": [{"c": "nivel", "n": 7, "icon": "scale", "sub": sub("THE OFFER", "LA OFERTA"), "of": 7}], "sfx": [{"s": "whoosh"}, {"s": "stinger_nivel", "mas": .1}]}},
 "9": {"musica": "tema_cierre", "antes": {"dur": 1.6, "toma": "e3c_mes", "p": {"mes": "feb"}, "hud": [{"c": "calendario", "dur": 1.5, "n": 12, "unit": "months", "from": "snow", "to": "flower"}], "sfx": [{"s": "whoosh"}]}},
 "10": {},
}

# ---------- controles: todas las líneas, palabras y claves de toma existen; duración de cada toma; subtítulos con la palabra (nunca más de 0,3 s antes)
falta = set(LIN) ^ set(L)
if falta: raise SystemExit(f'líneas sin plan o de más: {sorted(falta)}')
hay = set(re.findall(r'^  async (\w+)\(M', open(f'{AQ}/escenas/ep03_n3.js').read(), re.M)); n = sum(1 for s in SEC.values() if s.get('antes', {}).get('toma'))
for k, v in L.items():
    if 'sub_w' in v: v['sub_en'] = round(max(0, segp(k, v.pop('sub_w')) - .1) / LIN[k]['dur'], 3)
    for e in v.get('hud', []) + v.get('sfx', []) + v.get('caja', []):
        if 'palabra' in e: pos(k, e['palabra'])
    suyas = {e['palabra'] for e in v.get('hud', []) + v.get('caja', []) if 'palabra' in e and 'amount' not in e and e.get('c') != 'recibo'}
    for e in v.get('hud', []) + v.get('sfx', []) + v.get('caja', []):   # montos y su sonido, a la hora real de la palabra
        if e.get('palabra') in suyas and 'palabra' in e and e.get('c') not in ('recibo', 'recibo_linea'):
            w = e.pop('palabra'); dif = segp(k, w) - pos(k, w); e['en'] = round(segp(k, w) / LIN[k]['dur'], 4)
            if isinstance(e.get('hasta'), (int, float)): e['hasta'] = round(e['hasta'] - dif, 2)
    for e in v.get('hud', []):
        if isinstance(e.get('hasta'), float) and e['hasta'] < .9: print(f"AVISO {k}: {e.get('c')} dura {e['hasta']} s"); e['hasta'] = .9
    tt = v['toma'] = v['toma'] if isinstance(v['toma'], list) else [v['toma']]; n += len(tt); ens = [t['en'] for t in tt]
    if ens != sorted(set(ens)): raise SystemExit(f'{k}: cortes desordenados {ens}')
    for t, z in zip(tt, ens[1:] + [1]):
        if t['k'] not in hay: raise SystemExit(f"{k}: no existe la toma {t['k']}")
        d = (z - t['en']) * LIN[k]['dur']
        if d < 1.1 or d > 4.8: print(f"AVISO {k}: {t['k']} {t['p'].get('vista', '')} dura {d:.1f} s")
json.dump({"secciones": SEC, "lineas": L}, open(f'{AQ}/guiones/ep03_plan_n3.json', 'w'), ensure_ascii=False, indent=1)
print('ep03_plan_n3.json:', len(L), 'líneas,', n, 'tomas,', round(sum(r['dur'] for r in LIN.values()), 1), 's de voz')
