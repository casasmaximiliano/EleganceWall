"""Episodio 2 · POV: You Open a Food Truck With $75,000 — todos los números del guion se calculan acá.
Ciudad: Austin, Texas. Supuestos ilustrativos dentro de rangos publicados (FUENTES al final, con qué dice cada una).
Lo que es de la historia (clientes por día de cada mes, clima, personajes, la oferta) está marcado "ilustrativo".
Correr: python3 ep02_numeros.py"""
ahorro = 75_000

# ------------------------------------------------------------------ APERTURA (febrero–marzo)
camion = 45_000
# Usado y equipado. Square: "a used truck at about $40,000 to $80,000"; RestroWorks: precio usado 2026 ~ $46,800.
# DoorDash: nuevo y equipado $75,000–$200,000  -> usamos 100_000 como "nuevo" (Homebase: promedio total ~$100,000).
camion_nuevo = 100_000
wrap = 4_000              # wrap de vinilo: "$2,500 and $5,000" (profitableventure) / "$2,000 to $6,000" (thepricer)
supresion = 3_500         # sistema de supresión de incendios: food truck "$2,000 and $6,500" (mobilefoodmath),
                          # Buckeye para food truck $2,500–3,500 (instalador). El del camión usado no pasa la inspección.
permiso_dshs = 876        # DSHS Texas, Mobile Food Vendor tipo III (prepara y cocina en el camión): $876 al aplicar (tipo II = $618)
insp_dshs = 500           # + $500 de inspección previa (tipo III; tipo II = $400) a la licencia (DSHS). Desde el 1/7/2026 DSHS reemplaza a Austin Public Health.
insp_bomberos = 222       # Austin Fire Dept: inspección de vendedor móvil con propano $222 (APH/AFD FY26)
reinsp_bomberos = 296     # AFD: "subsequent inspection" $296 (mismo cuadro de tasas)
otros_tramites = 106      # ilustrativo: certificado de Food Manager, carnets de manipulador, nombre comercial (DBA)
permisos = permiso_dshs + insp_dshs + insp_bomberos + reinsp_bomberos + otros_tramites
pos = 800                 # ilustrativo: lector Square + tablet
inventario = 2_800        # ilustrativo: primera compra de comida, descartables, utensilios chicos
garantias = 2_000         # ilustrativo: primer mes + depósito del commissary
apertura = {"Used truck (fitted)": camion, "Wrap": wrap, "Fire suppression system": supresion, "Permits & inspections": permisos,
            "POS": pos, "First inventory & smallwares": inventario, "Commissary first month + deposit": garantias}
gasto_apertura = sum(apertura.values()); reserva = ahorro - gasto_apertura
otros_apertura = gasto_apertura - camion
dias_demora_bomberos = 9  # ilustrativo: días entre la inspección fallida y la siguiente

# ------------------------------------------------------------------ PRECIO Y MARGEN POR TICKET
ticket = 13.00            # food truck $12–18 por ticket (dojobusiness); ponemos un combo de 2 tacos de brisket + bebida
food_cost_pct = .32       # "target 25-35% food cost" (varias guías); Toast usa 40 % en su ejemplo de taco truck
costo_ticket = round(ticket * food_cost_pct, 2)        # 4,16
pct_tarjeta = .80         # ilustrativo (como EP01): 8 de cada 10 pagan con tarjeta
tasa, fijo_tx = .026, .15 # Square en persona, plan Free: 2,6 % + 15 ¢ (Square help center, NerdWallet 2026)
fee_ticket = round(ticket * tasa + fijo_tx, 2)          # 0,49
margen_ticket = round(ticket - costo_ticket - pct_tarjeta * fee_ticket, 2)

# ------------------------------------------------------------------ COSTOS FIJOS MENSUALES
staff_hora = 18.0         # BLS mayo 2025: mediana nacional de cocineros de restaurante $17,98/h
horas_staff_sem = 40
impuesto_empleador = .0765   # IRS: el empleador paga 6,2 % de Social Security + 1,45 % de Medicare sobre el sueldo
staff_mes = round(staff_hora * horas_staff_sem * 52 / 12 * (1 + impuesto_empleador))   # 3.359 con cargas
fijos = {
    "Spot at a food truck park": 1_000,   # Food Park on Ken Street (10014 N Lamar, Austin): "$1,000 per month" por espacio
    "Commissary": 1_000,                  # Austin: "$1,000–$1,500 per month" (Roaming Hunger); nacional full-service $500–1,500
    "Fuel, propane & generator": 700,     # "$400 – $900 per month for fuel and propane combined"
    "Insurance": 400,                     # "$300 – $600 per month for commercial/auto coverage"
    "Maintenance": 300,                   # "$200 – $500 per month"
    "Software, phone & other": 200,       # ilustrativo
    "Staff (Rosa)": staff_mes,
}
fijo_mes = sum(fijos.values())
fijo_sin_staff = fijo_mes - staff_mes

# ------------------------------------------------------------------ VENTAS: clientes por día en el parque (ilustrativo)
# Austin: primavera y otoño buenos; julio–agosto el calor baja la clientela ~20 % (Taco Xpress, Community Impact 2023)
dias_mes = 22             # abre miércoles a domingo (~5 días por semana)
clientes = {"Apr": 58, "May": 62, "Jun": 56, "Jul": 45, "Aug": 42, "Sep": 52, "Oct": 60, "Nov": 58,
            "Dec": 48, "Jan": 40, "Feb": 50, "Mar": 62}
caida_calor = round((1 - clientes["Jul"] / clientes["Jun"]) * 100)   # 20 %
dias_cerrado = {"Jul": 2}  # se rompe el aire acondicionado: dos días sin abrir

# ------------------------------------------------------------------ EVENTOS
# Octubre: un festival de música de dos fines de semana (ilustrativo), el organizador cobra el 20 % de las ventas brutas
# ("the vendor pay the Festival 20% of total sales": contrato real citado por la búsqueda; rango típico 10–25 %).
fest_dias, fest_clientes_dia, fest_pct = 6, 360, .20
fest_ayudantes, fest_horas = 2, 12                      # dos ayudantes extra, 12 h por día de festival
fest_bruto = fest_dias * fest_clientes_dia * ticket
fest_corte = round(fest_bruto * fest_pct)
fest_staff = round(fest_ayudantes * fest_horas * fest_dias * staff_hora * (1 + impuesto_empleador))
fest_dias_parque_perdidos = 4                           # dos sábados y dos domingos que no estás en el parque
corte_ticket = round(ticket * fest_pct, 2)
margen_ticket_fest = round(margen_ticket - corte_ticket, 2)
# Junio: un "food truck rally" de un sábado: $250 fijos + 10 % (modelo híbrido citado: "$250 + 10%"); llueve.
rally_fijo, rally_pct, rally_clientes = 250, .10, 70

# ------------------------------------------------------------------ IMPREVISTOS
aire = 700                # aire acondicionado del camión: reparación de AC "$250 to $700" (Fixr), tomamos el tope
gen_calor = 200           # ilustrativo: el generador quema más combustible con el aire al máximo (jul y ago)
imprevistos = {"Jul": aire}
extra_comb = {"Jul": gen_calor, "Aug": gen_calor}

N = dict(dias_100_normal=29, dias_100_desde_2020=44, grados_mas_adentro="10 to 20", edad_rosa=24, hora_comisario="11 p.m.",
         minutos_comisario=90, grados_julio=104, grados_apertura=78)

horas_dueno_semana = 60   # incluye el viaje nocturno al commissary (ilustrativo)


def mes(m):
    dias = dias_mes - dias_cerrado.get(m, 0)
    t_parque = clientes[m] * dias
    v = t_parque * ticket; ev = 0; corte = 0; staff_ev = 0; t_ev = 0
    if m == "Oct":
        t_parque -= clientes[m] * fest_dias_parque_perdidos; v = t_parque * ticket
        t_ev = fest_dias * fest_clientes_dia; ev = fest_bruto; corte = fest_corte; staff_ev = fest_staff
    if m == "Jun":
        t_parque -= clientes[m]; v = t_parque * ticket            # el sábado del rally no está en el parque
        t_ev = rally_clientes; ev = rally_clientes * ticket; corte = rally_fijo + round(ev * rally_pct)
    t = t_parque + t_ev; bruto = v + ev
    comida = bruto * food_cost_pct
    tarjeta = t * pct_tarjeta * fee_ticket
    g = bruto - comida - tarjeta - corte - fijo_mes - staff_ev - imprevistos.get(m, 0) - extra_comb.get(m, 0)
    return dict(g=round(g), bruto=bruto, tickets=t, tarjeta=tarjeta, comida=comida, corte=corte, staff_ev=staff_ev)


res = {m: mes(m) for m in clientes}
ganancia = {m: r["g"] for m, r in res.items()}
anual = sum(ganancia.values())
facturacion = round(sum(r["bruto"] for r in res.values())); tickets_anual = sum(r["tickets"] for r in res.values())
tarjeta_anual = round(sum(r["tarjeta"] for r in res.values())); comida_anual = round(sum(r["comida"] for r in res.values()))
cortes_anual = sum(r["corte"] for r in res.values())
caja = reserva; caja_mes = {}; acum = -gasto_apertura; recupera = None
for m in clientes:
    caja += ganancia[m]; acum += ganancia[m]; caja_mes[m] = caja
    if recupera is None and acum >= 0: recupera = m
pico_caja = max(caja_mes.items(), key=lambda x: x[1]); min_caja = min(caja_mes.items(), key=lambda x: x[1])

# --- el día de apertura y el punto de equilibrio
fijo_dia = round(fijo_mes / dias_mes)
equilibrio_dia = round(fijo_mes / margen_ticket / dias_mes)
apertura_tickets = 41     # ilustrativo: primer día
apertura_venta = apertura_tickets * ticket

# --- #1 el commissary
commissary_anual = fijos["Commissary"] * 12
commissary_pct_camion = round(commissary_anual / camion * 100)
horas_comisario_anio = round(N["minutos_comisario"] / 60 * dias_mes * 12)

# --- #2 el calor
jul_sin_calor = round(clientes["Jun"] * dias_mes * margen_ticket - fijo_mes)   # un mes con la gente de junio, sin aire roto ni combustible extra
calor_costo = sum(jul_sin_calor - ganancia[m] for m in ("Jul", "Aug"))

# --- #3 el corte del festival
fest_neto = round(fest_bruto - fest_bruto * food_cost_pct - fest_dias * fest_clientes_dia * pct_tarjeta * fee_ticket - fest_corte - fest_staff)
parque_perdido = round(clientes["Oct"] * fest_dias_parque_perdidos * margen_ticket)
rally_bruto = rally_clientes * ticket
rally_corte = rally_fijo + round(rally_bruto * rally_pct)
rally_neto = round(rally_bruto * (1 - food_cost_pct) - rally_clientes * pct_tarjeta * fee_ticket - rally_corte)
sabado_parque = round(clientes["Jun"] * margen_ticket)

# --- el camión es la parte barata: todo lo que cuesta tenerlo en la calle durante el año
alrededor = {"Spot": fijos["Spot at a food truck park"] * 12, "Commissary": commissary_anual,
             "Fuel/propane/generator": fijos["Fuel, propane & generator"] * 12 + sum(extra_comb.values()),
             "Insurance": fijos["Insurance"] * 12, "Maintenance & repairs": fijos["Maintenance"] * 12 + aire,
             "Event cuts": cortes_anual, "Card fees": tarjeta_anual, "Permits & inspections": permisos,
             "Wrap + fire system": wrap + supresion}
costo_alrededor = sum(alrededor.values())

# --- la oferta de marzo
oferta = 40_000           # ilustrativo: camión + wrap; un camión usado pierde valor más rápido en los primeros años
caja_si_vendes = caja_mes["Feb"] + oferta
caja_fin = caja_mes["Mar"]
perdida_camion = camion - oferta
resultado_vs_inversion = anual - gasto_apertura
staff_anual = staff_mes * 12 + fest_staff
por_hora = anual / (horas_dueno_semana * 52)
margen_pct = round(anual / facturacion * 100)          # 19 % antes de pagarte a vos
margen_industria = "6% to 9%"                           # Toast: margen promedio de food trucks 6–9 %
centavos_por_dolar = margen_pct

# --- P&L del año (para el recibo grande) y chequeo de que cierra
pl = {"Sales": facturacion, "Food & packaging": -comida_anual, "Card fees": -tarjeta_anual, "Event cuts": -cortes_anual,
      "Staff (incl. payroll tax)": -staff_anual, "Food truck park spot": -fijos["Spot at a food truck park"] * 12,
      "Commissary": -commissary_anual, "Fuel, propane & generator": -alrededor["Fuel/propane/generator"],
      "Insurance": -fijos["Insurance"] * 12, "Maintenance & repairs": -alrededor["Maintenance & repairs"],
      "Software, phone & other": -fijos["Software, phone & other"] * 12}
assert abs(sum(pl.values()) - anual) <= 12, (sum(pl.values()), anual)   # redondeo mensual
fijos_sin_commissary = fijo_mes - fijos["Commissary"]
mas_que_empezaste = caja_si_vendes - ahorro
alrededor_menos_camion = costo_alrededor - camion

if __name__ == "__main__":
    print("APERTURA", apertura, "\n total", gasto_apertura, "reserva", reserva, "| sin el camión", otros_apertura, "| permisos", permisos)
    print("ticket", ticket, "costo", costo_ticket, "fee", fee_ticket, "margen", margen_ticket, "| fest: corte/ticket", corte_ticket, "margen", margen_ticket_fest)
    print("fijos/mes", fijo_mes, fijos, "| sin staff", fijo_sin_staff, "| por día", fijo_dia, "| equilibrio clientes/día", equilibrio_dia)
    print("apertura día:", apertura_tickets, "tickets =", apertura_venta)
    for m in clientes:
        r = res[m]; print(f"{m} clientes/día {clientes[m]:>3} tickets {r['tickets']:>5} bruto {r['bruto']:>8.0f} ganancia {ganancia[m]:>7} caja {caja_mes[m]:>7}")
    print("facturación", facturacion, "tickets", tickets_anual, "comida", comida_anual, "tarjeta", tarjeta_anual, "cortes", cortes_anual, "staff", staff_anual, "ganancia", anual)
    print("#1 commissary año", commissary_anual, f"({commissary_pct_camion}% del camión) | horas de commissary al año", horas_comisario_anio)
    print("#2 calor: caída", caida_calor, "% | julio sin calor", jul_sin_calor, "| costo jul+ago", calor_costo, "| aire", aire)
    print("#3 festival: bruto", fest_bruto, "corte", fest_corte, "staff", fest_staff, "neto", fest_neto, "parque perdido", parque_perdido)
    print("   rally: bruto", rally_bruto, "corte", rally_corte, "neto", rally_neto, "vs sábado en el parque", sabado_parque)
    print("ALREDEDOR DEL CAMIÓN", alrededor, "total", costo_alrededor, "vs camión", camion)
    print("pico de caja", pico_caja, "| mínimo", min_caja, "| recupera en", recupera)
    print("oferta", oferta, "caja si vendés", caja_si_vendes, "vs ahorro", ahorro, "| caja fin", caja_fin, "| camión pierde", perdida_camion)
    print("P&L", pl, "suma", sum(pl.values()), "| fijos sin commissary", fijos_sin_commissary, "| alrededor - camión", alrededor_menos_camion, "| si vendés, más que el ahorro", mas_que_empezaste)
    print("margen", margen_pct, "% vs industria", margen_industria, "| camión nuevo", camion_nuevo)
    print("resultado vs inversión", resultado_vs_inversion, "| tu sueldo por hora", round(por_hora, 2), "vs Rosa", staff_hora)

FUENTES = [
    "Used truck $40,000–$80,000; permits avg $1,864 across 19 cities: https://squareup.com/us/en/townsquare/food-truck-cost",
    "Used truck ~$46,800 (2026), new ~$109,500: https://www.restroworks.com/blog/food-truck-cost/",
    "New fitted truck $75,000–$200,000: https://merchants.doordash.com/en-us/blog/how-much-does-a-food-truck-cost",
    "Average total startup ~$100,000: https://www.joinhomebase.com/blog/how-much-does-it-cost-to-start-a-food-truck",
    "Vinyl wrap $2,500–$5,000: https://www.profitableventure.com/cost-wrap-food-truck/",
    "Fire suppression for a food truck $2,000–$6,500: https://mobilefoodmath.pages.dev/guides/food-truck-fire-suppression-system",
    "Texas DSHS Mobile Food Vendor permit (type II $618 + $400 pre-licensing inspection; DSHS licenses Austin vendors from July 1, 2026): https://www.dshs.texas.gov/retail-food-establishments/mobile-food-vendors",
    "Austin: state requires every mobile unit to have a central preparation facility (commissary) agreement: https://www.austintexas.gov/health/programs/mobile-food-vendors",
    "Austin Fire mobile vending inspection $222, subsequent inspection $296 (FY26): https://www.austintexas.gov/sites/default/files/files/Fire/Prevention/FY26-Approved-Fee-Schedule.pdf",
    "APH fee schedule FY2025-26: https://www.austintexas.gov/sites/default/files/files/APH%20Comms/EHSD-Fee-Schedule-FY2025-26-Eff-09-01-2025.pdf",
    "Austin commissary $1,000–$1,500/month: https://roaminghunger.com/blog/19663/austin-food-truck-rentals",
    "Commissary full-service $500–$1,500/month: https://mobilefoodmath.pages.dev/guides/food-truck-commissary-costs",
    "Food truck park spot, Austin, $1,000/month (Food Park on Ken Street, 10014 N Lamar): https://neuhausre.com/properties/austin/10014-lamar-blvd-02441804040000/",
    "Fuel & propane $400–$900/mo; insurance $300–$600/mo; maintenance $200–$500/mo: https://pos.toasttab.com/blog/on-the-line/food-truck-monthly-expenses",
    "Average ticket $12–$18: https://dojobusiness.com/blogs/news/food-truck-average-ticket",
    "Monthly sales $20,000–$42,000 for a successful truck; taco truck COGS 40%: https://pos.toasttab.com/blog/on-the-line/taco-truck-revenue",
    "Average food truck profit margin 6%–9%: https://pos.toasttab.com/blog/on-the-line/how-much-do-food-trucks-make",
    "Food truck margins & food cost 25–35%: https://dojobusiness.com/blogs/news/food-truck-profit-margins",
    "Square in-person 2.6% + 15¢ (Free plan): https://squareup.com/help/us/en/article/6109-processing-fees",
    "Square fees 2026: https://www.nerdwallet.com/business/software/learn/square-fees",
    "Restaurant cooks median $17.98/h, May 2025 (BLS OEWS): https://www.bls.gov/news.release/pdf/ocwage.pdf",
    "Employer payroll tax 6.2% Social Security + 1.45% Medicare: https://www.irs.gov/taxtopics/tc751",
    "Event fee: 20% of total sales (vendor contract) / 10–25% typical / $250 + 10% hybrid: https://www.ticketfairy.com/blog/vendor-revenue-share-vs-stall-rental-weighing-risk-and-reward-for-food-festivals",
    "Washington State Food Truck Assn: % fee ideally ≤10%, never >15%: https://wafoodtrucks.squarespace.com/event-information",
    "Austin 100°F days: 29/yr normal 1991–2020, ~44/yr since 2020: https://www.weather.gov/media/ewx/climate/ClimateSummary-ewx-Austin.pdf",
    "Austin ~44 days ≥100°F per year since 2020 (Austin American-Statesman): https://www.yahoo.com/news/articles/often-does-austin-hit-100-215006990.html",
    "Austin food trucks in the heat (sales −20%, trucks 10–20° hotter inside, AC units replaced): https://communityimpact.com/austin/central-austin/business/2023/08/16/austin-area-food-trucks-struggle-in-scorching-heat",
    "AC repair $250–$700 (avg $375): https://www.fixr.com/costs/central-air-conditioner-repair",
]
