# genera guiones/ep05_plan_n1.json (EP05 · secciones 0-3: COLD OPEN, THE PREMISE, LEVEL 1 THE NAPKIN, LEVEL 2 HIDDEN COST #1 THE SINK)
# Montos: guiones/ep05_numeros.py. Caja: 80,000 → servilleta (76,000 · 67,000 · 62,800 · 54,800 · 46,000 · 44,400 · 43,500 · 41,000 · 40,000) → obra (25,500 · 22,000 · 19,500 · 18,100 · 14,100).
import json, os, sys
AQ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hora_pausas import reloj
LIN = {k: r for r in json.load(open(f'{AQ}/voz/ep05/lineas.json')) if (k := f"s{r['sec']:02d}_l{r['n']:02d}") < 's04'}
VERDE, ROJO, ORO, AZUL = '#2FAE74', '#E4513F', '#F5B83D', '#5AA9E6'
S = lambda en, es: {'en': en, 'es': es}
seg = reloj(LIN, f'{AQ}/voz/ep05')   # segundo real de cada palabra (pausas del wav)

# ---------------- atajos
fr = lambda k, s: round(max(0, s) / LIN[k]['dur'], 4)
P_ = lambda k, **p: {'k': 'e5a_' + k, 'p': p} if p else {'k': 'e5a_' + k}
corte = lambda k, w, mas=0.0: max(0, seg(k, w) - .1 + mas)
def T(k, *c): return [{**x, 'en': 0} if isinstance(x, dict) else {**x[1], 'en': fr(k, corte(k, x[0], x[2] if len(x) > 2 else 0) if isinstance(x[0], str) else x[0])} for x in c]   # (palabra o segundo, toma[, corrimiento])
def at(k, w, mas=0.0): return {'en': fr(k, seg(k, w)), 'mas': mas}
def hasta(k, w0, w1, mas=0.0): return round(corte(k, w1, mas) - (seg(k, w0) if w0 else 0) - .1, 2)
def SUBS(k, *ps): return [{'en': en, 'es': es, 'desde': fr(k, seg(k, w) - .05) if w else 0} for w, en, es in ps]
def CO(k, w, xy, dx, dy, icon, text=None, color=None, h='fin', mas=.05, **a): return {'c': 'callout', **at(k, w, mas), 'hasta': h, 'at': {'x': xy[0], 'y': xy[1]}, 'dx': dx, 'dy': dy, 'icon': icon, **({'text': text} if text else {}), **({'color': color} if color else {}), **a}
def FX(k, s, w=None, gan=-9, mas=0.0, **a): return {'s': s, **(at(k, w, mas) if w else {'en': 0, 'mas': mas}), 'gan': gan, **a}
FIN = lambda k, s, gan=-9, mas=.05, **a: {'s': s, 'en': 1, 'mas': mas, 'gan': gan, **a}
def LAB(n, sub, icon, y=690, **a): return {'c': 'etiqueta', 'mode': 'lower', 'name': n, 'sub': sub, 'icon': icon, 'at': {'x': 90, 'y': y}, 'en': .03, 'hasta': 'fin', **a}
def REC(i, no, icon, titulo, n, x=1650, y=130, s=.6, h='fin', w=520): return {'c': 'recibo', 'id': i, 'en': 0, 'hasta': h, 'icon': icon, 'no': no, 'max': n, 'width': w, 'title': titulo, 'states': [{'t': 0, 'mode': 'big', 'x': x, 'y': y, 's': s}]}
def RL(k, i, w, icon, label, amount, mas=.05): return {'c': 'recibo_linea', 'id': i, 'icon': icon, 'label': label, 'amount': amount, **(at(k, w, mas) if w else {'en': 0, 'mas': mas})}
def CAJA(k, v, w, mas=.1): return {'v': v, **at(k, w, mas)}
OCU = {'c': 'ocultos', 'en': 0, 'hasta': 'fin', 'ts': [], 'y': 8}
nivel = lambda n, icon, en, es, toma, p: {'dur': 2.4, 'toma': 'e5a_' + toma, 'p': p, 'hud': [{'c': 'nivel', 'n': n, 'icon': icon, 'sub': S(en, es), 'of': 7}], 'sfx': [{'s': 'whoosh'}, {'s': 'stinger_nivel', 'mas': .1}]}

secciones = {
 '0': {'musica': 'tema_apertura', 'musica_gan': -3},
 '1': {'musica': 'tema_verano', 'musica_gan': -5},
 '2': {'musica': 'tema_construccion', 'musica_gan': -4, 'antes': nivel(1, 'receipt', 'THE NAPKIN · JANUARY', 'LA SERVILLETA · ENERO', 'gota', {})},
 '3': {'musica': 'tema_tension', 'musica_gan': -4, 'antes': nivel(2, 'repair', 'HIDDEN COST #1 · THE SINK', 'COSTO OCULTO #1 · LA PILETA', 'piletas', {'v': 'triple'})},
}
l = {}
def linea(k, *tomas, sub=None, hud=(), sfx=(), caja=(), **a):
    l[k] = {'toma': T(k, *tomas), **({'sub': sub if isinstance(sub, list) else S(*sub)} if sub else {}), **({'hud': list(hud)} if hud else {}), **({'caja': list(caja)} if caja else {}), **({'sfx': list(sfx)} if sfx else {}), **a}

# ---------------- 0 · COLD OPEN
BAJA = lambda g: [{'en': 0, 'dur': 'fin', 'gan': g, 'rampa': .25}]
k = 's00_l00'; linea(k, P_('reloj'), (1.2, P_('llaves')), (2.2, P_('llaves', v='entrega')), (3.0, P_('trio')),
    sub=SUBS(k, (None, 'Monday, 6:02 a.m.', 'Lunes, 6:02 de la mañana'), ('your boss', 'Your keys. To his son.', 'Tus llaves. Para el hijo.')),
    hud=[LAB('MONDAY', S('6:02 AM', '6:02 DE LA MAÑANA'), 'clock', hasta=2.9)],
    sfx=[FX(k, 'tic_tac', gan=-8, hasta=1.2), FX(k, 'whoosh', 'your boss', -9, mas=-.2), FX(k, 'monedas', 'your boss', -10, mas=.15), FX(k, 'golpe_grave', 'son', -9, mas=-.1)])
k = 's00_l01'; linea(k, P_('nave'), sub=('“Train him.”', '“Enseñale.”'), caja=[{'v': 80000, 'en': 0, 'reset': True}],
    sfx=[FX(k, 'click_luz', gan=-8), FX(k, 'whoosh', gan=-10, mas=-.1), FIN(k, 'pop', -8)])
k = 's00_l02'; linea(k, P_('trio', v='senala'), (.85, P_('sueldo')), ('Yesterday', P_('sueldo', v='ayer')),
    sub=SUBS(k, (None, 'Train him for…', 'Enseñale por…'), ('fifteen', '$15 an hour', '$15 la hora'), ('Yesterday', 'Yesterday: $17', 'Ayer: $17')),
    hud=[CO(k, 'fifteen', (1270, 300), 80, -170, 'down', '$17 → $15', ROJO, h=2.6, unit=S('/ hour', '/ hora'))],
    sfx=[FX(k, 'drain', 'fifteen', -9, mas=-.1), FX(k, 'pop', 'Yesterday', -9, mas=-.1), FIN(k, 'sello', -10, -.1)], fondo_gan=BAJA(-5))
k = 's00_l03'; linea(k, P_('cuelga'), (.8, P_('cruza')), sub=('An empty store. Across the street.', 'Un local vacío. Cruzando la calle.'), sfx=[FX(k, 'puerta_campanita', gan=-12), FX(k, 'whoosh', 'empty', -9, mas=-.6)], fondo_gan=BAJA(-3))
k = 's00_l04'; linea(k, P_('montaje'), (1.0, P_('montaje', v='toldo')), (1.95, P_('montaje', v='frente')), (2.95, P_('montaje', v='pasos')),
    sub=SUBS(k, (None, 'So you put…', 'Así que ponés…'), ('eighty', '$80,000', '$80,000'), ('twenty', '20 steps from his.', 'A 20 pasos del de él.')),
    hud=[{'c': 'gancho', **at(k, 'eighty', .05), 'hasta': 2.0, 'amount': 80000, 'icon': 'key', 'then': ['arrow', 'store', 'question'], 'y': 470}],
    sfx=[FX(k, 'golpe_grave', 'eighty', -7, mas=.0), FX(k, 'whoosh', 'coffee', -10, mas=-.2), FX(k, 'pop', 'twenty', -10), FIN(k, 'ding', -10)], fondo_gan=BAJA(-5))
k = 's00_l05'; linea(k, P_('destello'), (.9, P_('destello', v='maquina')), (1.75, P_('destello', v='impuestos')), (2.5, P_('destello', v='sink')),
    sub=SUBS(k, (None, '3 hidden costs', '3 costos ocultos'), ('The first', '#1: a sink.', '#1: una pileta.')), hud=[OCU],
    sfx=[FX(k, 'pop', gan=-8, mas=.05), FX(k, 'pop', 'costs', -8), FX(k, 'pop', 'waiting', -8), FX(k, 'tic_tac', gan=-13, hasta=3.0), FX(k, 'golpe_grave', 'sink', -8, mas=-.1)], fondo_gan=BAJA(-5))
k = 's00_l06'; linea(k, P_('anio'), (.62, P_('anio', v='invierno')), (1.3, P_('vuelve')), (2.45, P_('vuelve', v='llaves')),
    sub=SUBS(k, (None, 'One year in…', 'Un año después…'), ('your old', 'Guess who walks in.', 'Adiviná quién entra.')),
    hud=[CO(k, 'One', (960, 330), 0, -150, 'calendar', S('ONE YEAR LATER', 'UN AÑO DESPUÉS'), ORO, h=2.6)],
    sfx=[FX(k, 'whoosh', gan=-9), FX(k, 'whoosh', 'year in', -10, mas=.2), FX(k, 'puerta_campanita', 'your old', -8), FX(k, 'monedas', 'holding', -9, mas=-.1), FIN(k, 'golpe_grave', -8)])

# ---------------- 1 · THE PREMISE
k = 's01_l00'; linea(k, P_('antes'), (1.9, P_('antes', v='abre')), (3.0, P_('antes', v='granos')), (4.25, P_('antes', v='avena')), (5.45, P_('antes', v='finge')),
    sub=SUBS(k, (None, 'Six years: you WERE the shop.', 'Seis años: vos ERAS el café.'), ('You opened', 'You opened it.', 'Abrías.'), ('You ordered', 'You ordered the beans.', 'Pedías el café.'), ('You knew', 'You knew who took oat milk…', 'Sabías quién tomaba leche de avena…'), ('and who', '…and who was pretending to.', '…y quién hacía como que sí.')),
    hud=[LAB('6 YEARS EARLIER', S('…to last week', '…hasta la semana pasada'), 'calendar', y=250, hasta=hasta(k, None, 'You ordered'))],
    sfx=[FX(k, 'whoosh', gan=-12), FX(k, 'puerta_campanita', 'You opened', -12), FX(k, 'pop', 'You ordered', -11), FX(k, 'pop', 'You knew', -12), FX(k, 'ding', 'and who', -13)])
k = 's01_l01'; linea(k, P_('fila'), pausa=0.9, sub=SUBS(k, (None, 'In this story…', 'En esta historia…'), ('hundred', '190 orders a day', '190 pedidos por día')),
    hud=[CO(k, 'hundred', (900, 520), 320, -270, 'cash', S('190 orders/day', '190 pedidos/día'), ORO)], sfx=[FX(k, 'puerta_campanita', gan=-13), FX(k, 'ding', 'hundred', -10)])
k = 's01_l02'; linea(k, P_('dot'), (1.2, P_('dot', v='monedas')), (2.4, P_('dot', v='taza')),
    sub=SUBS(k, (None, 'Dot, retired mail carrier', 'Dot, cartera jubilada'), ('has not', 'She hasn’t said her order…', 'No dice su pedido…'), ('since', '…since week two.', '…desde la segunda semana.')),
    hud=[LAB('DOT', S('REGULAR', 'CLIENTA FIJA'), 'star', y=690, hasta=2.4)], sfx=[FX(k, 'monedas', 'has not', -10), FIN(k, 'pop', -10)])
k = 's01_l03'; linea(k, P_('russ'), (2.32, P_('russ', v='cardio')), (3.9, P_('corey')), (5.2, P_('corey', v='sinTrabajo')), (6.4, P_('corey', v='bebe')),
    sub=SUBS(k, (None, 'Russ isn’t a villain. He’s 61.', 'Russ no es un villano. Tiene 61.'), ('His cardio', 'His cardiologist gave him a speech.', 'El cardiólogo le dio un discurso.'), ('And Corey', 'Corey: 29, out of work…', 'Corey: 29, sin trabajo…'), ('with a', '…with a 6-week-old baby.', '…y un bebé de 6 semanas.')),
    sfx=[FX(k, 'tic_tac', 'His cardio', -12, hasta=2.0), FX(k, 'puerta_campanita', 'And Corey', -10), FX(k, 'pop', 'with a', -11)])
k = 's01_l04'; linea(k, P_('habla'), ("He's got", P_('habla', v='bebe')), ('no health', P_('habla', v='seguro'), -.15), ("I can't", P_('habla', v='dos')), ('What', P_('habla', v='vos')),
    sub=SUBS(k, (None, '“He’s my son.”', '“Es mi hijo.”'), ("He's got", '“He’s got a baby…”', '“Tiene un bebé…”'), ('no health', '“…and no health insurance.”', '“…y no tiene obra social.”'), ("I can't", '“I can’t pay two managers.”', '“No puedo pagar dos encargados.”'), ('What', '“What would you do?”', '“¿Qué harías vos?”')),
    hud=[LAB('RUSS', S('YOUR BOSS', 'TU JEFE'), 'store', y=690, hasta=2.6)], sfx=[FX(k, 'pop', 'no health', -12), FX(k, 'sello', "I can't", -12, mas=.5), FIN(k, 'golpe_grave', -12)])
k = 's01_l05'; linea(k, P_('dudas'), (1.1, P_('dudas', v='bebe')), sub=('You don’t have a good answer.', 'No tenés una buena respuesta.'), fondo_gan=[{'en': 0, 'dur': 1.0, 'gan': -14, 'rampa': .2}])
k = 's01_l06'; linea(k, P_('trato'), ('Now he', P_('trato', v='menos')), (5.85, P_('trato', v='ensena')), (6.95, P_('trato', v='corey')),
    sub=SUBS(k, (None, 'As manager…', 'Como encargada…'), ('thirty', '$39,780 a year', '$39,780 al año'), ('Now he', 'Now: $2 less an hour', 'Ahora: $2 menos por hora'), ('and teach', '…and teach the new manager…', '…y enseñarle al nuevo encargado…'), ('how to do', '…how to do YOUR job.', '…a hacer TU trabajo.')),
    hud=[CO(k, 'thirty', (1010, 800), 300, -330, 'staff', S('$39,780 / year', '$39,780 al año'), VERDE, h=2.0),
         CO(k, 'two', (1150, 720), 330, -100, 'down', '$17 → $15', ROJO, h=round(5.85 - seg(k, 'two') - .15, 2), unit=S('/ hour', '/ hora'))],
    sfx=[FX(k, 'ka_ching', 'thirty', -11), FX(k, 'drain', 'two', -10, mas=-.2), FX(k, 'pop', 'how to', -10)])
k = 's01_l07'; linea(k, P_('delantal'), (1.35, P_('delantal', v='barra')), (2.6, P_('delantal', v='sale')), (3.55, P_('vereda')),
    sub=SUBS(k, (None, 'You fold your apron.', 'Doblás el delantal.'), ('very', 'Very politely.', 'Con mucha educación.'), ("You'll be", 'You’ll be furious…', 'La furia…'), ('on the', '…on the sidewalk.', '…es en la vereda.')),
    sfx=[FX(k, 'pop', 'very', -13), FX(k, 'puerta_campanita', "You'll be", -8, mas=.2), FX(k, 'golpe_grave', 'on the', -11, mas=.3)])
k = 's01_l08'; linea(k, P_('mapa', v='calle'), (1.4, P_('mapa')), (2.65, P_('mapa', v='tazas')), (3.95, P_('mapa', v='puesto')),
    sub=SUBS(k, (None, 'Of the 100 biggest U.S. cities…', 'De las 100 ciudades más grandes de EE. UU.…'), ('Pittsburgh', 'Pittsburgh: most coffee shops per person', 'Pittsburgh: la que más cafés tiene por habitante'), ('actual', 'Actual 2026 ranking', 'Ranking real de 2026')),
    hud=[{'c': 'fuentes', 'en': fr(k, seg(k, "That's")), 'hasta': 'fin', 'bottom': 950, 'text': S('Source in description · 2026 ranking', 'Fuente en la descripción · ranking 2026')}],
    sfx=[FX(k, 'whoosh', 'biggest', -11, mas=-.4), FX(k, 'pop', 'coffee', -10, mas=-.2), FX(k, 'ding', "That's", -10)])
k = 's01_l09'; linea(k, P_('mapa', v='uno'), pausa=1.2, sub=('You’re about to add one.', 'Vos estás por sumar uno.'), hud=[CO(k, "You're", (960, 640), 340, -220, 'store', '+1', ORO, h=1.8)], sfx=[FX(k, 'golpe_grave', gan=-9, mas=.4)])
k = 's01_l10'; linea(k, P_('tapados'), (1.25, P_('tapados', v='golpe')), (2.3, P_('tapados', v='historia')), (4.0, P_('tapados', v='fuentes')),
    sub=SUBS(k, (None, 'I’ll number the hidden costs…', 'Voy a numerar los costos ocultos…'), ('Every', 'Real, or marked as story.', 'Real, o marcado como parte de la historia.'), ('and the sources', 'Sources below ↓', 'Fuentes abajo ↓')),
    sfx=[FX(k, 'pop', gan=-10, mas=.1), FX(k, 'pop', gan=-10, mas=.45), FX(k, 'pop', gan=-10, mas=.8), FX(k, 'golpe_grave', 'as they', -11), FX(k, 'impresora', 'and the sources', -15, mas=-.2)])

# ---------------- 2 · LEVEL 1 · THE NAPKIN
k = 's02_l00'; linea(k, P_('lata'), sub=('First, the money.', 'Primero, la plata.'), sfx=[FX(k, 'monedas', gan=-10)])
k = 's02_l01'; linea(k, P_('noche'), (1.45, P_('noche', v='propinas')), (2.75, P_('noche', v='roomie')), ('A government', P_('noche', v='prestamo')), (6.6, P_('noche', v='tope')),
    sub=SUBS(k, (None, 'You have $30,000.', 'Tenés $30,000.'), ("That's", '6 years of tips…', '6 años de propinas…'), ('and one', '…and one roommate who never leaves.', '…y un compañero de cuarto que no se va nunca.'), ('A government', 'A government-backed microloan…', 'Un microcrédito con respaldo estatal…'), ('fifty', 'Microloan: +$50,000', 'Microcrédito: +$50,000'), ('the most', 'The program’s maximum.', 'El máximo del programa.')),
    hud=[{'c': 'barras', **at(k, 'A government', .4), 'hasta': hasta(k, 'A government', 'the most', .4), 'x': 1500, 'y': 430, 'w': 520, 'h': 540, 'items': [{'v': 30000, 'icon': 'piggy', 'color': VERDE}, {'v': 50000, 'icon': 'loan', 'color': ORO}]}],
    sfx=[FX(k, 'monedas', "That's", -11), FX(k, 'ding', 'fifty', -11), FX(k, 'ka_ching', 'fifty', -14, mas=.3), FX(k, 'sello', 'the most', -13, mas=.6)])
k = 's02_l02'; linea(k, P_('cuota'), ('Nine', P_('cuota', v='sobre')), ('starting', P_('cuota', v='vacio'), -.1),
    sub=SUBS(k, (None, '11% over 6 years (in this story)', '11% a 6 años (en esta historia)'), ('Nine', '$952 a month', '$952 por mes'), ('starting', 'Coffee sold or not.', 'Vendas café o no.')),
    hud=[CO(k, 'Nine', (960, 700), 390, -300, 'loan', '−$952', ROJO, h=2.4, unit=S('/ month', '/ mes'))],
    sfx=[FX(k, 'whoosh', gan=-13), FX(k, 'drain', 'Nine', -12), FX(k, 'sello', 'starting', -10, mas=.3)])
k = 's02_l03'; linea(k, P_('compra', v='local'), ('First month', P_('compra', v='deposito')), ('A used', P_('compra', v='usada')), ('A new', P_('compra', v='nueva')),
    pausa=1.7, sub=SUBS(k, (None, '900 sq ft', '900 pies cuadrados (unos 84 m²)'), ('two thousand', '900 sq ft · $2,000 a month', '900 pies² · $2,000 por mes'), ('First month', 'First month + deposit: $4,000', 'Primer mes + depósito: $4,000'), ('A used', 'Used espresso machine: $9,000', 'Máquina de espresso usada: $9,000'), ('A new', 'New: about $11,000', 'Nueva: unos $11,000')),
    caja=[CAJA(k, 76000, 'four thousand'), CAJA(k, 67000, 'nine thousand')],
    hud=[CO(k, 'two thousand', (800, 830), -260, -450, 'key', '$2,000', ORO, h=2.4, unit=S('/ month', '/ mes')),
         REC('e5a_serv', '0601', 'receipt', S('The napkin', 'La servilleta'), 5, x=1650, y=120, s=.66), RL(k, 'e5a_serv', 'four thousand', 'key', S('Deposit', 'Depósito'), -4000), RL(k, 'e5a_serv', 'nine thousand', 'supplies', S('Espresso machine', 'Máquina'), -9000),
         CO(k, 'eleven', (900, 640), -330, -340, 'cash', '≈ $11,000', AZUL, h=1.9)],
    sfx=[FX(k, 'whoosh', gan=-13), FX(k, 'sello', 'four thousand', -11), FX(k, 'ka_ching', 'nine thousand', -12), FX(k, 'pop', 'eleven', -10)])
def recibo_sigue(i, previas, icon='receipt'):   # el mismo recibo con lo ya gastado impreso
    return [REC(i, '0601', 'receipt', S('The napkin', 'La servilleta'), 5, x=1650, y=120, s=.66)] + [{**RL(None, i, None, ic, la, a, .0), 'ya': True} for ic, la, a in previas]
V = [('key', S('Deposit', 'Depósito'), -4000), ('supplies', S('Espresso machine', 'Máquina'), -9000)]
k = 's02_l04'; linea(k, P_('compra', v='molinillos'), ('Fridges', P_('compra', v='frio')), ('Counter', P_('compra', v='mostrador')), (7.2, P_('serv', v='anota', n0=4, n1=5)),
    sub=SUBS(k, (None, '2 grinders: $4,200', '2 molinillos: $4,200'), ('Fridges', 'Fridges, ice, brewer: $8,000', 'Heladeras, hielo y cafetera: $8,000'), ('Counter', 'Counter & paint (DIY): $8,800', 'Mostrador y pintura (vos): $8,800')),
    caja=[CAJA(k, 62800, 'forty-two'), CAJA(k, 54800, 'eight thousand'), CAJA(k, 46000, 'eighty-eight')],
    hud=recibo_sigue('e5a_serv2', V) + [RL(k, 'e5a_serv2', 'forty-two', 'supplies', S('Grinders', 'Molinillos'), -4200), RL(k, 'e5a_serv2', 'eight thousand', 'fridge', S('Cold & brew', 'Frío y café'), -8000), RL(k, 'e5a_serv2', 'eighty-eight', 'build', S('Counter, paint', 'Mostrador'), -8800)],
    sfx=[FX(k, 'whoosh', gan=-13), FX(k, 'ka_ching', 'forty-two', -13), FX(k, 'ka_ching', 'eight thousand', -13), FX(k, 'ka_ching', 'eighty-eight', -13)])
V += [('supplies', S('Grinders', 'Molinillos'), -4200), ('fridge', S('Cold & brew', 'Frío y café'), -8000), ('build', S('Counter, paint', 'Mostrador'), -8800)]
k = 's02_l05'; linea(k, P_('compra', v='cartel'), ('A register', P_('compra', v='caja')), ('First stock', P_('compra', v='stock')), ('Paperwork', P_('compra', v='papeles')),
    sub=SUBS(k, (None, 'Sign: $1,600', 'Cartel: $1,600'), ('A register', 'Register: $900', 'Caja: $900'), ('First stock', 'First stock: $2,500', 'Primera mercadería: $2,500'), ('Paperwork', 'Paperwork: $1,000', 'Trámites: $1,000')),
    caja=[CAJA(k, 44400, 'sixteen'), CAJA(k, 43500, 'nine hundred'), CAJA(k, 41000, 'twenty-five'), CAJA(k, 40000, 'a thousand')],
    hud=recibo_sigue('e5a_serv3', V[-3:]) + [RL(k, 'e5a_serv3', 'sixteen', 'ads', S('Sign', 'Cartel'), -1600), RL(k, 'e5a_serv3', 'nine hundred', 'cash', S('Register', 'Caja'), -900), RL(k, 'e5a_serv3', 'twenty-five', 'milk', S('First stock', 'Mercadería'), -2500), RL(k, 'e5a_serv3', 'a thousand', 'check', S('Paperwork', 'Trámites'), -1000)],
    sfx=[FX(k, 'pop', gan=-11), FX(k, 'ka_ching', 'A register', -13), FX(k, 'pop', 'First stock', -11), FX(k, 'sello', 'Paperwork', -10, mas=.3)])
k = 's02_l06'; linea(k, P_('serv', v='total'), ('Which', P_('lata', v='queda')), ('You actually', P_('noche', v='rie')),
    sub=SUBS(k, (None, 'Total: $40,000', 'Total: $40,000'), ('Which', '$40,000 left in the bank', '$40,000 quedan en el banco'), ('You actually', 'You laugh out loud.', 'Te reís en voz alta.')),
    hud=[REC('e5a_tot', '0601', 'receipt', S('The napkin', 'La servilleta'), 2, x=1640, y=120, s=.6, h=hasta(k, None, 'Which')), RL(None, 'e5a_tot', None, 'receipt', S('9 lines', '9 renglones'), -40000),
         CO(k, 'forty thousand sitting', (1000, 700), 340, -340, 'piggy', '$40,000', VERDE, h=hasta(k, 'forty thousand sitting', 'You actually'))],
    sfx=[FX(k, 'impresora', gan=-15), FX(k, 'ding', 'forty thousand sitting', -10), FIN(k, 'pop', -10)])
k = 's02_l07'; linea(k, P_('serv', v='falta'), ("There's", P_('gota'), -.1), sub=SUBS(k, (None, 'Look at the napkin again.', 'Mirá la servilleta otra vez.'), ("There's", 'No line for water.', 'No hay renglón para el agua.')),
    sfx=[FX(k, 'pop', "There's", -9, mas=.4), FIN(k, 'golpe_grave', -12)])

# ---------------- 3 · LEVEL 2 · THE SINK
k = 's03_l00'; linea(k, P_('febrero'), (1.35, P_('ray')), (3.9, P_('ray', v='mostrador')), (5.25, P_('ray', v='atras')),
    sub=SUBS(k, (None, 'February', 'Febrero'), ('Your plumber', 'Ray, your plumber, looks for…', 'Ray, tu plomero, busca…'), ('He checks behind', 'Behind the counter…', 'Atrás del mostrador…'), ('He checks the', '…and in the back.', '…y al fondo.')),
    hud=[LAB('RAY', S('PLUMBER', 'PLOMERO'), 'repair', at={'x': 1540, 'y': 760}, en=fr(k, seg(k, 'Your plumber')), hasta=hasta(k, 'Your plumber', 'He checks behind'))],
    sfx=[FX(k, 'whoosh', gan=-12), FX(k, 'puerta_campanita', 'Your plumber', -10), FX(k, 'click_luz', 'He checks behind', -11), FX(k, 'pop', 'He checks the', -12)])
k = 's03_l01'; linea(k, P_('ray', v='habla'), ('Phones', P_('ray', v='telefonos')), sub=SUBS(k, (None, '“This was a phone repair place.”', '“Esto era un local de celulares.”'), ('Phones', '“Phones don’t need a sink.”', '“Los celulares no necesitan pileta.”')), sfx=[FIN(k, 'golpe_grave', -12)])
k = 's03_l02'; linea(k, P_('uso'), (3.1, P_('uso', v='sello')), (4.6, P_('uso', v='planos')), (5.95, P_('uso', v='freno')),
    sub=SUBS(k, (None, 'Phone store → food business', 'De celulares a comida'), ('change', '“Change of use”', '“Cambio de uso”'), ('The county', 'County health has to approve…', 'Salud del condado tiene que aprobar…'), ('your drawings', '…your drawings…', '…tus planos…'), ('before', '…before anyone builds.', '…antes de que alguien construya.')),
    hud=[CO(k, 'change', (960, 500), 340, -270, 'store', S('CHANGE OF USE', 'CAMBIO DE USO'), ORO, h=2.6)],
    sfx=[FX(k, 'whoosh', 'change', -12), FX(k, 'sello', 'approve', -10), FX(k, 'golpe_grave', 'before', -12, mas=.3)])
k = 's03_l03'; linea(k, P_('almanaque'), pausa=1.4, sub=SUBS(k, (None, 'And it says the review takes…', 'Y dice que la revisión tarda…'), ('six to', '6 to 8 weeks. At least.', 'De 6 a 8 semanas. Mínimo.')),
    hud=[CO(k, 'six to', (1180, 720), 300, -120, 'calendar', S('6–8 weeks', '6–8 semanas'), ROJO, h=1.8)], sfx=[FX(k, 'whoosh', gan=-12), FX(k, 'tic_tac', gan=-13, hasta=2.4)])
k = 's03_l04'; linea(k, P_('piletas'), ('a three', P_('piletas', v='triple')), ('a mop', P_('piletas', v='trapeador')), ('and a grease', P_('piletas', v='grasa')), ('For a', P_('piletas', v='todas')),
    sub=SUBS(k, (None, '1. Hand sink', '1. Lavamanos'), ('a three', '2. Three-compartment sink', '2. Pileta de tres bachas'), ('a mop', '3. Mop sink', '3. Pileta para trapeador'), ('and a grease', '4. Grease trap', '4. Trampa de grasa'), ('For a', 'For a coffee shop.', 'Para un café.')),
    sfx=[FX(k, 'pop', 'hand', -8, mas=-.1), FX(k, 'pop', 'a three', -8), FX(k, 'pop', 'a mop', -8), FX(k, 'pop', 'and a grease', -8), FIN(k, 'golpe_grave', -10, -.2)])
k = 's03_l05'; linea(k, P_('cano'), (1.6, P_('cano', v='cable')), ('The grease', P_('cano', v='trampa')),
    sub=SUBS(k, (None, 'New pipes…', 'Caños nuevos…'), ('bigger', '…and a bigger electrical line:', '…y una línea eléctrica más grande:'), ('fourteen', 'Pipes + power: $14,500', 'Caños + luz: $14,500'), ('The grease', 'Grease trap: $3,500', 'Trampa de grasa: $3,500')),
    caja=[CAJA(k, 25500, 'fourteen'), CAJA(k, 22000, 'thirty-five')],
    hud=[REC('e5a_obra', '0602', 'repair', S('Hidden cost #1', 'Costo oculto #1'), 3), RL(k, 'e5a_obra', 'fourteen', 'repair', S('Pipes + power', 'Caños + luz'), -14500), RL(k, 'e5a_obra', 'thirty-five', 'supplies', S('Grease trap', 'Trampa de grasa'), -3500)],
    sfx=[FX(k, 'whoosh', gan=-13), FX(k, 'ka_ching', 'fourteen', -11), FX(k, 'ka_ching', 'thirty-five', -11)])
O = [('repair', S('Pipes + power', 'Caños + luz'), -14500), ('supplies', S('Grease trap', 'Trampa de grasa'), -3500)]
def obra_sigue(i, previas, n=3, **a): return [REC(i, '0602', 'repair', S('Hidden cost #1', 'Costo oculto #1'), n, **a)] + [{**RL(None, i, None, ic, la, v, .0), 'ya': True} for ic, la, v in previas]
k = 's03_l06'; linea(k, P_('papeles'), ('Permits', P_('papeles', v='permisos')), sub=SUBS(k, (None, 'Drawings: $2,500', 'Planos: $2,500'), ('Permits', 'Permits & fees: $1,400', 'Permisos y tasas: $1,400')),
    caja=[CAJA(k, 19500, 'twenty-five'), CAJA(k, 18100, 'fourteen')],
    hud=obra_sigue('e5a_obra2', O, 4) + [RL(k, 'e5a_obra2', 'twenty-five', 'build', S('Drawings', 'Planos'), -2500), RL(k, 'e5a_obra2', 'fourteen', 'check', S('Permits', 'Permisos'), -1400)],
    sfx=[FX(k, 'pop', gan=-12), FX(k, 'ka_ching', 'twenty-five', -12), FX(k, 'sello', 'Permits', -10), FX(k, 'ka_ching', 'fourteen', -12)])
O += [('build', S('Drawings', 'Planos'), -2500), ('check', S('Permits', 'Permisos'), -1400)]
k = 's03_l07'; linea(k, P_('balde'), ("where you", P_('balde', v='cero')), ('Two extra', P_('balde', v='renta')),
    sub=SUBS(k, (None, 'And while you wait, rent.', 'Y mientras esperás, alquiler.'), ('where you', 'Not one cup sold.', 'Sin vender un solo vaso.'), ('four', '2 extra months: $4,000', '2 meses extra: $4,000')),
    caja=[CAJA(k, 14100, 'four')],
    hud=obra_sigue('e5a_obra3', O, 5) + [RL(k, 'e5a_obra3', 'four', 'key', S('2 months rent', '2 meses alquiler'), -4000)], sfx=[FX(k, 'drain', 'four', -10), FIN(k, 'golpe_grave', -12)])
k = 's03_l08'; linea(k, P_('total'), ('Almost', P_('total', v='maquinas')), ('spent', P_('total', v='tapado')),
    sub=SUBS(k, (None, '$25,900', '$25,900'), ('Almost', 'Almost 3 espresso machines…', 'Casi 3 máquinas de espresso…'), ('spent', '…no customer will ever see.', '…que ningún cliente va a ver.')),
    hud=[CO(k, 'Twenty', (960, 640), 340, -340, 'repair', '−$25,900', ROJO, h=hasta(k, 'Twenty', 'Almost')),
         {'c': 'barras', **at(k, 'Almost', .5), 'hasta': 1.9, 'x': 1690, 'y': 340, 'w': 380, 'h': 440, 'items': [{'v': 25900, 'icon': 'repair', 'color': ROJO}, {'v': 9000, 'icon': 'supplies', 'color': ORO}]}],
    sfx=[FX(k, 'golpe_grave', gan=-8, mas=.9), FX(k, 'pop', 'Almost', -10), FX(k, 'whoosh', 'spent', -12)])
k = 's03_l09'; linea(k, P_('total', v='colchon'), pausa=1.4, sub=SUBS(k, (None, 'Your $40,000 cushion…', 'Tu colchón de $40,000…'), ('fourteen', '…is now $14,100.', '…ahora es de $14,100.')),
    hud=[CO(k, 'forty', (960, 640), 360, -320, 'piggy', '$40,000', VERDE, h=hasta(k, 'forty', 'fourteen')), CO(k, 'fourteen', (900, 700), 420, -380, 'piggy', '$14,100', ROJO, h=1.9)], sfx=[FX(k, 'drain', 'fourteen', -9, mas=-.3)])
k = 's03_l10'; linea(k, P_('russ_cafe'), ('He hands', P_('russ_cafe', v='da'), -.1), sub=('One cold afternoon, Russ crosses the street.', 'Una tarde fría, Russ cruza la calle.'), sfx=[FX(k, 'whoosh', gan=-15), FX(k, 'pop', 'He hands', -12)])
k = 's03_l11'; linea(k, P_('russ_cafe', v='habla'), ('You know', P_('russ_cafe', v='agujero')), sub=SUBS(k, (None, '“You look frozen.”', '“Estás congelada.”'), ('You know', '“You could’ve just stayed.”', '“Podrías haberte quedado.”')), hud=[LAB('RUSS', S('ACROSS THE STREET', 'ENFRENTE'), 'store', y=250, hasta=2.2)])
k = 's03_l12'; linea(k, P_('russ_cafe', v='toma'), ("It's", P_('russ_cafe', v='blend'), -.15), sub=SUBS(k, (None, 'The coffee is good.', 'El café está bueno.'), ("It's", 'It’s the blend you picked.', 'Es la mezcla que elegiste vos.')), sfx=[FIN(k, 'ding', -12)])

# ---------------- control y salida
falta = [q for q in LIN if q not in l]; assert not falta, falta
js = open(f'{AQ}/escenas/ep05_n1.js').read(); usadas = [(x['k'], x.get('p', {})) for v in l.values() for x in v['toma']] + [(s['antes']['toma'], s['antes']['p']) for s in secciones.values() if 'antes' in s]
for c, p in usadas:
    assert f'async {c}(' in js, c
    assert 'v' not in p or f"'{p['v']}'" in js, (c, p)
ks = list(l); durs = []
for i, q in enumerate(ks):
    d = LIN[q]['dur']; fin = d + (.42 if i + 1 < len(ks) and ks[i + 1][:3] == q[:3] else 1.3) - .12; e = [x['en'] * d - (0 if x['en'] else .12) for x in l[q]['toma']] + [fin]
    for a, b, x in zip(e, e[1:], l[q]['toma']):
        durs.append((x['k'], x.get('p', {}), round(b - a, 2)))
        if not (.9 if q < 's01' else 1.2) <= b - a <= 4.3: print(f"  duración {b - a:.2f} s: {q} {x['k']} {x.get('p', '')}")
json.dump({'opciones': {'cerrar_en_corte': True, 'maestro': {'lufs': -14, 'tp': -2}}, 'secciones': secciones, 'lineas': l}, open(f'{AQ}/guiones/ep05_plan_n1.json', 'w'), ensure_ascii=False, indent=1)
if '--durs' in sys.argv: json.dump(durs, open(sys.argv[sys.argv.index('--durs') + 1], 'w'))
print(f'{len(l)} líneas, {len(usadas)} tomas ({len({json.dumps(u) for u in usadas})} distintas)')
