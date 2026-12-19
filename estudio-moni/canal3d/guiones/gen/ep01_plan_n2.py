# genera guiones/ep01_plan_n2.json (secciones 4-6). Cifras: guiones/ep01_numeros.py
import json
def S(en, es): return {"en": en, "es": es}
def co(at, dx=170, dy=-150, **k): return {"c": "callout", "at": {"x": at[0], "y": at[1]}, "dx": dx, "dy": dy, **k}
def lab(en, es, sub_en, sub_es, icon): return {"c": "etiqueta", "mode": "lower", "name": S(en, es), "sub": S(sub_en, sub_es), "icon": icon, "at": {"x": 90, "y": 830}, "en": .05, "hasta": "fin"}
def tk(k, **p): return {"k": k, "p": p} if p else k
def multi(*xs): return [{"k": k, "en": en, **({"p": p} if p else {})} for k, en, p in xs]
def nivel(n, icon, en, es, toma, p): return {"dur": 2.4, "toma": toma, "p": p,
    "hud": [{"c": "nivel", "n": n, "icon": icon, "sub": S(en, es), "of": 7}], "sfx": [{"s": "whoosh"}, {"s": "stinger_nivel", "mas": 0.1}]}

sec = {
 "4": {"musica": "tema_tension", "musica_gan": -4, "antes": nivel(3, "percent", "HIDDEN COST #1", "COSTO OCULTO #1", "n2_calle_nivel", {"clima": "nubes"})},
 "5": {"musica": "tema_verano", "musica_gan": -4, "antes": nivel(4, "fire", "HIDDEN COST #2", "COSTO OCULTO #2", "n2_calle_nivel", {"clima": "sol"})},
 "6": {"musica": "tema_invierno", "musica_gan": -4, "antes": nivel(5, "scale", "THE MATH", "LA CUENTA", "n2_calle_nivel", {"clima": "otono"})},
}
L = {}
# ---------------- SECCIÓN 4 · tarjeta
L["s04_l00"] = {"toma": "n2_extracto_banco", "sub": S("June. Something doesn't add up.", "Junio. Algo no cierra."),
  "sfx": [{"s": "ding", "en": .25, "gan": -10}]}
L["s04_l01"] = {"toma": tk("n2_lector_tarjeta", v="medio"), "sub": S("8 of 10 pay by card: 2.6% + 10¢ each", "8 de 10 pagan con tarjeta: 2.6% + 10¢ cada una"), "sub_en": .1,
  "hud": [{"c": "ocultos", "en": 0, "hasta": "fin", "ts": [0, 0, 0], "revela": [{"n": 1, "icon": "percent", "linea": "s04_l01", "palabra": "two point six"}]},
          co((1250, 560), 190, -170, icon="percent", text="2.6% + 10¢", palabra="two point six", hasta="fin")],
  "sfx": [{"s": "stinger_costo", "palabra": "two point six", "gan": -4}, {"s": "pop", "palabra": "plus ten", "gan": -10}]}
L["s04_l02"] = {"toma": tk("n2_lector_tarjeta", v="macro"), "sub": S("$5 cone → −$0.23 = 4.6% of every sale", "Cono de $5 → −$0.23 = 4.6% de cada venta"),
  "hud": [co((1180, 600), 200, -200, icon="cone", text="−$0.23", unit=S("/cone", "/cono"), color="#E4572E", palabra="twenty-three", hasta="linea:s04_l03"),
          co((1180, 600), 200, 30, icon="percent", text="4.6%", color="#E4572E", palabra="four point six", hasta="fin")],
  "sfx": [{"s": "drain", "palabra": "twenty-three", "gan": -8}]}
L["s04_l03"] = {"toma": "n2_cono_margen", "sub": S("Profit per cone: $4.10 → $3.92", "Ganancia por cono: $4.10 → $3.92"),
  "hud": [co((1300, 520), 170, -160, icon="cone", text="$4.10 → $3.92", unit=S("/cone", "/cono"), palabra="three ninety", mas=-.2, hasta="fin")],
  "sfx": [{"s": "pop", "palabra": "three ninety", "gan": -9}]}
L["s04_l04"] = {"toma": "n2_fuga_monedas", "sub": S("Card fees in a year: $7,428", "Comisiones de tarjeta en un año: $7,428"), "sub_en": .3,
  "hud": [{"c": "barras", "palabra": "seven thousand", "hasta": "linea:s04_l06", "x": 1420, "y": 470, "w": 700, "h": 560,
           "items": [{"v": -7428, "icon": "percent", "label": S("Card fees", "Comisiones")}, {"v": -7500, "icon": "key", "label": S("3 months rent", "3 meses de alquiler")}]}],
  "sfx": [{"s": "monedas", "en": .05, "gan": -12}, {"s": "drain", "palabra": "seven thousand", "gan": -6}]}
L["s04_l05"] = {"toma": multi(("n2_fuga_monedas", 0, None), ("n2_buzon", .5, None)), "sub": S("= 3 months of rent. No invoice.", "= 3 meses de alquiler. Sin factura."),
  "sfx": [{"s": "whoosh", "en": .5, "gan": -12}]}
L["s04_l06"] = {"toma": tk("n2_lluvia_calle", v="dolly"), "sub": S("Last weekend of June: rain", "Último fin de semana de junio: lluvia"),
  "sfx": [{"s": "golpe_grave", "palabra": "it rains", "gan": -6}]}
L["s04_l07"] = {"toma": tk("n2_split", modo="lluvia"), "sub": S("Sunny Saturday 300 cones · rainy 70", "Sábado de sol 300 conos · con lluvia 70"),
  "hud": [co((480, 640), 150, -200, icon="sun", text="300", unit=S("cones", "conos"), color="#F2A541", palabra="three hundred", hasta="fin"),
          co((1440, 640), 150, -200, icon="rain", text="70", unit=S("cones", "conos"), color="#E4572E", palabra="this one", hasta="fin")],
  "sfx": [{"s": "pop", "palabra": "three hundred", "gan": -9}, {"s": "drain", "palabra": "this one", "gan": -8}]}
L["s04_l08"] = {"toma": tk("n2_lluvia_calle", v="charco"), "sub": S("2 days of rain: −460 cones = −$2,300 of sales", "2 días de lluvia: −460 conos = −$2,300 de ventas"),
  "hud": [co((1100, 520), 220, -170, icon="cone", text="−460", unit=S("cones", "conos"), color="#E4572E", palabra="four hundred", hasta="fin"),
          co((1100, 520), 220, 60, icon="cash", value=-2300, palabra="twenty-three", hasta="fin")],
  "sfx": [{"s": "drain", "palabra": "twenty-three", "gan": -6}]}
L["s04_l09"] = {"toma": "n2_tu_puerta_lluvia", "sub": S("Rent, staff, freezers: still paid", "Alquiler, sueldos, heladeras: igual se pagan"),
  "sfx": [{"s": "tic_tac", "en": 0, "gan": -14, "hasta": 3.0}]}
L["s04_l10"] = {"toma": "n2_timelapse_sol", "sub": S("June profit: +$10,363", "Ganancia de junio: +$10,363"),
  "caja": [{"v": 28961, "palabra": "ten thousand three hundred"}],
  "hud": [co((1150, 430), 230, -130, icon="sun", value=28300, sign=False, unit=S("no rain", "sin lluvia"), palabra="twenty-eight", hasta="fin")],
  "sfx": [{"s": "ka_ching", "palabra": "ten thousand three hundred", "gan": -6}]}
# ---------------- SECCIÓN 5 · compresor
L["s05_l00"] = {"toma": tk("n2_julio_fila_esquina", v="esquina"), "sub": S("July: 200 cones a day", "Julio: 200 conos por día"), "sub_en": .3,
  "hud": [co((1300, 520), 180, -170, icon="cone", text="200", unit=S("/day", "/día"), palabra="two hundred", hasta="fin")],
  "sfx": [{"s": "ka_ching", "en": .15, "gan": -12}, {"s": "ka_ching", "en": .4, "gan": -11}, {"s": "ka_ching", "palabra": "two hundred", "gan": -8}]}
L["s05_l01"] = {"toma": tk("n2_dani_agotada", v="medio")}
L["s05_l02"] = {"toma": tk("n2_dani_agotada", v="cu"), "hud": [lab("DANI", "DANI", "your employee", "tu empleada", "staff")]}
L["s05_l03"] = {"toma": "n2_ayudante", "sub": S("Summer helper: $1,300/month · Jul + Aug", "Ayudante de verano: $1,300/mes · jul + ago"),
  "hud": [{"c": "recibo", "id": "n2_staff", "en": .1, "hasta": "fin", "icon": "staff", "no": "0705", "max": 3, "width": 500,
           "title": S("Summer helper", "Ayudante de verano"), "states": [{"t": 0, "mode": "big", "x": 1400, "y": 150, "s": .8}]},
          {"c": "recibo_linea", "id": "n2_staff", "icon": "calendar", "label": S("July", "Julio"), "amount": -1300, "palabra": "thirteen hundred"},
          {"c": "recibo_linea", "id": "n2_staff", "icon": "calendar", "label": S("August", "Agosto"), "amount": -1300, "palabra": "for july"}],
  "sfx": [{"s": "impresora", "palabra": "thirteen hundred", "gan": -10}, {"s": "impresora", "palabra": "for july", "gan": -10}]}
L["s05_l04"] = {"toma": tk("n2_inspectora", v="entra"), "sub": S("Wednesday, 11 a.m. Surprise inspection.", "Miércoles, 11 de la mañana. Inspección sorpresa."),
  "sfx": [{"s": "puerta_campanita", "palabra": "walks in", "gan": -6}, {"s": "golpe_grave", "palabra": "no warning", "gan": -10}]}
L["s05_l05"] = {"toma": multi(("n2_inspectora", 0, {"v": "heladera"}), ("n2_inspectora", .5, {"v": "lavamanos"})),
  "sfx": [{"s": "ding", "palabra": "fine", "gan": -10}, {"s": "golpe_grave", "palabra": "full of boxes", "gan": -9}]}
L["s05_l06"] = {"toma": tk("n2_inspectora", v="habla"),
  "hud": [lab("THE INSPECTOR", "LA INSPECTORA", "health department", "bromatología", "check"),
          co((640, 420), -200, -120, icon="receipt", value=-150, palabra="re-inspection", hasta="fin")],
  "sfx": [{"s": "drain", "palabra": "a hundred and fifty", "gan": -8}]}
L["s05_l07"] = {"toma": tk("n2_inspectora", v="sello"), "sub": S("Re-inspection: −$150", "Re-inspección: −$150"),
  "caja": [{"v": 28811, "palabra": "a hundred and fifty"}],
  "sfx": [{"s": "sello", "en": .15, "gan": -10}, {"s": "drain", "palabra": "a hundred and fifty", "mas": .1, "gan": -14}]}
L["s05_l08"] = {"toma": tk("n2_julio_fila_esquina", v="grua"), "sub": S("July profit: +$12,046 · best month ever", "Ganancia de julio: +$12,046 · el mejor mes"),
  "caja": [{"v": 41007, "palabra": "twelve thousand"}],
  "sfx": [{"s": "ka_ching", "palabra": "twelve thousand", "gan": -6}]}
L["s05_l09"] = {"toma": tk("n2_ola_calor", v="termometro"), "sub": S("August. Heat wave: 98°F", "Agosto. Ola de calor: 37 °C"),
  "sfx": [{"s": "whoosh", "en": 0, "gan": -12}]}
L["s05_l10"] = {"toma": tk("n2_ola_calor", v="fila"), "sub": S("Saturday, 3 p.m. Busiest hour of the year.", "Sábado, 3 de la tarde. La hora más fuerte del año."),
  "sfx": [{"s": "tic_tac", "en": .3, "gan": -12, "hasta": 3.2}]}
L["s05_l11"] = {"toma": tk("n2_compresor_humo", fase="muere", v="frente", ev=.72), "pausa": .6,
  "hud": [{"c": "ocultos", "en": 0, "hasta": "fin", "ts": [0, 0, 0],
           "revela": [{"n": 1, "t": 0, "icon": "percent"}, {"n": 2, "icon": "fire", "linea": "s05_l11", "palabra": "dies"}]}],
  "sfx": [{"s": "golpe_grave", "palabra": "dies", "gan": -4}, {"s": "stinger_costo", "palabra": "dies", "gan": -4}]}
L["s05_l12"] = {"toma": multi(("n2_compresor_humo", 0, {"fase": "derrite", "v": "tu"}), ("n2_compresor_humo", .45, {"fase": "derrite", "v": "clientes"})),
  "sub": S("12 flavors melting · 20 customers", "12 sabores derritiéndose · 20 clientes")}
L["s05_l13"] = {"toma": "n2_tecnico", "sub": S("Emergency repair: −$3,200", "Arreglo de urgencia: −$3,200"), "sub_en": .6,
  "hud": [{"c": "recibo", "id": "n2_rep", "en": 0, "hasta": "fin", "icon": "repair", "no": "0817", "max": 3, "width": 520,
           "title": S("Repair", "Arreglo"), "states": [{"t": 0, "mode": "big", "x": 1380, "y": 130, "s": .8}]},
          {"c": "recibo_linea", "id": "n2_rep", "icon": "fire", "label": S("Visit + compressor + melted stock", "Visita + compresor + helado tirado"), "amount": -3200, "palabra": "three thousand two hundred"}],
  "caja": [{"v": 37807, "palabra": "three thousand two hundred"}],
  "sfx": [{"s": "impresora", "palabra": "three thousand two hundred", "mas": -.3, "gan": -10}, {"s": "drain", "palabra": "three thousand two hundred", "gan": -5}]}
L["s05_l14"] = {"toma": multi(("L", 0, None), ("n2_compresor_humo", .5, {"fase": "derrite", "v": "vitrina"})),
  "hud": [co((1250, 520), 190, -170, icon="piggy", value=4000, palabra="four thousand", hasta=1.8),
          co((1250, 520), 190, -170, icon="fire", value=-3200, palabra="in august", hasta="fin")],
  "sfx": [{"s": "ka_ching", "palabra": "four thousand", "gan": -10}, {"s": "drain", "palabra": "takes back", "gan": -7}]}
L["s05_l15"] = {"toma": tk("n2_ola_calor", v="atardecer"), "sub": S("August profit: +$7,430", "Ganancia de agosto: +$7,430"),
  "caja": [{"v": 48437, "palabra": "seven thousand four hundred thirty"}],
  "sfx": [{"s": "ka_ching", "palabra": "seven thousand four hundred thirty", "gan": -7}]}
L["s05_l16"] = {"toma": "n2_tu_celebra", "sub": S("Bank: $48,437", "Banco: $48,437"), "sub_en": .25,
  "sfx": [{"s": "monedas", "palabra": "winning", "gan": -10}]}
# ---------------- SECCIÓN 6 · la cuenta
L["s06_l00"] = {"toma": multi(("n2_septiembre_calle", 0, None), ("n2_septiembre_playa_vacia", .55, None)),
  "sub": S("September: back to school", "Septiembre: vuelven las clases"),
  "sfx": [{"s": "whoosh", "en": .55, "gan": -12}]}
L["s06_l01"] = {"toma": tk("n2_proveedor_camion", v="llega"), "sfx": [{"s": "puerta_campanita", "en": .1, "gan": -14}]}
L["s06_l02"] = {"toma": tk("n2_proveedor_camion", v="habla"),
  "hud": [lab("WALT", "WALT", "your supplier", "tu proveedor", "truck"),
          co((1450, 330), 150, -130, icon="supplies", text="+8%", color="#E4572E", palabra="eight percent", hasta="fin")],
  "sfx": [{"s": "pop", "palabra": "eight percent", "gan": -9}]}
L["s06_l03"] = {"toma": "n2_hoja_precios", "sub": S("Cost per scoop: $0.90 → $0.97", "Costo por bocha: $0.90 → $0.97"),
  "hud": [co((1400, 470), 50, -260, icon="cone", text="$0.90 → $0.97", unit=S("/scoop", "/bocha"), color="#E4572E", palabra="becomes", hasta="fin")],
  "sfx": [{"s": "pop", "palabra": "seven cents", "gan": -9}]}
L["s06_l04"] = {"toma": "n2_cajas_proveedor", "sub": S("Sep → Apr: −$1,373", "Sep → abr: −$1,373"),
  "hud": [{"c": "recibo", "id": "n2_prov", "en": 0, "hasta": "fin", "icon": "supplies", "no": "0901", "max": 2, "width": 520,
           "title": S("Supplier +8%", "Proveedor +8%"), "states": [{"t": 0, "mode": "big", "x": 1380, "y": 150, "s": .8}]},
          {"c": "recibo_linea", "id": "n2_prov", "icon": "supplies", "label": S("Sep → Apr", "Sep → abr"), "amount": -1373, "palabra": "one thousand"}],
  "sfx": [{"s": "impresora", "palabra": "one thousand", "gan": -9}, {"s": "drain", "palabra": "seventy-three", "gan": -8}]}
L["s06_l05"] = {"toma": multi(("n2_yogur_competidor", 0, {"v": "mapa"}), ("n2_yogur_competidor", .6, {"v": "fachada"})),
  "sub": S("3 blocks away: frozen yogurt, −50%", "A 3 cuadras: yogur helado, −50%"), "sub_en": .2,
  "hud": [co((1250, 420), 200, -130, icon="map", text=S("3 blocks", "3 cuadras"), palabra="three blocks", hasta=1.6),
          co((1180, 330), 220, -100, icon="alert", text="−50%", color="#E4572E", palabra="half price", hasta="fin")],
  "sfx": [{"s": "golpe_grave", "palabra": "frozen yogurt", "gan": -9}, {"s": "pop", "palabra": "half price", "gan": -9}]}
L["s06_l06"] = {"toma": tk("n2_split", modo="yogur"),
  "hud": [{"c": "barras", "palabra": "fifteen hundred", "hasta": "fin", "x": 1440, "y": 290, "w": 640, "h": 380,
           "items": [{"v": -1500, "icon": "leaf", "label": S("Sep", "Sep")}, {"v": -1500, "icon": "leaf", "label": S("Oct", "Oct")}, {"v": -1000, "icon": "snow", "label": S("Nov", "Nov")}]}],
  "sfx": [{"s": "drain", "palabra": "fifteen hundred", "gan": -9}, {"s": "drain", "palabra": "in october", "gan": -9}, {"s": "drain", "palabra": "a thousand", "gan": -9}]}
L["s06_l07"] = {"toma": "n2_pasan_de_largo", "sub": S("−$4,000 of sales = −$3,077 of profit", "−$4,000 de ventas = −$3,077 de ganancia"),
  "hud": [co((1250, 480), 200, -170, icon="cart", value=-4000, palabra="four thousand", hasta="fin"),
          co((1250, 480), 200, 60, icon="cash", value=-3077, palabra="three thousand", hasta="fin")],
  "sfx": [{"s": "drain", "palabra": "four thousand", "gan": -8}, {"s": "drain", "palabra": "three thousand", "gan": -8}]}
L["s06_l08"] = {"toma": "n2_columnas_caja", "sub": S("September: +$3,461 · bank $51,898 (the peak)", "Septiembre: +$3,461 · banco $51,898 (el pico)"), "sub_en": .2,
  "caja": [{"v": 51898, "palabra": "fifty-one"}],
  "sfx": [{"s": "ka_ching", "palabra": "fifty-one", "gan": -8}, {"s": "ding", "palabra": "highest", "gan": -9}]}
L["s06_l09"] = {"toma": tk("n2_octubre_roja", v="interior"), "sub": S("October: 83 cones/day · break-even: 85", "Octubre: 83 conos/día · equilibrio: 85"),
  "hud": [co((1240, 520), 190, -190, icon="cone", text="83", unit=S("/day", "/día"), color="#E4572E", palabra="eighty-three", hasta="fin"),
          co((1240, 520), 190, 50, icon="scale", text="85", unit=S("break-even", "equilibrio"), palabra="break-even", hasta="fin")],
  "sfx": [{"s": "pop", "palabra": "eighty-three", "gan": -9}, {"s": "golpe_grave", "palabra": "eighty-five", "gan": -9}]}
L["s06_l10"] = {"toma": tk("n2_octubre_roja", v="exterior"), "sub": S("October: −$385. First month in the red.", "Octubre: −$385. Primer mes en rojo."), "sub_en": .3,
  "caja": [{"v": 51513, "palabra": "minus three hundred"}],
  "sfx": [{"s": "drain", "palabra": "minus three hundred", "gan": -5}]}
L["s06_l11"] = {"toma": tk("n2_calle_nivel", clima="otono"), "sub": S("The rent doesn't know what season it is.", "El alquiler no sabe en qué estación estamos."), "sub_en": .4,
  "hud": [{"c": "linea", "en": 0, "hasta": "fin", "data": [4098, 10363, 12046, 7430, 3461, -385], "start": 5, "letters": True,
           "icon": "up", "total": True, "w": 900, "h": 520, "x": 960, "y": 420, "title": S("Monthly profit", "Ganancia por mes")}],
  "sfx": [{"s": "whoosh", "en": 0, "gan": -12}]}
L["s06_l12"] = {"toma": tk("n2_split", modo="estaciones"),
  "hud": [{"c": "barras", "palabra": "thirty thousand", "hasta": "fin", "x": 960, "y": 360, "w": 640, "h": 460, "badge": "−70%",
           "items": [{"v": 30000, "icon": "sun", "label": S("Best month", "Mejor mes")}, {"v": 9000, "icon": "snow", "label": S("Worst month", "Peor mes")}]}],
  "sfx": [{"s": "ka_ching", "palabra": "thirty thousand", "gan": -10}, {"s": "drain", "palabra": "sell nine", "gan": -8}]}
L["s06_l13"] = {"toma": tk("n2_split", modo="estaciones", viga=True), "sub": S("Fixed costs: $10,000 every month", "Costos fijos: $10,000 todos los meses"),
  "hud": [co((960, 470), 200, -170, icon="key", value=-10000, unit=S("/month", "/mes"), palabra="ten thousand", hasta="fin")],
  "sfx": [{"s": "golpe_grave", "palabra": "fixed costs", "gan": -6}]}

json.dump({"secciones": sec, "lineas": L}, open("/home/user/EleganceWall/estudio-moni/canal3d/guiones/ep01_plan_n2.json", "w"), ensure_ascii=False, indent=1)
print(len(L))
