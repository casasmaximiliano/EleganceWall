"""Plan de títulos y horarios del 8/12/2026 al 3/1/2027 (período congelado del MANUAL.md).
Solo títulos y horarios. Los guiones, cifras y videos se hacen el día anterior a cada publicación,
con datos actuales y verificados. Una X en un título es una cifra que se calcula ese día.
Genera plan/plan_titulos.md:  python3 plan/plan_titulos.py
"""
import datetime as dt, pathlib

# Playlists fijas
PL = {"G": "Cuánto gana", "T": "Precios que te engañan", "C": "Lo que cuesta de verdad", "E": "Empresas por dentro"}

# Largos: lunes, miércoles, viernes y domingo a las 18:00. (fecha, título A, título B en lista, playlist)
LARGOS = [
 ("2026-12-09", "Delivery: cuánto gastás por año en pedir por app (y cuánto se queda la app)", "7 cobros del delivery que pagás sin darte cuenta", "C"),
 ("2026-12-11", "Cuánto gana Messi por día, por hora y por minuto", "5 cifras de Messi que no vas a poder creer", "G"),
 ("2026-12-13", "Por qué todo cuesta $9,99: los trucos de precios que te hacen gastar más", "6 trucos de precios que te hacen gastar de más (y cómo esquivarlos)", "T"),
 ("2026-12-14", "Gastos hormiga: cuánto te sacan por año sin que te des cuenta", "Los 7 gastos hormiga que más plata te sacan por año", "C"),
 ("2026-12-16", "Aguinaldo: cómo no gastarlo en una semana", "5 reglas para que el aguinaldo te dure hasta marzo", "C"),
 ("2026-12-18", "Cuánto gana de verdad un kiosco con cada cosa que comprás", "8 cosas del kiosco y cuánto gana con cada una", "E"),
 ("2026-12-20", "Cuánto cuesta de verdad la Navidad (y en qué se va la plata)", "9 gastos de Navidad que podés recortar sin que nadie lo note", "C"),
 ("2026-12-21", "Trucos del supermercado para que gastes más", "9 trucos del súper que las familias ahorradoras esquivan", "T"),
 ("2026-12-23", "Suscripciones: cuánto pagás por año sin darte cuenta", "5 reglas para no pagar suscripciones que no usás", "C"),
 ("2026-12-25", "Cuánto ganan por día los futbolistas mejor pagados del mundo", "Los 10 futbolistas que más ganan por día en 2026", "G"),
 ("2026-12-27", "Cosas que dejé de comprar y no extraño (y cuánto ahorré por año)", "12 cosas que dejé de comprar y no extraño", "C"),
 ("2026-12-28", "McDonald's no gana plata con hamburguesas: cómo gana de verdad", "5 negocios de McDonald's que no son la hamburguesa", "E"),
 ("2026-12-30", "Hábitos de la gente que siempre llega a fin de mes", "10 hábitos de la gente que siempre llega a fin de mes", "C"),
 ("2027-01-01", "Cuánto vas a gastar en 2027 sin darte cuenta (y cómo frenarlo)", "7 gastos de 2027 que podés frenar desde hoy", "C"),
 ("2027-01-03", "Cuánto cuestan de verdad las vacaciones de verano", "8 gastos de las vacaciones que nadie calcula", "C"),
]

# Shorts: 4 por día. Cada uno (título, playlist). Orden = orden de los horarios del día.
SH = {
 "2026-12-08": [("El envase chico me cobra 50 % más 🧴","T"),("Junté puntos un año y me alcanzó para $60 💳","T"),("La impresora salió $60. La tinta, $210 por año 🖨️","E")],
 "2026-12-09": [("“Solo por hoy”… todos los días ⏳","T"),("Pagué más de $55 la hora para no caminar 10 minutos 🛵","C"),("La pantalla me pidió 20 % de propina por un café 🧾","T"),("Pagué $80 de garantía por una tele de $500 📺","T")],
 "2026-12-10": [("Cuánto gana Bad Bunny por concierto 🎤","G"),("La “tarifa de servicio” que nadie lee 🧾","T"),("El café de todos los días me cuesta un viaje ☕","C"),("Cuánto se queda la app de cada pedido 📱","E")],
 "2026-12-11": [("Messi gana tu sueldo mientras mirás esto ⚽","G"),("La camiseta de $X: cuánto se queda el club 👕","E"),("Llenar el álbum del Mundial me costó $X 📒","C"),("Cuánto gana un árbitro del Mundial ⚽","G")],
 "2026-12-12": [("El agua del aeropuerto cuesta X veces más ✈️","T"),("El estacionamiento me costó más que la película 🚗","C"),("Cuánto gana un streamer por cada donación 🎮","G"),("La leche del kiosco vs. la del súper 🥛","T")],
 "2026-12-13": [("“Hasta 70 % off”… y casi nada está al 70 🏷️","T"),("El precio por kilo que nadie mira ⚖️","T"),("Mismo shampoo, X % más caro por ser rosa 🧴","T"),("“Llevá 3, pagá 2”: la cuenta que no hacés 🛒","T")],
 "2026-12-14": [("El snack de la máquina del trabajo: $X al año 🍫","C"),("El taxi de 5 cuadras me costó $X al año 🚕","C"),("Las comisiones que me cobra la billetera virtual 📱","C"),("El chicle de todos los días suma $X 🍬","C")],
 "2026-12-15": [("Cuánto gana Cristiano por minuto de partido ⚽","G"),("Cuánto gana Netflix con tu cuenta compartida 📺","E"),("El regalo del amigo invisible me salió $X 🎁","C"),("La luz del arbolito cuesta $X al mes 🎄","C")],
 "2026-12-16": [("Cobré el aguinaldo y en 7 días no quedaba nada 💸","C"),("Cuánto cuesta el aguinaldo en cuotas 💳","T"),("El “me lo merezco” del aguinaldo 🛍️","C"),("Cuánto gana un Papá Noel de shopping 🎅","G")],
 "2026-12-17": [("Cuánto gana Coca-Cola con una lata 🥤","E"),("El pan dulce de $X: cuánto es de verdad 🍞","C"),("Por qué el turrón sube en diciembre 🍫","T"),("Cuánto gana Spotify por cada canción que escuchás 🎧","E")],
 "2026-12-18": [("Lo que gana el kiosco con tu alfajor 🍪","E"),("Los $2 del kiosco que suman $X al año 🏪","C"),("Por qué el kiosco abre a las 3 de la mañana 🌙","E"),("El kiosco cobra X % más que el súper 🛒","T")],
 "2026-12-19": [("Cuánto gana Shakira por concierto 🎤","G"),("El delivery de la cena de Navidad me salió $X 🍗","C"),("Cuánto gana un influencer por un posteo 📸","G"),("El juguete de $X que dura 2 días 🧸","C")],
 "2026-12-20": [("La cena de Navidad cuesta $X por persona 🎄","C"),("Los regalos de último momento cuestan X % más 🎁","T"),("Cuánto gastamos en pirotecnia en una noche 🎆","C"),("El papel de regalo más caro que el regalo 🎀","C")],
 "2026-12-21": [("La góndola del medio está a tu altura a propósito 🛒","T"),("El pan recién horneado que te hace comprar más 🥖","T"),("Por qué la leche está al fondo del súper 🥛","T"),("El carrito grande que te hace gastar X % más 🛒","T")],
 "2026-12-22": [("Cuánto gana Mercado Libre con tu compra 📦","E"),("Cuánto gana un taxista por viaje 🚕","G"),("El último día de compras navideñas: X % más caro 🎁","T"),("Cuánto gana Apple con cada iPhone 📱","E")],
 "2026-12-23": [("La prueba gratis que se cobra sola 📱","C"),("Pago 3 plataformas y miro 1 📺","C"),("Cuánto gana Netflix por cada suscriptor 📺","E"),("La suscripción del gimnasio de enero 🏋️","C")],
 "2026-12-24": [("Cuánto gana Papá Noel según los economistas 🎅","G"),("La sidra de $X: cuánto es de verdad la botella 🍾","C"),("El último regalo me costó el doble 🎁","T"),("Cuánto se gasta en Nochebuena en Argentina 🎄","C")],
 "2026-12-25": [("Cuánto gana Mbappé por día ⚽","G"),("Cuánto gana Haaland por gol ⚽","G"),("Lo que sobró de Navidad cuesta $X 🍗","C"),("Cuánto gana Vinícius por partido ⚽","G")],
 "2026-12-26": [("El cambio de regalo que te hace gastar más 🔁","T"),("Las rebajas del 26 que no son rebajas 🏷️","T"),("Cuánto vale el regalo que no te gustó 🎁","C"),("Cuánto gana Amazon por segundo 📦","E")],
 "2026-12-27": [("Dejé de comprar agua embotellada: $X al año 💧","C"),("Dejé el delivery 30 días: cuánto ahorré 🛵","C"),("Dejé el café de afuera un mes ☕","C"),("Dejé de comprar en cuotas 💳","C")],
 "2026-12-28": [("McDonald's gana más con el terreno que con la hamburguesa 🍔","E"),("Cuánto gana McDonald's por segundo 🍟","E"),("Por qué el helado de McDonald's siempre está roto 🍦","E"),("Cuánto gana un franquiciado de comida rápida 🍔","G")],
 "2026-12-29": [("Cuánto gana Elon Musk por segundo 🚀","G"),("El brindis de Año Nuevo me salió $X 🥂","C"),("La ropa blanca de Año Nuevo que usás una vez 👕","C"),("Cuánto gana un DJ en Año Nuevo 🎧","G")],
 "2026-12-30": [("Lo que hace distinto el que siempre llega a fin de mes 📅","C"),("El que siempre tiene plata no hace esto 🙅","C"),("La regla de las 24 horas antes de comprar ⏱️","C"),("Cuánto ahorrás si cocinás 4 días por semana 🍳","C")],
 "2026-12-31": [("Lo que gastamos en una noche de Año Nuevo 🎆","C"),("Cuánto gana un restaurante el 31 🍽️","E"),("Los propósitos de Año Nuevo que cuestan plata 📋","C"),("El taxi del 1 de enero a las 4 de la mañana 🚕","T")],
 "2027-01-01": [("Lo que vas a gastar en 2027 en café ☕","C"),("Tus suscripciones de 2027, sumadas 📱","C"),("Cuánto te sale el delivery en un año 🛵","C"),("2027: la cuenta del kiosco anual 🏪","C")],
 "2027-01-02": [("Cuánto gana un guardavidas en temporada 🏖️","G"),("La sombrilla de playa de $X por día ⛱️","C"),("Cuánto gana un heladero en la costa 🍦","G"),("El agua en la playa cuesta X veces más 💧","T")],
 "2027-01-03": [("Vacaciones en cuotas: lo que pagás en marzo ✈️","T"),("El “ya que estamos” de las vacaciones 🧳","C"),("La valija extra en el avión: $X ✈️","T"),("Cuánto cuesta un día en la costa para 4 personas 🏖️","C")],
}

def slots(d):
    larg = d.weekday() in (0, 2, 4, 6)
    first = "14:00" if d.weekday() >= 5 else "13:00"
    return [first, "18:30", "19:30", "21:30"] if larg else [first, "16:00", "19:30", "21:30"]

L = {x[0]: x for x in LARGOS}
out = ["# Plan de títulos y horarios · 8/12/2026 al 3/1/2027", "",
       "Generado por `plan/plan_titulos.py`. Solo títulos y horarios (hora de Argentina).",
       "- Los guiones y videos se hacen **el día anterior**, con datos actuales y verificados. Una **X** es una cifra que se calcula ese día; si un dato no se puede verificar, cambia el título.",
       "- **Prueba de la semana:** cada Short dice **C** (13 a 16 s) o **L** (21 a 24 s). Dos y dos por día, alternando horarios. Empieza el 10/12 (lo del 8 y el 9/12 ya está hecho).",
       "- El Short de las 18:30 ya no sale del largo: es un Short normal que en Video relacionado apunta al largo del día.",
       "- **Playlists:** " + ", ".join(PL.values()) + ".", ""]
d = dt.date(2026, 12, 8); last_long = None; n = 0
while d <= dt.date(2027, 1, 3):
    k = d.isoformat(); dias = "lun mar mié jue vie sáb dom".split()[d.weekday()]
    out.append(f"## {dias} {d.day}/{d.month}")
    out.append("| Hora | Tipo | Título | Dur. | Playlist | Video relacionado |"); out.append("|---|---|---|---|---|---|")
    s = ["13:00", "19:30", "21:30"] if k == "2026-12-08" else slots(d); items = [(h, "short", t) for h, t in zip(s, SH[k])]
    if k in L: items.insert(1, ("18:00", "largo", None))
    for h, tipo, it in items:
        if tipo == "largo":
            _, a, b, p = L[k]; out.append(f"| {h} | **Largo** | **A:** {a}<br>**B:** {b} | 8–10 min | {PL[p]} | — |"); last_long = a; continue
        t, p = it; n += 1
        hecho = d <= dt.date(2026, 12, 9) and "caminar" not in t
        dur = "ya hecho" if hecho else "C" if (n % 2 == 1) == (d.toordinal() % 2 == 0) else "L"
        prev = [x for x in LARGOS if x[0] < k or (x[0] == k and h > "18:00")]
        same = [x for x in prev if x[3] == p]
        rel = L[k][1] if (h == "18:30" and k in L) else (same or prev or [(0, "—")])[-1][1]
        out.append(f"| {h} | Short | {t} | {dur} | {PL[p]} | {rel or '—'} |")
    out.append(""); d += dt.timedelta(days=1)
pathlib.Path(__file__).with_suffix(".md").write_text("\n".join(out))
print(n, "Shorts,", len(LARGOS), "largos")
