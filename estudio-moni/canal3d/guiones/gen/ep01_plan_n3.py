import json
AZ, ORO, VERDE, ROJO = '#5AA9E6', '#F5B83D', '#2FAE74', '#E4513F'
def mes(en, es, v, **kw): return {"c": "etiqueta", "mode": "lower", "name": {"en": en, "es": es}, "icon": "calendar", "color": AZ, "sub": v, "at": {"x": 1330, "y": 40}, "hasta": "fin", **kw}
def quien(en, es, icon): return {"c": "etiqueta", "mode": "lower", "name": {"en": en, "es": es}, "icon": icon, "en": 0, "hasta": "fin", "at": {"x": 90, "y": 830}}
def sub(en, es): return {"en": en, "es": es}
L = {}
# ===== 7 · LEVEL 6 · WINTER
L["s07_l00"] = {"toma": "n3_noviembre_vacio", "sub": sub("November: 67 cones a day.", "Noviembre: 67 conos por día."), "sfx": [{"s": "puerta_campanita", "en": .3, "gan": -14}]}
L["s07_l01"] = {"toma": {"k": "n3_tu_primer_plano", "p": {"expr": "preocupada", "set": "invierno"}}, "sub": sub("November: −$2,308", "Noviembre: −$2,308"), "caja": [{"v": 49205, "palabra": "Minus"}],
               "hud": [mes("NOVEMBER", "NOVIEMBRE", -2308, palabra="Minus")], "sfx": [{"s": "drain", "palabra": "Minus", "gan": -12}]}
L["s07_l02"] = {"toma": "n3_mesa_dani"}
L["s07_l03"] = {"toma": "n3_dani_pregunta", "hud": [quien("DANI", "DANI", "staff")]}
L["s07_l04"] = {"toma": [{"k": "n3_mesa_dani", "p": {"vista": "tu"}, "en": 0}, {"k": "n3_tu_primer_plano", "p": {"expr": "cansada", "set": "invierno"}, "en": .5}]}
L["s07_l05"] = {"toma": {"k": "n3_calle_invierno", "p": {"vista": "frente"}}, "sub": sub("You keep both. Your pay: $0.", "Te quedás con los dos. Tu sueldo: $0.")}
L["s07_l06"] = {"toma": {"k": "n3_tortas", "p": {"fase": "molde"}}, "sub": sub("Ice cream cakes: $40 each.", "Tortas heladas: $40 cada una."),
               "hud": [{"c": "callout", "en": .5, "hasta": "fin", "at": {"x": 900, "y": 560}, "dx": -260, "dy": -230, "icon": "cone", "value": 40, "sign": False}],
               "sfx": [{"s": "ding", "palabra": "Ice cream cakes", "gan": -10}]}
L["s07_l07"] = {"toma": {"k": "n3_tortas", "p": {"fase": "cajas"}}, "sub": sub("70 cakes × $40 = $2,800", "70 tortas × $40 = $2,800"),
               "sfx": [{"s": "pop", "en": .1, "gan": -12}, {"s": "pop", "en": .3, "gan": -12}, {"s": "pop", "en": .5, "gan": -12}, {"s": "ka_ching", "palabra": "Two thousand", "gan": -8}]}
L["s07_l08"] = {"toma": {"k": "n3_tortas", "p": {"fase": "salida"}}, "sub": sub("The cakes leave you $1,896.", "Las tortas te dejan $1,896."),
               "hud": [{"c": "callout", "palabra": "one thousand", "hasta": "fin", "at": {"x": 1250, "y": 640}, "dx": 170, "dy": -300, "icon": "cone", "value": 1896}],
               "sfx": [{"s": "monedas", "palabra": "one thousand", "gan": -10}]}
L["s07_l09"] = {"toma": "n3_calle_invierno", "sub": sub("December: −$720 (without cakes: −$2,616)", "Diciembre: −$720 (sin tortas: −$2,616)"),
               "caja": [{"v": 48485, "palabra": "December still"}],
               "hud": [{"c": "barras", "palabra": "seven hundred", "hasta": "fin", "x": 1420, "y": 470, "w": 720, "h": 600,
                        "items": [{"v": -720, "icon": "cone", "label": {"en": "With cakes", "es": "Con tortas"}}, {"v": -2616, "icon": "x", "label": {"en": "Without", "es": "Sin tortas"}}]}],
               "sfx": [{"s": "drain", "palabra": "December", "gan": -9}]}
L["s07_l10"] = {"toma": {"k": "n3_calle_invierno", "p": {"clima": "noche", "vista": "frente"}},
               "hud": [{"c": "ocultos", "en": 0, "hasta": "fin", "revela": [{"n": 1, "t": 0, "icon": "percent"}, {"n": 2, "t": 0, "icon": "fire"}]}],
               "sfx": [{"s": "tic_tac", "en": 0, "gan": -12, "hasta": 2.2}, {"s": "click_luz", "en": .1, "gan": -8}]}
L["s07_l11"] = {"toma": "n3_freezers_noche", "sub": sub("They run all night, all winter.", "Andan toda la noche, todo el invierno."),
               "hud": [{"c": "ocultos", "en": 0, "hasta": 2.4, "ts": [0, 0, 0], "revela": [{"n": 1, "t": 0, "icon": "percent"}, {"n": 2, "t": 0, "icon": "fire"}, {"n": 3, "t": 0, "icon": "power"}]}],
               "sfx": [{"s": "stinger_costo", "en": 0, "gan": -3}]}
L["s07_l12"] = {"toma": [{"k": "n3_freezers_noche", "p": {"vista": "medidor"}, "en": 0}, {"k": "n3_freezers_noche", "en": .55}],
               "sub": sub("Power: $900/mo × 4 = $3,600", "Luz: $900/mes × 4 = $3,600"),
               "hud": [{"c": "callout", "palabra": "Nine hundred", "hasta": "linea:s07_l13", "at": {"x": 960, "y": 620}, "dx": 300, "dy": -230, "icon": "power", "value": -900, "unit": "perMonth"},
                       {"c": "callout", "palabra": "Three thousand", "hasta": "fin", "at": {"x": 760, "y": 560}, "dx": -260, "dy": -260, "icon": "snow", "text": {"en": "×4 = −$3,600", "es": "×4 = −$3,600"}, "color": ROJO}],
               "sfx": [{"s": "golpe_grave", "palabra": "Nine hundred", "gan": -7}, {"s": "drain", "palabra": "Three thousand", "gan": -9}]}
L["s07_l13"] = {"toma": {"k": "n3_ruth_nieve", "p": {"vista": "llega"}}, "sub": sub("January 1st.", "1 de enero.")}
L["s07_l14"] = {"toma": {"k": "n3_ruth_nieve", "p": {"vista": "habla"}}, "hud": [quien("RUTH · LANDLORD", "RUTH · LA DUEÑA", "key")]}
L["s07_l15"] = {"toma": {"k": "n3_ruth_nieve", "p": {"vista": "sale"}}, "sub": sub("Winter rent: 4 × $2,500 = $10,000", "Alquiler de invierno: 4 × $2,500 = $10,000"),
               "hud": [{"c": "recibo", "id": "n3r", "en": 0, "hasta": "fin", "icon": "key", "no": "0106", "max": 4, "width": 520}]
                      + [{"c": "recibo_linea", "id": "n3r", "icon": "key", "label": {"en": m, "es": e}, "amount": -2500, "en": .08 + i * .13} for i, (m, e) in enumerate([("Nov", "Nov"), ("Dec", "Dic"), ("Jan", "Ene"), ("Feb", "Feb")])],
               "sfx": [{"s": "impresora", "en": .05, "gan": -9}, {"s": "sello", "palabra": "ten thousand", "gan": -8}]}
L["s07_l16"] = {"toma": {"k": "n3_noviembre_vacio", "p": {"mes": "ene"}}, "sub": sub("January: 60 cones a day · −$3,077", "Enero: 60 conos por día · −$3,077"),
               "caja": [{"v": 45408, "palabra": "Minus"}], "hud": [mes("JANUARY", "ENERO", -3077, palabra="Minus")], "sfx": [{"s": "drain", "palabra": "Minus", "gan": -6}]}
L["s07_l17"] = {"toma": [{"k": "n3_yogur_cerrado", "p": {"vista": "pasa"}, "en": 0}, {"k": "n3_yogur_cerrado", "p": {"vista": "cartel"}, "en": .62}], "sfx": [{"s": "click_luz", "palabra": "The lights are off", "gan": -10}]}
L["s07_l18"] = {"toma": {"k": "n3_yogur_cerrado", "p": {"vista": "cartel"}}, "pausa": .6}
L["s07_l19"] = {"toma": {"k": "n3_calle_invierno", "p": {"vista": "alta"}}, "sub": sub("February: −$2,693", "Febrero: −$2,693"),
               "caja": [{"v": 42715, "palabra": "minus"}], "hud": [mes("FEBRUARY", "FEBRERO", -2693, palabra="minus")], "sfx": [{"s": "drain", "palabra": "minus", "gan": -6}]}
L["s07_l20"] = {"toma": {"k": "n3_freezers_noche", "p": {"vista": "medidor"}}, "sub": sub("Winter: −$8,798", "Invierno: −$8,798"),
               "hud": [{"c": "linea", "en": 0, "hasta": "fin", "data": [-2308, -720, -3077, -2693], "start": 11, "letters": True, "icon": "snow", "total": True, "w": 900, "h": 560, "y": 470}],
               "sfx": [{"s": "golpe_grave", "palabra": "eight thousand", "gan": -8}]}
L["s07_l21"] = {"toma": "n3_tu_libros_medianoche", "sub": sub("Scoop, clean, books at midnight. Pay: $0.", "Servís, limpiás, cuentas a medianoche. Sueldo: $0."), "sfx": [{"s": "tic_tac", "en": 0, "gan": -14, "hasta": 4}]}
# ===== 8 · LEVEL 7 · THE DECISION
L["s08_l00"] = {"toma": [{"k": "n3_hombre_oferta", "p": {"vista": "entra"}, "en": 0}, {"k": "n3_hombre_oferta", "p": {"vista": "mesa"}, "en": .55}],
               "sfx": [{"s": "puerta_campanita", "en": .02, "gan": -10}]}
L["s08_l01"] = {"toma": {"k": "n3_hombre_oferta", "p": {"vista": "habla"}},
               "hud": [quien("THE BUYER", "EL COMPRADOR", "business"),
                       {"c": "callout", "palabra": "Forty thousand", "hasta": "fin", "at": {"x": 470, "y": 720}, "dx": 150, "dy": -420, "icon": "cash", "value": 40000, "sign": False, "color": VERDE}],
               "sfx": [{"s": "monedas", "palabra": "Forty thousand", "gan": -8}]}
L["s08_l02"] = {"toma": {"k": "n3_tu_primer_plano", "p": {"expr": "shock", "set": "marzo"}}}
L["s08_l03"] = {"toma": {"k": "n3_hombre_oferta", "p": {"vista": "habla2"}}, "hud": [quien("THE BUYER", "EL COMPRADOR", "business")]}
L["s08_l04"] = {"toma": [{"k": "n3_decision", "p": {"lado": "a"}, "en": 0}, {"k": "n3_decision", "p": {}, "en": .6}],
               "sub": sub("$42,715 + $40,000 = $82,715", "$42,715 + $40,000 = $82,715"),
               "hud": [{"c": "callout", "palabra": "forty-two", "hasta": "linea:s08_l05", "at": {"x": 820, "y": 600}, "dx": -250, "dy": -300, "icon": "bank", "value": 42715, "sign": False},
                       {"c": "callout", "palabra": "Take his", "hasta": "linea:s08_l05", "at": {"x": 980, "y": 640}, "dx": 230, "dy": -330, "icon": "cash", "value": 40000}],
               "sfx": [{"s": "ka_ching", "palabra": "eighty-two", "gan": -8}]}
L["s08_l05"] = {"toma": {"k": "n3_decision", "p": {}}, "sub": sub("$22,715 more than your $60,000", "$22,715 más que tus $60,000"),
               "hud": [{"c": "barras", "en": 0, "hasta": "fin", "x": 960, "y": 470, "w": 760, "h": 600, "badge": "+$22,715", "badgeColor": VERDE,
                        "items": [{"v": 82715, "icon": "cash", "label": {"en": "Sell", "es": "Vender"}}, {"v": 60000, "icon": "piggy", "color": ORO, "label": {"en": "Savings", "es": "Ahorros"}}]}]}
L["s08_l06"] = {"toma": [{"k": "n3_mayo_fila_vuelve", "p": {"flash": True, "vista": "fila"}, "en": 0}, {"k": "n3_dani_pregunta", "p": {"modo": "verano"}, "en": .38}, {"k": "n3_tortas", "p": {"fase": "molde"}, "en": .7}],
               "sfx": [{"s": "whoosh", "en": 0, "gan": -12}]}
L["s08_l07"] = {"toma": {"k": "n3_tu_primer_plano", "p": {"anim": "emote-no", "expr": "preocupada", "set": "marzo"}}, "pausa": .8, "sub": sub("You say no.", "Decís que no."),
               "sfx": [{"s": "golpe_grave", "en": 0, "gan": -9}]}
L["s08_l08"] = {"toma": {"k": "n3_hombre_oferta", "p": {"vista": "sale"}}, "sub": sub("March: $0", "Marzo: $0"), "hud": [mes("MARCH", "MARZO", 0, palabra="March ends")]}
L["s08_l09"] = {"toma": "n3_abril_sol", "sub": sub("April: +$3,076", "Abril: +$3,076"), "caja": [{"v": 45791, "palabra": "plus"}],
               "hud": [mes("APRIL", "ABRIL", 3076, palabra="plus", color=ORO, icon="sun")], "sfx": [{"s": "ka_ching", "palabra": "plus", "gan": -7}]}
# ===== 9 · YEAR ONE
L["s09_l00"] = {"toma": "n3_pyl", "sub": sub("1 year · 40,020 cones · $202,900 in sales", "1 año · 40,020 conos · $202,900 en ventas"),
               "hud": [{"c": "linea", "en": 0, "hasta": "fin", "data": [4098, 10363, 12046, 7430, 3461, -385, -2308, -720, -3077, -2693, 0, 3076], "start": 5, "letters": True, "icon": "up", "total": True,
                        "marks": [{"m": i, "icon": "snow"} for i in (6, 7, 8, 9)], "y": 450}]}
# 6 líneas (el recibo suma solo las líneas visibles: con max 6 no se pliega ninguna). Total = 31,291
lin = [("cone", "sales", 202900, {"en": 0.02}), ("supplies", {"en": "Food & fees", "es": "Insumos y comis."}, -45659, {"palabra": "card fees"}),
       ("staff", "staff", -74600, {"palabra": "the staff"}), ("key", "rent", -30000, {"palabra": "the rent"}), ("power", "power", -10800, {"palabra": "the freezers"}),
       ("repair", {"en": "Other & repairs", "es": "Otros y arreglos"}, -10550, {"palabra": "a dead compressor"})]
assert sum(x[2] for x in lin) == 31291
L["s09_l01"] = {"toma": {"k": "n3_pyl", "p": {"vista": "interior"}},
               "hud": [{"c": "recibo", "id": "pyl", "en": 0, "hasta": "linea:s09_l03", "icon": "receipt", "no": "0365", "max": 6, "width": 660, "title": {"en": "YEAR ONE", "es": "AÑO UNO"}}]
                      + [dict({"c": "recibo_linea", "id": "pyl", "icon": i, "label": l, "amount": a}, **w) for i, l, a, w in lin],
               "sfx": [{"s": "impresora", "en": .02, "gan": -10}, {"s": "impresora", "palabra": "the staff", "gan": -12}, {"s": "impresora", "palabra": "the freezers", "gan": -12}]}
L["s09_l02"] = {"toma": "G", "sub": sub("Year-one profit: $31,291", "Ganancia del primer año: $31,291"), "sfx": [{"s": "stinger_nivel", "palabra": "thirty-one", "gan": -8}]}
L["s09_l03"] = {"toma": [{"k": "D", "en": 0}, {"k": "L", "en": .55}], "sub": sub("Opening cost $45,500 · still $14,209 short", "Abrir costó $45,500 · faltan $14,209"),
               "hud": [{"c": "barras", "palabra": "forty-five", "hasta": "fin", "x": 960, "y": 470, "w": 760, "h": 600, "badge": "−$14,209",
                        "items": [{"v": -45500, "icon": "build", "label": {"en": "Opening", "es": "Apertura"}}, {"v": 31291, "icon": "up", "label": {"en": "Profit", "es": "Ganancia"}}]}],
               "sfx": [{"s": "drain", "palabra": "fourteen thousand", "gan": -8}]}
L["s09_l04"] = {"toma": "n3_tu_y_dani", "sub": sub("60 h a week: $10.03/h vs. Dani's $15/h", "60 h por semana: $10.03/h vs. Dani $15/h"),
               "hud": [{"c": "callout", "palabra": "ten dollars", "hasta": "fin", "at": {"x": 600, "y": 360}, "dx": -90, "dy": -170, "icon": "you", "text": "$10.03/h", "color": ROJO},
                       {"c": "callout", "palabra": "Less than Dani", "hasta": "fin", "at": {"x": 1330, "y": 360}, "dx": 90, "dy": -170, "icon": "staff", "text": "$15.00/h", "color": VERDE}]}
L["s09_l05"] = {"toma": {"k": "n3_pyl", "p": {"vista": "barrio"}},
               "hud": [{"c": "callout", "palabra": "thirty-four", "hasta": "fin", "at": {"x": 960, "y": 560}, "dx": 230, "dy": -280, "icon": "business", "text": "34.7%", "color": ROJO},
                       {"c": "fuentes", "en": .05, "hasta": "fin", "text": {"en": "Source: BLS · 34.7% of 2013 businesses still open in 2023", "es": "Fuente: BLS · 34.7% de los negocios de 2013 seguía abierto en 2023"}}]}
L["s09_l06"] = {"toma": {"k": "n3_yogur_cerrado", "p": {"vista": "dia"}}}
# ===== 10 · CLOSE
L["s10_l00"] = {"toma": "n3_mayo_fila_vuelve", "sfx": [{"s": "puerta_campanita", "palabra": "You flip", "gan": -9}]}
L["s10_l01"] = {"toma": [{"k": "n3_dani_pregunta", "p": {"modo": "verano"}, "en": 0}, {"k": "n3_mayo_fila_vuelve", "p": {"vista": "fila"}, "en": .5}]}
L["s10_l02"] = {"toma": {"k": "n3_mayo_fila_vuelve", "p": {"vista": "alta"}},
               "hud": [{"c": "pregunta", "palabra": "Forty thousand", "hasta": "fin", "amount": 40000, "icon": "cash", "q": {"en": "Would you take it?", "es": "¿La aceptarías?"}}],
               "sfx": [{"s": "ding", "palabra": "One for yes", "gan": -10}]}
L["s10_l03"] = {"toma": "n3_food_truck_teaser", "sub": sub("Next: you open a food truck.", "Próximo: abrís un food truck."), "sfx": [{"s": "whoosh", "en": .05, "gan": -10}]}
SEC = {
 "7": {"musica": "tema_invierno", "antes": {"dur": 2.6, "toma": "F3", "hud": [{"c": "nivel", "n": 6, "icon": "snow", "sub": {"en": "HIDDEN COST #3", "es": "COSTO OCULTO #3"}, "of": 7, "color": AZ}],
        "sfx": [{"s": "whoosh"}, {"s": "stinger_nivel", "mas": .1}]}},
 "8": {"musica": "tema_tension", "antes": {"dur": 2.4, "toma": "n3_calle_invierno", "p": {"clima": "marzo"}, "hud": [{"c": "nivel", "n": 7, "icon": "scale", "sub": {"en": "THE DECISION", "es": "LA DECISIÓN"}, "of": 7}],
        "sfx": [{"s": "whoosh"}, {"s": "stinger_nivel", "mas": .1}]}},
 "9": {"musica": "tema_cierre", "antes": {"dur": 1.6, "toma": "n3_pyl", "p": {"vista": "barrio"}, "hud": [{"c": "calendario", "dur": 1.5, "n": 12, "unit": "months", "from": "sun", "to": "flower"}], "sfx": [{"s": "whoosh"}]}},
 "10": {},
}
json.dump({"secciones": SEC, "lineas": L}, open('/home/user/EleganceWall/estudio-moni/canal3d/guiones/ep01_plan_n3.json', 'w'), ensure_ascii=False, indent=1)
