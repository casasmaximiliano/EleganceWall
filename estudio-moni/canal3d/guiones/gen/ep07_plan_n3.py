# EP07 (expendedoras, Tulsa) · plan de tomas y HUD de las secciones 7–9: LEVEL 6 (la tinta violeta) · YEAR ONE · LEVEL 7, final y cierre.
# Genera guiones/ep07_plan_n3.json. Montos: guiones/ep07_numeros.py (se corre y se compara). Voz: voz/ep07/lineas.json (si cambian los cortes, volver a correr).
# Tomas: escenas/ep07_n3.js (e7c_*). p.ev = segundos desde el inicio de la toma hasta la palabra.
# HUD: caja y un solo gráfico por vez (recibo, barras, callout o la pregunta). Las demás comparaciones son carteles 3D que salen en su palabra.
# El final: después de «Card or coins, Brock.» van el cierre sin voz ni HUD (8,3 s, pantalla final de YouTube); la música sigue y se apaga.
import json, os, subprocess, sys
AQ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SAL = subprocess.run([sys.executable, f'{AQ}/guiones/ep07_numeros.py'], capture_output=True, text=True, check=True).stdout
for x in ("Nov  ventas 1,860 | neto    668 | caja  3,537", "Dec  ventas 2,040 | neto    741 | caja  4,278",
          "'Sales': 20210, 'Product': -9702, 'Running it': -3544, 'Setup and gear': -2341, 'The three hidden costs': -2345",
          "GANANCIA 2278 | caja final 4278", "HORAS 436 (8/sem) | por hora 5.22 | mínimo 7.25 | Tulsa promedio 28.4",
          "total 10278 | ventaja 278 | por hora 0.64", "ventas 22800 | gastos 16107 | ganancia 6693 | cada una 3346 | horas 208 | por hora 16.09"):
    assert x in SAL, x
assert 20210 - 9702 - 3544 - 2341 - 2345 == 2278 and 4278 + 6000 == 10278 and 22800 - 16107 == 6693
LIN = {f"s{r['sec']:02d}_l{r['n']:02d}": r for r in json.load(open(f'{AQ}/voz/ep07/lineas.json')) if 7 <= r['sec'] <= 9}
try:    # posición real de las pausas de la voz, si existe el alineador
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from hora_pausas import reloj
    segp = reloj(LIN, f'{AQ}/voz/ep07')
except ImportError:
    def segp(k, w):
        t = LIN[k]['texto'].lower(); i = t.find(w.lower()); assert i >= 0, (k, w); return LIN[k]['dur'] * i / len(t)

def sub(en, es): return {"en": en, "es": es}
def at(k, w, antes=.05): return round(max(0, segp(k, w) - antes) / LIN[k]['dur'], 4)
def SUBS(k, *ps): return [{**sub(en, es), 'desde': at(k, w) if w else 0} for w, en, es in ps]
def T(toma, v=None, en=0, **p): return {"k": "e7c_" + toma, "p": {**({"v": v} if v else {}), **p}, "en": en}
def cortes(k, *tomas):
    """(palabra|fracción|None, toma, vista, palabra_ev, palabra_ev2, palabra_ev3) → el corte cae en la palabra y ev se mide desde ahí"""
    out = []
    for w, toma, v, *evs in tomas:
        en = 0 if w is None else w if isinstance(w, float) else at(k, w, .15)
        p = {}
        for nom, e in zip(('ev', 'ev2', 'ev3'), evs):
            if e is not None: p[nom] = e if isinstance(e, float) else round(max(.15, segp(k, e) - en * LIN[k]['dur'] + (.12 if w is None else 0)), 2)
        out.append(T(toma, v, en, **p))
    return out
def sfx(s, k=None, w=None, gan=-12, **kw): return {"s": s, "gan": gan, **({"en": at(k, w)} if w else {"en": 0}), **kw}
def quien(n, hasta=2.4, y=690): return {"c": "etiqueta", "mode": "lower", "name": sub(n, n), "icon": "staff" if n == 'JEN' else "you", "color": '#8a4fd6' if n == 'JEN' else '#3f7fb5', "en": .02, "hasta": hasta, "at": {"x": 90, "y": y}}
def rec(id, k, w, title, icon, max, total, hasta, no):
    return {"c": "recibo", "id": id, "en": at(k, w), "mas": -.3, "hasta": hasta, "icon": icon, "no": no, "max": max, "width": 640, "title": title, "totalLabel": total,
            "states": [{"t": 0, "mode": "big", "x": 1650, "y": 36, "s": .58}]}
def rl(id, k, w, icon, ing, esp, v): return {"c": "recibo_linea", "id": id, "icon": icon, "label": sub(ing, esp), "amount": v, "en": at(k, w)}

BAJA = [{"en": 0, "dur": "fin", "gan": -4, "rampa": .3}]   # el remate: música y efectos 4 dB más abajo
L = {}
def linea(k, toma, subt=None, **extra): L[k] = {"toma": toma, **({"sub": subt} if subt else {}), **extra}

# ===================== 7 · LEVEL 6: THE PURPLE INK
k = 's07_l00'
linea(k, cortes(k, (None, 'cocina', 'cuenta'), ('two thousand', 'cocina', 'total', 'two thousand'), ('You hit', 'cocina', 'rodea', 'Once')),
    SUBS(k, (None, 'December:', 'Diciembre:'), ('two thousand', '$2,040', '$2,040'), ('You hit', 'You hit his number. Once.', 'Llegaste a su número. Una vez.')),
    caja=[{"v": 3537, "en": 0}, {"v": 4278, "en": at(k, 'two thousand')}],
    sfx=[sfx("monedas", k, None, -12), sfx("ka_ching", k, 'two thousand', -10), sfx("pop", k, 'Once', -11)])
k = 's07_l01'
linea(k, cortes(k, (None, 'comedor', 'levanta', 'stands'), ("That's how", 'comedor', 'tuniega')),
    SUBS(k, (None, 'At Christmas, Brock stands up.', 'En Navidad, Brock se levanta.'), ("That's how", "That's how you know he wants something.", 'Así sabés que quiere algo.')),
    sfx=[sfx("puerta_campanita", k, None, -14), sfx("pop", k, 'stands', -10)])
k = 's07_l02'
linea(k, cortes(k, (None, 'comedor', 'brockcara'), ("I'll take", 'comedor', 'ofrece'), ('Six thousand', 'comedor', 'cheque')),
    SUBS(k, (None, '“You look tired.', '«Te veo cansada.'), ("I'll take", 'I’ll take it off your hands.', 'Te la saco de encima.'), ('Six thousand', 'Six thousand. Family price.”', 'Seis mil. Precio de familia.»')),
    hud=[quien('BROCK'), {"c": "callout", "at": {"x": 1010, "y": 520}, "dx": 250, "dy": -200, "icon": "cash", "text": sub('$6,000', '$6,000'), "en": at(k, 'Six thousand'), "hasta": "fin"}],
    sfx=[sfx("sello", k, 'Six thousand', -9)])
k = 's07_l03'
linea(k, cortes(k, (None, 'comedor', 'tushock'), ('Now that', 'comedor', 'precios', 'six')),
    SUBS(k, (None, 'You paid $8,000.', 'Pagaste $8,000.'), ('Now that', 'Now he’d like it back for $6,000.', 'Ahora la quiere de vuelta por $6,000.')),
    sfx=[sfx("drain", k, 'six', -14)])
k = 's07_l04'
linea(k, cortes(k, (None, 'comedor', 'levantaj', .1)) + [T('comedor', 'lapicera', round((LIN[k]['dur'] + .1) / LIN[k]['dur'], 3), ev=.55)],
    sub('Your sister puts her pen on the check.', 'Tu hermana deja su lapicera sobre el cheque.'), sfx=[{"s": "click_luz", "en": 1.0, "mas": .65, "gan": -6}], pausa=1.7)
k = 's07_l05'
linea(k, cortes(k, (None, 'comedor', 'jenhabla'), (.55, 'comedor', 'techo')), sub('“Tell them whose handwriting that is, Brock.”', '«Deciles de quién es esa letra, Brock.»'), hud=[quien('JEN', 1.0)])
k = 's07_l06'
linea(k, cortes(k, (None, 'papeles', 'letra'), ('Same loops', 'papeles', 'cerca', 'purple')),
    SUBS(k, (None, 'You open the notebook next to her grocery list.', 'Abrís la libreta al lado de su lista de compras.'), ('Same loops', 'Same loops. Same purple.', 'La misma letra. El mismo violeta.')),
    sfx=[sfx("pop", k, 'You open', -12), sfx("golpe_grave", k, 'purple', -12)], pausa=.6)
k = 's07_l07'
linea(k, cortes(k, (None, 'flash', 'carga'), ('for three', 'flash', 'patada', .7), ('Saturdays', 'flash', 'naranja', 'two nights'), ('He counted', 'flash', 'cuenta', 'money')),
    SUBS(k, (None, '“I ran that route for three years.', '«Hice esa ruta tres años.'), ('Saturdays', 'Saturdays, and two nights.', 'Los sábados y dos noches.'), ('He counted', 'He counted the money.”', 'Él contaba la plata.»')),
    hud=[quien('JEN')], sfx=[sfx("golpe_grave", k, 'three years', -12), sfx("monedas", k, 'money', -10)])
k = 's07_l08'
linea(k, cortes(k, (None, 'papeles', 'dosmil', 'true'), ('The call', 'flash', 'turnos', 'three'), ('and I had', 'flash', 'fuerte', 'back')),
    SUBS(k, (None, '“$2,000 a month was true.', '«Lo de $2,000 por mes era verdad.'), ('The call', 'The call center had three shifts,', 'El call center tenía tres turnos,'), ('and I had', 'and I had a back.”', 'y yo tenía espalda.»')),
    sfx=[sfx("ka_ching", k, None, -14), sfx("pop", k, 'three', -11), sfx("pop", k, 'back', -10)])
k = 's07_l09'
linea(k, cortes(k, (None, 'flash', 'dobla', 'back went'), ("He'd have", 'flash', 'brockmira', 'lift'), ('So he put', 'papeles', 'venta', 'sale'), ('to the closest', 'comedor', 'precios', 0.15)),
    SUBS(k, (None, 'Then her back went.', 'Después se le fue la espalda.'), ("He'd have", 'He’d have had to lift something himself.', 'Iba a tener que levantar algo él.'), ('So he put', 'So he put the route up for sale,', 'Así que puso la ruta en venta,'), ('to the closest', 'to the closest person with savings.', 'a la persona con ahorros más cercana.')),
    sfx=[sfx("golpe_grave", k, 'back went', -7), sfx("sello", k, 'sale', -10)])
k = 's07_l10'
linea(k, cortes(k, (None, 'bote', 'llega')), sub('And bought a boat.', 'Y se compró un bote.'),
    hud=[{"c": "etiqueta", "mode": "lower", "name": sub('ALSO', 'TAMBIÉN'), "sub": sub('ONE USED PONTOON BOAT', 'UN PONTÓN USADO'), "icon": "cart", "en": 0, "hasta": 2.3, "at": {"x": 90, "y": 690}}],
    sfx=[sfx("ding", k, None, -10), sfx("pop", k, None, -10)], pausa=1.9)
k = 's07_l11'
linea(k, cortes(k, (None, 'comedor', 'tupregunta')), sub('Why didn’t you say anything?', '¿Por qué no dijiste nada?'))
k = 's07_l12'
linea(k, cortes(k, (None, 'comedor', 'cumple', 'the machines')), sub('“At my own birthday? I said the machines are fine.”', '«¿En mi propio cumpleaños? Dije que las máquinas andan bien.»'),
    hud=[quien('JEN')], sfx=[sfx("puerta_campanita", k, None, -16)])
k = 's07_l13'
linea(k, cortes(k, (None, 'comedor', 'jencara'), ('Did you', 'comedor', 'tuniega')),
    SUBS(k, (None, '“I didn’t say the word passive.', '«No dije la palabra pasivo.'), ('Did you', 'Did you hear me say passive?”', '¿Me escuchaste decir pasivo?»')))
k = 's07_l14'
linea(k, cortes(k, (None, 'comedor', 'jenrie', 'real'), ('It was just', 'papeles', 'sabados', 'her Saturdays')),
    SUBS(k, (None, 'The money was real.', 'La plata era real.'), ('It was just', 'It was just her Saturdays.', 'Eran sus sábados, nada más.')), sfx=[sfx("ding", k, 'her Saturdays', -12)], pausa=.9)

# ===================== 8 · YEAR ONE: THE REAL P&L
PAUSAS8 = {'s08_l00': .42, 's08_l01': .42, 's08_l02': .42, 's08_l03': .6}
hasta_rec = round(sum(LIN[k]['dur'] + p for k, p in PAUSAS8.items()) - segp('s08_l00', 'twenty thousand') + segp('s08_l04', 'The three') - .5, 2)
k = 's08_l00'
linea(k, cortes(k, (None, 'pl', 'mapa'), ('twenty thousand', 'pl', 'ventas', 'twenty thousand')),
    SUBS(k, (None, 'Here’s your year.', 'Este fue tu año.'), ('twenty thousand', 'Sales: $20,210', 'Ventas: $20,210')),
    hud=[rec("e7c_pl", k, 'twenty thousand', sub('YEAR ONE', 'AÑO UNO'), "receipt", 5, sub('YOU KEEP', 'TE QUEDAN'), hasta_rec, "0701"),
         rl("e7c_pl", k, 'twenty thousand', "income", "Sales", "Ventas", 20210)], sfx=[sfx("ka_ching", k, 'twenty thousand', -10)])
k = 's08_l01'
linea(k, cortes(k, (None, 'pl', 'producto', 'nine thousand'), ('Commissions', 'pl', 'corrida', 'card', 'gas', 'insurance')),
    SUBS(k, (None, 'Product takes…', 'El producto se lleva…'), ('nine thousand', 'Product: −$9,702', 'Producto: −$9,702'), ('Commissions', 'Commissions, card fees, gas, insurance…', 'Comisiones, tarjetas, nafta, seguro…'), ('three thousand five', '…−$3,544', '…−$3,544')),
    hud=[rl("e7c_pl", k, 'nine thousand', "cart", "Product", "Producto", -9702), rl("e7c_pl", k, 'three thousand five', "truck", "Running it", "Operación", -3544)],
    sfx=[sfx("drain", k, 'nine thousand', -14), sfx("pop", k, 'card'), sfx("pop", k, 'gas'), sfx("golpe_grave", k, 'three thousand five', -13)])
k = 's08_l02'
linea(k, cortes(k, (None, 'pl', 'equipo', 'card readers', 'a bill reader', 'decals')) + [T('pl', 'equipo', .68, ev=0.1, ev2=0.1, ev3=0.1, cerca=True)],
    SUBS(k, (None, 'Setup, card readers, a bill reader, July’s decals…', 'Arranque, lectores, billetero, calcos de julio…'), ('two thousand three hundred', 'Setup and gear: −$2,341', 'Arranque y equipo: −$2,341')),
    hud=[rl("e7c_pl", k, 'two thousand three hundred', "build", "Setup and gear", "Equipo", -2341)],
    sfx=[sfx("pop", k, 'card readers'), sfx("pop", k, 'a bill reader'), sfx("pop", k, 'decals'), sfx("sello", k, 'two thousand three hundred', -10)])
k = 's08_l03'
linea(k, cortes(k, (None, 'pl', 'ocultos', 'sticker', 'thermometer', 'padlock')) + [T('pl', 'ocultos', .72, ev=0.1, ev2=0.1, ev3=0.1, cerca=True)],
    SUBS(k, (None, 'The sticker, the thermometer, the padlock:', 'La calco, el termómetro, el candado:'), ('two thousand', 'Hidden costs: −$2,345', 'Costos ocultos: −$2,345')),
    hud=[rl("e7c_pl", k, 'two thousand', "alert", "Hidden costs", "Costos ocultos", -2345)],
    sfx=[sfx("pop", k, 'sticker'), sfx("pop", k, 'thermometer'), sfx("pop", k, 'padlock'), sfx("golpe_grave", k, 'two thousand', -9)], pausa=PAUSAS8['s08_l03'])
k = 's08_l04'
linea(k, cortes(k, (None, 'pl', 'queda', 'two thousand two'), ('The three', 'pl', 'ocultos')),
    SUBS(k, (None, 'You keep…', 'Te quedan…'), ('two thousand two', '$2,278, before income taxes', '$2,278, antes de Ganancias'), ('The three', 'The three hidden costs got paid better than you.', 'Los costos ocultos cobraron mejor que vos.')),
    hud=[{"c": "barras", "en": at(k, 'The three'), "hasta": 3.4, "x": 960, "y": 480, "w": 720, "h": 600,
          "items": [{"v": 2345, "icon": "alert", "color": "#d8343f", "label": sub('Hidden', 'Ocultos')}, {"v": 2278, "icon": "you", "color": "#2FAE74", "label": sub('You', 'Vos')}]}],
    sfx=[sfx("ka_ching", k, 'two thousand two', -11), sfx("golpe_grave", k, 'The three', -7)], pausa=2.0)
L[k]['toma'][1]['p'] = {"v": "ocultos", "mudo": True}
k = 's08_l05'
linea(k, cortes(k, (None, 'cajas', 'diez', 'ten thousand'), ('You have', 'cajas', 'banco', 'four thousand'), ('The rest', 'cajas', 'cajas', 'five')),
    SUBS(k, (None, 'You started with $10,000.', 'Empezaste con $10,000.'), ('You have', 'You have $4,278 in the bank.', 'Tenés $4,278 en el banco.'), ('The rest', 'The rest is five metal boxes around Tulsa.', 'El resto son cinco cajas de metal por Tulsa.')),
    hud=[{"c": "callout", "at": {"x": 900, "y": 610}, "dx": 190, "dy": -260, "icon": "bank", "text": sub('CASH $4,278 of $10,000', 'CAJA $4,278 de $10,000'), "en": at(k, 'four thousand'), "hasta": 2.4}],
    sfx=[sfx("monedas", k, 'ten thousand', -10), sfx("pop", k, 'four thousand'), sfx("golpe_grave", k, 'five', -12)])
k = 's08_l06'
linea(k, cortes(k, (None, 'horas', 'reloj', 'four hundred'), ("That's five", 'horas', 'hora', 'five dollars'), ("Oklahoma", 'horas', 'barras', 0.15, 'seven twenty-five'), ('The average', 'horas', 'barras', 0.1, 0.1, 'twenty-eight')),
    SUBS(k, (None, 'About 436 hours.', 'Unas 436 horas.'), ("That's five", '$5.22 an hour.', '$5.22 la hora.'), ("Oklahoma", "Oklahoma's minimum wage: $7.25", 'Salario mínimo de Oklahoma: $7.25'), ('The average', 'The average job in Tulsa: $28.40', 'El empleo promedio en Tulsa: $28.40')),
    sfx=[sfx("tic_tac", k, None, -14, hasta=2.0), sfx("drain", k, 'five dollars', -12), sfx("pop", k, 'seven twenty-five'), sfx("ding", k, 'twenty-eight', -10)], pausa=.6)
k = 's08_l07'
linea(k, cortes(k, (None, 'cocina', 'suspiro', 'passive')), sub('So much for passive.', 'Adiós ingreso pasivo.'), sfx=[sfx("drain", k, 'passive', -14)], pausa=.5,
    fondo_gan=[{'en': 1.0, 'dur': 1.4, 'gan': -30, 'rampa': .3}])

# ===================== 9 · LEVEL 7: THE DECISION
k = 's09_l00'
linea(k, cortes(k, (None, 'comedor', 'dos')), sub('Now there are two things on the table.', 'Ahora hay dos cosas sobre la mesa.'))
k = 's09_l01'
RS = "linea:s09_l02"
linea(k, cortes(k, (None, 'cuenta', 'cheque'), ('ten thousand', 'cuenta', 'banco', .2, .9), ("That's two", 'cuenta', 'adelante', 'two hundred seventy-eight dollars'),
                (.52, 'comedor', 'tushock'), ('About sixty', 'cuenta', 'hora', 'sixty-four'), ('But no', 'cuenta', 'soda', 'warm')),
    SUBS(k, (None, 'Take the check…', 'Agarrás el cheque…'), ('ten thousand', 'and you walk away with $10,278', 'y te vas con $10,278'), ("That's two", '$278 ahead, for a year of Saturdays', '$278 de ventaja por un año de sábados'), ('About sixty', 'About $0.64 an hour.', 'Unos $0.64 la hora.'), ('But no', 'But no more warm sodas.', 'Pero se acabaron las gaseosas calientes.')),
    hud=[rec("e7c_venta", k, 'Take', sub('SELL TO BROCK', 'VENDERLE A BROCK'), "cash", 2, sub('YOU WALK WITH', 'TE VAS CON'), RS, "0702"),
         rl("e7c_venta", k, 'Take', "bank", "In the bank", "En el banco", 4278), rl("e7c_venta", k, 'ten thousand', "cash", "Brock's check", "Cheque de Brock", 6000)],
    sfx=[sfx("sello", k, None, -10), sfx("ka_ching", k, 'ten thousand', -10), sfx("pop", k, 'sixty-four'), sfx("drain", k, 'warm', -14)])
k = 's09_l02'
linea(k, cortes(k, (None, 'comedor', 'servilleta', 'Jen'), ('Jen wants', 'comedor', 'mitad', 'half')),
    SUBS(k, (None, 'Or keep it.', 'O te la quedás.'), ('Jen wants', 'Jen wants half.', 'Jen quiere la mitad.')), sfx=[sfx("click_luz", k, None, -8), sfx("pop", k, 'half', -10)], pausa=.6)
k = 's09_l03'
linea(k, cortes(k, (None, 'comedor', 'jencara'), ('I can count', 'comedor', 'jencuenta', 'count', 'shop', 'orange'), ('You lift', 'equipo', 'cargas')),
    SUBS(k, (None, '“I can’t lift.', '«Yo no puedo levantar.'), ('I can count', 'I can count, shop, and remember who likes orange.', 'Puedo contar, comprar y acordarme a quién le gusta la naranja.'), ('You lift', 'You lift.”', 'Vos cargás.»')),
    hud=[quien('JEN')], sfx=[sfx("monedas", k, 'count', -12), sfx("pop", k, 'orange', -11)], pausa=1.0)
k = 's09_l04'
linea(k, cortes(k, (None, 'cuenta', 'venta2'), ('and leaves', 'cuenta', 'queda2', 'six thousand'), ("That's three", 'cuenta', 'cada', 'three thousand three')),
    SUBS(k, (None, 'In this story, a normal second year…', 'En esta historia, un segundo año normal…'), ('twenty-two', 'sells $22,800', 'vende $22,800'), ('and leaves', 'and leaves $6,693 before taxes.', 'y deja $6,693 antes de impuestos.'), ("That's three", '$3,346 each.', '$3,346 para cada una.')),
    hud=[rec("e7c_dos", k, 'twenty-two', sub('YEAR TWO · ESTIMATE', 'AÑO DOS · ESTIMADO'), "calendar", 2, sub('PROFIT', 'GANANCIA'), "linea:s09_l05", "0703"),
         rl("e7c_dos", k, 'twenty-two', "income", "Sales", "Ventas", 22800), rl("e7c_dos", k, 'six thousand', "cart", "Costs", "Costos", -16107)],
    sfx=[sfx("ka_ching", k, 'twenty-two', -10), sfx("sello", k, 'six thousand', -10), sfx("pop", k, 'three thousand three')])
k = 's09_l05'
linea(k, cortes(k, (None, 'equipo', 'juntos', 'work'), ('goes to', 'equipo', 'cargas'), ('If nothing', 'equipo', 'candado', 'padlocked')),
    SUBS(k, (None, 'Split the work,', 'Repartís el trabajo,'), ('your hour', 'and your hour goes to about $16.', 'y tu hora pasa a unos $16.'), ('If nothing', 'If nothing else gets padlocked.', 'Si no le ponen candado a nada más.')),
    hud=[{"c": "callout", "at": {"x": 1000, "y": 300}, "dx": 250, "dy": -110, "icon": "clock", "text": sub('$16.09/h each', '$16.09/h cada una'), "en": at(k, 'sixteen'), "hasta": 1.4}],
    sfx=[sfx("pop", k, 'sixteen'), sfx("golpe_grave", k, 'padlocked', -9)], pausa=.6)
k = 's09_l06'
d6 = LIN[k]['dur']
linea(k, cortes(k, (None, 'comedor', 'dos'), ('One,', 'comedor', 'elige', 'One,', 'Two,'), ('Two,', 'comedor', 'elige', 0.1, 0.1), ('Put your', 'comedor', 'miran', 0.6)),
    SUBS(k, (None, 'So what do you do?', '¿Y vos qué hacés?'), ('One,', '1: take the $6,000 and get your savings back.', '1: agarrás los $6,000 y recuperás tus ahorros.'), ('Two,', '2: keep the route, split it with your sister.', '2: seguís y la repartís con tu hermana.'), ('Put your', 'Put your number in the comments.', 'Dejá tu número en los comentarios.')),
    hud=[{"c": "pregunta", "en": at(k, 'Put your'), "mas": -.1, "hasta": 2.4, "y": 390, "icon": "question", "q": sub('What do you do?', '¿Qué hacés?'), "disclaimer": False,
          
          "options": [{"icon": "cash", "color": "#2FAE74"}, {"icon": "staff", "color": "#8a4fd6"}]},
         {"c": "fuentes", "en": at(k, 'Put your'), "mas": .3, "hasta": 2.0, "bottom": 180, "text": sub('Illustrative story · Not financial advice', 'Historia ilustrativa · No es asesoramiento financiero')}],
    sfx=[sfx("pop", k, 'One,'), sfx("pop", k, 'Two,'), sfx("ding", k, 'Put your', -10)], pausa=1.6)
k = 's09_l07'
linea(k, cortes(k, (None, 'comedor', 'para'), (.66, 'comedor', 'bolsillos', 0.3)), sub('On your way out, Brock stops at the machine.', 'Cuando te vas, Brock frena frente a la máquina.'))
k = 's09_l08'
linea(k, cortes(k, (None, 'comedor', 'pide'), ('Family', 'comedor', 'pidemaq', 'Family')),
    SUBS(k, (None, '“Can I get a Snickers?', '«¿Me das un Snickers?'), ('Family', 'Family price.”', 'Precio de familia.»')), hud=[quien('BROCK', 2.0)], fondo_gan=BAJA)
k = 's09_l09'
D9 = LIN[k]['dur']; ESP = 1.25; FIN = 8.3     # ESP: la cara de Brock después del remate; FIN: el cierre sin voz
linea(k, cortes(k, (None, 'comedor', 'senala'), (round((D9 + .1) / D9, 3), 'comedor', 'mira')) + [T('cierre', None, round((D9 + ESP) / D9, 4))],
    sub('“Card or coins, Brock.”', '«Tarjeta o monedas, Brock.»'), hud=[quien('JEN', 1.5)], fondo_gan=BAJA,
    sfx=[sfx("ding", k, None, -16), {"s": "whoosh", "en": 1.0, "mas": ESP - .1, "gan": -14}], pausa=round(ESP + FIN - 1.5, 2))

def nivel(n, icon, en, es, toma, p, mas=0): return {"dur": 2.4 + mas, "toma": toma, "p": p,
    "hud": [{"c": "nivel", "n": n, "icon": icon, "sub": sub(en, es), "of": 7, "mas": mas, "dur": 2.4}], "sfx": [{"s": "whoosh", "mas": mas}, {"s": "stinger_nivel", "mas": mas + .1}]}
L['s09_l06']['toma'][2]['p']['cerca'] = True
S = {"7": {"musica": "tema_invierno", "musica_gan": -5, "antes": nivel(6, "receipt", 'DECEMBER', 'DICIEMBRE', "e7c_cocina", {"v": "cuenta"})},
     "8": {"musica": "tema_apertura", "musica_gan": -9},
     "9": {"musica": "tema_cierre", "musica_gan": -4, "antes": nivel(7, "scale", 'YEAR TWO', 'AÑO DOS', "e7c_comedor", {"v": "dos"})}}

assert set(L) == set(LIN), set(LIN) ^ set(L)
for k, v in L.items():
    e = [t['en'] for t in v['toma']]
    assert e == sorted(e), (k, e)
json.dump({"opciones": {"cerrar_en_corte": True, "caja_fuera_al_final": True}, "secciones": S, "lineas": L}, open(f'{AQ}/guiones/ep07_plan_n3.json', 'w'), ensure_ascii=False, indent=1)
n = sum(len(v['toma']) for v in L.values()); d = sum(r['dur'] for r in LIN.values())
print(f'{len(L)} líneas · {n} tomas + 2 de nivel · voz {d:.0f} s · {d / n:.2f} s por toma')
