"""Episodio 5 · POV: Your Boss Gave Your Job to His Son — todos los números del guion se calculan acá.
Ciudad: Pittsburgh, Pennsylvania. Una cafetería de barrio de 900 pies² en un ex local de reparación de teléfonos, enfrente de la de tu ex jefe.
Capital: $30,000 de ahorros + $50,000 de un microcrédito SBA. Año 1: mayo a abril.
Lo que es de la historia (personajes, clientes por día, la avería, la guerra de precios, las ofertas) está marcado "ilustrativo".
Los montos con fuente tienen la referencia al lado; los enlaces están en ep05_meta.md.
Correr: python3 ep05_numeros.py"""

# ------------------------------------------------------------------ TU VIEJO TRABAJO
sueldo_viejo_hora = 17          # ilustrativo: encargada/o (BLS may-2025, mostrador Pittsburgh: mediana $13.58; Indeed Flex barista $13-18)
oferta_para_entrenar = 15       # ilustrativo: lo que te ofrece Russ para entrenar a Corey
horas_viejas = 45
anios_con_russ = 6              # ilustrativo
pedidos_russ_contigo, pedidos_russ_corey = 190, 110     # ilustrativo
sueldo_viejo_anio = sueldo_viejo_hora * horas_viejas * 52

# ------------------------------------------------------------------ CAPITAL
ahorros = 30_000                # ilustrativo
prestamo = 50_000               # SBA microloan: hasta $50,000
tasa, plazo = .11, 72           # SBA: en general 8-13 %; plazo máximo 6-7 años
capital = ahorros + prestamo

# ------------------------------------------------------------------ LA SERVILLETA (lo que creías que costaba)
renta_mes = 2_000               # ilustrativo, ~$26.67/ft²/año en 900 ft²: avisos de Pittsburgh piden $17-$30/ft²
pies2 = 900
renta_pie = round(renta_mes * 12 / pies2, 2)
assert 17 <= renta_pie <= 30
maquina = 9_000                 # La Marzocco de 2 grupos usada: $8,000-16,000; nueva desde $11,380
molinos = 2 * 2_100             # Mazzer Super Jolly V Pro $2,095; Mahlkönig E65S $2,199
servilleta = {"First month + deposit": 2 * renta_mes, "Used espresso machine": maquina, "Two grinders": molinos,
              "Fridges, ice machine, brewer": 8_000, "Counter, furniture, paint": 8_800, "Sign": 1_600,
              "Register and card reader": 900, "First stock": 2_500, "LLC, licenses, insurance": 1_000}
servilleta_total = sum(servilleta.values())
assert servilleta_total == 40_000
colchon_sonado = capital - servilleta_total

# ------------------------------------------------------------------ COSTO OCULTO #1: LA PILETA (cambio de uso)
plomeria_electricidad = 14_500  # ilustrativo
trampa_grasa = 3_500            # interceptor bajo mesada: $950-$4,500 ($3,000-$7,000 automáticos)
planos = 2_500                  # ilustrativo
permisos = 1_400                # ilustrativo (PLI 2026: $7 por cada $1,000 de obra; más zonificación, ocupación y salud)
meses_sin_vender = 3            # febrero, marzo, abril. ACHD: la revisión de planos tarda al menos 6-8 semanas
renta_extra = (meses_sin_vender - 1) * renta_mes        # el primer mes ya estaba en la servilleta
pileta = {"Plumbing and electrical": plomeria_electricidad, "Grease trap": trampa_grasa, "Drawings": planos,
          "Permits and fees": permisos, "Two extra months of rent": renta_extra}
oculto1 = sum(pileta.values())
apertura_total = servilleta_total + oculto1
colchon = capital - apertura_total
assert apertura_total + colchon == capital and colchon > 10_000

# ------------------------------------------------------------------ CADA PEDIDO
ticket = 7.00                   # ilustrativo (Joe Coffee: promedio en independientes $8.47; Toast: café de filtro $3.65)
insumos_pct = .30               # 25-35 % citado para cafeterías
insumos = round(ticket * insumos_pct, 2)
pct_tarjeta = .85               # ilustrativo
fee_pct, fee_fijo = .026, .15   # Square, presencial, plan gratis: 2.6 % + 15¢
fee_tarjeta = round(ticket * fee_pct + fee_fijo, 2)
neto_pedido = ticket - insumos - pct_tarjeta * fee_tarjeta
# el latte
precio_latte = 5.25             # ilustrativo (Toast: capuchino promedio $4.94)
cafe_lb = 12.0                  # ilustrativo, tostador mayorista (BLS nov-2026, café molido de supermercado: $9.33/lb)
leche_gal = 4.19                # BLS nov-2026: leche entera $4.187 por galón
cafe_latte = 18 / 453.6 * cafe_lb
leche_latte = 10 / 128 * leche_gal
vaso = .25                      # ilustrativo
costo_latte = round(cafe_latte + leche_latte + vaso, 2)

# ------------------------------------------------------------------ COSTOS FIJOS DEL MES
hora_equipo = 14                # ilustrativo, sobre la mediana BLS de Pittsburgh ($13.58). Mínimo de PA: $7.25
horas_equipo = 60               # June + un part-time, por semana
carga = 1.10                    # FICA 7.65 % (IRS) + desempleo y workers' comp (obligatorio en PA)
def nomina(h): return round(h * hora_equipo * 52 / 12 * carga)
equipo_mes = nomina(horas_equipo)
r = tasa / 12
cuota = round(prestamo * r / (1 - (1 + r) ** -plazo))
fijos = {"Rent": renta_mes, "Staff": equipo_mes, "Loan payment": cuota, "Utilities": 750, "Insurance": 200,
         "Software, internet, music": 200, "Supplies and upkeep": 450, "Ads": 150}
fijos_mes = sum(fijos.values())
fijos_dia = round(fijos_mes / 30)
equilibrio = int(-(-fijos_mes / 30 // neto_pedido))      # pedidos por día para empatar

# ------------------------------------------------------------------ EL AÑO (mayo a abril), clientes ilustrativos
meses = ["May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec", "Jan", "Feb", "Mar", "Apr"]
por_dia = dict(zip(meses, [55, 70, 74, 62, 84, 98, 96, 102, 66, 72, 94, 108]))
# costo oculto #2: la máquina (agosto)
repuestos, horas_tecnico, tarifa_tecnico = 840, 6, 135   # repuestos ilustrativos; técnico $100-150/h, un taller publica $135
reparacion = repuestos + horas_tecnico * tarifa_tecnico
assert reparacion == 1_650
pedidos_mes = {m: por_dia[m] * 30 for m in meses}
res, caja = {}, colchon
for m in meses:
    g = round(pedidos_mes[m] * neto_pedido - fijos_mes - (reparacion if m == "Aug" else 0))
    caja += g
    res[m] = dict(dia=por_dia[m], g=g, caja=caja)
    assert caja > 0, m
ganancia = {m: res[m]["g"] for m in meses}
anual = sum(ganancia.values())
pedidos = sum(pedidos_mes.values())
ventas = round(pedidos * ticket)
insumos_anio = round(pedidos * insumos)
tarjetas_anio = ventas - insumos_anio - 12 * fijos_mes - reparacion - anual      # cierra el redondeo mes a mes
assert abs(tarjetas_anio - round(pedidos * pct_tarjeta * fee_tarjeta)) <= 12
pl = {"Sales": ventas, "Ingredients": -insumos_anio, "Card fees": -tarjetas_anio}
pl.update({k: -12 * v for k, v in fijos.items()})
pl["The dead machine"] = -reparacion
assert sum(pl.values()) == anual, (sum(pl.values()), anual)
caja_fin = colchon + anual
assert caja_fin == res["Apr"]["caja"]
pedidos_dia_prom = round(pedidos / 360)

# ------------------------------------------------------------------ COSTO OCULTO #3: EL IMPUESTO QUE NADIE TE RETUVO
saldo = prestamo
for _ in range(12): saldo = saldo * (1 + r) - cuota
saldo = round(saldo)
capital_pagado = prestamo - saldo                        # no se deduce: pagás impuesto sobre plata que ya le diste al banco
# depreciación lineal (ilustrativo: el contador NO usa bonus/Section 179)
equipos_7 = maquina + molinos + servilleta["Fridges, ice machine, brewer"] + servilleta["Counter, furniture, paint"] + servilleta["Register and card reader"]
obra_15 = plomeria_electricidad + trampa_grasa + planos + permisos + servilleta["Sign"]
arranque = meses_sin_vender * renta_mes + servilleta["LLC, licenses, insurance"]
deducciones = round(equipos_7 / 7 + obra_15 / 15 + 5_000 + (arranque - 5_000) / 15)
base_imponible = anual + capital_pagado - deducciones
se = round(base_imponible * .9235 * .153)                # IRS Topic 554
pa = round(base_imponible * .0307)                       # Pennsylvania 3.07 %
pgh = round(base_imponible * .03)                        # Pittsburgh: 1 % ciudad + 2 % escuelas
impuestos = se + pa + pgh
impuesto_empleado = round(sueldo_viejo_anio * (.0765 + .0307 + .03))
limpio = anual - impuestos
limpio_empleado = sueldo_viejo_anio - impuesto_empleado
diferencia_limpio = limpio_empleado - limpio

# ------------------------------------------------------------------ HORAS
horas_sem = 68                  # ilustrativo
horas_anio = horas_sem * 52
por_hora = round(anual / horas_anio, 2)
por_hora_limpio = round(limpio / horas_anio, 2)
por_hora_viejo_limpio = round(limpio_empleado / (horas_viejas * 52), 2)
assert por_hora < hora_equipo < sueldo_viejo_hora        # ganás menos que June
# cuánto de lo tuyo queda: caja - deuda - impuestos
neto_si_cierra = caja_fin - saldo - impuestos

# ------------------------------------------------------------------ LA GUERRA DE PRECIOS
precio_guerra = 2.00
fee_guerra = precio_guerra * fee_pct + fee_fijo
queda_guerra = round(precio_guerra - costo_latte - pct_tarjeta * fee_guerra, 2)
equilibrio_guerra = int(-(-fijos_mes / 30 // queda_guerra))

# ------------------------------------------------------------------ LAS DOS OPCIONES DE RUSS (año 2, ilustrativo)
salario_russ = 36_000
cobertura_op1 = 35; costo_op1 = round(cobertura_op1 * hora_equipo * 52 * carga)
extra_op1 = salario_russ - costo_op1
clientes_que_cruzan = 30
margen_cruzan = round(clientes_que_cruzan * 360 * neto_pedido)
cobertura_op2 = 25; costo_op2 = round(cobertura_op2 * hora_equipo * 52 * carga)
extra_op2 = margen_cruzan - costo_op2
diferencia_opciones = extra_op2 - extra_op1
assert 0 < extra_op1 < extra_op2

# ------------------------------------------------------------------ cifras sueltas que dice o muestra el guion
assert sueldo_viejo_hora - oferta_para_entrenar == 2
assert round(oculto1 / maquina, 1) == 2.9                       # "casi tres máquinas"
assert sum(12 * fijos[k] for k in ("Utilities", "Insurance", "Software, internet, music", "Supplies and upkeep", "Ads")) == 21_000
assert sum(fijos[k] for k in ("Software, internet, music", "Insurance", "Supplies and upkeep", "Ads")) == 1_000
otros_pl = sum(12 * fijos[k] for k in ("Insurance", "Software, internet, music", "Supplies and upkeep", "Ads"))   # "other" en pantalla
assert otros_pl == 12_000
assert 21_800 < diferencia_opciones < 22_000                    # "casi veintidós mil"
assert [m for m in meses if ganancia[m] < 0] == ["May", "Aug"]
assert max(meses, key=ganancia.get) == "Apr"

if __name__ == "__main__":
    print("SUELDO VIEJO", sueldo_viejo_anio, "| CAPITAL", capital, "| renta/ft²", renta_pie)
    print("SERVILLETA", servilleta, "=", servilleta_total, "| colchón soñado", colchon_sonado)
    print("OCULTO #1", pileta, "=", oculto1, "| apertura", apertura_total, "| queda", colchon)
    print(f"PEDIDO ticket {ticket} insumos {insumos} fee {fee_tarjeta} neto {neto_pedido:.4f} | latte {precio_latte} cuesta {costo_latte} (café {cafe_latte:.2f} leche {leche_latte:.2f} vaso {vaso})")
    print("FIJOS", fijos, "=", fijos_mes, "| por día", fijos_dia, "| equilibrio", equilibrio, "pedidos/día")
    for m, x in res.items(): print(f"{m} {x['dia']:4}/día | mes {x['g']:>7,} | caja {x['caja']:>7,}")
    print("AÑO pedidos", pedidos, "| prom/día", pedidos_dia_prom, "| ventas", ventas, "| GANANCIA", anual, "| caja final", caja_fin)
    print("P&L", pl)
    print("OCULTO #3 saldo", saldo, "capital pagado", capital_pagado, "deducciones", deducciones, "base", base_imponible, "| SE", se, "PA", pa, "PGH", pgh, "= ", impuestos)
    print("LIMPIO", limpio, "| empleado", limpio_empleado, "(imp", impuesto_empleado, ") dif", diferencia_limpio)
    print("POR HORA", por_hora, "| limpio", por_hora_limpio, "| viejo limpio", por_hora_viejo_limpio, "| si cierra hoy", neto_si_cierra)
    print("GUERRA queda", queda_guerra, "| equilibrio", equilibrio_guerra)
    print("OPCIÓN 1", salario_russ, "-", costo_op1, "=", extra_op1, "| OPCIÓN 2", margen_cruzan, "-", costo_op2, "=", extra_op2, "| dif", diferencia_opciones)
