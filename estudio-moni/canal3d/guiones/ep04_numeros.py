"""Episodio 4 · POV: You Open a Gym With $100,000 — todos los números del guion se calculan acá.
Ciudad: Milwaukee, Wisconsin (un gimnasio de barrio de 3.600 pies² en un ex dojo de karate). Sin banco: ahorros + equipos usados financiados por el vendedor.
Supuestos ilustrativos dentro de rangos publicados (FUENTES al final, con qué dice cada una y cómo se vio).
Lo que es de la historia (altas y bajas de cada mes, quién viene y quién no, la dentista, las llamadas, la oferta, los personajes) está marcado "ilustrativo".
Correr: python3 ep04_numeros.py"""
ahorro = 100_000

# ------------------------------------------------------------------ EL LOCAL
pies2 = 3_600             # ilustrativo: gimnasio de barrio chico (Zenoti: un independiente chico tiene 2.500–5.000 ft²)
renta_pie = 14.52         # Marcus & Millichap, pronóstico 2026: alquiler pedido promedio de retail en Milwaukee $14.52/ft²/año (Q3 2025: $14.61)
nnn_pie = 4.83            # Bradley Square (N. 76th St, Milwaukee), aviso 2026: impuestos + mantenimiento (CAM) $4.83/ft²/año
alquiler_base_mes = round(pies2 * renta_pie / 12)
nnn_mes = round(pies2 * nnn_pie / 12)
alquiler_mes = alquiler_base_mes + nnn_mes

# ------------------------------------------------------------------ APERTURA
depositos = 3             # ilustrativo: 2 meses de depósito + el primero
entrada_local = depositos * alquiler_mes
cintas, cinta_precio = 6, 2_399          # Precor TRM 731 reacondicionada, publicada a $2,399
maquinas, maquina_precio = 10, 2_500     # Hammer Strength usadas publicadas a $2,499.99 y $2,875 (eBay) -> 2.500
libres = 12_606           # ilustrativo: racks, mancuernas, bancos y bicicletas (completa el lote en $52.000)
equipos = cintas * cinta_precio + maquinas * maquina_precio + libres
equipos_entrada = round(equipos * .20)   # ilustrativo: 20 % al contado
equipos_deuda = equipos - equipos_entrada
tasa_equipos, plazo = .12, 60            # ilustrativo, dentro del 5–20 % anual publicado para leasing/financiación de equipos de gimnasio
r = tasa_equipos / 12
cuota_equipos = round(equipos_deuda * r / (1 - (1 + r) ** -plazo))
piso_pies, piso_precio = 2_800, 5        # Gymdesk: piso de goma "around $5 per square foot"
piso = piso_pies * piso_precio
reforma = 14_000          # ilustrativo: pintura, luces, duchas y espejos (el dojo ya tenía vestuarios; una obra desde cero cuesta $30–$150/ft², Vagaro)
cartel_permisos = 5_500   # ilustrativo
puerta_software = 4_500   # ilustrativo: puerta con llavero, cámaras, alta del sistema
preventa = 4_000          # ilustrativo: publicidad antes de abrir
apertura = {"Rent: two months down + the first": entrada_local, "Used equipment, 20% down": equipos_entrada, "Rubber floor": piso,
            "Paint, lights, showers, mirrors": reforma, "Sign and permits": cartel_permisos, "Key-fob door, cameras, software": puerta_software, "Opening ads": preventa}
apertura_total = sum(apertura.values()); colchon = ahorro - apertura_total

# ------------------------------------------------------------------ COSTOS FIJOS DEL MES
hora_tess = 17.95         # ZipRecruiter (21/11/2026): front desk gym, Milwaukee, promedio $17.95/h (la mayoría $15–$20)
imp_empleador = .0765     # IRS: 6,2 % + 1,45 %
def sueldo(horas_sem): return round(horas_sem * hora_tess * 52 / 12 * (1 + imp_empleador))
tess_mes = sueldo(40)
servicios = 1_400         # gimnasio de 3.000–5.000 ft²: $600–$1,600 por mes
seguro = 345              # MoneyGeek: gimnasio chico con empleados y local alquilado, cerca de $345 por mes
software = 159            # PushPress Core Pro: $159 por mes
publicidad = 400          # ilustrativo
otros = 450               # ilustrativo: limpieza, toallas, internet, agua y licencias de música
fijos = {"Rent": alquiler_mes, "Tess": tess_mes, "Equipment loan": cuota_equipos, "Utilities": servicios, "Insurance": seguro,
         "Software": software, "Ads": publicidad, "Everything else": otros}
fijos_mes = sum(fijos.values())

# ------------------------------------------------------------------ LA CUOTA
cuota = 49                # HFA: cuota mensual en EE. UU. 2024, mediana $38 y promedio $69 -> $49 está en el medio
inscripcion = 29          # ilustrativo
# Wisconsin NO le cobra impuesto a la cuota si el club se usa sobre todo para entrenar (DOR, Pub 204 y Boletín 78): por eso no hay sales tax acá.
fee_pct, fee_fijo = .029, .30            # Gymdesk Payments: 2,9 % + $0.30 por cobro
neto_cuota = round(cuota - cuota * fee_pct - fee_fijo, 2)
pct_rebote = .09          # ABC Fitness: entre 7 y 12 % de las cuotas del mes no se cobran al primer intento -> 9 %
recupera = .50            # ilustrativo: con reintentos y mensajes se recupera la mitad (Glofox: 30–40 % solo con reintentos)
se_va = .25               # ilustrativo: 1 de cada 4 rechazadas no vuelve nunca (tarjeta vencida, no contesta)
equilibrio = -(-fijos_mes // (neto_cuota * (1 - pct_rebote * (1 - recupera))))   # socios que pagan para empatar
equilibrio = int(equilibrio)

# ------------------------------------------------------------------ EL AÑO (mayo a abril), todo ilustrativo salvo lo marcado
meses = ["May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec", "Jan", "Feb", "Mar", "Apr"]
fundadores = 130          # socios de la preventa, sin inscripción
altas = dict(zip(meses, [42, 26, 20, 24, 34, 26, 18, 12, 96, 38, 30, 24]))
bajas = dict(zip(meses, [2, 6, 8, 8, 9, 9, 9, 10, 9, 15, 16, 16]))      # las que avisan; el total mensual queda en el 4–6 % que citan los proveedores
llamadas, se_dan_baja, vuelven = 60, 20, 26                             # marzo: llamás a 60 dormidos (ilustrativo)
no_atienden = llamadas - se_dan_baja - vuelven
bajas["Mar"] += se_dan_baja
prepagos = {"Jan": 36}; meses_prepagos = 10
precio_anual = meses_prepagos * cuota                                    # 12 meses al precio de 10
garantia = 500            # ilustrativo: costo de la garantía. Wisconsin exige "proof of financial responsibility" para cobrar más de $100 por adelantado (Wis. Stat. 100.177(13))
bandera = 800             # ilustrativo: la publicidad de diciembre
# costo oculto #2: el piso
zona_pies, baldosa = 400, 15.17          # Greatmats dBTile de 2,5": $15.17/ft²
baldosas = round(zona_pies * baldosa); base_instal = 3_000               # ilustrativo: capa acústica e instalación
piso_nuevo = baldosas + base_instal
# costo oculto #3: los que vienen
tarde_horas = 20; tarde_mes = sueldo(tarde_horas)                        # refuerzo de tarde, enero y febrero
arreglos = dict(zip(meses, [0, 120, 120, 250, 200, 200, 200, 250, 1_580, 1_900, 400, 300]))   # cinta con tabla $490, motor $300–$600
extra = {"Sep": piso_nuevo, "Dec": bandera, "Jan": tarde_mes + garantia, "Feb": tarde_mes}

M, P, caja, res = fundadores, 0, colchon, {}
for m in meses:
    pp = prepagos.get(m, 0); M += altas[m] - pp; P += pp
    rechazadas = round(M * pct_rebote); perdidas = round(rechazadas / 2); perdidos = round(rechazadas * se_va)
    cobradas = M - perdidas
    ing = cobradas * cuota + altas[m] * inscripcion + pp * precio_anual
    fees = ing * fee_pct + fee_fijo * (cobradas + altas[m])              # la inscripción y el año prepago van en un solo cobro
    g = round(ing - fees - fijos_mes - arreglos[m] - extra.get(m, 0)); caja += g
    res[m] = dict(M=M, P=P, total=M + P, rechazadas=rechazadas, perdidas=perdidas, perdidos=perdidos, ing=ing, fees=round(fees), g=g, caja=caja)
    M -= bajas[m] + perdidos
socios_fin = M + P
ganancia = {m: x["g"] for m, x in res.items()}; anual = sum(ganancia.values())
facturacion = sum(x["ing"] for x in res.values())
min_caja = min(res, key=lambda m: res[m]["caja"])
# comprobación de caja mes a mes: ningún mes en rojo y la suma cierra con la caja final
corr = colchon
for m in meses:
    corr += ganancia[m]; assert corr == res[m]["caja"] and corr > 0, m
assert ahorro - apertura_total + anual == res["Apr"]["caja"]
assert min_caja == "Dec"

# --- LEVEL 1/2
socios_por_cinta = round(res["Dec"]["total"] / cintas)
costo_dia = round(fijos_mes / 30)
# --- Hal, socio 001: paga desde mayo, vino 2 veces hasta diciembre (ilustrativo)
hal_pagos = 8; hal_visitas = 2; hal_total = hal_pagos * cuota; hal_por_visita = hal_total // hal_visitas; hal_anio = 12 * cuota
# --- los dormidos: socios que no pasaron el llavero en 30 días (ilustrativo; NPR/Vice: cerca de la mitad en Planet Fitness)
dormidos_dic = 139; dormidos_pct = round(dormidos_dic / res["Dec"]["total"] * 100); assert dormidos_pct > 50
# --- #1 rechazos
cuotas_perdidas = sum(x["perdidas"] for x in res.values()); rechazos_total = cuotas_perdidas * cuota
socios_evaporados = sum(x["perdidos"] for x in res.values())
rechazadas_total = sum(x["rechazadas"] for x in res.values())
# --- enero
enero_pct_altas = round(altas["Jan"] / (fundadores + sum(altas.values())) * 100)   # encuestas: 10,6 % (GymMaster) a 12 % (IHRSA)
prepago_total = prepagos["Jan"] * precio_anual
prepago_neto = round(prepago_total * (1 - fee_pct))
enero_sin_prepago = ganancia["Jan"] - prepago_neto
perdida_may_dic = -sum(ganancia[m] for m in meses[:8])
enero_cubre = round(ganancia["Jan"] / perdida_may_dic * 100)
costo_3 = 2 * tarde_mes + arreglos["Jan"] + arreglos["Feb"]
# --- las llamadas
baja_mensual_llamadas = se_dan_baja * cuota; pct_baja = se_dan_baja / llamadas
# --- LA OFERTA (fin de abril)
por_socio = 300           # ilustrativo. Referencias: Basic-Fit pagó unos €473 por socio (Wellyou, 2026); gimnasios vendidos en BizBuySell: mediana 0,65 de la facturación
oferta = por_socio * socios_fin; oferta_vs_ventas = round(oferta / facturacion, 2)
dormidos_abr = 148        # ilustrativo: dormidos que todavía no llamaste
se_irian = round(dormidos_abr * pct_baja)
oferta_despierta = por_socio * (socios_fin - se_irian)
callado = res["Apr"]["caja"] + oferta; despierto = res["Apr"]["caja"] + oferta_despierta
callado_dif, despierto_dif = callado - ahorro, despierto - ahorro
diferencia = oferta - oferta_despierta
saldo = equipos_deuda
for _ in range(12): saldo = saldo * (1 + r) - cuota_equipos
saldo = round(saldo)      # la compradora se hace cargo de la financiación y del alquiler
assert .5 <= oferta_vs_ventas <= .71
assert 0 < despierto_dif < 200   # 'un año de tu vida por $73'
# --- horas
horas_sem = 55; horas_anio = horas_sem * 52; por_hora = round(anual / horas_anio, 2)

# --- cifras de pantalla que suman otras
assert cartel_permisos + puerta_software + preventa == piso == reforma == 14_000      # "somehow, also fourteen thousand"
arreglos_ene_feb = arreglos["Jan"] + arreglos["Feb"]; refuerzo_total = 2 * tarde_mes
assert arreglos_ene_feb + refuerzo_total == costo_3
altas_total = fundadores + sum(altas.values()); siguen_pct = round(socios_fin / altas_total * 100); retencion_media = 66   # HFA: 66,4 %
personas_530 = 44; espera_hal = 25; gimnasios_diane = 11        # ilustrativos

# --- P&L
pl = {"Monthly dues collected": sum((x["M"] - x["perdidas"]) * cuota for x in res.values()), "Join fees": sum(altas.values()) * inscripcion,
      "Prepaid years": prepago_total, "Rent": -12 * alquiler_mes, "Tess": -12 * tess_mes, "Evening help (Jan–Feb)": -2 * tarde_mes, "Equipment loan": -12 * cuota_equipos,
      "Utilities": -12 * servicios, "Insurance": -12 * seguro, "Software & card fees": -(12 * software + sum(x["fees"] for x in res.values())),
      "The new floor": -piso_nuevo, "Repairs": -sum(arreglos.values()), "Ads": -(12 * publicidad + bandera), "Everything else": -(12 * otros + garantia)}
assert abs(sum(pl.values()) - anual) <= 12, (sum(pl.values()), anual)

FUENTES = [  # Todas vistas SOLO en el extracto del buscador el 26/12/2026: el entorno no deja abrir páginas (red restringida). (*) = floja, revisar a mano.
    "Alquiler de retail en Milwaukee, promedio pedido $14.52/ft² (2026): https://www.marcusmillichap.com/research/market-report/milwaukee/milwaukee-2026-investment-forecast-retail-market-report",
    "Alquiler Milwaukee Q3 2025 $14.61/ft²: https://rejournals.com/the-outlook-for-milwaukees-retail-sector-rising-rents-and-dropping-vacancies/",
    "Impuestos + CAM 2026 $4.83/ft² (un solo aviso, Bradley Square) (*): https://www.crexi.com/properties/1669662/wisconsin-bradley-square",
    "Recepción de gimnasio en Milwaukee, $17.95/h: https://www.ziprecruiter.com/Jobs/Front-Desk-Gym/-in-Milwaukee,WI",
    "Impuestos del empleador 7,65 %: https://www.irs.gov/taxtopics/tc751",
    "Cuotas de clubes de fitness exentas si el uso principal es entrenar: https://www.revenue.wi.gov/DOR%20Publications/pb204.pdf y https://www.revenue.wi.gov/WisconsinTaxBulletin/078tra.pdf",
    "Cinta Precor TRM 731 reacondicionada $2,399: https://reach.dog/shop/ace-fitness-equipment/products/precor-trm-731-commercial-treadmill",
    "Hammer Strength usada $2,499.99 y $2,875: https://www.ebay.com/itm/267348948639 y https://ebay.com/itm/175088263278",
    "Financiación de equipos de gimnasio, 5–20 % anual (*): https://lendio.com/blog/cost-lease-gym-equipment",
    "Piso de goma, cerca de $5/ft²: https://gymdesk.com/blog/how-much-does-it-cost-to-open-a-gym",
    "Obra $30–$150/ft²: https://www.vagaro.com/learn/gym-startup-costs",
    "Servicios de un gimnasio de 3.000–5.000 ft², $600–$1,600 por mes (*): https://dojobusiness.com/blogs/news/costs-running-gym",
    "Seguro de gimnasio chico con empleados, cerca de $345 por mes: https://www.moneygeek.com/insurance/business/fitness-services/gym/cost/",
    "Software PushPress Core Pro $159 por mes: https://pushpress.com/blog/what-does-gym-software-really-cost",
    "Cobro 2,9 % + $0.30: https://gymdesk.com/blog/gym-management-software-cost",
    "Cuota mediana $38 y promedio $69 (HFA, datos de 2024): https://athletechnews.com/american-fitness-membership-data-hfa/",
    "Cuotas rechazadas 7–12 %: https://abcfitness.com/abc-articles/payment-failure-rate/",
    "Reintentos recuperan 30–40 %: https://www.glofox.com/glossary/failed-payment-recovery/",
    "Retención anual 66,4 % (HFA 2025): https://www.healthandfitness.org/hfa-releases-2025-fitness-industry-benchmarking-report/",
    "Bajas mensuales de 4–6 % en gimnasios tradicionales (*): https://gymdesk.com/blog/gym-retention-rate-benchmarks",
    "Planet Fitness, 6.500 socios por local y lugar para unos 300: https://www.npr.org/sections/money/2014/12/30/373996649/why-we-sign-up-for-gym-memberships",
    "Cerca de la mitad de los socios nunca va (Vice, que cita a Planet Money) (*): https://free.vice.com/en_us/article/evkdp7/dont-buy-this-your-annual-gym-membership-is-a-waste-of-money",
    "'Sleepers': 17 % de socios del Reino Unido sin visitas en 90 días o más (*): https://resamania.co.uk/blog/will-switching-gym-software-wake-sleepers/",
    "DellaVigna y Malmendier (AER 2006): más de $17 por visita contra $10 con el pase de 10: https://www.aeaweb.org/articles?id=10.1257%2Faer.96.3.694",
    "Altas de enero: 10,6 % (GymMaster 2025): https://www.gymmaster.com/blog/gym-trends-survey-2025/ y 12 % (IHRSA, vía Glofox): https://www.glofox.com/blog/6-new-years-resolution-gym-statistics-you-need-to-know/",
    "FTC, regla de 2024 anulada (8/7/2025) y proceso reabierto el 11/3/2026: https://www.ftc.gov/news-events/news/press-releases/2026/03/ftc-seeks-public-comment-response-advance-notice-proposed-rulemaking-regarding-negative-option y https://www.consumerfinancialserviceslawmonitor.com/2026/03/ftc-reopens-negative-option-rulemaking-after-eight-circuit-vacates-2024-amendments/",
    "Wisconsin: 3 días para arrepentirse: https://datcp.wi.gov/Pages/Publications/FitnessCenter129.aspx",
    "Wisconsin: garantía para cobrar más de $100 por adelantado, 100.177(13): https://docs.legis.wisconsin.gov/statutes/statutes/100/177/13/a",
    "El golpe viaja por la losa, no por la pared: https://commercial-acoustics.com/gym-sound-treatment-case-study/",
    "Baldosa de 2,5 pulgadas para caída de pesas $15.17/ft²: https://greatmats.com/rubber-gym-flooring/heavy-drop-gym-tiles-black.php",
    "Cinta: banda con tabla $490: https://www.airtasker.com/us/handyman/treadmill-repair/price/treadmill-repair-cost (*) · motor $300–$600: https://www.walkingpad.com/blogs/all/average-treadmill-repair-cost (*)",
    "Gimnasios vendidos 2021–2025, mediana 0,65 de la facturación: https://gymdesk.com/blog/selling-your-gym y https://www.bizbuysell.com/learning-center/valuation-benchmarks/gym-fitness-center/",
    "Basic-Fit pagó unos €473 por socio de Wellyou: https://www.healthclubmanagement.co.uk/health-club-management-news/Basic-Fit-expands-German-footprint-with-Wellyou-acquisition/363179",
]

if __name__ == "__main__":
    print("ALQUILER", alquiler_base_mes, "+", nnn_mes, "=", alquiler_mes)
    print("APERTURA", apertura, "=", apertura_total, "| queda", colchon, "| equipos", equipos, "deuda", equipos_deuda, "cuota", cuota_equipos)
    print("FIJOS", fijos, "=", fijos_mes, "| por día", costo_dia, "| neto cuota", neto_cuota, "| equilibrio", equilibrio, "socios")
    for m, x in res.items(): print(f"{m}  pagan {x['M']:3} + prepago {x['P']:2} = {x['total']:3} | rechazadas {x['rechazadas']:2} | mes {x['g']:>7,} | caja {x['caja']:>7,}")
    print("ANUAL", anual, "| facturación", facturacion, "| socios al cierre", socios_fin, "| horas", horas_anio, "| por hora", por_hora)
    for n in ("socios_por_cinta hal_total hal_por_visita hal_anio dormidos_pct cuotas_perdidas rechazos_total rechazadas_total socios_evaporados baldosas piso_nuevo tarde_mes costo_3 "
              "enero_pct_altas precio_anual prepago_total prepago_neto enero_sin_prepago perdida_may_dic enero_cubre baja_mensual_llamadas no_atienden oferta oferta_vs_ventas se_irian oferta_despierta "
              "callado callado_dif despierto despierto_dif diferencia saldo arreglos_ene_feb refuerzo_total altas_total siguen_pct").split(): print(f"  {n:22} {globals()[n]:,}")
    print("P&L", pl, "=", sum(pl.values()))
