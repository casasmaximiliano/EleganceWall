# genera guiones/ep06_plan_n1.json (EP06 · secciones 0-3: COLD OPEN, THE PREMISE, LEVEL 1 THE FIVE HUNDRED, LEVEL 2 THE SPRAY BOTTLE)
# Montos: guiones/ep06_numeros.py. Caja: 500 → kit (460 · 310 · 275 · 255 · 210 · 185 · 173 · 78) → enero 627 → febrero 1,570 → mármol 920 → seguro 869.
import json, os, sys
AQ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hora_pausas import reloj
LIN = {k: r for r in json.load(open(f'{AQ}/voz/ep06/lineas.json')) if (k := f"s{r['sec']:02d}_l{r['n']:02d}") < 's04'}
VERDE, ROJO, ORO, AZUL = '#2FAE74', '#E4513F', '#F5B83D', '#5AA9E6'
S = lambda en, es: {'en': en, 'es': es}
seg = reloj(LIN, f'{AQ}/voz/ep06')   # segundo real de cada palabra (pausas del wav)

# ---------------- atajos
fr = lambda k, s: round(max(0, s) / LIN[k]['dur'], 4)
P_ = lambda k, v=None: {'k': 'e6a_' + k, 'p': {'v': v}} if v else {'k': 'e6a_' + k}
corte = lambda k, w, mas=0.0: max(0, seg(k, w) - .1 + mas)
def T(k, *c): return [{**x, 'en': 0} if isinstance(x, dict) else {**x[1], 'en': fr(k, corte(k, x[0], x[2] if len(x) > 2 else 0) if isinstance(x[0], str) else x[0])} for x in c]   # (palabra o segundo, toma[, corrimiento])
def at(k, w, mas=0.0): return {'en': fr(k, seg(k, w)), 'mas': mas}
def hasta(k, w0, w1, mas=0.0): return round(corte(k, w1, mas) - (seg(k, w0) if w0 else 0) - .1, 2)
def SUBS(k, *ps): return [{'en': en, 'es': es, 'desde': fr(k, seg(k, w) - .05) if w else 0} for w, en, es in ps]
def CO(k, w, xy, dx, dy, icon, text=None, color=None, h='fin', mas=.05, **a): return {'c': 'callout', **at(k, w, mas), 'hasta': h, 'at': {'x': xy[0], 'y': xy[1]}, 'dx': dx, 'dy': dy, 'icon': icon, **({'text': text} if text else {}), **({'color': color} if color else {}), **a}
def FX(k, s, w=None, gan=-9, mas=0.0, **a): return {'s': s, **(at(k, w, mas) if w else {'en': 0, 'mas': mas}), 'gan': gan, **a}
FIN = lambda k, s, gan=-9, mas=.05, **a: {'s': s, 'en': 1, 'mas': mas, 'gan': gan, **a}
def LAB(n, sub, icon, y=690, **a): return {'c': 'etiqueta', 'mode': 'lower', 'name': n, 'sub': sub, 'icon': icon, 'at': {'x': 90, 'y': y}, 'en': .03, 'hasta': 'fin', **a}
def REC(i, icon, titulo, n, x=1660, y=120, s=.62, h='fin', w=520, **a): return {'c': 'recibo', 'id': i, 'en': 0, 'hasta': h, 'icon': icon, 'no': '0601', 'max': n, 'width': w, 'title': titulo, 'states': [{'t': 0, 'mode': 'big', 'x': x, 'y': y, 's': s}], **a}
def RL(k, i, w, icon, label, amount, mas=.05): return {'c': 'recibo_linea', 'id': i, 'icon': icon, 'label': label, 'amount': amount, **(at(k, w, mas) if w else {'en': 0, 'mas': mas})}
def CAJA(k, v, w, mas=.1): return {'v': v, **at(k, w, mas)}
OCU = lambda k, w: {'c': 'ocultos', **at(k, w), 'hasta': 'fin', 'ts': [], 'y': 8}
nivel = lambda n, icon, en, es, toma, v: {'dur': 2.4, 'toma': 'e6a_' + toma, 'p': {'v': v}, 'hud': [{'c': 'nivel', 'n': n, 'icon': icon, 'sub': S(en, es), 'of': 7}], 'sfx': [{'s': 'whoosh'}, {'s': 'stinger_nivel', 'mas': .1}]}

secciones = {
 '0': {'musica': 'tema_apertura', 'musica_gan': -3},
 '1': {'musica': 'tema_verano', 'musica_gan': -5},
 '2': {'musica': 'tema_construccion', 'musica_gan': -4, 'antes': nivel(1, 'supplies', 'THE FIVE HUNDRED · JANUARY', 'LOS QUINIENTOS · ENERO', 'mesa', 'fila')},
 '3': {'musica': 'tema_tension', 'musica_gan': -4, 'antes': nivel(2, 'supplies', 'HIDDEN COST #1 · THE SPRAY BOTTLE', 'COSTO OCULTO #1 · EL ROCIADOR', 'isla', 'brillo')},
}
l = {}
def linea(k, *tomas, sub=None, hud=(), sfx=(), caja=(), **a):
    l[k] = {'toma': T(k, *tomas), **({'sub': sub if isinstance(sub, list) else S(*sub)} if sub else {}), **({'hud': list(hud)} if hud else {}), **({'caja': list(caja)} if caja else {}), **({'sfx': list(sfx)} if sfx else {}), **a}

# ---------------- 0 · COLD OPEN
k = 's00_l00'; linea(k, P_('reloj'), ('fifty-five', P_('credencial'), .35), ('Your boss', P_('gail', 'anteojos'), -.45), ('laughs', P_('gail', 'rie')),
    sub=SUBS(k, (None, 'Friday, 4:55 p.m. You quit.', 'Viernes, 4:55. Renunciás.'), ('Your boss', 'Your boss laughs.', 'Tu jefa se ríe.')),
    hud=[LAB('FRIDAY', S('4:55 PM', '16:55'), 'clock', hasta=2.4)],
    sfx=[FX(k, 'tic_tac', gan=-8, hasta=1.0), FX(k, 'click_luz', gan=-7, mas=.4), FX(k, 'sello', 'you quit', -10), FX(k, 'pop', 'laughs', -9)])
k = 's00_l01'; linea(k, P_('gail', 'almendra'), ('With what', P_('gail', 'burla')), sub=('“Cleaning houses? With what?”', '“¿Limpiando casas? ¿Con qué?”'), caja=[{'v': 500, 'en': 0, 'reset': True}],
    hud=[LAB('GAIL', S('YOUR BOSS', 'TU JEFA'), 'store')], sfx=[FX(k, 'whoosh', gan=-12), FX(k, 'pop', 'With what', -10)])
k = 's00_l02'; linea(k, P_('billetes'), sub=('Five hundred dollars, you say.', 'Quinientos dólares, decís.'),
    hud=[CO(k, 'Five', (1240, 770), 230, -330, 'cash', '$500', VERDE)], sfx=[FX(k, 'monedas', gan=-9), FX(k, 'ka_ching', 'hundred', -12)])
k = 's00_l03'; linea(k, P_('gail', 'seria'), ('and shuts', P_('cajon', 'cierra')), ('Hold on', P_('cajon', 'cerrado')),
    sub=SUBS(k, (None, 'She stops laughing.', 'Deja de reírse.'), ('and shuts', 'She shuts her drawer.', 'Cierra su cajón.'), ('Hold on', 'Hold on to that drawer.', 'Acordate de ese cajón.')),
    sfx=[FX(k, 'golpe_grave', 'shuts', -7, mas=.45), FX(k, 'ding', 'Hold on', -12)])
k = 's00_l04'; linea(k, P_('destello', 'rociador'), ('hidden', P_('destello', 'capo')), ('coming', P_('destello', 'calendario'), -.1), ('The first', P_('destello', 'spray')), (LIN[k]['dur'] - .25, P_('sale')),
    pausa=2.0, sub=SUBS(k, (None, '3 hidden costs are coming.', 'Vienen 3 costos ocultos.'), ('The first', 'The first one is a spray bottle.', 'El primero es un rociador.')),
    hud=[{**OCU(k, 'three'), 'hasta': hasta(k, 'three', 'spray', 1.0)}],
    sfx=[FX(k, 'pop', 'three', -8), FX(k, 'pop', 'hidden', -8), FX(k, 'pop', 'costs', -8), FX(k, 'tic_tac', gan=-13, hasta=3.0), FX(k, 'whoosh', 'spray', -9), FIN(k, 'ding', -10, .0)])

# ---------------- 1 · THE PREMISE
k = 's01_l00'; linea(k, P_('recepcion'), ("at Gail's", P_('recepcion', 'cartel'), -.1), ('in Louisville', P_('mapa'), -.1),
    sub=SUBS(k, (None, '5 years at the front desk (in this story)', '5 años en la recepción (en esta historia)'), ("at Gail's", 'Gail’s insurance agency', 'La agencia de seguros de Gail'), ('in Louisville', 'Louisville, Kentucky', 'Louisville, Kentucky')),
    hud=[LAB('5 YEARS', S('AT THE FRONT DESK', 'EN LA RECEPCIÓN'), 'calendar', y=250, hasta=hasta(k, None, "at Gail's"))],
    sfx=[FX(k, 'puerta_campanita', gan=-11), FX(k, 'whoosh', 'in Louisville', -11, mas=-.2)])
k = 's01_l01'; linea(k, P_('sueldo', 'hora'), ('Thirty-three', P_('sueldo', 'anio')), ('with a health', P_('sueldo', 'salud')), ('Also', P_('sueldo', 'silla')), ('and a phone', P_('sueldo', 'muerde')),
    sub=SUBS(k, (None, '$16 an hour', '$16 la hora'), ('Thirty-three', '$33,280 a year', '$33,280 al año'), ('with a health', 'With a health plan.', 'Con obra social.'), ('Also', 'A chair that leans left…', 'Una silla que se vence…'), ('and a phone', '…and a phone that rings while you chew.', '…y un teléfono que suena mientras masticás.')),
    hud=[CO(k, 'Thirty-three', (1180, 360), 200, -130, 'cash', '$33,280 / year', VERDE, h=hasta(k, 'Thirty-three', 'Also'))],
    sfx=[FX(k, 'pop', gan=-10), FX(k, 'ka_ching', 'Thirty-three', -12), FX(k, 'ding', 'health', -12), FX(k, 'drain', 'leans', -13), FX(k, 'puerta_campanita', 'phone', -10)])
k = 's01_l02'; linea(k, P_('bano', 'sucio'), ('for cash', P_('bano', 'billete'), -.1), ('At your desk', P_('recepcion', 'pila')), ('A bathroom', P_('bano', 'brilla'), -.5), (7.25, P_('bano', 'sonrie')),
    sub=SUBS(k, (None, 'Last summer: a friend’s apartment…', 'El verano pasado: el depto de una amiga…'), ('for cash', '…for cash.', '…por plata.'), ('At your desk', 'At your desk, nothing is finished.', 'En el escritorio nada se termina.'), ('A bathroom', 'A bathroom gets finished.', 'Un baño se termina.')),
    sfx=[FX(k, 'monedas', 'for cash', -10), FX(k, 'impresora', 'At your desk', -15), FX(k, 'whoosh', 'A bathroom', -9), FX(k, 'ding', 'gets finished', -10)])
k = 's01_l03'; linea(k, P_('gailp', 'oficina'), ('She taught', P_('gailp', 'ensena')), ('and she brought', P_('gailp', 'sopa')), ('She keeps', P_('gailp', 'frasco')), ('and everything', P_('gailp', 'cajon')),
    sub=SUBS(k, (None, 'Gail, 58. She isn’t cruel.', 'Gail, 58. No es cruel.'), ('She taught', 'She taught you the whole office.', 'Te enseñó toda la oficina.'), ('and she brought', 'She brought you soup.', 'Te llevó sopa.'), ('She keeps', 'Almonds in a jar…', 'Almendras en un frasco…'), ('and everything', '…everything else in one drawer.', '…y todo lo demás en un cajón.')),
    hud=[LAB('GAIL', S('58', '58'), 'store', y=690, hasta=2.6)], sfx=[FX(k, 'pop', gan=-12), FX(k, 'pop', 'She taught', -12), FX(k, 'ding', 'soup', -12), FX(k, 'monedas', 'almonds', -16), FX(k, 'click_luz', 'drawer', -10)])
k = 's01_l04'; linea(k, P_('duda', 'habla'), (1.15, P_('duda', 'cajon')), sub=('“I was going to give you something Monday.”', '“El lunes te iba a dar una cosa.”'), sfx=[FIN(k, 'click_luz', -10)])
k = 's01_l05'; linea(k, P_('puerta', 'frente'), sub=('“Give it to someone who likes chairs.”', '“Dásela a alguien a quien le gusten las sillas.”'), sfx=[FX(k, 'whoosh', gan=-11), FIN(k, 'puerta_campanita', -10)])
k = 's01_l06'; linea(k, P_('sola', 'credencial'), pausa=0.8, sub=('That was mean. You’ll think about it for a year.', 'Fue feo. Lo vas a pensar un año.'), fondo_gan=[{'en': 0, 'dur': 1.0, 'gan': -14, 'rampa': .2}])
k = 's01_l07'; linea(k, P_('sola', 'habla'), sub=('“You’ll be back by spring. Keep your receipts.”', '“Volvés en primavera. Guardá los recibos.”'), sfx=[FX(k, 'pop', 'Keep', -12)])
k = 's01_l08'; linea(k, P_('zapatos', 'caen'), ('in a shoebox', P_('zapatos', 'llena'), -.4), ("I'll number", P_('zapatos', 'tres')),
    sub=SUBS(k, (None, 'You keep them.', 'Los guardás.'), ('in a shoebox', 'Every single one, in a shoebox.', 'Todos, en una caja de zapatos.'), ("I'll number", 'I’ll number the hidden costs.', 'Voy a numerar los costos ocultos.')),
    hud=[OCU(k, "I'll")], sfx=[FX(k, 'impresora', gan=-15), FX(k, 'pop', "I'll", -10), FX(k, 'pop', 'number', -10), FX(k, 'pop', 'hidden', -10)])

# ---------------- 2 · LEVEL 1 · THE FIVE HUNDRED
k = 's02_l00'; linea(k, P_('mesa', 'fila'), ("That's", P_('mesa', 'cara')), sub=SUBS(k, (None, '5 bills on a kitchen table.', '5 billetes en una mesa.'), ("That's", 'That’s the whole company.', 'Esa es toda la empresa.')),
    sfx=[FX(k, 'pop', gan=-11, mas=.3), FX(k, 'pop', gan=-11, mas=.9), FX(k, 'ding', "That's", -12)])
k = 's02_l01'; linea(k, P_('compra', 'papeles'), ('A vacuum', P_('compra', 'aspiradora')), ('Mop', P_('compra', 'balde')), ('Microfiber', P_('compra', 'panos')),
    pausa=1.5, sub=SUBS(k, (None, 'Kentucky LLC: $40', 'Sociedad en Kentucky: $40'), ('A vacuum', 'Vacuum: $150', 'Aspiradora: $150'), ('Mop', 'Mop + bucket: $35', 'Trapeador y balde: $35'), ('Microfiber', 'Cloths: $20', 'Paños: $20')),
    caja=[CAJA(k, 460, 'forty'), CAJA(k, 310, 'a hundred fifty'), CAJA(k, 275, 'thirty-five'), CAJA(k, 255, 'twenty.')],
    hud=[REC('e6a_k1', 'receipt', S('The kit', 'El equipo'), 5, h=round(LIN[k]['dur'] + .9, 2)),
         RL(k, 'e6a_k1', 'forty', 'check', S('LLC', 'Sociedad'), -40), RL(k, 'e6a_k1', 'a hundred fifty', 'supplies', S('Vacuum', 'Aspiradora'), -150), RL(k, 'e6a_k1', 'thirty-five', 'supplies', S('Mop + bucket', 'Trapeador'), -35), RL(k, 'e6a_k1', 'twenty.', 'supplies', S('Cloths', 'Paños'), -20)],
    sfx=[FX(k, 'sello', 'forty', -12), FX(k, 'ka_ching', 'a hundred fifty', -13), FX(k, 'pop', 'thirty-five', -12), FX(k, 'pop', 'twenty.', -12)])
k = 's02_l02'; linea(k, P_('compra', 'limpiadores'), ('One of them', P_('vinagre')), ('Gloves', P_('compra', 'guantes')), ('A caddy', P_('compra', 'caddy')), ('Flyers', P_('compra', 'volantes')),
    pausa=1.6, sub=SUBS(k, (None, 'Cleaners: $45', 'Productos: $45'), ('One of them', 'One is vinegar. Remember it.', 'Uno es vinagre. Acordate.'), ('Gloves', 'Gloves + brushes: $25', 'Guantes y cepillos: $25'), ('A caddy', 'Caddy: $12', 'Canasta: $12'), ('Flyers', 'Flyers + magnet: $95', 'Volantes e imán: $95')),
    caja=[CAJA(k, 210, 'forty-five'), CAJA(k, 185, 'twenty-five'), CAJA(k, 173, 'twelve'), CAJA(k, 78, 'ninety-five')],
    hud=[REC('e6a_k2', 'receipt', S('The kit', 'El equipo'), 5, h=round(LIN[k]['dur'] + 1.0, 2)), {**RL(None, 'e6a_k2', None, 'receipt', S('First 4 items', 'Primeras 4'), -245, 0), 'ya': True},
         RL(k, 'e6a_k2', 'forty-five', 'supplies', S('Cleaners', 'Productos'), -45), RL(k, 'e6a_k2', 'twenty-five', 'supplies', S('Gloves', 'Guantes'), -25), RL(k, 'e6a_k2', 'twelve', 'supplies', S('Caddy', 'Canasta'), -12), RL(k, 'e6a_k2', 'ninety-five', 'ads', S('Flyers, magnet', 'Volantes, imán'), -95)],
    sfx=[FX(k, 'pop', 'forty-five', -12), FX(k, 'golpe_grave', 'vinegar', -12), FX(k, 'pop', 'twenty-five', -12), FX(k, 'pop', 'twelve', -12), FX(k, 'ka_ching', 'ninety-five', -13)])
k = 's02_l03'; linea(k, P_('montones', 'montones'), ('Liability', P_('montones', 'seguro')), ('That would', P_('montones', 'nafta')),
    sub=SUBS(k, (None, 'You have $78 left.', 'Te quedan $78.'), ('Liability', 'Liability insurance…', 'El seguro de responsabilidad…'), ('fifty-one', '…averages about $51 a month.', '…cuesta unos $51 por mes.'), ('That would', 'That leaves $27 for gas.', 'Quedan $27 para nafta.')),
    hud=[CO(k, 'seventy-eight', (960, 640), 330, -330, 'piggy', 'LEFT $78', VERDE, h=hasta(k, 'seventy-eight', 'Liability')),
         CO(k, 'fifty-one', (1130, 700), 300, -360, 'loan', '$51 / month', ROJO, h=hasta(k, 'fifty-one', 'That would')),
         CO(k, 'twenty-seven', (820, 720), -250, -380, 'cash', '$27', ORO)],
    sfx=[FX(k, 'monedas', gan=-11), FX(k, 'pop', 'fifty-one', -10), FX(k, 'drain', 'twenty-seven', -12)])
k = 's02_l04'; linea(k, P_('montones', 'llave'), pausa=0.8, sub=('You pick gas.', 'Elegís la nafta.'), sfx=[FIN(k, 'monedas', -9, -.1)])
k = 's02_l05'; linea(k, P_('volantes', 'puerta'), ('One dog', P_('volantes', 'perro')), ('One woman', P_('volantes', 'llama')),
    sub=SUBS(k, (None, 'Flyers under 90 doors.', 'Volantes bajo 90 puertas.'), ('One dog', 'One dog takes one.', 'Un perro se lleva uno.'), ('One woman', 'One woman calls.', 'Una mujer llama.')),
    sfx=[FX(k, 'whoosh', gan=-12), FX(k, 'pop', 'dog', -8), FX(k, 'golpe_grave', 'takes', -14), FX(k, 'puerta_campanita', 'woman', -8), FX(k, 'ding', 'calls', -9)])
k = 's02_l06'; linea(k, P_('lois', 'linterna'), ('who pays', P_('lois', 'cheque'), -.1), ('owns a cat', P_('lois', 'gato'), -.1),
    sub=SUBS(k, (None, 'Your first client: Lois, 79.', 'Tu primera clienta: Lois, 79.'), ('who pays', 'She pays by check.', 'Paga con cheque.'), ('owns a cat', 'Her cat: Senator.', 'Su gato: Senator.')),
    hud=[LAB('LOIS', S('FIRST CLIENT · 79', 'PRIMERA CLIENTA · 79'), 'star', hasta=2.0)], sfx=[FX(k, 'click_luz', gan=-8), FX(k, 'pop', 'check', -12), FX(k, 'ding', 'Senator', -12)])
k = 's02_l07'; linea(k, P_('lois', 'habla'), ('Senator', P_('lois', 'gato')), sub=SUBS(k, (None, '“I’ve fired five cleaners.”', '“Eché a cinco limpiadoras.”'), ('Senator', '“Senator voted for all five.”', '“Senator votó por las cinco.”')), sfx=[FX(k, 'golpe_grave', 'five', -13), FIN(k, 'pop', -12)])
k = 's02_l08'; linea(k, P_('zocalo', 'zocalo'), ('You get', P_('zocalo', 'asiente')), ("You'll live", P_('zocalo', 'feliz')),
    sub=SUBS(k, (None, 'Baseboards. With a flashlight.', 'Los zócalos. Con linterna.'), ('You get', 'One nod.', 'Un gesto de aprobación.'), ("You'll live", 'You’ll live on it for a week.', 'Vivís de eso una semana.')),
    sfx=[FX(k, 'click_luz', gan=-10), FX(k, 'ding', 'nod', -10)])
k = 's02_l09'; linea(k, P_('precio', 'ciento'), ('One national', P_('precio', 'sitio')), ('cleaning', P_('mapa', 'ciudad'), -.15), ('around a', P_('precio', 'sitio'), -.1), ("You're too", P_('precio', 'miedo')),
    sub=SUBS(k, (None, 'You charge $120 a house.', 'Cobrás $120 por casa.'), ('One national', 'A national site’s Louisville average…', 'El promedio en Louisville según un sitio…'), ('a hundred sixty-eight', '…around $168.', '…ronda los $168.'), ("You're too", 'You’re too scared to ask that.', 'Te da miedo pedir eso.')),
    hud=[CO(k, 'hundred twenty', (1020, 420), 260, -180, 'cash', '$120 / house', ORO, h=hasta(k, 'hundred twenty', 'One national')),
         CO(k, 'hundred sixty-eight', (1140, 600), 280, -250, 'house', 'avg. $168', AZUL, h=hasta(k, 'hundred sixty-eight', "You're too"))],
    sfx=[FX(k, 'ka_ching', 'hundred twenty', -12), FX(k, 'ding', 'sixty-eight', -10), FX(k, 'pop', 'scared', -12)])
k = 's02_l10'; linea(k, P_('puertas', 'seis'), ('seven hundred', P_('puertas', 'sobre'), -.1), ('After supplies', P_('puertas', 'gastos')), ('five hundred forty', P_('puertas', 'neto'), -.2),
    pausa=0.9, sub=SUBS(k, (None, 'January: 6 houses…', 'Enero: 6 casas…'), ('seven hundred', '…$720.', '…$720.'), ('After supplies', 'After supplies, gas, phone…', 'Menos productos, nafta, celular…'), ('five hundred forty', '…$549 is yours.', '…te quedan $549.')),
    caja=[CAJA(k, 627, 'five hundred forty')],
    hud=[CO(k, 'seven hundred', (960, 600), 360, -300, 'cash', '$720', ORO, h=hasta(k, 'seven hundred', 'After supplies')),
         CO(k, 'five hundred forty', (960, 650), 360, -330, 'piggy', '$549', VERDE)],
    sfx=[FX(k, 'pop', gan=-12, mas=.2), FX(k, 'ka_ching', 'seven hundred', -11), FX(k, 'drain', 'After', -13), FX(k, 'ding', 'five hundred forty', -10)])
k = 's02_l11'; linea(k, P_('sofa', 'pies'), ("So you're", P_('sofa', 'dormida'), -.1), sub=SUBS(k, (None, 'That isn’t rent.', 'Eso no es un alquiler.'), ("So you're", 'So you’re on Tasha’s couch.', 'Así que estás en el sofá de Tasha.')),
    hud=[LAB('TASHA', S('YOUR COUCH LANDLORD', 'LA DUEÑA DE TU SOFÁ'), 'house', at={'x': 90, 'y': 690}, en=fr(k, seg(k, "So you're")))], sfx=[FX(k, 'drain', gan=-14), FX(k, 'pop', 'Tasha', -12)])
k = 's02_l12'; linea(k, P_('sofa', 'tasha'), ('You clean', P_('sofa', 'ducha'), -.1), sub=SUBS(k, (None, '“Stay as long as you want.”', '“Quedate lo que quieras.”'), ('You clean', '“You clean the shower.”', '“Vos limpiás la ducha.”')), sfx=[FX(k, 'pop', 'You clean', -10)])

# ---------------- 3 · LEVEL 2 · THE SPRAY BOTTLE
k = 's03_l00'; linea(k, P_('isla', 'amplia'), ('white marble', P_('isla', 'brillo'), -.1), ('that her late', P_('isla', 'harold')), ('with his own', P_('isla', 'amigos')),
    sub=SUBS(k, (None, 'February.', 'Febrero.'), ('Lois has', 'Lois has a white marble island…', 'Lois tiene una isla de mármol blanco…'), ('that her late', '…that her late husband installed…', '…que instaló su difunto marido…'), ('with his own', '…with his own hands (and friends).', '…con sus manos (y varios amigos).')),
    caja=[CAJA(k, 1570, 'February')], sfx=[FX(k, 'ka_ching', 'February', -14), FX(k, 'ding', 'white', -12), FX(k, 'pop', 'husband', -13)], fondo_gan=[{'en': 0, 'dur': 1.0, 'gan': -18, 'rampa': .2}])
k = 's03_l01'; linea(k, P_('spray', 'rocia'), ('all-purpose', P_('spray', 'canta')), ('while you', P_('spray', 'pileta'), -.1),
    sub=SUBS(k, (None, 'You spray your vinegar mix.', 'Rociás tu mezcla de vinagre.'), ('You leave', 'You leave it a minute…', 'La dejás un minuto…'), ('while you', '…while you do the sink.', '…mientras hacés la pileta.')),
    sfx=[FX(k, 'whoosh', gan=-9, mas=.15), FX(k, 'whoosh', gan=-9, mas=.7), FX(k, 'whoosh', gan=-9, mas=1.25)])
k = 's03_l02'; linea(k, P_('manchas', 'limpia'), ('the shine', P_('manchas', 'cara'), .15), sub=('When you wipe it off, the shine comes off with it.', 'Al secarlo, el brillo se va con el trapo.'), sfx=[FX(k, 'golpe_grave', 'shine', -8)])
k = 's03_l03'; linea(k, P_('quimica', 'acido'), ('Marble reacts', P_('quimica', 'burbujas')), ('are called', P_('quimica', 'cenital')), ('and rubbing', P_('quimica', 'trapo')), ('It takes', P_('quimica', 'pulidora')),
    sub=SUBS(k, (None, 'Vinegar is an acid.', 'El vinagre es un ácido.'), ('Marble reacts', 'Marble reacts to acid.', 'El mármol reacciona al ácido.'), ('The marks', 'The marks: etching.', 'Las marcas: corrosión.'), ('and rubbing', 'A rag won’t bring the shine back.', 'Un trapo no devuelve el brillo.'), ('It takes', 'It takes polishing tools.', 'Hace falta pulirlo.')),
    hud=[CO(k, 'etching', (1150, 600), -330, -300, 'alert', 'acid + marble = etching', ROJO, h=2.3)],
    sfx=[FX(k, 'pop', gan=-11, mas=.2), FX(k, 'drain', 'reacts', -13), FX(k, 'golpe_grave', 'etching', -11), FX(k, 'whoosh', 'polishing', -12)])
k = 's03_l04'; linea(k, P_('frota', 'rapido'), ('Senator', P_('frota', 'senator'), -.1), sub=SUBS(k, (None, 'You rub anyway.', 'Frotás igual.'), ('Senator', 'Senator watches you make it worse.', 'Senator te mira empeorarlo.')), sfx=[FX(k, 'tic_tac', gan=-12, hasta=1.0), FX(k, 'pop', 'Senator', -10)])
k = 's03_l05'; linea(k, P_('harold', 'linterna'), ("He's passed", P_('harold', 'habla')), ('I can.', P_('harold', 'cerca'), -.1),
    sub=SUBS(k, (None, '“Harold put that in.”', '“Eso lo puso Harold.”'), ("He's passed", '“He’s passed, so he can’t be upset.”', '“Falleció, así que él no se puede enojar.”'), ('I can.', '“I can.”', '“Yo sí.”')),
    sfx=[FX(k, 'click_luz', gan=-7), FX(k, 'golpe_grave', 'I can.', -9)])
k = 's03_l06'; linea(k, P_('piedra', 'llega'), ('to hone', P_('piedra', 'anota')), ('six hundred', P_('piedra', 'papel'), -.35),
    pausa=1.3, sub=SUBS(k, (None, 'A stone man comes to polish it.', 'Viene un marmolero a pulirlo.'), ('In this story', 'In this story…', 'En esta historia…'), ('six hundred', '…$650.', '…$650.')),
    caja=[CAJA(k, 920, 'six hundred')],
    hud=[REC('e6a_marmol', 'supplies', S('Hidden cost #1', 'Costo oculto #1'), 1, y=150, h=2.3, **at(k, 'six hundred', -.35)), RL(k, 'e6a_marmol', 'six hundred', 'repair', S('Marble repolish', 'Pulido'), -650)],
    sfx=[FX(k, 'pop', 'stone', -12), FX(k, 'ka_ching', 'six hundred', -10), FX(k, 'drain', 'fifty', -12)])
k = 's03_l07'; linea(k, P_('piedra', 'compara'), pausa=1.1, sub=('More than all January left you.', 'Más que todo lo que te dejó enero.'),
    hud=[{'c': 'barras', 'en': 0, 'mas': .0, 'hasta': round(LIN[k]['dur'] + .7, 2), 'x': 1330, 'y': 450, 'w': 640, 'h': 600, 'items': [{'v': 650, 'icon': 'repair', 'color': ROJO, 'label': S('MARBLE', 'MÁRMOL')}, {'v': 549, 'icon': 'calendar', 'color': ORO, 'label': S('JANUARY', 'ENERO')}]}],
    sfx=[FX(k, 'golpe_grave', gan=-8, mas=.7)])
k = 's03_l08'; linea(k, P_('cheque', 'cheque'), ('You chose', P_('cheque', 'nadie'), -.1), sub=SUBS(k, (None, 'And there’s nobody to call.', 'Y no hay a quién llamar.'), ('You chose', 'You chose gas.', 'Elegiste la nafta.')), sfx=[FX(k, 'sello', gan=-12, mas=.3), FIN(k, 'golpe_grave', -12)])
k = 's03_l09'; linea(k, P_('seguro', 'auto'), ('Fifty-one', P_('seguro', 'celu'), -.1), ("It won't", P_('seguro', 'mancha')), ('And read', P_('seguro', 'poliza')),
    sub=SUBS(k, (None, 'March: you buy the insurance.', 'Marzo: sacás el seguro.'), ('Fifty-one', '$51 a month', '$51 por mes'), ("It won't", 'It won’t pay for this one.', 'Este no te lo paga.'), ('And read', 'Read what yours covers: fine print.', 'Leé qué cubre el tuyo: la letra chica.')),
    caja=[CAJA(k, 869, 'Fifty-one')],
    hud=[REC('e6a_seg', 'loan', S('Insurance', 'Seguro'), 1, y=150, h=hasta(k, 'Fifty-one', 'And read'), **at(k, 'Fifty-one', -.1)), RL(k, 'e6a_seg', 'Fifty-one', 'loan', S('Liability / month', 'Por mes'), -51)],
    sfx=[FX(k, 'whoosh', gan=-13), FX(k, 'ka_ching', 'Fifty-one', -12), FX(k, 'sello', "It won't", -9, mas=.4), FX(k, 'pop', 'read', -12)])
k = 's03_l10'; linea(k, P_('trapo', 'entrega'), sub=('Lois doesn’t fire you.', 'Lois no te echa.'), sfx=[FX(k, 'ding', gan=-10)])
k = 's03_l11'; linea(k, P_('trapo', 'habla'), ('And next', P_('trapo', 'medalla')), sub=SUBS(k, (None, '“Water and a soft cloth.”', '“Agua y un paño suave.”'), ('And next', '“Next time, ask what a thing is first.”', '“La próxima, preguntá qué es antes de mojarlo.”')), sfx=[FX(k, 'pop', 'And next', -12)])
k = 's03_l12'; linea(k, P_('etiqueta', 'pega'), ("It's still", P_('etiqueta', 'queda'), -.15), sub=SUBS(k, (None, 'A red label: NO STONE.', 'Etiqueta roja: NADA DE PIEDRA.'), ("It's still", 'It’s still there.', 'Todavía está.')), sfx=[FX(k, 'sello', 'red', -9), FIN(k, 'ding', -12)])

# ---------------- control y salida
falta = [q for q in LIN if q not in l]; assert not falta, falta
js = open(f'{AQ}/escenas/ep06_n1.js').read(); usadas = [(x['k'], x.get('p', {})) for v in l.values() for x in v['toma']] + [(s['antes']['toma'], s['antes']['p']) for s in secciones.values() if 'antes' in s]
for c, p in usadas:
    assert f'async {c}(' in js, c
    assert 'v' not in p or f"'{p['v']}'" in js or f"{p['v']}:" in js, (c, p)
ks = list(l); durs = []
for i, q in enumerate(ks):
    d = LIN[q]['dur']; fin = d + (l[q].get('pausa', .42) if i + 1 < len(ks) and ks[i + 1][:3] == q[:3] else 1.3) - .12; e = [x['en'] * d - (0 if x['en'] else .12) for x in l[q]['toma']] + [fin]
    for a, b, x in zip(e, e[1:], l[q]['toma']):
        durs.append((q, x['k'], x.get('p', {}).get('v', ''), round(b - a, 2)))
        if not .8 <= b - a <= 4.3: print(f"  duración {b - a:.2f} s: {q} {x['k']} {x.get('p', '')}")
# QA: la voz quedaba a menos de 6 dB sobre el fondo en estas frases
for _k, _g in {'s00_l00': -4, 's00_l03': -4, 's00_l04': -4, 's01_l05': -3, 's02_l04': -6, 's02_l07': -6, 's02_l12': -4, 's03_l05': -6, 's03_l11': -6}.items(): l[_k]['fondo_gan'] = [{'en': 0, 'dur': 'fin', 'gan': _g, 'rampa': .25}]
json.dump({'opciones': {'cerrar_en_corte': True, 'maestro': {'lufs': -14, 'tp': -2}}, 'secciones': secciones, 'lineas': l}, open(f'{AQ}/guiones/ep06_plan_n1.json', 'w'), ensure_ascii=False, indent=1)
if '--durs' in sys.argv: json.dump(durs, open(sys.argv[sys.argv.index('--durs') + 1], 'w'))
print(f'{len(l)} líneas, {len(usadas)} tomas ({len({json.dumps(u) for u in usadas})} distintas)')
