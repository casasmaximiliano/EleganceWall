# EP06 (cleaning business, Louisville) · plan de tomas y HUD de las secciones 7–9: LEVEL 6 (el cajón) · YEAR ONE · LEVEL 7 y final.
# Genera guiones/ep06_plan_n3.json. Montos: guiones/ep06_numeros.py (se corre y se compara). Voz: voz/ep06/lineas.json (si cambian los cortes, volver a correr).
# Tomas: escenas/ep06_n3.js (e6c_*). p.ev = segundos desde el inicio de la toma hasta la palabra.
# Gráficos HUD: solo caja, recibo y la pregunta. Las comparaciones (escritorio, Tasha, horas) son carteles 3D que salen en su palabra.
import json, os, subprocess, sys
AQ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hora_pausas import reloj
SAL = subprocess.run([sys.executable, f'{AQ}/guiones/ep06_numeros.py'], capture_output=True, text=True, check=True).stdout
for x in ('caja  27,565', 'caja  32,070', 'caja  36,677', 'GANANCIA 36177', "'Sales': 45240, 'Running costs': -5295, 'Protection and fees': -1107, 'The three hidden costs': -2661",
          'SE 4725 KY 1170 LOU 736 = 6631', 'LIMPIO 29546 | escritorio limpio 28837 | ventaja 709', 'HORAS 1802 | por hora 20.08', 'horas/sem dic 45',
          'sueldo 23400 | fijo 27108', 'empate 18 | 24 casas 9410 | 12 casas -8849'):
    assert x in SAL, x
assert 23400 + 2340 + 12 * 114 == 27108
LIN = {f"s{r['sec']:02d}_l{r['n']:02d}": r for r in json.load(open(f'{AQ}/voz/ep06/lineas.json')) if 7 <= r['sec'] <= 9}
segp = reloj(LIN, f'{AQ}/voz/ep06')

AZ = '#5AA9E6'
def sub(en, es): return {"en": en, "es": es}
def at(k, w, antes=.05): return round(max(0, segp(k, w) - antes) / LIN[k]['dur'], 4)
def SUBS(k, *ps): return [{**sub(en, es), 'desde': at(k, w) if w else 0} for w, en, es in ps]
def T(toma, v=None, en=0, **p): return {"k": "e6c_" + toma, "p": {**({"v": v} if v else {}), **p}, "en": en}
def cortes(k, *tomas):
    """tomas: (palabra|fracción|None, toma, vista, palabra_ev, palabra_ev2, palabra_ev3) → el corte cae en la palabra y ev se mide desde ahí"""
    out = []
    for w, toma, v, *evs in tomas:
        en = 0 if w is None else w if isinstance(w, float) else at(k, w, .15)
        p = {}
        for nom, e in zip(('ev', 'ev2', 'ev3'), evs):
            if e is not None: p[nom] = e if isinstance(e, float) else round(max(.15, segp(k, e) - en * LIN[k]['dur'] + (.12 if w is None else 0)), 2)
        out.append(T(toma, v, en, **p))
    return out
def sfx(s, k=None, w=None, gan=-12, **kw): return {"s": s, "gan": gan, **({"en": at(k, w)} if w else {"en": 0}), **kw}
def quien(n, icon='staff'): return {"c": "etiqueta", "mode": "lower", "name": sub(n, n), "icon": icon, "color": AZ, "en": .02, "hasta": "fin", "at": {"x": 90, "y": 690}}
def rec(id, k, w, hasta, title, icon, max, total):
    return {"c": "recibo", "id": id, "en": at(k, w), "mas": -.3, "hasta": hasta, "icon": icon, "no": "0601", "max": max, "width": 640, "title": title, "totalLabel": total,
            "states": [{"t": 0, "mode": "big", "x": 1650, "y": 36, "s": .58}]}
def rl(id, k, w, icon, ing, esp, v): return {"c": "recibo_linea", "id": id, "icon": icon, "label": sub(ing, esp), "amount": v, "en": at(k, w)}

L = {}
def linea(k, toma, subt=None, **extra): L[k] = {"toma": toma, **({"sub": subt} if subt else {}), **extra}

# ===================== 7 · LEVEL 6: THE DRAWER
k = 's07_l00'
linea(k, cortes(k, (None, 'diciembre', 'nov', 'thirty-four'), ('December', 'diciembre', 'dic', .2), ('thirty-six', 'diciembre', 'agenda', .7), ('and a brace', 'diciembre', 'muneca', 'brace')),
    SUBS(k, (None, 'November: 34 houses', 'Noviembre: 34 casas'), ('December', 'December: 36', 'Diciembre: 36'), ('and a brace', '…and a brace on your wrist', '…y una muñequera')),
    caja=[{"v": 27565, "en": 0}, {"v": 32070, "en": at(k, 'thirty-four')}, {"v": 36677, "en": at(k, 'thirty-six')}],
    sfx=[sfx("monedas", k, 'thirty-four'), sfx("monedas", k, 'thirty-six'), sfx("pop", k, 'brace')])
k = 's07_l01'
linea(k, cortes(k, (None, 'agencia', 'puerta'), ('Four', 'agencia', 'reloj', 'fifty-five'), ('Exactly', 'agencia', 'camina'), ('You slap', 'agencia', 'golpe', 'slap')),
    SUBS(k, (None, 'First Friday of January', 'Primer viernes de enero'), ('Four', '4:55 p.m.', '4:55 p. m.'), ('Exactly', 'Exactly one year.', 'Exactamente un año.'), ('You slap', "One sheet of paper on Gail's desk", 'Una hoja en el escritorio de Gail')),
    sfx=[sfx("puerta_campanita", k, None, -10), sfx("tic_tac", k, 'Four', -14, hasta=1.6), sfx("sello", k, 'slap', -6)])
k = 's07_l02'
linea(k, cortes(k, (None, 'agencia', 'hoja'), ('Your year', 'agencia', 'orgullo'), ("You've", 'ducha', 'propia'), ('Other', 'ducha', 'ajena')),
    SUBS(k, ('Your year', 'Your year, before your income taxes', 'Tu año, antes de Ganancias'), ("You've", "You've rehearsed this in the shower.", 'Lo ensayaste en la ducha.'), ('Other', "Other people's showers.", 'Duchas ajenas.')),
    sfx=[sfx("ka_ching", k, None, -10), sfx("pop", k, 'Other', -11)])
k = 's07_l03'
linea(k, cortes(k, (None, 'agencia', 'lee'), ('She doesn', 'agencia', 'seria'), ('She opens', 'agencia', 'cajon', 'drawer'), ('and takes', 'agencia', 'saca', 'yellow'), ('It says', 'agencia', 'imancu')),
    SUBS(k, (None, 'She reads it twice.', 'La lee dos veces.'), ('She doesn', "She doesn't laugh.", 'No se ríe.'), ('She opens', 'She opens the drawer…', 'Abre el cajón…'), ('and takes', 'an old ledger and a car magnet', 'un cuaderno viejo y un imán'), ('It says', "“Gail's Shine”", '«Gail’s Shine»')),
    sfx=[sfx("click_luz", k, 'drawer', -7), sfx("pop", k, 'yellow', -10), sfx("golpe_grave", k, 'It says', -12)])
k = 's07_l04'
linea(k, cortes(k, (None, 'agencia', 'habla'), ('I had', 'recuerdo', 'dolares', 'four hundred'), (1.04, 'agencia', 'libreta')),
    SUBS(k, (None, 'Twenty years ago.', 'Hace veinte años.'), ('I had', 'I had $400.', 'Tenía $400.')),
    hud=[quien('GAIL')], pausa=1.9, sfx=[sfx("monedas", k, 'four hundred'), {"s": "ding", "en": 1.0, "mas": .3, "gan": -10}])
k = 's07_l05'
linea(k, cortes(k, (None, 'recuerdo', 'espejo', 'mirror'), ('got a tax', 'recuerdo', 'impuesto', 'bill'), ('and then', 'agencia', 'hombro')),
    SUBS(k, (None, 'A broken mirror, no insurance', 'Un espejo roto, sin seguro'), ('got a tax', "A tax bill I didn't know existed", 'Un impuesto que no sabía que existía'), ('and then', 'and then my shoulder went', 'y después se me fue el hombro')),
    sfx=[sfx("golpe_grave", k, 'mirror', -8), sfx("sello", k, 'bill', -10), sfx("drain", k, 'shoulder', -14)])
k = 's07_l06'
linea(k, cortes(k, (None, 'agencia', 'habla'), ('Just for', 'agencia', 'invierno', 'winter')),
    SUBS(k, (None, 'I took this desk to pay it off.', 'Agarré este escritorio para pagarlo.'), ('Just for', 'Just for one winter.', 'Solo por un invierno.')), sfx=[sfx("tic_tac", k, 'winter', -15, hasta=1.8)])
k = 's07_l07'
linea(k, cortes(k, (None, 'agencia', 'igual'), ('I laughed', 'agencia', 'rio'), ('crying', 'agencia', 'llorar'), (1.02, 'agencia', 'frasco')),
    SUBS(k, (None, 'You said it exactly how I said it.', 'Lo dijiste igual que yo.'), ('I laughed', 'I laughed, because the other choice…', 'Me reí, porque la otra opción…'), ('crying', 'was crying at work.', 'era llorar en el trabajo.')),
    pausa=1.5, sfx=[{"s": "pop", "en": 1.0, "mas": .45, "gan": -14}])
k = 's07_l08'
linea(k, cortes(k, (None, 'agencia', 'sienta'), ('Well', 'agencia', 'mostly', 'Mostly')),
    SUBS(k, (None, 'It was never about you.', 'Nunca fue por vos.'), ('Well', 'Well. Mostly.', 'Bueno. Casi.')))
k = 's07_l09'
linea(k, cortes(k, (None, 'agencia', 'pregunta')), sub('What was Monday?', '¿Qué era lo del lunes?'))
k = 's07_l10'
linea(k, cortes(k, (None, 'agencia', 'carta', 'Nineteen'), ('I gave', 'agencia', 'nueva')),
    SUBS(k, (None, 'Office manager.', 'Encargada de oficina.'), ('Nineteen', '$19 an hour.', '$19 la hora.'), ('I gave', 'I gave it to the new girl.', 'Se lo di a la chica nueva.')),
    hud=[quien('GAIL')], sfx=[sfx("sello", k, 'Nineteen', -12)])
k = 's07_l11'
linea(k, cortes(k, (None, 'agencia', 'si')), sub('Is she good?', '¿Es buena?'))
k = 's07_l12'
linea(k, cortes(k, (None, 'agencia', 'henderson')), sub('She found the Henderson file.', 'Encontró el legajo Henderson.'), sfx=[sfx("ding", k, 'Henderson', -9)], pausa=.6)

# ===================== 8 · YEAR ONE: THE REAL P&L
def pl(k, w): return rec("e6c_pl", k, w, "linea:s08_l04", sub('YEAR ONE', 'AÑO UNO'), "receipt", 4, sub('YOU', 'VOS'))
k = 's08_l00'
linea(k, cortes(k, (None, 'pyl', 'mapa', 'Three'), ('Forty-five', 'pyl', 'ventas', 'Forty-five')),
    SUBS(k, (None, '308 houses', '308 casas'), ('Forty-five', 'Sales: $45,240', 'Ventas: $45,240')),
    hud=[pl(k, 'Forty-five'), rl("e6c_pl", k, 'Forty-five', "income", "Sales", "Ventas", 45240)], sfx=[sfx("ka_ching", k, 'Forty-five', -10)])
k = 's08_l01'
linea(k, cortes(k, (None, 'pyl', 'insumos', 'Supplies', 'gas'), ('card', 'pyl', 'tarjeta', 'card', 'phone', 'ads'), ('and the car', 'pyl', 'auto', 'car')),
    SUBS(k, (None, 'Supplies, gas…', 'Insumos, nafta…'), ('card', 'card fees, phone, ads…', 'comisiones, teléfono, avisos…'), ('take five', 'Running costs: −$5,295', 'Gastos corrientes: −$5,295')),
    hud=[rl("e6c_pl", k, 'five thousand', "car", "Running costs", "Gastos corrientes", -5295)],
    sfx=[sfx("pop", k, 'Supplies'), sfx("pop", k, 'card'), sfx("golpe_grave", k, 'five thousand', -13)])
k = 's08_l02'
linea(k, cortes(k, (None, 'pyl', 'kit'), ('insurance', 'pyl', 'seguro'), ("and Kentucky", 'pyl', 'kentucky', 'one hundred seventy-five')),
    SUBS(k, (None, 'Startup kit, insurance…', 'Equipo inicial, seguro…'), ('one hundred seventy-five', "Kentucky's $175 minimum tax", 'El impuesto mínimo de $175'), ('take one thousand', 'Start, insurance, fees: −$1,107', 'Arranque, seguro y tasas: −$1,107')),
    hud=[rl("e6c_pl", k, 'one thousand', "staff", "Start, insurance, fees", "Arranque y seguro", -1107)],
    sfx=[sfx("pop", k, None), sfx("pop", k, 'insurance'), sfx("sello", k, 'one hundred seventy-five', -10)])
k = 's08_l03'
linea(k, cortes(k, (None, 'pyl', 'marmol'), ('the alternator', 'pyl', 'alternador'), ('and the six', 'pyl', 'seis', 'six percent')),
    SUBS(k, (None, 'The marble…', 'El mármol…'), ('the alternator', 'the alternator…', 'el alternador…'), ('and the six', 'and the 6%', 'y el 6%'), ('two thousand', 'Hidden costs: −$2,661', 'Costos ocultos: −$2,661')),
    hud=[rl("e6c_pl", k, 'two thousand', "alert", "Hidden costs", "Costos ocultos", -2661)], sfx=[sfx("golpe_grave", k, 'two thousand', -10)], pausa=1.6)
TX = sub('YOUR TAXES', 'TUS IMPUESTOS')
k = 's08_l04'
linea(k, cortes(k, (None, 'pyl', 'impuestos', 'your own'), ('Self-employment', 'pyl', 'calcu'), ('Kentucky', 'pyl', 'ky', 'eleven'), ('Louisville', 'pyl', 'lou', 'seven hundred thirty-six')),
    SUBS(k, (None, 'Then your own taxes.', 'Y tus propios impuestos.'), ('four thousand', 'Self-employment: −$4,725', 'Autónomos: −$4,725'), ('Kentucky', 'Kentucky: −$1,170', 'Kentucky: −$1,170'), ('Louisville', 'Louisville: −$736', 'Louisville: −$736')),
    hud=[rec("e6c_tax", k, 'four thousand', "linea:s08_l05", TX, "tax", 3, sub('TOTAL', 'TOTAL')), rl("e6c_tax", k, 'four thousand', "percent", "Self-employment", "Autónomos", -4725),
         rl("e6c_tax", k, 'eleven', "house", "Kentucky", "Kentucky", -1170), rl("e6c_tax", k, 'seven hundred thirty-six', "store", "Louisville", "Louisville", -736)],
    sfx=[sfx("impresora", k, 'four thousand', -14), sfx("monedas", k, 'eleven'), sfx("monedas", k, 'seven hundred thirty-six')], pausa=1.8)
k = 's08_l05'
w = 'twenty-nine'; w2 = 'twenty-eight'; c = at(k, 'The desk', .15)
linea(k, [T('contra', 'pilas', 0, ev=round(segp(k, w) + .1, 2), ev2=round(segp(k, w2), 2))] ,
    SUBS(k, (None, 'You keep…', 'Te quedan…'), (w, 'You keep $29,546', 'Te quedan $29,546'), ('The desk', 'The desk would’ve left you…', 'El escritorio te dejaba…'), (w2, 'The desk: $28,837', 'El escritorio: $28,837')),
    sfx=[sfx("pop", k, w), sfx("pop", k, w2)])
L[k]['toma'] = cortes(k, (None, 'contra', 'pilas', w, w2), ('before', 'agencia', 'orgullo'), ('The desk', 'contra', 'pilas', 0.15, w2))
k = 's08_l06'
linea(k, cortes(k, (None, 'contra', 'diferencia', 'seven hundred'), ('With no', 'contra', 'salud', 'plan'), ('no paid', 'contra', 'vacaciones', 'week off'), ('and that', 'diciembre', 'muneca', 'wrist')),
    SUBS(k, (None, "You beat Gail's desk…", 'Le ganaste al escritorio…'), ('seven hundred', 'by $709', 'por $709'), ('With no', 'No health plan.', 'Sin obra social.'), ('no paid', 'No paid week off.', 'Sin vacaciones pagas.'), ('and that', 'And that wrist.', 'Y esa muñeca.')),
    sfx=[sfx("golpe_grave", k, 'seven hundred', -8), sfx("pop", k, 'plan'), sfx("pop", k, 'week off')])
k = 's08_l07'
linea(k, cortes(k, (None, 'horas', 'reloj', 'eighteen'), ('not two', 'horas', 'completo', 'two thousand'), ('Before income', 'horas', 'tuya', 'twenty dollars'), ('Hers', 'horas', 'suya', 'sixteen'), ('The catch', 'horas', 'puertas', 'you have'), ('every one', 'horas', 'volantes', 'every one')),
    SUBS(k, (None, 'About 1,800 hours', 'Unas 1,800 horas'), ('not two', 'not 2,080', 'no 2,080'), ('Before income', 'Before income taxes…', 'Antes de Ganancias…'), ('twenty dollars', 'your hour: $20.08', 'tu hora: $20.08'), ('Hers', 'Hers paid $16.', 'La de ella pagaba $16.'), ('The catch', 'The catch: you find every one.', 'La trampa: las buscás todas vos.')),
    sfx=[sfx("tic_tac", k, None, -14, hasta=2.4), sfx("ka_ching", k, 'twenty dollars', -10), sfx("pop", k, 'sixteen'), sfx("puerta_campanita", k, 'The catch', -10)], pausa=.7)

# ===================== 9 · LEVEL 7: THE DECISION
k = 's09_l00'
linea(k, cortes(k, (None, 'tasha', 'entra'), ('That\'s how', 'tasha', 'unas', 'serious')),
    SUBS(k, (None, 'Tasha cut her nails.', 'Tasha se cortó las uñas.'), ('That\'s how', "That's how you know it's serious.", 'Así sabés que va en serio.')), sfx=[sfx("pop", k, 'nails', -10)])
k = 's09_l01'
linea(k, cortes(k, (None, 'tasha', 'habla'), ('Thirty', 'tasha', 'horas', 'Thirty', 'fifteen'), ('I need', 'tasha', 'ruego')),
    SUBS(k, (None, 'Hire me.', 'Contratame.'), ('Thirty', '30 hours a week, $15 an hour', '30 horas por semana, $15 la hora'), ('I need', 'I need it to be thirty.', 'Necesito que sean treinta.')), hud=[{**quien('TASHA', 'you'), "hasta": 1.6}],
    sfx=[sfx("pop", k, 'Thirty'), sfx("pop", k, 'fifteen')])
k = 's09_l02'
linea(k, cortes(k, (None, 'tasha', 'ley', "workers'"), ('With that', 'tasha', 'casco'), ('Tasha costs', 'tasha', 'cuenta')),
    SUBS(k, (None, 'In Kentucky, one employee means…', 'En Kentucky, un empleado obliga…'), ("workers'", "workers' compensation", 'a tener seguro de accidentes'), ('With that', 'With that and payroll taxes…', 'Con eso y las cargas…'), ('about twenty-seven', 'Tasha: about $27,108 a year', 'Tasha: unos $27,108 por año')),
    hud=[rec("e6c_ta", k, "workers'", "linea:s09_l03", sub('HIRE TASHA', 'CONTRATAR A TASHA'), "staff", 3, sub('TOTAL', 'TOTAL')), rl("e6c_ta", k, "workers'", "alert", "Workers' comp", "Seguro de accidentes", -1368),
         rl("e6c_ta", k, 'payroll', "percent", "Payroll taxes", "Cargas", -2340), rl("e6c_ta", k, 'twenty-seven', "wallet", "Wages", "Sueldo", -23400)],
    sfx=[sfx("pop", k, "workers'"), sfx("pop", k, 'payroll'), sfx("golpe_grave", k, 'twenty-seven', -10)], pausa=1.8)
k = 's09_l03'
linea(k, cortes(k, (None, 'cuentas', 'pines', 'eighteen'), ('before', 'tasha', 'piensa')),
    SUBS(k, (None, '18 extra houses every month…', '18 casas más cada mes…'), ('before', 'before you see a cent.', 'antes de ver un centavo.')), sfx=[sfx("pop", k, 'eighteen')])
k = 's09_l04'
linea(k, cortes(k, (None, 'cuentas', 'barras', 'nine thousand', 'eight thousand'), ("And it", 'tasha', 'renta', 'rent')),
    SUBS(k, (None, '24 houses a month…', '24 casas por mes…'), ('nine thousand', 'you make $9,410 more', 'ganás $9,410 más'), ('Find twelve', 'Find 12…', 'Conseguís 12…'), ('eight thousand', 'and you lose $8,849', 'y perdés $8,849'), ('And it', "And it's her rent.", 'Y es su alquiler.')),
    sfx=[sfx("ka_ching", k, 'nine thousand', -10), sfx("drain", k, 'eight thousand', -12), sfx("golpe_grave", k, 'rent', -10)], pausa=.6)
k = 's09_l05'
linea(k, cortes(k, (None, 'solo', 'carga', 'thirty-six'), ('about', 'solo', 'semana', 'forty-five'), ("and there's", 'diciembre', 'muneca', 'arms')),
    SUBS(k, (None, 'Solo: 36 houses in December', 'Sola: 36 casas en diciembre'), ('about', 'About 45 hours a week', 'Unas 45 horas por semana'), ("and there's", 'No more room in your arms.', 'Los brazos no dan más.')), sfx=[sfx("drain", k, 'no more', -14)])
k = 's09_l06'
linea(k, cortes(k, (None, 'eleccion', 'ancho'), ('One,', 'eleccion', 'uno'), ('Two,', 'eleccion', 'dos'), ('Put your', 'eleccion', 'numero')),
    SUBS(k, (None, 'So what do you do?', '¿Y vos qué hacés?'), ('One,', '1: stay solo', '1: seguís sola'), ('Two,', '2: hire Tasha', '2: contratás a Tasha'), ('Put your', 'Comment 1 or 2', 'Comentá 1 o 2')),
    hud=[{"c": "pregunta", "en": at(k, 'Put your'), "mas": -.1, "hasta": "fin", "y": 370, "icon": "question", "q": sub('Year two?', '¿Año dos?'), "disclaimer": False, "options": [{"icon": "you", "color": "#2FAE74"}, {"icon": "staff", "color": AZ}]}],
    sfx=[sfx("pop", k, 'One,'), sfx("pop", k, 'Two,'), sfx("ding", k, 'Put your', -10)], pausa=2.2)
k = 's09_l07'
linea(k, cortes(k, (None, 'final', 'sale'), ('slaps', 'final', 'pega', 'magnet')), sub("Gail slaps her old magnet on your car.", 'Gail te pega su viejo imán en el auto.'),
    hud=[{"c": "fuentes", "en": .05, "hasta": "fin", "bottom": 170, "text": sub('Illustrative story · Not financial advice', 'Historia ilustrativa · No es asesoramiento financiero')}],
    sfx=[sfx("sello", k, 'magnet', -8)])
k = 's09_l08'
D8 = LIN[k]['dur']; P8 = 2.5
linea(k, cortes(k, (None, 'final', 'familia'), ('Now', 'final', 'iman')) + [T('final', 'resbala', round((D8 + .15) / D8, 3), ev=1.7)],
    SUBS(k, (None, 'There.', 'Listo.'), ('Now', "Now it's a family business.", 'Ahora es un negocio familiar.')), hud=[quien('GAIL')], pausa=P8,
    sfx=[{"s": "drain", "en": 1.0, "mas": .35, "gan": -10}, {"s": "golpe_grave", "en": 1.0, "mas": 2.15, "gan": -7}])
k = 's09_l09'
linea(k, cortes(k, (None, 'final', 'miran')), sub('It was never very sticky.', 'Nunca pegó muy bien.'), pausa=-1.25)   # corte seco, sin placa: el video termina acá

S = {"7": {"musica": "tema_invierno", "musica_gan": -5, "antes": {"dur": 2.4, "toma": "e6c_agencia", "p": {"v": "cajon", "ev": .4},
          "hud": [{"c": "nivel", "n": 6, "icon": "key", "sub": sub('ONE YEAR LATER', 'UN AÑO DESPUÉS'), "of": 7}], "sfx": [{"s": "whoosh"}, {"s": "stinger_nivel", "mas": .1}]}},
     "8": {"musica": "tema_apertura", "musica_gan": -7},
     "9": {"musica": "tema_cierre", "musica_gan": -4, "antes": {"dur": 2.4, "toma": "e6c_tasha", "p": {"v": "entra"},
          "hud": [{"c": "nivel", "n": 7, "icon": "supplies", "sub": sub('YEAR TWO', 'AÑO DOS'), "of": 7}], "sfx": [{"s": "whoosh"}, {"s": "stinger_nivel", "mas": .1}]}}}

assert set(L) == set(LIN), set(LIN) ^ set(L)
for k, v in L.items():
    e = [t['en'] for t in v['toma']]
    assert e == sorted(e), (k, e)
# QA: la voz quedaba a menos de 6 dB sobre el fondo en estas frases
for _k, _g in {'s09_l01': -4, 's09_l09': -6}.items(): L[_k]['fondo_gan'] = [{'en': 0, 'dur': 'fin', 'gan': _g, 'rampa': .25}]
json.dump({"opciones": {"cerrar_en_corte": True, "caja_fuera_al_final": True}, "secciones": S, "lineas": L}, open(f'{AQ}/guiones/ep06_plan_n3.json', 'w'), ensure_ascii=False, indent=1)
n = sum(len(v['toma']) for v in L.values()); d = sum(r['dur'] for r in LIN.values())
print(f'{len(L)} líneas · {n} tomas + 2 de nivel · voz {d:.0f} s · {d / n:.2f} s por toma')
