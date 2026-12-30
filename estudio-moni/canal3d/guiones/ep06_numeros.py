"""Episodio 6 · POV: Your Boss Laughed When You Quit — todos los números del guion se calculan acá.
Ciudad: Louisville, Kentucky. Limpieza de casas, sola, con $500. Año 1: enero a diciembre (año calendario, lo pide la regla de los $12,000).
Lo que es de la historia (personajes, casas por mes, el mármol, el alternador, la libreta de Gail) está marcado "ilustrativo".
Las fuentes y enlaces están en ep06_meta.md.
Correr: python3 ep06_numeros.py"""

# ------------------------------------------------------------------ TU VIEJO TRABAJO (mostrador en la agencia de seguros de Gail)
hora_vieja = 16                 # ilustrativo (Payscale recepción Louisville $15.07; Oysterlink $15.78)
sueldo_viejo = hora_vieja * 40 * 52
anios_con_gail = 5              # ilustrativo
hora_encargada = 19             # ilustrativo: la carta que Gail tenía en el cajón

# ------------------------------------------------------------------ LOS $500
capital = 500
kit = {"Kentucky LLC": 40,                       # Secretaría de Estado de KY: artículos de organización
       "Bagged upright vacuum": 150,             # Bissell comercial publicada a $149.95
       "Mop and bucket": 35, "Microfiber cloths": 20, "Cleaners": 45,
       "Gloves and brushes": 25, "Caddy": 12,
       "Flyers and door magnet": 95}
gasto_kit = sum(kit.values())
sobra = capital - gasto_kit
assert gasto_kit == 422 and sobra == 78
seguro_mes = 51                 # Insureon: responsabilidad civil, limpieza de casas, ~$51/mes ($608/año)
assert sobra - seguro_mes == 27

# ------------------------------------------------------------------ CADA CASA
precio_inicial, precio = 120, 150       # ilustrativo (HomeAdvisor Louisville: $118-232, promedio $168; Bark ~$165)
promedio_publicado = 168
insumos_casa = 7                        # ilustrativo
millas_casa, millas_extra_mes = 18, 100 # ilustrativo: ida y vuelta + presupuestos
mpg, nafta = 24, 3.15                   # nafta en KY, diciembre 2026 (Choose Energy $3.15; GasBuddy Louisville $3.151)
nafta_milla = nafta / mpg
pct_tarjeta = .60                       # ilustrativo
fee_pct, fee_fijo = .026, .15           # Square presencial
impuesto_venta = .06                    # KRS 139.200: janitorial incluye limpieza residencial
exento = 12_000                         # KRS 139.470: primeros $12,000 del año (regla de pequeño vendedor)

meses = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
casas = dict(zip(meses, [6, 10, 16, 22, 28, 32, 26, 32, 34, 32, 34, 36]))     # ilustrativo
precios = {m: (precio_inicial if m in meses[:3] else precio) for m in meses}
ventas_mes = {m: casas[m] * precios[m] for m in meses}

# ------------------------------------------------------------------ LOS TRES COSTOS OCULTOS
marmol = 650                    # #1 pulir la isla (HomeAdvisor piedra $428-1,296; otra guía $300-1,200) - febrero
alternador, grua = 840, 95      # #2 julio. RepairPal $757-1,032; KBB $747-842; grúa ilustrativa
telefono_mes, publicidad_mes, auto_mes = 40, 40, 50     # ilustrativos
llet = 175                      # Kentucky LLET: mínimo anual de una LLC

# #3 la línea de los $12,000: se cruza en junio; se entera en septiembre; desde octubre lo cobra aparte
acum, cruce = 0, None
for m in meses:
    acum += ventas_mes[m]
    if cruce is None and acum > exento: cruce = m
assert cruce == "Jun"
hasta_sep = sum(ventas_mes[m] for m in meses[:9])
sobre_linea = hasta_sep - exento
deuda_impuesto = round(sobre_linea * impuesto_venta)
assert deuda_impuesto == 1_076
impuesto_por_casa = round(precio * impuesto_venta)
assert impuesto_por_casa == 9
cobrado_aparte = round(sum(ventas_mes[m] for m in meses[9:]) * impuesto_venta)    # pasa de largo: se cobra y se gira

# ------------------------------------------------------------------ EL AÑO, mes a mes (caja del negocio, antes de pagarte)
caja = sobra
res = {}
for m in meses:
    i = meses.index(m)
    g = {"Sales": ventas_mes[m],
         "Supplies": -casas[m] * insumos_casa,
         "Gas": -round((casas[m] * millas_casa + millas_extra_mes) * nafta_milla),
         "Card fees": -round(casas[m] * pct_tarjeta * (precios[m] * fee_pct + fee_fijo)),
         "Phone": -telefono_mes,
         "Ads": -(publicidad_mes if i >= 1 else 0),
         "Car upkeep": -auto_mes,
         "Insurance": -(seguro_mes if i >= 2 else 0),
         "Marble": -(marmol if m == "Feb" else 0),
         "Alternator and tow": -(alternador + grua if m == "Jul" else 0),
         "Sales tax": -(deuda_impuesto if m == "Oct" else 0),
         "LLC minimum tax": -(llet if m == "Dec" else 0)}
    neto = sum(g.values())
    caja += neto
    res[m] = dict(casas=casas[m], ventas=ventas_mes[m], neto=neto, caja=caja, det=g)
    assert caja > 0, (m, caja)

total = {k: sum(res[m]["det"][k] for m in meses) for k in res["Jan"]["det"]}
ventas = total["Sales"]
casas_anio = sum(casas.values())
ganancia = ventas + sum(v for k, v in total.items() if k != "Sales") - gasto_kit
assert ganancia == caja - capital, (ganancia, caja)
assert casas_anio == 308 and ventas == 45_240
assert marmol > res["Jan"]["neto"]                     # el mármol se lleva más que todo enero

# ------------------------------------------------------------------ RESUMEN EN CINCO RENGLONES
pl = {"Sales": ventas,
      "Running costs": total["Supplies"] + total["Gas"] + total["Card fees"] + total["Phone"] + total["Ads"] + total["Car upkeep"],
      "Protection and fees": total["Insurance"] + total["LLC minimum tax"] - gasto_kit,
      "The three hidden costs": total["Marble"] + total["Alternator and tow"] + total["Sales tax"]}
assert sum(pl.values()) == ganancia
ocultos = -pl["The three hidden costs"]

# ------------------------------------------------------------------ IMPUESTOS (sin federal a las ganancias)
millas = sum(casas[m] * millas_casa + millas_extra_mes for m in meses)
tasa_milla = .765               # IRS 2027
deduccion_millas = round(millas * tasa_milla)
auto_real = -(total["Gas"] + total["Car upkeep"] + total["Alternator and tow"])
base = ganancia + auto_real - deduccion_millas
se = round(base * .9235 * .153)             # IRS Topic 554
ky = round(base * .035)                     # Kentucky 3.5 %
lou = round(base * .022)                    # Louisville Metro, residente 2.2 %
impuestos = se + ky + lou
limpio = ganancia - impuestos
limpio_viejo = sueldo_viejo - round(sueldo_viejo * (.0765 + .035 + .022))
ventaja = limpio - limpio_viejo
assert 0 < ventaja < 2_000                  # le gana al escritorio por poco

# ------------------------------------------------------------------ HORAS
horas_casa, horas_admin_sem = 4.5, 8        # ilustrativo: limpiar 3.5 + manejar, cargar y lavar trapos 1
horas = round(casas_anio * horas_casa + horas_admin_sem * 52)
por_hora = round(ganancia / horas, 2)
por_hora_limpio = round(limpio / horas, 2)
por_hora_viejo_limpio = round(limpio_viejo / 2080, 2)
horas_dic = round(casas["Dec"] * horas_casa / (52 / 12) + horas_admin_sem)
assert por_hora > hora_vieja and horas < 2080

# ------------------------------------------------------------------ LA LIBRETA DE GAIL (ilustrativo, hace 20 años)
gail_inicio, gail_anio1 = 400, 11_400

# ------------------------------------------------------------------ LA DECISIÓN: CONTRATAR A TASHA
tasha_hora, tasha_sem = 15, 30              # ilustrativo (mucamas en Louisville, mediana ~$14.83)
tasha_sueldo = tasha_hora * tasha_sem * 52
carga = 1.10                                # FICA 7.65 % + desempleo (aprox.)
comp_mes = 114                              # Insureon: workers' comp en limpieza, promedio
fijo_tasha = round(tasha_sueldo * carga) + 12 * comp_mes
por_casa_tasha = precio - insumos_casa - millas_casa * tasa_milla - pct_tarjeta * (precio * fee_pct + fee_fijo)
empate_casas = int(-(-fijo_tasha / 12 // por_casa_tasha))
def con_tasha(casas_mes): return round(casas_mes * 12 * por_casa_tasha - fijo_tasha)
tasha_bien, tasha_mal = con_tasha(24), con_tasha(12)
assert tasha_bien > 0 > tasha_mal and empate_casas == 18
assert 24 * horas_casa / (52 / 12) < tasha_sem           # 24 casas entran en 30 horas

if __name__ == "__main__":
    print("SUELDO VIEJO", sueldo_viejo, "| CAPITAL", capital, "| KIT", kit, "=", gasto_kit, "| sobra", sobra, "| seguro", seguro_mes, "-> quedan", sobra - seguro_mes)
    for m, x in res.items(): print(f"{m} {x['casas']:3} casas x ${precios[m]} = {x['ventas']:>6,} | neto {x['neto']:>6,} | caja {x['caja']:>7,}")
    print("TOTALES", total)
    print("AÑO casas", casas_anio, "| ventas", ventas, "| GANANCIA", ganancia, "| caja final", caja)
    print("P&L", pl, "| ocultos", ocultos)
    print("OCULTO #3 cruce", cruce, "| hasta sep", hasta_sep, "| sobre la línea", sobre_linea, "| debe", deuda_impuesto, "| cobrado aparte oct-dic", cobrado_aparte, "| por casa", impuesto_por_casa)
    print("MILLAS", millas, "| deducción", deduccion_millas, "| base", base, "| SE", se, "KY", ky, "LOU", lou, "=", impuestos)
    print("LIMPIO", limpio, "| escritorio limpio", limpio_viejo, "| ventaja", ventaja)
    print("HORAS", horas, "| por hora", por_hora, "| limpio", por_hora_limpio, "| escritorio", por_hora_viejo_limpio, "| horas/sem dic", horas_dic)
    print("TASHA sueldo", tasha_sueldo, "| fijo", fijo_tasha, "| por casa", round(por_casa_tasha, 2), "| empate", empate_casas, "| 24 casas", tasha_bien, "| 12 casas", tasha_mal)
