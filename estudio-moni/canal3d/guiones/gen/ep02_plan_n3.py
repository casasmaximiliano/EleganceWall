# EP02 (food truck, Austin) · plan de tomas y HUD de las secciones 7–10:
# 7 HIDDEN COST #3: THE CUT · 8 LEVEL 7 THE DECISION · 9 YEAR ONE THE REAL P&L · 10 CLOSE.
# Genera guiones/ep02_plan_n3.json. Montos: guiones/ep02_numeros.py (se importa; nada escrito a mano).
# Tomas: escenas/ep02_n3.js (e2c_*). p.ev = segundos desde el inicio de la toma hasta la palabra (evento físico sincronizado).
import json, os, sys, io, contextlib, importlib.util
AQ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
spec = importlib.util.spec_from_file_location('n', f'{AQ}/guiones/ep02_numeros.py'); N = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(N)
LIN = {f"s{r['sec']:02d}_l{r['n']:02d}": r for r in json.load(open(f'{AQ}/voz/ep02/lineas.json'))}

AZ, ORO, VERDE, ROJO, NARANJA = '#5AA9E6', '#F5B83D', '#2FAE74', '#E4513F', '#FF7A1A'
CM = N.caja_mes
def usd(v, dec=False): return ('−' if v < 0 else '') + '$' + (f'{abs(v):,.2f}' if dec else f'{abs(round(v)):,}')
def sub(en, es): return {"en": en, "es": es}
def mes(en, es, v, **kw): return {"c": "etiqueta", "mode": "lower", "name": {"en": en, "es": es}, "icon": "calendar", "color": AZ, "sub": v, "at": {"x": 1330, "y": 40}, "hasta": "fin", **kw}
def quien(en, es, icon, hasta="fin", y=830): return {"c": "etiqueta", "mode": "lower", "name": {"en": en, "es": es}, "icon": icon, "en": 0, "hasta": hasta, "at": {"x": 90, "y": y}}
Y_LAB_SUB = 690   # zócalo cuando hay subtítulo (y = 930) en pantalla: con 830 lo tapaba (QA v2, toma 153)
def pos(k, w):
    r = LIN[k]; i = r['texto'].lower().find(w.lower())
    if i < 0: raise SystemExit(f'{k}: no encuentro «{w}»')
    return r['dur'] * i / len(r['texto'])
def tarde(k, e, mas=.85):
    """QA v2: montos que entraban ~0,7–1,06 s antes de la voz. 'palabra' no admite 'mas' en episodio.py; 'en' sí"""
    e = dict(e); w = e.pop("palabra"); return {**e, "en": round(pos(k, w) / LIN[k]['dur'], 3), "mas": mas}
def ev(k, w, en=0):
    """segundos desde el inicio de la toma (que corta en la fracción en de la línea) hasta la palabra w"""
    ini = LIN[k]['dur'] * en - (.12 if not en else 0)
    return round(pos(k, w) - ini, 2)

# ---------- números (todo de ep02_numeros.py)
gan = dict(N.ganancia)   # ganancia por mes
assert N.fest_bruto == 28080 and N.fest_corte == 5616 and N.fest_staff == 2790 and N.parque_perdido == 2028 and N.fest_neto == 9842
comida_tarjeta = round(N.fest_bruto * N.food_cost_pct + N.fest_dias * N.fest_clientes_dia * N.pct_tarjeta * N.fee_ticket)
assert N.fest_bruto - N.fest_corte - N.fest_staff - comida_tarjeta == N.fest_neto
assert (gan['Oct'], gan['Nov'], gan['Dec'], gan['Jan'], gan['Feb'], gan['Mar']) == (12007, 3821, 1962, 475, 2334, 4564)
assert (CM['Oct'], CM['Nov'], CM['Dec'], CM['Jan'], CM['Feb'], CM['Mar']) == (41615, 45436, 47398, 47873, 50207, 54771)
assert N.caja_si_vendes == 90207 and N.mas_que_empezaste == 15207 and N.perdida_camion == 5000
assert N.anual == 39871 and N.facturacion == 205010 and N.tickets_anual == 15770 and N.resultado_vs_inversion == -20229
MESES = ['Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec', 'Jan', 'Feb', 'Mar']
OCU = [{"n": 1, "t": 0, "icon": "store"}, {"n": 2, "t": 0, "icon": "sun"}]   # #1 commissary, #2 el calor (ya destapados en las secciones 4 y 5)

L = {}
# ===== 7 · HIDDEN COST #3: THE CUT
L["s07_l00"] = {"toma": {"k": "e2c_grant", "p": {"vista": "llega"}}, "sub": sub("September: Grant is back.", "Septiembre: vuelve Grant."),
               "hud": [quien("GRANT · EVENT ORGANIZER", "GRANT · ORGANIZADOR DE EVENTOS", "party", hasta=3.2, y=Y_LAB_SUB)]}
L["s07_l01"] = {"toma": [{"k": "e2c_grant", "p": {"vista": "habla"}, "en": 0}, {"k": "e2c_grant", "p": {"vista": "pulsera", "ev": .3}, "en": .78}],
               "hud": [quien("GRANT", "GRANT", "party", hasta=round(LIN["s07_l01"]['dur'] - .3, 2)),   # sale antes del subtítulo de s07_l02
                       {"c": "callout", "palabra": "twenty percent", "hasta": "fin", "at": {"x": 960, "y": 560}, "dx": 300, "dy": -260, "icon": "percent", "text": sub("20% of your gross", "20% de tus ventas"), "color": NARANJA}],
               "sfx": [{"s": "ding", "palabra": "twenty percent", "gan": -10}]}
L["s07_l02"] = {"toma": [{"k": "e2c_festival", "p": {"vista": "aerea"}, "en": 0}, {"k": "e2c_festival", "p": {"vista": "fila"}, "en": .48}],
               "sub": sub("6 festival days · 360 orders a day", "6 días de festival · 360 pedidos por día"),
               "hud": [{"c": "callout", "palabra": "three hundred sixty", "hasta": "fin", "at": {"x": 760, "y": 560}, "dx": 260, "dy": -300, "icon": "receipt", "text": sub("× 6 = 2,160 orders", "× 6 = 2.160 pedidos"), "color": AZ}],
               "sfx": [{"s": "pop", "palabra": "six festival", "gan": -12}]}
L["s07_l03"] = {"toma": [{"k": "e2c_festival", "p": {"vista": "ventanilla"}, "en": 0}, {"k": "e2c_festival", "p": {"vista": "noche"}, "en": .55}],
               "hud": [{"c": "recibo", "id": "fest", "palabra": "Twenty-eight", "hasta": "fin_s07_l07", "icon": "party", "no": "1031", "max": 5, "width": 560, "title": {"en": "FESTIVAL", "es": "FESTIVAL"},
                        "states": [{"linea": "s07_l03", "palabra": "Twenty-eight", "mode": "big", "x": 1500, "y": 110}]},
                       {"c": "recibo_linea", "id": "fest", "icon": "income", "label": "sales", "amount": N.fest_bruto, "palabra": "Twenty-eight"}],
               "sfx": [{"s": "ka_ching", "palabra": "Twenty-eight", "gan": -9}, {"s": "ka_ching", "palabra": "The biggest", "gan": -12}, {"s": "ka_ching", "palabra": "ever see", "gan": -12}]}
# #3 se destapa: el 20 % de arriba del fajo se levanta y se va (evento físico) + stinger_costo
L["s07_l04"] = {"toma": [{"k": "e2c_corte", "p": {"ev": ev("s07_l04", "Off the top")}, "en": 0}, {"k": "e2c_festival", "p": {"vista": "plancha"}, "en": .7}],
               "hud": [{"c": "recibo_linea", "id": "fest", "icon": "percent", "label": {"en": "Grant 20%", "es": "Grant 20%"}, "amount": -N.fest_corte, "palabra": "five thousand"},
                       {"c": "ocultos", "en": 0, "hasta": "fin", "ts": [0, 0, 0], "revela": OCU + [{"n": 3, "linea": "s07_l04", "palabra": "Off the top", "icon": "percent"}]}],
               "sfx": [{"s": "drain", "palabra": "five thousand", "gan": -13}, {"s": "stinger_costo", "palabra": "Off the top", "gan": -4}]}
L["s07_l05"] = {"toma": [{"k": "e2c_ticket", "p": {"vista": "bandeja"}, "en": 0}, {"k": "e2c_ticket", "p": {"vista": "monedas", "ev": ev("s07_l05", "two sixty", .38)}, "en": .38}],
               "hud": [{"c": "callout", "palabra": "thirteen-dollar", "hasta": "linea:s07_l06", "at": {"x": 700, "y": 520}, "dx": -240, "dy": -250, "icon": "receipt", "value": N.ticket, "sign": False},
                       {"c": "callout", "palabra": "two sixty", "hasta": "fin", "at": {"x": 1350, "y": 520}, "dx": 160, "dy": -260, "icon": "percent", "text": usd(-N.corte_ticket, True), "color": ROJO},
                       {"c": "callout", "palabra": "eight forty-five", "hasta": "fin", "at": {"x": 900, "y": 700}, "dx": -120, "dy": -330, "icon": "coins", "text": f"{usd(N.margen_ticket, True)} → {usd(N.margen_ticket_fest, True)}", "color": ORO}],
               "sfx": [{"s": "monedas", "palabra": "two sixty", "gan": -13}]}
L["s07_l06"] = {"toma": [{"k": "e2c_festival", "p": {"vista": "equipo"}, "en": 0}, {"k": "e2c_parque_vacio", "en": .5}],
               "sub": sub("4 weekend days away from your spot", "4 días de fin de semana sin tu lugar"),
               "hud": [{"c": "recibo_linea", "id": "fest", "icon": "staff", "label": {"en": "2 helpers", "es": "2 ayudantes"}, "amount": -N.fest_staff, "palabra": "two thousand seven"},
                       {"c": "callout", "palabra": "two thousand twenty-eight", "hasta": "fin", "at": {"x": 700, "y": 640}, "dx": -220, "dy": -330, "icon": "store", "text": sub(f"Park days lost {usd(-N.parque_perdido)}", f"Días de parque perdidos {usd(-N.parque_perdido)}"), "color": ROJO}],
               "sfx": [{"s": "drain", "palabra": "two thousand seven", "gan": -14}, {"s": "drain", "palabra": "two thousand twenty-eight", "gan": -14}]}
L["s07_l07"] = {"toma": [{"k": "e2c_festival", "p": {"vista": "noche"}, "en": 0}, {"k": "e2c_tu_ventana", "p": {"expr": "feliz", "anim": "emote-yes", "est": "oct"}, "en": .58}],
               "sub": sub(f"Festival net: {usd(N.fest_neto)}", f"Neto del festival: {usd(N.fest_neto)}"),
               "hud": [{"c": "recibo_linea", "id": "fest", "icon": "supplies", "label": {"en": "Food & card fees", "es": "Comida y tarjeta"}, "amount": -comida_tarjeta, "palabra": "nine thousand"}],
               "sfx": [{"s": "ka_ching", "palabra": "nine thousand", "gan": -8}]}
L["s07_l08"] = {"toma": {"k": "e2c_cuenta", "p": {"vista": "caja"}}, "sub": sub(f"October: +{usd(gan['Oct'])}", f"Octubre: +{usd(gan['Oct'])}"),
               "caja": [{"v": CM['Oct'], "palabra": "twelve thousand"}], "hud": [mes("OCTOBER", "OCTUBRE", gan['Oct'], palabra="twelve thousand", color=ORO, icon="party")],
               "sfx": [{"s": "ka_ching", "palabra": "twelve thousand", "gan": -7}, {"s": "stinger_nivel", "palabra": "Your best", "gan": -12}]}
L["s07_l09"] = {"toma": [{"k": "e2c_carpa", "p": {"vista": "ancho"}, "en": 0}, {"k": "e2c_carpa", "p": {"vista": "cerca"}, "en": .5}],
               "sub": sub(f"Grant: {usd(N.fest_corte)} · your fire system: {usd(N.supresion)}", f"Grant: {usd(N.fest_corte)} · tu sistema contra incendios: {usd(N.supresion)}"),
               "hud": [{"c": "barras", "palabra": "fire system", "hasta": "fin", "x": 1460, "y": 470, "w": 640, "h": 560, "max": N.fest_corte,
                        "items": [{"v": N.fest_corte, "icon": "percent", "color": NARANJA, "label": {"en": "Grant", "es": "Grant"}}, {"v": N.supresion, "icon": "fire", "color": AZ, "label": {"en": "Fire system", "es": "Anti-incendio"}}]}],
               "sfx": [{"s": "monedas", "en": .1, "gan": -14}]}
lin12 = [gan[k] for k in MESES]
L["s07_l10"] = {"toma": [{"k": "e2c_festival", "p": {"vista": "desarme"}, "en": 0}, {"k": "e2c_parque", "p": {"est": "nov"}, "en": .3}, {"k": "e2c_parque", "p": {"est": "dic"}, "en": .58}],
               "caja": [{"v": CM['Nov'], "palabra": "three thousand eight"}, {"v": CM['Dec'], "palabra": "one thousand nine"}],
               "hud": [{"c": "linea", "en": 0, "hasta": "linea:s07_l11", "data": lin12[:9], "start": 4, "letters": True, "icon": "up", "total": False, "w": 900, "h": 520, "y": 480, "x": 760},
                       mes("NOVEMBER", "NOVIEMBRE", gan['Nov'], palabra="November", hasta=round(pos("s07_l10", "December") - pos("s07_l10", "November") - .45, 2), color=ORO, icon="leaf"), mes("DECEMBER", "DICIEMBRE", gan['Dec'], palabra="December", icon="rain")],
               "sfx": [{"s": "whoosh", "en": 0, "gan": -12}, {"s": "ding", "palabra": "three thousand eight", "gan": -12}, {"s": "ding", "palabra": "one thousand nine", "gan": -12}]}
L["s07_l11"] = {"toma": {"k": "e2c_parque", "p": {"est": "ene"}}, "sfx": [{"s": "whoosh", "en": .1, "gan": -16}]}
L["s07_l12"] = {"toma": [{"k": "e2c_parque", "p": {"est": "ene", "vista": "parabrisas"}, "en": 0}, {"k": "e2c_tu_ventana", "p": {"expr": "cansada", "est": "ene"}, "en": .42}],
               "sub": sub("January: 40 customers a day", "Enero: 40 clientes por día"),
               "caja": [tarde("s07_l12", {"v": CM['Jan'], "palabra": "Four hundred"})], "hud": [tarde("s07_l12", mes("JANUARY", "ENERO", gan['Jan'], palabra="Four hundred", icon="cold"))],
               "sfx": [tarde("s07_l12", {"s": "ding", "palabra": "Four hundred", "gan": -12})]}
L["s07_l13"] = {"toma": {"k": "e2c_parque", "p": {"est": "feb"}}, "caja": [{"v": CM['Feb'], "palabra": "two thousand"}],
               "hud": [mes("FEBRUARY", "FEBRERO", gan['Feb'], palabra="two thousand", icon="cold")], "sfx": [{"s": "ka_ching", "palabra": "two thousand", "gan": -11}]}
L["s07_l14"] = {"toma": [{"k": "e2c_commissary", "p": {"vista": "llega"}, "en": 0}, {"k": "e2c_commissary", "p": {"vista": "manguera"}, "en": .45}],
               "sub": sub("Commissary: 11 p.m., every night", "Commissary: 11 p.m., todas las noches"),
               "hud": [{"c": "callout", "palabra": "the thousand dollars", "hasta": "fin", "at": {"x": 1100, "y": 600}, "dx": 250, "dy": -260, "icon": "store", "value": -1000, "unit": "perMonth"}],
               "sfx": [{"s": "tic_tac", "en": 0, "gan": -15, "hasta": 2}, {"s": "drain", "palabra": "the thousand dollars", "gan": -13}]}

# ===== 8 · LEVEL 7 · THE DECISION
L["s08_l00"] = {"toma": [{"k": "e2c_grant", "p": {"vista": "camina", "mes": "mar"}, "en": 0}, {"k": "e2c_grant", "p": {"vista": "golpe", "mes": "mar"}, "en": .55}],
               "sub": sub("March", "Marzo"), "sfx": [{"s": "pop", "palabra": "He's not", "gan": -12}, {"s": "pop", "palabra": "book you", "gan": -12}]}
L["s08_l01"] = {"toma": {"k": "e2c_grant", "p": {"vista": "habla", "mes": "mar"}},
               "hud": [quien("GRANT", "GRANT", "party"),
                       {"c": "callout", "palabra": "Forty thousand", "hasta": "fin", "at": {"x": 1180, "y": 560}, "dx": 220, "dy": -280, "icon": "cash", "value": N.oferta, "sign": False, "color": VERDE}],
               "sfx": [{"s": "monedas", "palabra": "Forty thousand", "gan": -9}]}
L["s08_l02"] = {"toma": [{"k": "e2c_camion_valor", "p": {"vista": "precio", "ev": 99}, "en": 0}, {"k": "e2c_camion_valor", "p": {"vista": "gira"}, "en": .3},
                         {"k": "e2c_camion_valor", "p": {"vista": "precio", "ev": ev("s08_l02", "five thousand", .6)}, "en": .6}],
               "hud": [{"c": "callout", "palabra": "forty-five", "hasta": "fin", "at": {"x": 1180, "y": 520}, "dx": -300, "dy": -280, "icon": "truck", "text": sub(f"Paid {usd(N.camion)}", f"Pagaste {usd(N.camion)}"), "color": VERDE},
                       {"c": "callout", "palabra": "five thousand", "hasta": "fin", "at": {"x": 1300, "y": 600}, "dx": -240, "dy": 150, "icon": "down", "text": f"{usd(N.oferta)} ({usd(-N.perdida_camion)})", "color": ROJO}],
               "sfx": [{"s": "drain", "palabra": "five thousand", "gan": -13}]}
L["s08_l03"] = {"toma": {"k": "e2c_camion_valor", "p": {"vista": "pila"}}, "sub": sub("The truck was never the expensive part.", "El camión nunca fue la parte cara."),
               "sfx": [{"s": "golpe_grave", "en": .1, "gan": -10}]}
L["s08_l04"] = {"toma": [{"k": "e2c_decision", "p": {"lado": "a"}, "en": 0}, {"k": "e2c_decision", "p": {"lado": "ambos"}, "en": .55}],
               "sub": sub(f"{usd(CM['Feb'])} + {usd(N.oferta)} = {usd(N.caja_si_vendes)}", f"{usd(CM['Feb'])} + {usd(N.oferta)} = {usd(N.caja_si_vendes)}"),
               "hud": [{"c": "callout", "palabra": "fifty thousand", "hasta": "linea:s08_l05", "at": {"x": 640, "y": 620}, "dx": -230, "dy": -320, "icon": "bank", "value": CM['Feb'], "sign": False},
                       {"c": "callout", "palabra": "Take his", "hasta": "linea:s08_l05", "at": {"x": 800, "y": 660}, "dx": 250, "dy": -380, "icon": "cash", "value": N.oferta, "color": VERDE}],
               "sfx": [{"s": "ka_ching", "palabra": "ninety thousand", "gan": -8}]}
L["s08_l05"] = {"toma": {"k": "e2c_decision", "p": {"lado": "a2"}},
               "hud": [{"c": "barras", "en": 0, "hasta": "fin", "x": 1380, "y": 470, "w": 760, "h": 600, "badge": f"+{usd(N.mas_que_empezaste)}", "badgeColor": VERDE,
                        "items": [{"v": N.caja_si_vendes, "icon": "cash", "label": {"en": "Sell", "es": "Vender"}}, {"v": N.ahorro, "icon": "piggy", "color": ORO, "label": {"en": "Savings", "es": "Ahorros"}}]}]}
L["s08_l06"] = {"toma": [{"k": "e2c_festival", "p": {"vista": "fila", "flash": True}, "en": 0}, {"k": "e2c_rosa", "p": {"vista": "rie"}, "en": .36}, {"k": "e2c_parque", "p": {"est": "mar", "vista": "regulares"}, "en": .62}],
               "sfx": [{"s": "whoosh", "en": 0, "gan": -12}]}
L["s08_l07"] = {"toma": {"k": "e2c_tu_ventana", "p": {"expr": "preocupada", "anim": "emote-no", "est": "mar"}}, "pausa": .8, "sub": sub("You say no.", "Decís que no."),
               "sfx": [{"s": "golpe_grave", "en": 0, "gan": -10}]}
L["s08_l08"] = {"toma": {"k": "e2c_parque", "p": {"est": "mar"}}, "sub": sub(f"March: +{usd(gan['Mar'])}", f"Marzo: +{usd(gan['Mar'])}"),
               "caja": [{"v": CM['Mar'], "palabra": "four thousand"}], "hud": [mes("MARCH", "MARZO", gan['Mar'], palabra="four thousand", color=ORO, icon="flower")],
               "sfx": [{"s": "ka_ching", "palabra": "four thousand", "gan": -8}]}

# ===== 9 · YEAR ONE · THE REAL P&L
L["s09_l00"] = {"toma": [{"k": "e2c_pyl", "p": {"vista": "orbita"}, "en": 0}, {"k": "e2c_festival", "p": {"vista": "aerea"}, "en": .55}],
               "sub": sub(f"1 year · {N.tickets_anual:,} orders · {usd(N.facturacion)} in sales", f"1 año · {N.tickets_anual:,} pedidos · {usd(N.facturacion)} en ventas".replace(',', '.')),
               "hud": [{"c": "linea", "en": 0, "hasta": "fin", "data": lin12, "start": 4, "letters": True, "icon": "up", "total": True, "w": 1000, "h": 560, "y": 470,
                        "marks": [{"m": 6, "icon": "party", "color": NARANJA}, {"m": 3, "icon": "sun", "color": ROJO}, {"m": 9, "icon": "cold"}]}],
               "sfx": [{"s": "ka_ching", "palabra": "Two hundred five", "gan": -10}]}
# recibo P&L (ep02_numeros.pl). El $1 de redondeo mensual se absorbe en comida para que el TOTAL dé exactamente la ganancia del año.
pl = dict(N.pl); pl['Food & packaging'] += N.anual - sum(pl.values())
assert sum(pl.values()) == N.anual
rec = [("income", "sales", pl['Sales'], {"en": .02}),
       ("supplies", {"en": "Food & packaging", "es": "Comida y envases"}, pl['Food & packaging'], {"palabra": "the food"}),
       ("staff", {"en": "Staff (Rosa + helpers)", "es": "Sueldos (Rosa + ayudantes)"}, pl['Staff (incl. payroll tax)'], {"palabra": "Rosa"}),
       ("key", {"en": "Park spot", "es": "Lugar en el parque"}, pl['Food truck park spot'], {"palabra": "the spot"}),
       ("store", {"en": "Commissary", "es": "Commissary"}, pl['Commissary'], {"palabra": "the commissary"}),
       ("truck", {"en": "Fuel, propane & generator", "es": "Combustible, propano y generador"}, pl['Fuel, propane & generator'], {"palabra": "the fuel"}),
       ("percent", {"en": "Event cuts", "es": "Cortes de eventos"}, pl['Event cuts'], {"palabra": "the cuts"}),
       ("cash", {"en": "Card fees", "es": "Comisiones de tarjeta"}, pl['Card fees'], {"palabra": "the card fees"}),
       ("repair", {"en": "Insurance, repairs & other", "es": "Seguro, arreglos y otros"}, pl['Insurance'] + pl['Maintenance & repairs'] + pl['Software, phone & other'], {"palabra": "a dead air"})]
assert sum(x[2] for x in rec) == N.anual
L["s09_l01"] = {"toma": [{"k": "e2c_pyl", "p": {"vista": "alta"}, "en": 0}, {"k": "e2c_commissary", "p": {"vista": "llega"}, "en": .38}, {"k": "e2c_aire", "en": .78}],
               "hud": [{"c": "recibo", "id": "pyl", "en": 0, "hasta": "linea:s09_l03", "icon": "receipt", "no": "0365", "max": 9, "width": 760, "title": {"en": "YEAR ONE", "es": "AÑO UNO"},
                        # QA v2: 760 de ancho para que entren −$8,800 / −$11,500; s .8 para que no baje a los subtítulos; en s09_l02 se achica arriba a la derecha
                        "states": [{"linea": "s09_l01", "en": 0, "mode": "big", "x": 1460, "y": 40, "s": .8}, {"linea": "s09_l02", "en": 0, "mode": "small", "s": .5, "y": 30}]}]
                      + [dict({"c": "recibo_linea", "id": "pyl", "icon": i, "label": l, "amount": a}, **w) for i, l, a, w in rec],
               "sfx": [{"s": "impresora", "en": .02, "gan": -10}, {"s": "impresora", "palabra": "the spot", "gan": -12}, {"s": "impresora", "palabra": "the cuts", "gan": -12}]}
L["s09_l02"] = {"toma": {"k": "e2c_cuenta", "p": {"vista": "laptop"}}, "sub": sub(f"Year-one profit: {usd(N.anual)}", f"Ganancia del primer año: {usd(N.anual)}"),
               "sfx": [{"s": "stinger_nivel", "palabra": "thirty-nine", "gan": -8}]}
L["s09_l03"] = {"toma": [{"k": "e2c_dolar", "p": {"vista": "centavos", "ev": ev("s09_l03", "nineteen cents") + .3}, "en": 0}, {"k": "e2c_dolar", "p": {"vista": "industria", "ev": .4}, "en": .4},
                         {"k": "e2c_tu_ventana", "p": {"expr": "cansada", "est": "noche"}, "en": .72}],
               "sub": sub("You kept 19¢ because your pay was $0.", "Te quedaron 19¢ porque tu sueldo fue $0."),
               "hud": [{"c": "callout", "palabra": "nineteen cents", "hasta": "linea:s09_l04", "at": {"x": 960, "y": 330}, "dx": -300, "dy": -60, "icon": "coins", "text": sub(f"{N.centavos_por_dolar}¢ of every $1", f"{N.centavos_por_dolar}¢ de cada $1"), "color": VERDE},
                       {"c": "callout", "palabra": "six to nine", "hasta": "linea:s09_l04", "at": {"x": 1100, "y": 420}, "dx": 280, "dy": -180, "icon": "business", "text": sub("Industry: 6–9¢", "Industria: 6–9¢"), "color": ORO},
                       {"c": "fuentes", "palabra": "Industry guides", "hasta": 3.5, "bottom": 170, "text": {"en": "Source: Toast · average food truck margin 6–9%", "es": "Fuente: Toast · margen promedio de un food truck 6–9%"}}],
               "sfx": [{"s": "monedas", "palabra": "nineteen cents", "gan": -11}]}
L["s09_l04"] = {"toma": [{"k": "e2c_parque", "p": {"est": "noche", "vista": "solo"}, "en": 0}, {"k": "e2c_camion_valor", "p": {"vista": "pila"}, "en": .55}],
               "sub": sub(f"Opening cost {usd(N.gasto_apertura)} · still {usd(-N.resultado_vs_inversion)} short", f"Abrir costó {usd(N.gasto_apertura)} · faltan {usd(-N.resultado_vs_inversion)}"),
               "hud": [{"c": "barras", "palabra": "sixty thousand", "hasta": "fin", "x": 1380, "y": 470, "w": 760, "h": 600, "badge": usd(N.resultado_vs_inversion),
                        "items": [{"v": -N.gasto_apertura, "icon": "build", "label": {"en": "Opening", "es": "Apertura"}}, {"v": N.anual, "icon": "up", "label": {"en": "Profit", "es": "Ganancia"}}]}],
               "sfx": [{"s": "drain", "palabra": "twenty thousand", "gan": -12}]}
L["s09_l05"] = {"toma": [{"k": "e2c_commissary", "p": {"vista": "manguera"}, "en": 0}, {"k": "e2c_tu_rosa", "en": .5}],
               "sub": sub(f"{N.horas_dueno_semana} h a week → {usd(N.por_hora, True)}/h", f"{N.horas_dueno_semana} h por semana → {usd(N.por_hora, True)}/h"),
               "hud": [{"c": "callout", "palabra": "twelve dollars", "hasta": "fin", "at": {"x": 660, "y": 300}, "dx": -170, "dy": -120, "icon": "you", "text": f"{usd(N.por_hora, True)}/h", "color": ROJO},
                       {"c": "callout", "palabra": "Rosa makes", "hasta": "fin", "at": {"x": 1260, "y": 300}, "dx": 170, "dy": -120, "icon": "staff", "text": f"{usd(N.staff_hora, True)}/h", "color": VERDE}],
               "sfx": [{"s": "tic_tac", "en": 0, "gan": -15, "hasta": 3}]}
L["s09_l06"] = {"toma": [{"k": "e2c_mapa", "p": {"vista": "arriba"}, "en": 0}, {"k": "e2c_mapa", "p": {"vista": "bajo"}, "en": .5}],
               "sub": sub("Park ⇄ commissary, all year", "Parque ⇄ commissary, todo el año")}

# ===== 10 · CLOSE
L["s10_l00"] = {"toma": [{"k": "e2c_abril", "p": {"vista": "ventana"}, "en": 0}, {"k": "e2c_abril", "p": {"vista": "fila"}, "en": .62}],
               "sub": sub("April again.", "Otra vez abril."), "sfx": [{"s": "click_luz", "palabra": "You open", "gan": -10}, {"s": "puerta_campanita", "palabra": "The line", "gan": -12}]}
L["s10_l01"] = {"toma": {"k": "e2c_rosa", "p": {"vista": "guino"}}, "hud": [quien("ROSA", "ROSA", "staff")]}
L["s10_l02"] = {"toma": [{"k": "e2c_abril", "p": {"vista": "alta"}, "en": 0}, {"k": "e2c_abril", "p": {"vista": "frente"}, "en": .55}],
               "hud": [{"c": "pregunta", "palabra": "Forty thousand", "hasta": "fin", "amount": N.oferta, "icon": "truck", "q": {"en": "Would you sell?", "es": "¿Lo venderías?"}}],
               "sfx": [{"s": "ding", "palabra": "One for yes", "gan": -10}]}
L["s10_l03"] = {"toma": [{"k": "e2c_teaser", "p": {"vista": "grua"}, "en": 0}, {"k": "e2c_teaser", "p": {"vista": "vidriera"}, "en": .55}],
               "sub": sub("Next: you open a laundromat.", "Próximo: abrís un lavadero."), "sfx": [{"s": "whoosh", "en": .05, "gan": -10}]}

# subtítulos con montos: entran con la palabra (nunca más de 0.3 s antes)
for k, w in [("s07_l07", "nine thousand"), ("s07_l08", "twelve thousand"), ("s07_l09", "fire system"), ("s07_l12", "forty customers"), ("s08_l04", "fifty thousand"),
             ("s08_l08", "four thousand"), ("s09_l00", "Fifteen thousand"), ("s09_l02", "thirty-nine"), ("s09_l04", "sixty thousand"), ("s09_l05", "twelve dollars")]:
    L[k]["sub_en"] = round(max(0, pos(k, w) / LIN[k]['dur'] - .02), 3)
# recibo del festival: dura hasta el final de s07_l07
for k, v in L.items():
    for h in v.get('hud', []):
        if h.get('hasta') == 'fin_s07_l07': h['hasta'] = 'linea:s07_l08'

SEC = {
 "7": {"musica": "tema_tension", "antes": {"dur": 2.8, "toma": "e2c_festival", "p": {"vista": "aerea"},
        "hud": [{"c": "nivel", "n": 6, "icon": "percent", "sub": {"en": "HIDDEN COST #3", "es": "COSTO OCULTO #3"}, "of": 7, "color": NARANJA}],
        "sfx": [{"s": "whoosh", "mas": .4}, {"s": "stinger_nivel", "mas": .5}]}},
 "8": {"musica": "tema_invierno", "antes": {"dur": 2.4, "toma": "e2c_parque", "p": {"est": "mar"},
        "hud": [{"c": "nivel", "n": 7, "icon": "scale", "sub": {"en": "THE DECISION", "es": "LA DECISIÓN"}, "of": 7}],
        "sfx": [{"s": "whoosh"}, {"s": "stinger_nivel", "mas": .1}]}},
 "9": {"musica": "tema_cierre", "antes": {"dur": 1.6, "toma": "e2c_pyl", "p": {"vista": "alta"}, "hud": [{"c": "calendario", "dur": 1.5, "n": 12, "unit": "months", "from": "sun", "to": "flower"}], "sfx": [{"s": "whoosh"}]}},
 "10": {},
}
json.dump({"secciones": SEC, "lineas": L}, open(f'{AQ}/guiones/ep02_plan_n3.json', 'w'), ensure_ascii=False, indent=1)
n = sum(len(v['toma']) if isinstance(v['toma'], list) else 1 for v in L.values()) + sum(1 for s in SEC.values() if s.get('antes', {}).get('toma'))
print('ep02_plan_n3.json:', len(L), 'líneas,', n, 'tomas')
