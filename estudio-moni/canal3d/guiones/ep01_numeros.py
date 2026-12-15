"""Episodio 1 (You Open an Ice Cream Shop): todos los números del guion, calculados acá.
Supuestos ilustrativos dentro de rangos publicados (ver FUENTES al final)."""
ahorro = 60_000
apertura = {"used 12-flavor dipping cabinet": 4_500, "build-out & plumbing": 18_000, "lease deposit + first month": 7_500,
            "POS & card reader": 1_500, "permits & licenses": 2_000, "small equipment": 3_000, "first inventory": 4_000,
            "furniture & sign": 5_000}
gasto_apertura = sum(apertura.values()); reserva = ahorro - gasto_apertura
precio, costo_bola = 5.00, 0.90
margen_bola = precio - costo_bola
fijos = {"rent": 2_500, "staff (2 part-time)": 6_000, "electricity (freezers)": 900, "insurance & other": 600}
fijo_mes = sum(fijos.values())
# ventas por mes (mayo = apertura). pico julio 30.000 (fuente Toast/Restroworks); invierno -60 % vs pico
ventas = {"May": 18_000, "Jun": 26_000, "Jul": 30_000, "Aug": 28_000, "Sep": 19_000, "Oct": 14_000, "Nov": 11_000, "Dec": 12_000, "Jan": 9_000, "Feb": 9_500, "Mar": 13_000, "Apr": 17_000}
food_pct = costo_bola / precio
imprevistos = {"Aug": 3_200}   # se rompe el compresor de la vitrina
res = {}; caja = reserva; acumulado = -gasto_apertura; recupero = None
for m, v in ventas.items():
    g = v - v * food_pct - fijo_mes - imprevistos.get(m, 0)
    caja += g; acumulado += g; res[m] = round(g)
    if recupero is None and acumulado >= 0: recupero = m
anual = sum(res.values())
if __name__ == "__main__":
    print("apertura", gasto_apertura, "reserva", reserva)
    print("margen por bola", margen_bola, "food %", round(food_pct * 100, 1))
    print("fijos/mes", fijo_mes, "bolas para cubrir fijos/mes", round(fijo_mes / margen_bola), "por día", round(fijo_mes / margen_bola / 30))
    for m in ventas: print(m, ventas[m], "→", res[m], "bolas/día", round(ventas[m] / precio / 30))
    print("ganancia año 1", anual, "acumulado vs inversión", round(acumulado), "recupera en", recupero)
    print("caja mínima", min(reserva + sum(list(res.values())[:i + 1]) for i in range(12)))
FUENTES = ["https://www.restroworks.com/blog/how-much-does-it-cost-to-open-an-ice-cream-shop/",
           "https://upmetrics.co/startup-costs/ice-cream-shop", "https://pos.toasttab.com/blog/on-the-line/ice-cream-shop-revenue",
           "https://www.restroworks.com/blog/ice-cream-margins/", "https://dojobusiness.com/blogs/news/ice-cream-shop-food-cost"]
