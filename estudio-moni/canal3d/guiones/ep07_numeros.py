"""Episodio 7 · POV: Your Brother-in-Law Sold You a "Passive Income" Vending Route — todos los números del guion se calculan acá.
Ciudad: Tulsa, Oklahoma. Cinco máquinas usadas, $10,000 de ahorros, de enero a diciembre.
Lo que es de la historia (personajes, lugares, ventas por máquina, la libreta, el inspector, el compresor, el cierre del
call center, la oferta de recompra) está marcado "ilustrativo". Las fuentes y enlaces están en ep07_meta.md.
Correr: python3 ep07_numeros.py"""

meses = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

# ------------------------------------------------------------------ LOS $10,000
capital = 10_000
precio_brock = 8_000            # ilustrativo: 5 usadas, llaves y libreta. Usadas publicadas: ~$1,200-3,000 cada una
n_maquinas = 5
por_maquina_brock = precio_brock // n_maquinas
assert 1_200 <= por_maquina_brock <= 3_000
arranque = {"Oklahoma LLC": 100,          # 18 O.S. § 2055
            "Sales tax permit": 20,       # portal estatal (más cargo de gestión, no incluido)
            "First load of stock": 620,   # ilustrativo
            "Dolly and new locks": 90}    # ilustrativo
gasto_arranque = sum(arranque.values())
sobra = capital - precio_brock - gasto_arranque
assert gasto_arranque == 830 and sobra == 1_170

# ------------------------------------------------------------------ LO QUE PROMETÍA LA LIBRETA
libreta_mes = 2_000             # ilustrativo
libreta_por_maquina = libreta_mes // n_maquinas
censo_anual = 6_284             # NAMA, censo 2022-2023: venta media por máquina (proyección 2023)
censo_mes = round(censo_anual / 12)
assert libreta_por_maquina == 400 and censo_mes == 524
lata_costo = round(18.48 / 35, 2)        # Sam's Club, Coca-Cola 35 latas
lata_precio = 1.50                       # ilustrativo
assert lata_costo == 0.53

# ------------------------------------------------------------------ VENTAS POR MÁQUINA Y MES (ilustrativo)
#            Jan  Feb  Mar  Apr  May  Jun  Jul  Aug  Sep  Oct  Nov  Dec
ventas = {
    "call center drinks": [420, 420, 420, 520, 560, 580, 380, 560, 260, 0, 0, 0],
    "call center snacks": [330, 330, 340, 420, 450, 450, 420, 440, 200, 0, 0, 0],
    "body shop drinks":   [0,   0,   0,   0,   0,   0,   0,   0,   0,   420, 500, 560],
    "dance studio snacks":[0,   0,   0,   0,   0,   0,   0,   0,   0,   330, 420, 450],
    "tire shop":          [200, 200, 230, 260, 300, 350, 400, 400, 360, 330, 300, 320],
    "laundromat":         [150, 40,  170, 200, 220, 230, 250, 260, 270, 290, 300, 320],   # Feb: sellada
    "motel":              [150, 130, 190, 300, 340, 360, 420, 320, 380, 360, 340, 390],
}
ventas_mes = {m: sum(v[i] for v in ventas.values()) for i, m in enumerate(meses)}
comision_pct = {"call center drinks": .15, "call center snacks": .15, "body shop drinks": .10,
                "dance studio snacks": .10, "tire shop": 0.0, "laundromat": .10, "motel": .10}   # publicado: 5-25 %
cogs_pct = .48                  # producto, incluido lo vencido o derretido. Publicado: 40-55 %
con_lector = ["call center drinks", "call center snacks", "motel", "body shop drinks", "dance studio snacks"]
pct_tarjeta = .50               # ilustrativo
fee_tarjeta, lector_precio, lector_mes, lectores = .0595, 329, 9.95, 3     # Cantaloupe
millas_semana, mpg, nafta = 70, 22, 2.77     # millas y consumo ilustrativos; nafta de Oklahoma al 28/12/2026
nafta_mes = round(millas_semana * 52 / 12 / mpg * nafta)
seguro_mes = 38                 # Insureon: responsabilidad civil para vending

# ------------------------------------------------------------------ LOS TRES COSTOS OCULTOS
decal, multa = 75, 100          # 68 O.S. §§ 1503 y 1506: $75 por año (julio a junio) y $100 de multa por máquina
oculto_decal_feb = n_maquinas * (decal + multa)          # #1
decal_julio = n_maquinas * decal                         # renovación del año fiscal siguiente
compresor = 780                                          # #2 ilustrativo (publicado $450-1,050)
mudanza_maq, deposito = 300, 90                          # #3 publicado: $250-450 por máquina; depósito $75-175/mes
mudanza = 2 * mudanza_maq + deposito
validador = 149                                          # usado, publicado en eBay ~$149
assert oculto_decal_feb == 875 and decal_julio == 375 and mudanza == 690
dias_compresor = 12                                      # ilustrativo

# ------------------------------------------------------------------ EL AÑO, mes a mes (caja, antes de pagarte)
caja = capital - precio_brock
res = {}
for i, m in enumerate(meses):
    s = ventas_mes[m]
    tarjeta = sum(ventas[k][i] for k in con_lector) * pct_tarjeta if i >= 3 else 0
    g = {"Sales": s,
         "Product": -round(s * cogs_pct),
         "Commissions": -round(sum(ventas[k][i] * comision_pct[k] for k in ventas)),
         "Card fees": -round(tarjeta * fee_tarjeta + (lectores * lector_mes if i >= 3 else 0)),
         "Gas": -nafta_mes,
         "Insurance": -seguro_mes,
         "Startup": -(gasto_arranque if m == "Jan" else 0),
         "Card readers": -(lectores * lector_precio if m == "Apr" else 0),
         "Bill validator": -(validador if m == "May" else 0),
         "Decals and penalty": -(oculto_decal_feb if m == "Feb" else 0),
         "Decal renewal": -(decal_julio if m == "Jul" else 0),
         "Compressor": -(compresor if m == "Jul" else 0),
         "Movers and storage": -(mudanza if m == "Sep" else 0)}
    neto = sum(g.values())
    caja += neto
    res[m] = dict(ventas=s, neto=neto, caja=caja, det=g)
    assert caja > 0, (m, caja)

total = {k: sum(res[m]["det"][k] for m in meses) for k in res["Jan"]["det"]}
ventas_anio = total["Sales"]
ganancia = ventas_anio + sum(v for k, v in total.items() if k != "Sales")
caja_final = caja
assert caja_final == capital - precio_brock + ganancia
assert ventas_mes["Dec"] >= libreta_mes             # recién en diciembre llega al número de la libreta
assert all(ventas_mes[m] < libreta_mes for m in meses[:11])    # antes de diciembre nunca llega
enero_por_maquina = round(ventas_mes["Jan"] / n_maquinas)
assert enero_por_maquina == 250 and enero_por_maquina < censo_mes

# ------------------------------------------------------------------ RESUMEN EN CINCO RENGLONES
pl = {"Sales": ventas_anio,
      "Product": total["Product"],
      "Running it": total["Commissions"] + total["Card fees"] + total["Gas"] + total["Insurance"],
      "Setup and gear": total["Startup"] + total["Card readers"] + total["Bill validator"] + total["Decal renewal"],
      "The three hidden costs": total["Decals and penalty"] + total["Compressor"] + total["Movers and storage"]}
assert sum(pl.values()) == ganancia
ocultos = -pl["The three hidden costs"]
falta_recuperar = capital - caja_final
assert falta_recuperar > 0                           # al año no recuperó los ahorros

# ------------------------------------------------------------------ HORAS
horas_ruta, horas_compra, horas_cuentas = 5, 2, 1    # por semana, ilustrativo
horas_extra = 20                                     # sellado, compresor, mudanza
horas_semana = horas_ruta + horas_compra + horas_cuentas
horas = horas_semana * 52 + horas_extra
por_hora = round(ganancia / horas, 2)
minimo_ok = 7.25                                     # Oklahoma (SQ 832 rechazada el 16/6/2026)
promedio_tulsa = 28.40                               # BLS OEWS, mayo 2025, área de Tulsa, todas las ocupaciones
assert 0 < por_hora < minimo_ok

# ------------------------------------------------------------------ DECISIÓN 1: VENDERLE A BROCK
oferta_brock = 6_000                                 # ilustrativo
total_si_vende = caja_final + oferta_brock
ventaja_si_vende = total_si_vende - capital
por_hora_si_vende = round(ventaja_si_vende / horas, 2)
assert 0 < ventaja_si_vende < 1_500

# ------------------------------------------------------------------ DECISIÓN 2: SEGUIR, A MEDIAS CON JEN (año 2, ilustrativo)
venta2_mes = 1_900
venta2 = venta2_mes * 12
reparaciones2 = n_maquinas * 200                     # presupuesto publicado $200-600 por máquina y año
certificado = 25                                     # certificado anual de la LLC
gastos2 = (round(venta2 * cogs_pct) + round(venta2 * .09)                    # comisiones promedio
           + round(venta2 * .65 * pct_tarjeta * fee_tarjeta + 12 * lectores * lector_mes)
           + 12 * nafta_mes + 12 * seguro_mes + decal_julio + reparaciones2 + certificado)
ganancia2 = venta2 - gastos2
mitad2 = ganancia2 // 2
horas_cada = horas_semana * 52 // 2
por_hora2 = round(mitad2 / horas_cada, 2)
assert mitad2 > 2_000 and por_hora2 > minimo_ok

if __name__ == "__main__":
    print("CAPITAL", capital, "| BROCK", precio_brock, f"({por_maquina_brock}/máquina)", "| ARRANQUE", arranque, "=", gasto_arranque, "| sobra", sobra)
    print("LIBRETA", libreta_mes, f"({libreta_por_maquina}/máquina)", "| CENSO/mes", censo_mes, "| ENERO/máquina", enero_por_maquina, "| lata", lata_costo, "->", lata_precio)
    for m, x in res.items(): print(f"{m}  ventas {x['ventas']:>5,} | neto {x['neto']:>6,} | caja {x['caja']:>6,} | " + " ".join(f"{k}={v}" for k, v in x["det"].items() if v and k != "Sales"))
    print("TOTALES", total)
    print("P&L", pl, "| ocultos", ocultos)
    print("AÑO ventas", ventas_anio, "| GANANCIA", ganancia, "| caja final", caja_final, "| falta para recuperar", falta_recuperar)
    print("HORAS", horas, f"({horas_semana}/sem)", "| por hora", por_hora, "| mínimo", minimo_ok, "| Tulsa promedio", promedio_tulsa)
    print("VENDER A BROCK", oferta_brock, "| total", total_si_vende, "| ventaja", ventaja_si_vende, "| por hora", por_hora_si_vende)
    print("AÑO 2 con JEN: ventas", venta2, "| gastos", gastos2, "| ganancia", ganancia2, "| cada una", mitad2, "| horas", horas_cada, "| por hora", por_hora2)
