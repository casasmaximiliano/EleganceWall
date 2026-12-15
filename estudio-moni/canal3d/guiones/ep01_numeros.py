"""Episodio 1 · POV: You Open an Ice Cream Shop With $60,000 — todos los números del guion (v2) se calculan acá.
Supuestos ilustrativos dentro de rangos publicados (FUENTES al final). Correr: python3 ep01_numeros.py"""
ahorro = 60_000
apertura = {"Used 12-flavor dipping cabinet": 4_500, "Build-out & plumbing": 18_000, "Lease deposit + first month": 7_500,
            "POS & card reader": 1_500, "Permits & licenses": 2_000, "Small equipment": 3_000, "First inventory": 4_000, "Furniture & sign": 5_000}
gasto_apertura = sum(apertura.values()); reserva = ahorro - gasto_apertura
vitrina_nueva = 8_500                                 # "new, it would cost almost twice that"
ahorro_vitrina = vitrina_nueva - apertura["Used 12-flavor dipping cabinet"]
alquiler, deposito_meses, contrato_anios = 2_500, 2, 5  # depósito = 2 meses + primer mes = 7.500
assert apertura["Lease deposit + first month"] == alquiler * (deposito_meses + 1)

# --- precio y costo por cono ---
precio = 5.00
costo_bola = 0.90                                     # COGS por porción 0,55–1,20 (fuentes)
aumento_proveedor = .08                               # el proveedor sube 8 % desde septiembre
costo_bola_nuevo = round(costo_bola * (1 + aumento_proveedor), 2)   # 0,97: sigue dentro del rango publicado
mes_aumento = "Sep"
pct_tarjeta, tasa, fijo_tx = .80, .026, .10           # Square en persona 2,6 % + 10 ¢
fee_cono = round(precio * tasa + fijo_tx, 2)          # por cono cobrado con tarjeta

# --- costos fijos ---
staff_hora = 15.0                                     # BLS: mediana de mostrador 14,20 (2023) / 15,24 (2025)
fijos = {"Rent": alquiler, "Staff (2 employees)": 6_000, "Electricity (freezers)": 900, "Insurance & other": 600}
fijo_mes = sum(fijos.values())
horas_staff_mes = fijos["Staff (2 employees)"] / staff_hora          # 400 h/mes entre dos personas
# refuerzo de verano: una tercera persona 20 h/semana en julio y agosto
extra_horas_sem = 20
extra_staff_mes = round(extra_horas_sem * staff_hora * 52 / 12)       # 1.300
meses_extra = ["Jul", "Aug"]

# --- ventas de conos (bolas) por mes; la competencia de yogur helado se lleva una parte en otoño ---
ventas_base = {"May": 18_000, "Jun": 26_000, "Jul": 30_000, "Aug": 28_000, "Sep": 19_000, "Oct": 14_000, "Nov": 11_000,
               "Dec": 9_600, "Jan": 9_000, "Feb": 9_500, "Mar": 13_000, "Apr": 17_000}
competidor = {"Sep": 1_500, "Oct": 1_500, "Nov": 1_000}              # abre en septiembre, cierra en enero
ventas = {m: v - competidor.get(m, 0) for m, v in ventas_base.items()}
perdida_competidor = sum(competidor.values())

# --- línea de tortas heladas para las fiestas (diciembre) ---
precio_torta, costo_torta = 40, 12                    # 8": $42,90 de lista en una heladería real; costo ~30 %
tortas = {"Dec": 70}

# --- imprevistos (eventos) ---
inspeccion_reinsp = 150                               # tasa de re-inspección del condado
compresor = 3_200                                     # se quema el compresor de la vitrina usada en la ola de calor
imprevistos = {"Jul": inspeccion_reinsp, "Aug": compresor}

# --- datos narrativos (no son plata, pero salen en pantalla o en la voz) ---
N = dict(dia_apertura_grados=61, dia_apertura_conos=38, ola_calor_grados=98, hora_compresor="3 p.m.",
         finde_normal_conos=300, finde_lluvia_conos=70, dias_lluvia=2, sabores=12, cuadras_playa=2, cuadras_competidor=3,
         anios_ahorro=6, pct_tarjeta=80, abril_grados=55, edad_dani=19, veranos_dani=2, hora_inspeccion="11 a.m.",
         dias_reinspeccion=10, clientes_en_fila_compresor=20, sabor_oferta="pistachio")
venta_dia_apertura = N["dia_apertura_conos"] * precio                 # 190
fijo_dia = round(fijo_mes / 30)                                       # 333
lluvia_conos_perdidos = N["dias_lluvia"] * (N["finde_normal_conos"] - N["finde_lluvia_conos"])
lluvia_ventas_perdidas = lluvia_conos_perdidos * precio
junio_sin_lluvia = ventas["Jun"] + lluvia_ventas_perdidas            # junio real ya incluye la lluvia

horas_dueno_semana = 60
def cbola(m): return costo_bola_nuevo if list(ventas).index(m) >= list(ventas).index(mes_aumento) else costo_bola
def mes(m):
    v = ventas[m]; conos = v / precio
    comida = conos * cbola(m)
    n_t = tortas.get(m, 0); v_t = n_t * precio_torta
    tarjeta = conos * pct_tarjeta * fee_cono + n_t * pct_tarjeta * round(precio_torta * tasa + fijo_tx, 2)
    staff_extra = extra_staff_mes if m in meses_extra else 0
    g = v + v_t - comida - n_t * costo_torta - tarjeta - fijo_mes - staff_extra - imprevistos.get(m, 0)
    return g, conos, tarjeta, v + v_t
res = {m: mes(m) for m in ventas}
ganancia = {m: round(r[0]) for m, r in res.items()}
anual = sum(ganancia.values()); tarjeta_anual = round(sum(r[2] for r in res.values()))
facturacion = round(sum(r[3] for r in res.values())); conos_anual = round(sum(r[1] for r in res.values()))
ventas_torta = sum(n * precio_torta for n in tortas.values())
ganancia_torta = round(sum(n * (precio_torta - costo_torta - pct_tarjeta * round(precio_torta * tasa + fijo_tx, 2)) for n in tortas.values()))
comida_anual = round(sum(r[1] * cbola(m) for m, r in res.items()) + sum(n * costo_torta for n in tortas.values()))
costo_aumento = round(sum(res[m][1] * (costo_bola_nuevo - costo_bola) for m in ventas if cbola(m) == costo_bola_nuevo))
margen_competidor = round(sum(competidor[m] / precio * (precio - cbola(m) - pct_tarjeta * fee_cono) for m in competidor))
caja = reserva; min_caja = (caja, "open"); acum = -gasto_apertura; recupera = None; caja_mes = {}
for m in ventas:
    caja += ganancia[m]; acum += ganancia[m]; caja_mes[m] = caja
    if caja < min_caja[0]: min_caja = (caja, m)
    if recupera is None and acum >= 0: recupera = m
dic_sin_tortas = ganancia["Dec"] - ganancia_torta
caida_mejor_peor = round((min(ventas.values()) / max(ventas.values()) - 1) * 100)   # −70 %
pico_caja = max(caja_mes.items(), key=lambda x: x[1])
invierno = ["Nov", "Dec", "Jan", "Feb"]
perdida_invierno = sum(ganancia[m] for m in invierno)
luz_invierno = fijos["Electricity (freezers)"] * len(invierno)
alquiler_invierno = alquiler * len(invierno)
fee_pct = round(fee_cono / precio * 100, 1)
tarjeta_meses_alquiler = round(tarjeta_anual / alquiler, 1)
margen_cono = round(precio - costo_bola - pct_tarjeta * fee_cono, 2)
conos_dia_equilibrio = round(fijo_mes / margen_cono / 30)
# la oferta de marzo
oferta = 40_000
caja_si_vendes = caja_mes["Feb"] + oferta            # vendés a principios de marzo: te vas con esto
caja_fin_anio = caja_mes["Apr"]                      # no vendés: esto tenés en efectivo + el local
resultado_vs_inversion = anual - gasto_apertura
staff_anual = fijos["Staff (2 employees)"] * 12 + extra_staff_mes * len(meses_extra)
por_hora = anual / (horas_dueno_semana * 52)
if __name__ == "__main__":
    print("apertura", gasto_apertura, "reserva", reserva, "| vitrina nueva", vitrina_nueva, "ahorro", ahorro_vitrina)
    print("fee por cono", fee_cono, "(", fee_pct, "% ) | margen por cono", margen_cono, "| costo bola", costo_bola, "->", costo_bola_nuevo)
    print("día de apertura", N["dia_apertura_conos"], "conos =", venta_dia_apertura, "vs fijos por día", fijo_dia, "| mejor vs peor mes", caida_mejor_peor, "%")
    print("fijos/mes", fijo_mes, "conos/día para cubrir", conos_dia_equilibrio, "| horas staff/mes", horas_staff_mes, "| refuerzo verano/mes", extra_staff_mes)
    print("lluvia: conos perdidos", lluvia_conos_perdidos, "ventas perdidas", lluvia_ventas_perdidas, "junio sin lluvia", junio_sin_lluvia)
    for m in ventas: print(f"{m} ventas {ventas[m]:>6} conos/día {res[m][1]/30:>5.0f} facturación {res[m][3]:>7.0f} ganancia {ganancia[m]:>7} caja {caja_mes[m]:>7}")
    print("facturación", facturacion, "conos", conos_anual, "tarjeta año", tarjeta_anual, f"({tarjeta_meses_alquiler} meses de alquiler)", "ganancia año", anual)
    print("staff año", staff_anual, "comida año", comida_anual, "alquiler año", alquiler * 12, "luz año", fijos["Electricity (freezers)"] * 12, "seguro/otros año", fijos["Insurance & other"] * 12)
    print("aumento proveedor cuesta", costo_aumento, "| competidor: ventas", perdida_competidor, "margen perdido", margen_competidor)
    print("tortas: ventas", ventas_torta, "ganancia", ganancia_torta, "dic sin tortas", dic_sin_tortas, "| pico de caja", pico_caja, "| imprevistos", sum(imprevistos.values()))
    print("invierno nov–feb", perdida_invierno, "luz invierno", luz_invierno, "alquiler invierno", alquiler_invierno, "| peor caja", min_caja, "| recupera inversión en", recupera)
    print("oferta", oferta, "caja si vendés en marzo", caja_si_vendes, "vs ahorro", ahorro, "| caja fin de año", caja_fin_anio, "| resultado vs inversión", resultado_vs_inversion)
    print("tu sueldo por hora", round(por_hora, 2), "vs empleado", staff_hora)
FUENTES = ["Startup costs: https://www.restroworks.com/blog/how-much-does-it-cost-to-open-an-ice-cream-shop/",
           "Startup costs: https://upmetrics.co/startup-costs/ice-cream-shop",
           "Monthly revenue & winter drop: https://pos.toasttab.com/blog/on-the-line/ice-cream-shop-revenue",
           "Margins & cost per scoop: https://www.restroworks.com/blog/ice-cream-margins/",
           "Food cost %: https://dojobusiness.com/blogs/news/ice-cream-shop-food-cost",
           "Card fees (Square in-person 2.6% + 10¢): https://fitsmallbusiness.com/credit-card-processing-fees-2/",
           "Business survival (BLS): https://www.bls.gov/opub/ted/2024/34-7-percent-of-business-establishments-born-in-2013-were-still-operating-in-2023.htm",
           "Counter staff wages (BLS OEWS 35-3023, median $14.20/h May 2023): https://www.bls.gov/oes/2023/may/oes353023.htm",
           "Food & beverage serving workers (BLS OOH, median $15.24/h May 2025): https://www.bls.gov/ooh/food-preparation-and-serving/food-and-beverage-serving-and-related-workers.htm",
           "Health re-inspection fee ($150, county example): https://www.clackamas.us/publichealth/ehfees",
           "Health re-inspection fee ($150, county example): https://www.fortbendcountytx.gov/government/departments/health-and-human-services/environmental-health/permitting/permit-fees",
           "Wholesale ice cream prices (PPI, ice cream & frozen desserts): https://fred.stlouisfed.org/series/WPU0234",
           "Ice cream cake prices (8-inch $42.90 stock / $48.05 custom at an independent shop): https://herrells.com/cakes-parties/ice-cream-cakes"]
