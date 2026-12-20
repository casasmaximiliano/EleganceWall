"""Episodio 3 · POV: You Open a Laundromat With $60,000 — todos los números del guion se calculan acá.
Ciudad: Columbus, Ohio (un lavadero de barrio cerca del campus de Ohio State). No se construye: se COMPRA uno existente con un préstamo SBA 7(a).
Supuestos ilustrativos dentro de rangos publicados (FUENTES al final, con qué dice cada una).
Lo que es de la historia (vueltas por día de cada mes, máquinas rotas, el robo, los personajes, la oferta) está marcado "ilustrativo".
Correr: python3 ep03_numeros.py"""
ahorro = 60_000

# ------------------------------------------------------------------ EL LOCAL QUE COMPRÁS
lavarropas = 30           # ilustrativo: 30 lavarropas frontales de distintos tamaños (Trycents: "8-12 twenty-pound washers" en un plan chico; este es un local mediano)
secarropas = 30           # ilustrativo: 15 secarropas dobles = 30 bocas
edad_maquinas = 14        # ilustrativo. Vida útil de un lavarropas comercial "approximately 10 to 15 years" (Trycents); "about 15 years" (Lowe's)
metros2_pies = 3_000      # ilustrativo: 3.000 sq ft
dias_abierto = 360        # abre 6 a.m.–10 p.m. todos los días menos 5 feriados (ilustrativo)
horas_abierto_sem = 16 * 7  # 112 h por semana con la puerta abierta

# --- precio de venta por vuelta (vend price)
vend_20lb = 3.50          # American Coin-Op 2026 (vía Laundryheap): precio más común de un frontal de 20 lb = $3.50; top-load $3.00
vend_medio = 4.00         # ilustrativo: promedio entre los de 20 lb ($3.50) y los grandes de 40–60 lb
dryer_pct_washer = .50    # CLA: el ingreso de secarropas es "40 a 60 %" del ingreso de lavarropas -> usamos el medio

# --- vueltas por día (turns): una vuelta = un uso de un lavarropas
vueltas_vendedor = 4.5    # lo que dicen los libros del vendedor. Rango publicado: ~3 (regla vieja; estudio ACEEE 2,97) a 5,1 (frontales, American Coin-Op)
vueltas_anio_vend = lavarropas * vueltas_vendedor * dias_abierto       # 48.600 lavados al año
ingreso_lav_vend = vueltas_anio_vend * vend_medio
ingreso_vendedor = round(ingreso_lav_vend * (1 + dryer_pct_washer))    # lavado + secado

# --- agua y cloacas: tarifas comerciales de Columbus (Ohio)
CCF = 748                 # 1 CCF = 100 pies cúbicos = 748 galones
agua_2026 = 3.824         # Columbus, Código 1105: cargo comercial/industrial 2026 = $3.824 por CCF
cloaca_2026 = 6.130       # Columbus: cloaca comercial (no industrial) $6.130 por CCF (planilla de tarifas 2026; citado por comparador). Verificar en el PDF oficial.
aumento_agua, aumento_cloaca = .18, .08   # Columbus: aumentos aprobados desde el 1/1/2026: agua 18 %, cloaca 8 %, pluvial 2 %
agua_2025 = agua_2026 / (1 + aumento_agua); cloaca_2025 = cloaca_2026 / (1 + aumento_cloaca)
galones_vuelta = 20       # ilustrativo: ENERGY STAR frontal promedio 12,5 gal; >5 pies³ 20,5 gal; los de 40–60 lb gastan más
def agua_cloaca(vueltas, tarifa_agua, tarifa_cloaca):
    return vueltas * galones_vuelta / CCF * (tarifa_agua + tarifa_cloaca)
agua_vendedor = round(agua_cloaca(vueltas_anio_vend, agua_2025, cloaca_2025))
agua_mismo_2026 = round(agua_cloaca(vueltas_anio_vend, agua_2026, cloaca_2026))
suba_agua_anual = agua_mismo_2026 - agua_vendedor
suba_agua_pct = round((agua_2026 + cloaca_2026) / (agua_2025 + cloaca_2025) * 100 - 100, 1)   # ~11,8 % del total agua+cloaca
agua_por_vuelta_26 = round(galones_vuelta / CCF * (agua_2026 + cloaca_2026), 2)
aumento_agua_2027 = .18   # ABC6 Columbus: la ciudad planea otro 18 % en agua para 2027

# --- servicios totales: CLA ~21–22 % de la facturación (agua, cloaca, gas, electricidad)
servicios_pct = .21       # CLA: 22,3 % (encuesta 2020); 21 % (encuesta más reciente citada por PlanetLaundry); 20 % mediana 2024
servicios_vendedor = round(ingreso_vendedor * servicios_pct)
gas_luz_vendedor = servicios_vendedor - agua_vendedor
gas_luz_por_vuelta = gas_luz_vendedor / vueltas_anio_vend           # gas de secarropas y calefón + luz, por lavado

# --- alquiler: Columbus, strip center
renta_pie = 18.18         # CoStar (abril 2026): alquiler pedido en strip centers de Columbus $18.18/ft²/año
alquiler_anual = round(metros2_pies * renta_pie); alquiler_mes = round(alquiler_anual / 12)
alquiler_pct = round(alquiler_anual / ingreso_vendedor * 100)    # CLA: promedio 24 % de la facturación; 72 % por debajo de 29 %
contrato_anios = 10       # SBA: el plazo del alquiler (con opciones del inquilino) debe ser >= al plazo del préstamo (10 años sin inmueble)
escalada = .03            # ilustrativo: +3 % por año desde el año 2
alquiler_contrato_total = round(sum(alquiler_anual * (1 + escalada) ** k for k in range(contrato_anios)))

# --- personal: Denise, la encargada que viene con el local
sueldo_hora = 16.78       # BLS OEWS 2025 (vía O*NET 51-6011): mediana nacional de Laundry and Dry-Cleaning Workers $16.78/h
impuesto_empleador = .0765  # IRS: 6,2 % Social Security + 1,45 % Medicare
denise_horas = 40
def costo_personal(horas_sem, semanas=52):
    return horas_sem * sueldo_hora * semanas * (1 + impuesto_empleador)
denise_anual = round(costo_personal(denise_horas)); denise_mes = round(denise_anual / 12)
min_ohio = 11.00          # Ohio: salario mínimo 2026 $11.00 (empleadores con más de $405.000 de facturación); 2027: $11.40

seguro_anual = 4_400      # Wexford (Ohio): BOP de lavadero $2.600–$6.200 por año -> 4.400
seguro_mes = round(seguro_anual / 12)
reparaciones_vendedor = 3_000   # ilustrativo: lo que figura en los libros del vendedor (él mismo arreglaba las máquinas)
otros_anual = 6_000       # ilustrativo: basura, internet, cámaras, contador, insumos de limpieza
otros_mes = otros_anual // 12

# --- el "cash flow" del aviso (SDE: lo que queda antes de la deuda y del sueldo del dueño)
gastos_vendedor = {"Rent": alquiler_anual, "Utilities": servicios_vendedor, "Denise": denise_anual,
                   "Insurance": seguro_anual, "Repairs": reparaciones_vendedor, "Other": otros_anual}
sde_vendedor = ingreso_vendedor - sum(gastos_vendedor.values())
multiplo = 3.5            # BizBuySell (vendidos 2021–2025): múltiplo mediano de ganancias 3,50 (cuartiles 2,72–4,50)
precio = int(round(sde_vendedor * multiplo, -4))   # redondeado a 10.000
assert 3.4 <= precio / sde_vendedor <= 3.6, precio / sde_vendedor

# ------------------------------------------------------------------ EL PRÉSTAMO SBA 7(a)
capital_trabajo = 15_000  # ilustrativo: caja para el primer mes (cambio, insumos)
cierre = 10_000           # ilustrativo: gastos de cierre, abogado, tasación de equipos y comisiones del préstamo
proyecto = precio + capital_trabajo + cierre
aporte_pct = .10          # SBA SOP 50 10 8: cambio total de dueño -> aporte mínimo 10 % del costo total del proyecto
aporte = round(proyecto * aporte_pct)
prestamo = proyecto - aporte
assert prestamo > 350_000  # tramo de préstamos de más de $350.000 -> tope prime + 3 %
prime = .07               # NerdWallet / Bankrate (2026): prime 7 %; tope 7(a) variable para > $350.000 = 10 %
tasa = prime + .03        # ilustrativo que el banco cobre el tope
plazo_meses = 120         # adquisición sin inmueble: 10 años
r = tasa / 12
cuota = round(prestamo * r / (1 - (1 + r) ** -plazo_meses))
deuda_anual = cuota * 12
colchon = ahorro - aporte
intereses_total = int(cuota * plazo_meses - prestamo)
def saldo(meses):
    s = prestamo
    for _ in range(meses):
        s = s * (1 + r) - cuota
    return round(s)
saldo_12 = saldo(12); capital_pagado_1 = int(prestamo - saldo_12); intereses_1 = int(deuda_anual - capital_pagado_1)
lo_que_queda_vend = sde_vendedor - deuda_anual   # lo que le dejaría a un dueño que trabaje gratis, con los números del vendedor

# ------------------------------------------------------------------ TU AÑO (marzo a febrero)
meses = ["Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec", "Jan", "Feb"]
dias = {"Mar": 31, "Apr": 30, "May": 30, "Jun": 30, "Jul": 30, "Aug": 31, "Sep": 30, "Oct": 31, "Nov": 29, "Dec": 30, "Jan": 30, "Feb": 28}   # 5 feriados cerrado
assert sum(dias.values()) == dias_abierto
# vueltas por día por máquina SANA (ilustrativo): el campus se vacía en verano (Ohio State: clases de mayo a agosto son pocas)
vueltas = {"Mar": 4.6, "Apr": 4.5, "May": 4.0, "Jun": 3.7, "Jul": 3.7, "Aug": 4.3, "Sep": 4.8, "Oct": 4.8,
           "Nov": 4.7, "Dec": 4.3, "Jan": 4.8, "Feb": 4.7}
# --- costo oculto #1: las máquinas. Lavarropas fuera de servicio en promedio cada mes (ilustrativo)
rotos = {"Mar": 2, "Apr": 4, "May": 6, "Jun": 7, "Jul": 1, "Aug": 1, "Sep": 1, "Oct": 1, "Nov": 1, "Dec": 1, "Jan": 1, "Feb": 1}
visita_tecnico = 185      # ilustrativo: salida + primera hora. Técnicos de lavadero cobran de sueldo $22–$40/h (ZipRecruiter, avisos); la empresa factura más
visitas = {"Mar": 3, "Apr": 5, "May": 7, "Jun": 6, "Jul": 1, "Aug": 1, "Sep": 1, "Oct": 1, "Nov": 1, "Dec": 1, "Jan": 1, "Feb": 1}
repuestos = {"Mar": 600, "Apr": 1_100, "May": 1_500, "Jun": 1_300, "Jul": 200, "Aug": 200, "Sep": 200, "Oct": 200,
             "Nov": 200, "Dec": 200, "Jan": 200, "Feb": 200}   # ilustrativo: bombas, rulemanes, placas, trabas de puerta
reemplazados = 7          # en junio cambiás los 7 peores por reacondicionados
lavarropas_reacond = 2_300  # 123laundryshop: Speed Queen SC20 de 20 lb reacondicionado, $2.300
instalacion = 350         # ilustrativo: flete, conexión y garantía por máquina
reemplazo = reemplazados * (lavarropas_reacond + instalacion)
mes_reemplazo = "Jun"

# --- costo oculto #2: el robo (agosto, ilustrativo) y el sistema sin monedas
mes_robo = "Aug"
cambio_capacidad = 800    # Alliance Laundry Parts: el Standard MC100 "will hold up to 3,200 quarters ($800 capacity)"
cambio_lista = 4_746      # Alliance Laundry Parts: MC100 precio de lista $4.746 (lo paga el seguro menos la franquicia)
franquicia = 2_500        # ilustrativo: franquicia (deductible) de la póliza
vidrio_camaras = 1_400    # ilustrativo: puerta de vidrio + 2 cámaras nuevas (lo que no cubre la póliza)
dias_cerrado_robo = 1
costo_robo = cambio_capacidad + franquicia + vidrio_camaras   # la plata del cambio no la cubre la póliza (en esta historia)
# después del robo: lectores por app en las 60 máquinas (PayRange BluKey)
blukey = 79.95            # PayRange: BluKey $59.95 + $20 de "service bundle" por equipo = $79.95
maquinas = lavarropas + secarropas
blukey_total = round(maquinas * blukey)
fee_pct, fee_fijo = .0395, .02   # PayRange laundry: 3,95 % + $0.02 por transacción
pct_app = {"Sep": .25, "Oct": .35, "Nov": .40, "Dec": .45, "Jan": .45, "Feb": .50}   # ilustrativo: cuánto se paga por app
tx_por_lavado = 3         # ilustrativo: 1 pago del lavado + ~2 del secado
# --- costo oculto #3: "pasivo". Denise deja las noches en octubre; lanzás lavado por kilo (wash-dry-fold)
mes_wdf = "Oct"
wdf_precio = 2.00         # American Coin-Op (State of the Industry 2025): drop-off $1.00–$3.50/lb, el precio más común $2.00
wdf_lb_dia = {"Oct": 60, "Nov": 100, "Dec": 120, "Jan": 150, "Feb": 170}   # ilustrativo: libras por día
lb_por_hora = 33          # PlanetLaundry: un empleado procesa ~33 libras de wash-dry-fold por hora
wdf_insumos_lb = .12      # ilustrativo: jabón, bolsas, etiquetas por libra
nueva_horas = 28          # ilustrativo: Jordan, part-time de noche, desde octubre (además de las horas de wash-dry-fold)
# horas por semana que trabajás VOS (ilustrativo; American Coin-Op: más de un tercio de los dueños pasa más de 40 h/sem en el local)
horas_tuyas = {"Mar": 45, "Apr": 50, "May": 55, "Jun": 55, "Jul": 40, "Aug": 45, "Sep": 45, "Oct": 55, "Nov": 50, "Dec": 45, "Jan": 45, "Feb": 45}


def mes(m):
    d = dias[m] - (dias_cerrado_robo if m == mes_robo else 0)
    lav = round((lavarropas - rotos[m]) * vueltas[m] * d)
    ing_lav = lav * vend_medio; ing_sec = ing_lav * dryer_pct_washer; autoserv = ing_lav + ing_sec
    agua = agua_cloaca(lav, agua_2026, cloaca_2026); gas_luz = lav * gas_luz_por_vuelta
    rep = visitas[m] * visita_tecnico + repuestos[m] + (reemplazo if m == mes_reemplazo else 0)
    app = pct_app.get(m, 0)
    fees = autoserv * app * fee_pct + lav * tx_por_lavado * app * fee_fijo
    wdf_lb = wdf_lb_dia.get(m, 0) * dias[m]; wdf = wdf_lb * wdf_precio
    wdf_horas = wdf_lb / lb_por_hora
    personal = denise_mes + (wdf_horas * sueldo_hora + (nueva_horas * sueldo_hora * 52 / 12 if m in wdf_lb_dia else 0)) * (1 + impuesto_empleador)
    extra = (costo_robo if m == mes_robo else 0) + (blukey_total if m == "Sep" else 0)
    bruto = autoserv + wdf
    gastos = alquiler_mes + agua + gas_luz + rep + fees + personal + seguro_mes + otros_mes + wdf_lb * wdf_insumos_lb + extra
    ebitda = bruto - gastos
    return dict(lav=lav, bruto=bruto, autoserv=autoserv, wdf=wdf, wdf_lb=wdf_lb, wdf_horas=wdf_horas, agua=agua, gas_luz=gas_luz, rep=rep,
                fees=fees, personal=personal, extra=extra, ebitda=round(ebitda), g=round(ebitda - cuota))


res = {m: mes(m) for m in meses}
ganancia = {m: r["g"] for m, r in res.items()}          # después de la cuota del préstamo
anual = sum(ganancia.values())
sde_tuyo = sum(r["ebitda"] for r in res.values())         # antes de deuda, comparable con el aviso
facturacion = round(sum(r["bruto"] for r in res.values()))
lavados = sum(r["lav"] for r in res.values())
caja = colchon + capital_trabajo; caja_mes = {}   # tu colchón personal + la caja de trabajo del préstamo
for m in meses:
    caja += ganancia[m]; caja_mes[m] = caja
min_caja = min(caja_mes.items(), key=lambda x: x[1]); peor_mes = min(ganancia.items(), key=lambda x: x[1])

# --- LEVEL 2: el primer mes
dia1_lavados = 118        # ilustrativo: lavados del primer día (sábado)
mama_6_maquinas = round(6 * vend_medio * (1 + dryer_pct_washer))   # la mamá con 5 canastos: 6 lavarropas -> $36 (ilustrativo)
dia1_ingreso = round(dia1_lavados * vend_medio * (1 + dryer_pct_washer))
costo_dia = round((alquiler_mes + denise_mes + seguro_mes + otros_mes + cuota) / 30)   # fijos + cuota por día (sin servicios)
por_lavado_bruto = vend_medio * (1 + dryer_pct_washer)                                 # $6.00 por cliente que lava y seca
por_lavado_servicios = round(agua_por_vuelta_26 + gas_luz_por_vuelta, 2)
por_lavado_neto = round(por_lavado_bruto - por_lavado_servicios, 2)
equilibrio_lavados_dia = round((alquiler_mes + denise_mes + seguro_mes + otros_mes + cuota) / por_lavado_neto / 30)
equilibrio_vueltas = round(equilibrio_lavados_dia / lavarropas, 1)

# --- #1 las máquinas
rep_ene_jun = sum(visitas[m] * visita_tecnico + repuestos[m] for m in ["Mar", "Apr", "May", "Jun"])
visitas_4m = sum(visitas[m] for m in ["Mar", "Apr", "May", "Jun"])
lavados_perdidos = round(sum(rotos[m] * vueltas[m] * dias[m] for m in meses))
ingreso_perdido = round(lavados_perdidos * por_lavado_bruto)
maquinas_total = rep_ene_jun + reemplazo
reemplazo_todos_nuevo = None   # no se dice en el guion (precios de nuevos muy dispersos entre fuentes)
repar_anual = round(sum(r["rep"] for r in res.values()))
repar_vs_libros = repar_anual - reparaciones_vendedor

# --- #2 el robo y la app
fees_anual = round(sum(r["fees"] for r in res.values()))
fee_por_6 = round(por_lavado_bruto * fee_pct + tx_por_lavado * fee_fijo, 2)          # lo que se lleva la app de un cliente de $6
robo_total = costo_robo + blukey_total

# --- #3 pasivo
wdf_ingreso = round(sum(r["wdf"] for r in res.values()))
wdf_lb_total = sum(r["wdf_lb"] for r in res.values())
wdf_horas_total = round(sum(r["wdf_horas"] for r in res.values()))
wdf_mano_obra = round(wdf_horas_total * sueldo_hora * (1 + impuesto_empleador))
wdf_insumos = round(wdf_lb_total * wdf_insumos_lb)
wdf_margen_lb = round(wdf_precio - sueldo_hora * (1 + impuesto_empleador) / lb_por_hora - wdf_insumos_lb, 2)
nueva_anual = round(nueva_horas * sueldo_hora * 52 / 12 * 5 * (1 + impuesto_empleador))
horas_prom = round(sum(horas_tuyas.values()) / 12)
horas_anio = round(sum(horas_tuyas[m] * dias[m] / 7 for m in meses))
horas_cubiertas = horas_abierto_sem - denise_horas   # horas con la puerta abierta que nadie cubría (antes de Jordan)
feb_wdf = round(res["Feb"]["wdf"])

# --- THE MATH (septiembre): siete meses antes de la deuda vs lo que prometía el aviso
ebitda_mar_sep = sum(res[m]["ebitda"] for m in meses[:7])
sde_aviso_7m = round(sde_vendedor * 7 / 12)

# --- LA OFERTA (febrero)
oferta = 450_000          # ilustrativo: un operador con 5 locales; múltiplo implícito sobre tu SDE de ritmo (feb x 12)
sde_ritmo = res["Feb"]["ebitda"] * 12
multiplo_oferta = round(oferta / sde_ritmo, 2)
saldo_feb = saldo(12)
neto_venta = oferta - saldo_feb - round(oferta * .06)   # ilustrativo: 6 % de comisión de broker y abogados
corredor = round(oferta * .06)
caja_si_vendes = caja_mes["Feb"] + neto_venta
vs_ahorro = caja_si_vendes - ahorro
por_hora = anual / horas_anio
por_hora_con_capital = (anual + capital_pagado_1) / horas_anio   # contando el capital del préstamo que ya pagaste
alquiler_restante = round(sum(alquiler_anual * (1 + escalada) ** k for k in range(1, contrato_anios)))
agua_2027_extra = round(sum(r["agua"] for r in res.values()) * (agua_2026 * aumento_agua_2027) / (agua_2026 + cloaca_2026))

# --- P&L del año y chequeo de que cierra
pl = {"Self-service sales": round(sum(r["autoserv"] for r in res.values())), "Wash-dry-fold": wdf_ingreso,
      "Rent": -alquiler_mes * 12, "Water & sewer": -round(sum(r["agua"] for r in res.values())),
      "Gas & electric": -round(sum(r["gas_luz"] for r in res.values())), "Staff (incl. payroll tax)": -round(sum(r["personal"] for r in res.values())),
      "Repairs & replacements": -repar_anual, "Break-in": -costo_robo, "App readers": -blukey_total, "App fees": -fees_anual,
      "Insurance": -seguro_mes * 12, "Other & WDF supplies": -(otros_mes * 12 + wdf_insumos), "SBA loan payments": -deuda_anual}
assert abs(sum(pl.values()) - anual) <= 15, (sum(pl.values()), anual)
app_total = blukey_total + fees_anual
assert intereses_total > precio / 2   # "more than half of what you paid for the store"
assert vs_ahorro == caja_si_vendes - ahorro and horas_cubiertas == 72
servicios_tuyos = -(pl["Water & sewer"] + pl["Gas & electric"])
servicios_pct_tuyo = round(servicios_tuyos / facturacion * 100)
agua_tuya = -pl["Water & sewer"]

if __name__ == "__main__":
    print("LOCAL", lavarropas, "lavarropas", secarropas, "secarropas", edad_maquinas, "años |", metros2_pies, "ft²")
    print("VENDEDOR: ingreso", ingreso_vendedor, "| gastos", gastos_vendedor, "| SDE", sde_vendedor, "| precio", precio, f"({precio / sde_vendedor:.2f}x)")
    print("  agua+cloaca", agua_vendedor, "-> a tarifas 2026", agua_mismo_2026, "(+", suba_agua_anual, ",", suba_agua_pct, "%) | agua/lavado 2026", agua_por_vuelta_26,
          "| gas+luz", gas_luz_vendedor, "| alquiler", alquiler_anual, f"({alquiler_pct}%)", alquiler_mes, "/mes | contrato 10 años", alquiler_contrato_total)
    print("PRÉSTAMO: proyecto", proyecto, "aporte", aporte, "préstamo", prestamo, "tasa", tasa, "cuota", cuota, "/mes =", deuda_anual, "/año | colchón", colchon,
          "| intereses 10 años", intereses_total, "| saldo a 12 meses", saldo_12, "intereses año 1", intereses_1, "| SDE - deuda", lo_que_queda_vend)
    print("Denise", denise_mes, "/mes", denise_anual, "/año | seguro", seguro_mes, "| otros", otros_mes)
    print("POR CLIENTE: $", por_lavado_bruto, "- servicios", por_lavado_servicios, "=", por_lavado_neto, "| costo fijo+cuota por día", costo_dia,
          "| equilibrio", equilibrio_lavados_dia, "lavados/día =", equilibrio_vueltas, "vueltas | día 1:", dia1_lavados, "lavados =", dia1_ingreso)
    for m in meses:
        r = res[m]; print(f"{m} vueltas {vueltas[m]} rotos {rotos[m]:>2} lavados {r['lav']:>5} bruto {r['bruto']:>8.0f} rep {r['rep']:>6.0f} fees {r['fees']:>5.0f} "
                          f"wdf {r['wdf']:>6.0f} personal {r['personal']:>6.0f} ebitda {r['ebitda']:>6} g {ganancia[m]:>6} caja {caja_mes[m]:>6}")
    print("AÑO: facturación", facturacion, "lavados", lavados, "SDE tuyo", sde_tuyo, "vs vendedor", sde_vendedor, "| ganancia después de deuda", anual,
          "| caja mínima", min_caja, "| peor mes", peor_mes)
    print("#1 máquinas: técnico+repuestos mar-jun", rep_ene_jun, "visitas", visitas_4m, "| reemplazo", reemplazo, "| total", maquinas_total,
          "| lavados perdidos", lavados_perdidos, "=", ingreso_perdido, "| reparaciones año", repar_anual, "vs libros", reparaciones_vendedor, "(+", repar_vs_libros, ")")
    print("#2 robo:", costo_robo, "| BluKey", blukey_total, "| total", robo_total, "| fees app año", fees_anual, "| fee por cliente $6:", fee_por_6)
    print("#3 wash-dry-fold: ingreso", wdf_ingreso, "libras", wdf_lb_total, "horas", wdf_horas_total, "mano de obra", wdf_mano_obra, "insumos", wdf_insumos,
          "margen/lb", wdf_margen_lb, "| Jordan", nueva_anual, "| feb wdf", feb_wdf, "| tus horas prom", horas_prom, "año", horas_anio, "| horas sin cubrir", horas_cubiertas)
    print("MATH: mar-sep antes de deuda", ebitda_mar_sep, "vs aviso 7 meses", sde_aviso_7m)
    print("OFERTA", oferta, "| SDE ritmo", sde_ritmo, "x", multiplo_oferta, "| saldo", saldo_feb, "corredor", corredor, "neto", neto_venta,
          "| caja si vendés", caja_si_vendes, "vs ahorro", vs_ahorro, "| alquiler que queda (9 años)", alquiler_restante, "| agua 2027 +", agua_2027_extra)
    print("P&L", pl, "suma", sum(pl.values()), "| servicios", servicios_tuyos, f"({servicios_pct_tuyo}%)", "| tu sueldo por hora", round(por_hora, 2), "con capital", round(por_hora_con_capital, 2), "| capital pagado", capital_pagado_1, "| app total", app_total, "vs Denise", sueldo_hora)

FUENTES = [
    "Laundromat sale multiples (sold 2021–2025: median earnings multiple 3.50, quartiles 2.72–4.50): https://www.bizbuysell.com/learning-center/valuation-benchmarks/laundromats-coin-laundry/",
    "Typical sales at 3–5x net cash flow (before debt service and owner's salary): https://soferadvisors.com/insights/blog/how-to-value-a-laundromat-cash-flow-and-equipment",
    "Columbus OH laundromat listings (e.g. $499,000 asking, $129,620 cash flow): https://www.bizquest.com/coin-laundry-and-laundromat-businesses-for-sale-in-columbus-oh",
    "SBA 7(a): lease term should equal or exceed the loan term: https://www.sba.gov/sites/default/files/2023-12/SBA%20Procedural%20Notice%205000-852522.pdf",
    "SBA lease requirements for acquisitions (broker summary): https://www.bizbuysell.com/learning-center/article/sba-loan-lease-requirements/",
    "SBA SOP 50 10 8: 10% minimum equity injection for complete changes of ownership: https://www.liveoak.bank/blog/navigating-the-sbas-new-sop-50-10-8",
    "SBA 7(a) maximum variable rates (prime 7%; loans over $350,000: 10%): https://www.nerdwallet.com/business/loans/learn/sba-loan-rates",
    "SBA 7(a) max spread prime + 3% for loans over $350,000: https://www.bankrate.com/loans/small-business/sba-loan-rates/",
    "Vend price: 20 lb front-loader most common $3.50, top-load $3.00 (2026 American Coin-Op survey): https://www.laundryheap.com/blog/how-much-does-it-cost-to-wash-clothes-at-a-laundromat/",
    "Turns per day: top-load 3.8, front-load 5.1 (American Coin-Op survey): https://americancoinop.com/node/132609",
    "Turns per day ~2.97 metered across 77 washers (ACEEE 2006): https://aceee.org/files/proceedings/2006/data/papers/SS06_Panel9_Paper29.pdf",
    "Dryer income 40–60% of washer income (CLA): https://laundryassociation.org/for-investors/industry-overview/",
    "Utilities ~21% of revenue, rent average 24%, labor 22% for stores with employees (CLA survey, PlanetLaundry): https://planetlaundry.com/?p=14223",
    "Utilities 22.3% of gross revenue (CLA survey 2020): https://planetlaundry.com/?p=10459",
    "Water & sewer typically a laundry's largest utility cost: https://americancoinop.com/node/124393",
    "Columbus 2026 increases: water 18%, sewer 8%, stormwater 2% (effective Jan 1): https://www.columbus.gov/Services/Columbus-Water-Power/Find-Utility-Rates-Fees-and-Connection-Charges/2026-Rates",
    "Columbus Code ch. 1105: commercial/industrial water commodity charge 2026 $3.824 per CCF: https://library.municode.com/oh/columbus/codes/code_of_ordinances?nodeId=TIT11WASEELCO_CH1105WARACH",
    "Columbus water & sewer rate chart 2026 (sewer commodity per CCF): https://www.columbus.gov/files/sharedassets/city/v/7/services/public-utilities/water-rate-chart.pdf",
    "Columbus planned 18% water increase in 2027: https://abc6onyourside.com/newsletter-daily/columbus-data-centers-could-pay-more-under-proposed-rate-hike-for-high-usage-customers",
    "Front-load washers avg 12.5 gal/load; >5 cu ft 20.5 gal: https://prudentreviews.com/how-much-water-does-a-washing-machine-use/",
    "Columbus strip center asking rent $18.18/sq ft (CoStar, April 2026): https://www.costar.com/article/1281069645/columbus-retail-rents-surge-amid-tight-supply-steady-demand",
    "Commercial washer lifespan ~10–15 years: https://www.trycents.com/our-2-cents/commercial-laundry-machine-lifespan",
    "Commercial washer lifespan ~15 years, 20+ with maintenance: https://lowes.com/n/buying-guide/commercial-washer-dryer-right-your-home",
    "Refurbished Speed Queen SC20 20 lb front-load washer $2,300: https://www.123laundryshop.com/20lb-washing-machine-by-speedqueen-sc20md20u6000",
    "Commercial laundry technician pay ~$22.86/h average (ZipRecruiter) and $28–$40/h postings: https://www.ziprecruiter.com/Jobs/Commercial-Laundry",
    "Laundry & dry-cleaning workers median $16.78/h (BLS OEWS 2025 via O*NET): https://www.onetonline.org/link/localwages/51-6011.00",
    "Employer payroll tax 6.2% Social Security + 1.45% Medicare: https://www.irs.gov/taxtopics/tc751",
    "Ohio minimum wage 2026 $11.00 ($405,000 gross receipts threshold): https://spectrumlocalnews.com/columbus/news/2026/01/03/ohio-s-minimum-wage-increases-2026",
    "Laundromat insurance in Ohio, BOP $2,600–$6,200/yr: https://www.wexfordins.com/post/how-much-does-laundromat-business-insurance-cost-in-ohio",
    "Standard MC100 change machine list $4,746; holds 3,200 quarters ($800): https://parts.alliancelaundry.com/ag-423232-coin-changer-equipment.html",
    "Colorado laundromat hit repeatedly in 10 months, $18,000 in damages, coin machines ~$7,000 each: https://www.cbsnews.com/colorado/news/targeted-thefts-jefferson-county-laundromat-total-18000-damages",
    "Chicago police warning on thieves targeting laundromat coin machines: https://abc7chicago.com/post/chicago-crime-thieves-targeting-laundromats-leave-thousands-dollars-worth-damage-logan-square-humboldt-park/18333489/",
    "PayRange BluKey $59.95 + $20 service bundle per device: https://payrange.com/inbound-calls",
    "PayRange laundry transaction rate 3.95% + $0.02: https://payrange.com/payrange-pricing-plans/",
    "Wash-dry-fold $1.00–$3.50/lb, most common $2.00 (American Coin-Op State of the Industry): https://americancoinop.com/node/132601",
    "Wash-dry-fold productivity ~33 lb per employee-hour: https://planetlaundry.com/?p=2453",
    "Owner hours: more than a third of owners spend 40+ h/week at the store (American Coin-Op reader poll): https://americancoinop.com/node/64837",
    "Owner hours: majority spend 20+ h/week (American Coin-Op reader poll): https://americancoinop.com/node/68155",
    "Water bills as the standard check of a seller's revenue in laundromat due diligence: https://www.trycents.com/our-2-cents/the-definitive-guide-on-laundromat-due-diligence",
]
