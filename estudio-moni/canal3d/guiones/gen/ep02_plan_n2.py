# genera guiones/ep02_plan_n2.json (EP02 food truck, secciones 4-6). Cifras: guiones/ep02_numeros.py (corrélo antes de tocar montos)
# 4 · HIDDEN COST #1 THE COMMISSARY · 5 · HIDDEN COST #2 THE HEAT · 6 · THE MATH. Tomas: escenas/ep02_n2.js (e2b_*) + n1_cocina_noche de EP01.
# Caja (mes a mes): abril 18,721 → mayo 23,285 → junio 26,511 → julio 26,255 → agosto 26,902 → septiembre 29,608.
# Ocultos: #1 commissary = 'store' (se destapa con las luces de sodio que se encienden), #2 el calor = 'sun' (el termómetro sube a 104°F).
import json, os
LIN = {f"s{r['sec']:02d}_l{r['n']:02d}": r for r in json.load(open(os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "voz/ep02/lineas.json")))}
def S(en, es): return {"en": en, "es": es}
def co(at, dx=170, dy=-150, **k): return {"c": "callout", "at": {"x": at[0], "y": at[1]}, "dx": dx, "dy": dy, **k}
def lab(n_en, n_es, sub_en, sub_es, icon, y=830, **k): return {"c": "etiqueta", "mode": "lower", "name": S(n_en, n_es), "sub": S(sub_en, sub_es), "icon": icon, "at": {"x": 90, "y": y}, **{"en": .05, "hasta": "fin", **k}}
Y_LAB_SUB = 690   # zócalo cuando la línea tiene subtítulo (y = 930): con 830 lo tapaba (QA v2, tomas 78–79 y 94–95)
def tarde(ev, mas=.85):   # QA v2: montos que entraban ~0,7–1,06 s antes de la voz. 'palabra' no admite 'mas' en episodio.py; 'en' sí
    k, w = ev.pop("_linea"), ev.pop("palabra"); t = LIN[k]["texto"].lower(); i = t.find(w.lower()); assert i >= 0, (k, w)
    return {**ev, "en": round(i / len(t), 3), "mas": mas}
def tk(k, **p): return {"k": k, "p": p} if p else k
def multi(*xs): return [{"k": k, "en": en, **({"p": p} if p else {})} for k, en, p in xs]
def nivel(n, icon, en, es, toma, p): return {"dur": 2.4, "toma": toma, "p": p,
    "hud": [{"c": "nivel", "n": n, "icon": icon, "sub": S(en, es), "of": 7}], "sfx": [{"s": "whoosh"}, {"s": "stinger_nivel", "mas": 0.1}]}
OCU1 = {"n": 1, "t": 0, "icon": "store"}
def ocultos(*rev): return {"c": "ocultos", "en": 0, "hasta": "fin", "ts": [0, 0, 0], "revela": list(rev)}

sec = {
 "4": {"musica": "tema_tension", "musica_gan": -4, "antes": nivel(3, "store", "HIDDEN COST #1", "COSTO OCULTO #1", "e2b_commissary", {"v": "exterior"})},
 "5": {"musica": "tema_tension", "musica_gan": -3, "antes": nivel(4, "sun", "HIDDEN COST #2", "COSTO OCULTO #2", "e2b_calor", {"v": "plaza"})},
 "6": {"musica": "tema_invierno", "musica_gan": -4, "antes": nivel(5, "scale", "THE MATH", "LA CUENTA", "e2b_parque", {"v": "junio"})},
}
L = {}
# ---------------- SECCIÓN 4 · el commissary
L["s04_l00"] = {"toma": multi(("e2b_commissary", 0, {"v": "entra"}), ("e2b_tu_cu", .62, {"set": "commissary", "expr": "triste"})),
  "sub": S("11 p.m. Working since 9 a.m.", "11 de la noche. Trabajando desde las 9."),
  "sfx": [{"s": "golpe_grave", "en": .02, "gan": -14}, {"s": "tic_tac", "en": .55, "gan": -14, "hasta": 2.0}]}
L["s04_l01"] = {"toma": multi(("e2b_commissary", 0, {"v": "luces", "ev": .32}), ("e2b_commissary", .5, {"v": "manguera"}), ("e2b_commissary", .78, {"v": "piletas"})),
  "sub": S("Austin: your truck must be tied to a commissary", "Austin: tu camión tiene que estar ligado a un commissary"),
  "hud": [ocultos({"n": 1, "icon": "store", "linea": "s04_l01", "palabra": "commissary"}),
          lab("COMMISSARY", "COMMISSARY", "required for your truck", "obligatorio para tu camión", "store", y=Y_LAB_SUB, en=.3, hasta="fin")],
  "sfx": [{"s": "click_luz", "palabra": "commissary", "gan": -8}, {"s": "stinger_costo", "palabra": "commissary", "gan": -4}, {"s": "golpe_grave", "palabra": "commissary", "mas": .1, "gan": -10}]}
L["s04_l02"] = {"toma": tk("e2b_entrada_casa", ev=.35), "sub": S("Not in your driveway.", "No en la entrada de tu casa."),
  "sfx": [{"s": "sello", "en": .35, "gan": -9}]}
L["s04_l03"] = {"toma": multi(("e2b_factura", 0, {"v": "deposito"}), ("e2b_commissary", .55, {"v": "reloj"})),
  "sub": S("Paid up front: $2,000", "Pagado de entrada: $2,000"),
  "hud": [co((960, 470), 220, -190, icon="store", value=-2000, palabra="two thousand", hasta=2.2)],
  "sfx": [{"s": "sello", "palabra": "two thousand", "mas": -.2, "gan": -10}]}
L["s04_l04"] = {"toma": tk("e2b_factura", v="mensual", ev=.12), "sub": S("Commissary: −$1,000 a month", "Commissary: −$1,000 por mes"),
  "hud": [{"c": "recibo", "id": "e2b_com", "en": .05, "hasta": "fin", "icon": "store", "no": "0501", "max": 2, "width": 520,
           "title": S("Commissary", "Commissary"), "states": [{"t": 0, "mode": "big", "x": 1400, "y": 150, "s": .8}]},
          {"c": "recibo_linea", "id": "e2b_com", "icon": "calendar", "label": S("Every month", "Todos los meses"), "amount": -1000, "palabra": "a thousand"}],
  "sfx": [{"s": "impresora", "palabra": "a thousand", "mas": -.3, "gan": -10}, {"s": "drain", "palabra": "the line", "gan": -10}]}
L["s04_l05"] = {"toma": multi(("e2b_diorama", 0, {"modo": "fijos", "ev": .15}), ("e2b_diorama", .52, {"modo": "clientes37"})),
  "sub": S("Real bills: $6,959/month → 37 customers a day", "Gastos reales: $6,959/mes → 37 clientes por día"),
  "hud": [co((1240, 330), 200, -60, icon="receipt", value=-6959, unit=S("/month", "/mes"), palabra="six thousand", hasta="fin"),
          co((1240, 600), 200, 80, icon="staff", text="37", unit=S("/day", "/día"), palabra="thirty-seven", hasta="fin")],
  "sfx": [{"s": "golpe_grave", "palabra": "six thousand", "gan": -10}, {"s": "pop", "palabra": "thirty-seven", "gan": -9}]}
L["s04_l06"] = {"toma": multi(("e2b_diorama", 0, {"modo": "cuarto"}), ("e2b_commissary", .62, {"v": "duerme"})),
  "sub": S("$12,000 a year = 27% of the truck", "$12,000 por año = 27% del camión"),
  "hud": [{"c": "barras", "palabra": "twelve thousand", "hasta": "fin", "x": 460, "y": 430, "w": 640, "h": 520, "badge": "27%",
           "items": [{"v": -12000, "icon": "store", "label": S("Commissary / yr", "Commissary / año")}, {"v": 45000, "icon": "truck", "color": "#F5B83D", "label": S("Truck", "Camión")}]}],
  "sfx": [{"s": "drain", "palabra": "twelve thousand", "gan": -12}, {"s": "golpe_grave", "palabra": "a quarter", "gan": -10}]}
L["s04_l07"] = {"toma": multi(("e2b_commissary", 0, {"v": "reloj"}), ("e2b_ruta", .2, None), ("e2b_commissary", .45, {"v": "piletas"}), ("e2b_tu_cu", .8, {"set": "commissary", "expr": "triste", "anim": "emote-no"})),   # corte justo antes de "Nobody" (QA v2: la cartela 396 h no queda fantasma sobre la toma siguiente)
  "sub": S("90 min every night = 396 hours a year, unpaid", "90 min cada noche = 396 horas por año, sin cobrar"),
  "hud": [co((960, 300), 230, -40, icon="clock", text=S("90 min/night", "90 min/noche"), palabra="ninety minutes", hasta=3.2),
          {"c": "calendario", "palabra": "three hundred ninety-six", "dur": 1.6, "n": 396, "unit": "hours", "dim": False, "x": 1380, "y": 520,
           "plus": False, "word": S("HOURS A YEAR", "HORAS POR AÑO"), "word2": S("UNPAID", "SIN COBRAR")}],   # QA v2: no es "+396 HOURS LATER"
  "sfx": [{"s": "tic_tac", "palabra": "ninety minutes", "gan": -13, "hasta": 3.0}, {"s": "golpe_grave", "palabra": "three hundred ninety-six", "gan": -10}]}
L["s04_l08"] = {"toma": tk("e2b_parque", v="mayo"), "sub": S("May: +$4,564 · best month yet", "Mayo: +$4,564 · el mejor mes hasta ahora"),
  "caja": [{"v": 23285, "palabra": "four thousand"}],
  "sfx": [{"s": "ka_ching", "palabra": "four thousand", "gan": -7}]}
L["s04_l09"] = {"toma": tk("e2b_parque", v="grant_llega"), "sub": S("June: an event organizer", "Junio: un organizador de eventos"),
  "sfx": [{"s": "whoosh", "en": .1, "gan": -14}]}
L["s04_l10"] = {"toma": multi(("e2b_parque", 0, {"v": "grant_habla"}), ("e2b_rally", .6, {"v": "grant_carpa"})),
  "sub": S("Rally: $250 entry + 10% of sales", "Rally: $250 de entrada + 10% de las ventas"),
  "hud": [lab("GRANT", "GRANT", "event organizer", "organizador de eventos", "party", y=Y_LAB_SUB)],
  "sfx": [{"s": "pop", "palabra": "two hundred fifty", "gan": -10}, {"s": "pop", "palabra": "ten percent", "gan": -10}]}
L["s04_l11"] = {"toma": multi(("e2b_rally", 0, {"v": "ancho", "rayo": .12}), ("e2b_rally", .5, {"v": "toldo"})),
  "sub": S("It storms: 70 orders = $910", "Tormenta: 70 pedidos = $910"),
  "hud": [co((1250, 420), 200, -150, icon="receipt", text="70", unit=S("orders", "pedidos"), palabra="seventy", hasta="fin"),
          co((1250, 420), 200, 80, icon="income", value=910, sign=False, palabra="nine hundred ten", hasta="fin")],
  "sfx": [{"s": "golpe_grave", "palabra": "storms", "gan": -6}, {"s": "ka_ching", "palabra": "nine hundred ten", "gan": -12}]}
L["s04_l12"] = {"toma": multi(("e2b_rally", 0, {"v": "grant_carpa"}), ("e2b_rally", .5, {"v": "tu"})),
  "sub": S("Grant takes $341 · you keep $250", "Grant se lleva $341 · te quedan $250"),
  "hud": [{"c": "recibo", "id": "e2b_rally", "en": 0, "hasta": "fin", "icon": "party", "no": "0614", "max": 3, "width": 520,
           "title": S("Rally", "Rally"), "states": [{"t": 0, "mode": "big", "x": 1400, "y": 140, "s": .8}]},
          {"c": "recibo_linea", "id": "e2b_rally", "icon": "key", "label": S("Entry", "Entrada"), "amount": -250, "palabra": "grant takes"},
          {"c": "recibo_linea", "id": "e2b_rally", "icon": "percent", "label": S("10% of sales", "10% de ventas"), "amount": -91, "palabra": "three hundred forty-one"},
          {"c": "recibo_linea", "id": "e2b_rally", "icon": "cash", "label": S("You keep", "Te queda"), "amount": 250, "palabra": "you keep"}],
  "sfx": [{"s": "impresora", "palabra": "grant takes", "gan": -11}, {"s": "drain", "palabra": "three hundred forty-one", "gan": -13}]}
L["s04_l13"] = {"toma": multi(("e2b_parque", 0, {"v": "sabado"}), ("e2b_tu_cu", .62, {"set": "rally", "expr": "triste"})),
  "sub": S("A normal Saturday: $473. You paid to make less.", "Un sábado normal: $473. Pagaste para ganar menos."),
  "hud": [{"c": "barras", "palabra": "four hundred seventy-three", "hasta": "fin", "x": 1440, "y": 400, "w": 600, "h": 500,
           "items": [{"v": 250, "icon": "rain", "label": S("Rally", "Rally")}, {"v": 473, "icon": "sun", "label": S("Normal Saturday", "Sábado normal")}]}],
  "sfx": [{"s": "pop", "palabra": "four hundred seventy-three", "gan": -9}, {"s": "drain", "palabra": "paid to make less", "gan": -10}]}
L["s04_l14"] = {"toma": tk("e2b_parque", v="junio"), "sub": S("June: +$3,226", "Junio: +$3,226"),
  "caja": [{"v": 26511, "palabra": "three thousand"}],
  "sfx": [{"s": "ka_ching", "palabra": "three thousand", "gan": -8}]}
# ---------------- SECCIÓN 5 · el calor
L["s05_l00"] = {"toma": multi(("e2b_calor", 0, {"v": "asfalto"}), ("e2b_calor", .3, {"v": "termometro", "ev": .05})),
  "sub": S("July: 104°F", "Julio: 104 °F (40 °C)"),
  "hud": [ocultos(OCU1, {"n": 2, "icon": "sun", "linea": "s05_l00", "palabra": "a hundred and four"})],
  "sfx": [{"s": "stinger_costo", "palabra": "a hundred and four", "gan": -4}, {"s": "golpe_grave", "palabra": "a hundred and four", "mas": .1, "gan": -10}]}
L["s05_l01"] = {"toma": multi(("e2b_calor", 0, {"v": "calendario", "hasta": 29}), ("e2b_calor", .55, {"v": "calendario", "desde": 29, "hasta": 44})),
  "sub": S("Days ≥ 100°F in Austin: 29 a year (normal) · ~44 since 2020", "Días ≥ 100 °F en Austin: 29 por año (normal) · ~44 desde 2020"),
  "hud": [{"c": "fuentes", "en": .05, "hasta": "fin", "bottom": 170, "text": S("NWS Austin: 29 days/yr ≥100° (1991–2020) · ~44 since 2020", "NWS Austin: 29 días/año ≥100° (1991–2020) · ~44 desde 2020")}],
  "sfx": [{"s": "pop", "palabra": "twenty-nine", "gan": -10}, {"s": "pop", "palabra": "forty-four", "gan": -9}]}
L["s05_l02"] = {"toma": multi(("e2b_interior", 0, {"v": "plancha"}), ("e2b_interior", .5, {"v": "rosa_toalla"})),
  "sub": S("Inside the truck: 10–20° hotter than outside", "Adentro del camión: 10–20° más que afuera"),
  "sfx": [{"s": "whoosh", "en": .5, "gan": -14}]}
L["s05_l03"] = {"toma": multi(("e2b_interior", 0, {"v": "rosa_habla"}), ("e2b_interior", .5, {"v": "rosa_habla2"})),
  "hud": [lab("ROSA", "ROSA", "your cook", "tu cocinera", "staff", hasta=round(LIN["s05_l03"]["dur"] * .95 - .3, 2))]}   # sale antes del subtítulo de la línea siguiente
L["s05_l04"] = {"toma": tk("e2b_calor", v="vacia"), "sub": S("Nobody lines up on hot asphalt", "Nadie hace fila sobre el asfalto caliente")}
L["s05_l05"] = {"toma": multi(("e2b_calor", 0, {"v": "plaza"}), ("e2b_diorama", .4, {"modo": "clientes56", "ev": .15})),
  "sub": S("56 → 45 customers a day: −20%", "56 → 45 clientes por día: −20%"),
  "hud": [{"c": "barras", "palabra": "fifty-six", "hasta": "fin", "x": 1440, "y": 420, "w": 600, "h": 520, "badge": "−20%",
           "items": [{"v": 56, "num": True, "icon": "flower", "color": "#2FAE74", "label": S("June / day", "Junio / día")}, {"v": 45, "num": True, "icon": "sun", "color": "#E4513F", "label": S("July / day", "Julio / día")}]}],
  "sfx": [{"s": "drain", "palabra": "forty-five", "gan": -12}]}
L["s05_l06"] = {"toma": tk("e2b_parque", v="fila_calor"), "pausa": 1.0, "sub": S("Saturday, 3 p.m.: a real line", "Sábado, 3 de la tarde: fila de verdad"),
  "sfx": [{"s": "ka_ching", "en": .3, "gan": -13}]}
L["s05_l07"] = {"toma": tk("e2b_ac", v="muere", ev=.25), "pausa": .6,
  "sfx": [{"s": "golpe_grave", "palabra": "ac dies", "gan": -8}, {"s": "drain", "palabra": "dies", "gan": -9}]}
L["s05_l08"] = {"toma": multi(("e2b_interior", 0, {"v": "tu_shock"}), ("e2b_parque", .5, {"v": "cierra", "ev": .1})),
  "sub": S("130°F inside. You close the window.", "130 °F adentro. Cerrás la ventanilla."),
  "sfx": [{"s": "click_luz", "palabra": "close the window", "gan": -8}]}
L["s05_l09"] = {"toma": multi(("e2b_ac", 0, {"v": "tecnico"}), ("e2b_parque", .38, {"v": "cerrado"}), ("e2b_ac", .66, {"v": "generador"})),
  "sub": S("Repair $700 · 2 days closed · generator +$200/month", "Arreglo $700 · 2 días cerrado · generador +$200/mes"),
  "hud": [{"c": "recibo", "id": "e2b_ac", "en": 0, "hasta": "fin", "icon": "repair", "no": "0719", "max": 2, "width": 540,
           "title": S("AC repair", "Arreglo del aire"), "states": [{"t": 0, "mode": "big", "x": 1390, "y": 140, "s": .8}]},
          {"c": "recibo_linea", "id": "e2b_ac", "icon": "repair", "label": S("Repair", "Arreglo"), "amount": -700, "palabra": "seven hundred"},
          {"c": "recibo_linea", "id": "e2b_ac", "icon": "power", "label": S("Generator / month", "Generador / mes"), "amount": -200, "palabra": "two hundred dollars"},
          co((560, 420), 200, -150, icon="calendar", text=S("2 days closed", "2 días cerrado"), palabra="closed for two", hasta="fin")],
  "sfx": [{"s": "impresora", "palabra": "seven hundred", "mas": -.2, "gan": -10}, {"s": "drain", "palabra": "seven hundred", "mas": .2, "gan": -13}, {"s": "monedas", "palabra": "burns", "gan": -13}]}
L["s05_l10"] = {"toma": multi(("e2b_parque", 0, {"v": "rojo"}), ("e2b_tu_cu", .55, {"set": "parque", "clima": "atardecer", "expr": "triste", "prop": "telefono", "saldo": "−$256", "rojo": True})),
  "sub": S("July: −$256. First month in the red.", "Julio: −$256. Primer mes en rojo."),
  "caja": [tarde({"v": 26255, "_linea": "s05_l10", "palabra": "minus two hundred"})],
  "sfx": [tarde({"s": "drain", "_linea": "s05_l10", "palabra": "minus two hundred", "gan": -12}), {"s": "monedas", "palabra": "in the red", "gan": -14}]}
L["s05_l11"] = {"toma": tk("e2b_calor", v="agosto"), "sub": S("August: 42 a day · +$647", "Agosto: 42 por día · +$647"),
  "caja": [{"v": 26902, "palabra": "six hundred forty-seven"}],
  "hud": [co((640, 560), -200, -150, icon="staff", text="42", unit=S("/day", "/día"), palabra="forty-two", hasta="fin")],
  "sfx": [{"s": "ka_ching", "palabra": "six hundred forty-seven", "gan": -11}]}
L["s05_l12"] = {"toma": multi(("e2b_calor", 0, {"v": "termometro"}), ("e2b_diorama", .35, {"modo": "calor"})),
  "sub": S("Two months of heat: −$6,511", "Dos meses de calor: −$6,511"),
  "hud": [co((960, 400), 230, -150, icon="sun", value=-6511, palabra="six thousand five hundred", hasta="fin")],
  "sfx": [{"s": "drain", "palabra": "six thousand five hundred", "gan": -12}, {"s": "golpe_grave", "palabra": "heat cost", "gan": -10}]}
# ---------------- SECCIÓN 6 · la cuenta
L["s06_l00"] = {"toma": multi(("e2b_parque", 0, {"v": "septiembre"}), ("e2b_parque", .5, {"v": "septiembre_fila"})),
  "sub": S("September: 52 customers a day", "Septiembre: 52 clientes por día"),
  "sfx": [{"s": "whoosh", "en": .5, "gan": -13}, {"s": "puerta_campanita", "palabra": "fifty-two", "gan": -14}]}
L["s06_l01"] = {"toma": multi(("e2b_parque", 0, {"v": "septiembre_fila"}), ("e2b_tu_cu", .45, {"set": "parque", "clima": "atardecer", "expr": "feliz", "prop": "telefono", "saldo": "$29,608"})),
  "sub": S("September: +$2,706 · bank: $29,608", "Septiembre: +$2,706 · banco: $29,608"),
  "caja": [{"v": 29608, "palabra": "two thousand seven hundred"}],
  "sfx": [{"s": "ka_ching", "palabra": "two thousand seven hundred", "gan": -8}, {"s": "ding", "palabra": "twenty-nine thousand", "gan": -11}]}
L["s06_l02"] = {"toma": multi(("n1_cocina_noche", 0, None), ("e2b_libreta", .5, None)),
  "sub": S("That night: the whole year, on paper", "Esa noche: el año entero, en papel"),
  "sfx": [{"s": "click_luz", "en": .02, "gan": -12}]}
L["s06_l03"] = {"toma": tk("e2b_pila", n0=0, cam="frente"), "sub": S("Not the truck. Everything around it.", "No el camión. Todo lo que lo rodea."),
  "hud": [co((680, 470), -210, -160, icon="truck", value=45000, sign=False, palabra="not the truck", hasta="fin")]}
L["s06_l04"] = {"toma": multi(("e2b_pila", 0, {"n0": 0, "caen": [[0, .35]], "cam": "lado"}), ("e2b_pila", .5, {"n0": 1, "caen": [[1, .3]], "cam": "frente"})),
  "sub": S("Spot $12,000 · commissary $12,000", "Lugar $12,000 · commissary $12,000"),
  "sfx": [{"s": "pop", "palabra": "your spot", "mas": .3, "gan": -9}, {"s": "pop", "palabra": "commissary", "mas": .3, "gan": -9}]}
L["s06_l05"] = {"toma": multi(("e2b_pila", 0, {"n0": 2, "caen": [[2, .3]], "cam": "alto"}), ("e2b_pila", .4, {"n0": 3, "caen": [[3, .3]], "cam": "lado"}), ("e2b_pila", .7, {"n0": 4, "caen": [[4, .3]], "cam": "alto"})),
  "sub": S("Fuel & generator $8,800 · insurance $4,800 · repairs $4,300", "Combustible y generador $8,800 · seguro $4,800 · arreglos $4,300"),
  "sfx": [{"s": "pop", "palabra": "eight thousand", "gan": -9}, {"s": "pop", "palabra": "four thousand eight", "gan": -9}, {"s": "pop", "palabra": "four thousand three", "gan": -9}]}
L["s06_l06"] = {"toma": multi(("e2b_pila", 0, {"n0": 5, "caen": [[5, .1], [6, .25], [7, .4], [8, .55]], "cam": "frente"}), ("e2b_inspectora", .6, {"v": "extintor"})),
  "sub": S("Card fees $6,182 · event cuts $5,957 · permits $2,000 · wrap + fire $7,500", "Tarjetas $6,182 · eventos $5,957 · permisos $2,000 · wrap + incendio $7,500"),
  "sfx": [{"s": "pop", "en": .12, "gan": -10}, {"s": "pop", "en": .3, "gan": -10}, {"s": "pop", "en": .45, "gan": -10}]}
L["s06_l07"] = {"toma": multi(("e2b_pila", 0, {"n0": 9, "cam": "grua", "total": True, "tTotal": .25}), ("e2b_pila", .5, {"n0": 9, "cam": "comparar", "total": True, "tTotal": 0, "extra": True, "tExtra": .25})),
  "sub": S("Around the truck: $63,539 in a year · +$18,539 vs the truck", "Alrededor del camión: $63,539 en un año · +$18,539 vs. el camión"),
  "hud": [{"c": "barras", "palabra": "eighteen thousand", "hasta": "fin", "x": 460, "y": 420, "w": 560, "h": 520, "badge": "+$18,539",
           "items": [{"v": 45000, "icon": "truck", "color": "#F5B83D", "label": S("Truck", "Camión")}, {"v": -63539, "icon": "receipt", "label": S("Around it", "Alrededor")}]}],
  "sfx": [{"s": "golpe_grave", "palabra": "sixty-three", "gan": -5}, {"s": "drain", "palabra": "eighteen thousand", "gan": -12}]}
L["s06_l08"] = {"toma": multi(("e2b_nuevo", 0, {"v": "concesionaria"}), ("e2b_nuevo", .3, {"v": "etiqueta"}), ("e2b_nuevo", .6, {"v": "facturas"})),
  "sub": S("A new $100,000 truck: same bills", "Un camión nuevo de $100,000: las mismas facturas"),
  "sfx": [{"s": "ding", "palabra": "a hundred thousand", "gan": -10}, {"s": "impresora", "palabra": "every one", "gan": -12}]}
L["s06_l09"] = {"toma": multi(("e2b_diorama", 0, {"modo": "clientes37"}), ("e2b_parque", .55, {"v": "septiembre_fila"})),
  "sub": S("What decides it: 37 customers a day", "Lo que decide: 37 clientes por día"),
  "sfx": [{"s": "pop", "palabra": "thirty-seven", "gan": -9}]}
L["s06_l10"] = {"toma": tk("e2b_parque", v="farola"), "sub": S("Before food. Before Rosa. Before you.", "Antes de la comida. Antes de Rosa. Antes que vos."),
  "sfx": [{"s": "click_luz", "en": .05, "gan": -13}]}
L["s06_l11"] = {"toma": multi(("e2b_parque", 0, {"v": "farola_cerca"}), ("e2b_inspectora", .38, {"v": "sello"}), ("e2b_commissary", .68, {"v": "duerme"})),
  "sub": S("The truck: once. Everything else: every month.", "El camión: una vez. Todo lo demás: todos los meses."),
  "hud": [co((1060, 560), 220, -200, icon="truck", value=45000, sign=False, unit=S("once", "una vez"), palabra="pay for once", hasta=2.0)],
  "sfx": [{"s": "sello", "palabra": "legal", "gan": -10}, {"s": "tic_tac", "palabra": "every month", "gan": -14, "hasta": 1.6}]}

AQ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
json.dump({"secciones": sec, "lineas": L}, open(f"{AQ}/ep02_plan_n2.json", "w"), ensure_ascii=False, indent=1)
tomas = sum(len(v["toma"]) if isinstance(v["toma"], list) else 1 for v in L.values()) + len(sec)
print(len(L), "líneas ·", tomas, "tomas (con tarjetas)")
