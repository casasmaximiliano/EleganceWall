# genera guiones/ep06_plan_n2.json (EP06 cleaning business · secciones 4-6). Cifras: guiones/ep06_numeros.py (se importa y se compara).
# 4 · LEVEL 3 muy barata · 5 · COSTO OCULTO #2 el baúl · 6 · COSTO OCULTO #3 el seis por ciento. Tomas: escenas/ep06_n2.js (e6b_*).
# Caja: la parte 1 termina en 869 → marzo cerrado 2,465 → abril 5,312 → mayo 8,988 → junio 13,216 → alternador 12,281 → julio 15,680 → agosto 19,908 → sep 24,413 → impuesto 23,337 → oct 27,565.
# Tiempos: seg(línea, palabra) usa las pausas REALES del .wav (-v: duración de cada toma).
import json, os, sys
AQ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path[:0] = [f'{AQ}/guiones', os.path.dirname(os.path.abspath(__file__))]
import contextlib, io
with contextlib.redirect_stdout(io.StringIO()):
    import ep06_numeros as N
from hora_pausas import reloj
LIN = {f"s{r['sec']:02d}_l{r['n']:02d}": r for r in json.load(open(f'{AQ}/voz/ep06/lineas.json')) if 4 <= r['sec'] <= 6}
CAJ = {m: x['caja'] for m, x in N.res.items()}
assert [CAJ[m] for m in N.meses[2:10]] == [2465, 5312, 8988, 13216, 15680, 19908, 24413, 27565]
assert [N.casas[m] for m in ('Apr', 'May', 'Jun', 'Jul', 'Aug', 'Oct')] == [22, 28, 32, 26, 32, 32]
assert (N.ventas_mes['Jun'], N.ventas_mes['Jul'], N.alternador, N.grua, N.millas, N.hasta_sep, N.sobre_linea, N.deuda_impuesto, N.impuesto_por_casa) == (4800, 3900, 840, 95, 6744, 29940, 17940, 1076, 9)
TRAS_ALT = CAJ['Jun'] - N.alternador - N.grua; TRAS_IMP = CAJ['Sep'] - N.deuda_impuesto
assert (TRAS_ALT, TRAS_IMP) == (12281, 23337)

seg = reloj(LIN, f'{AQ}/voz/ep06')
def at(k, w, mas=0.0): return {'en': round((w if isinstance(w, (int, float)) else seg(k, w)) / LIN[k]['dur'], 4), 'mas': round(mas, 3)}
S = lambda en, es: {'en': en, 'es': es}
W = lambda *ps, mas=0.0: ('@', ps, mas)      # momentos de la toma (p.ev): se calculan contra el corte en que empieza
def P_(t, v=None, **p): return {'k': 'e6b_' + t, **({'p': {**({'v': v} if v else {}), **p}} if v or p else {})}
def T(k, *c):                                # la primera toma arranca con la línea; las otras con (palabra | segundo, toma)
    out = []
    for x in c:
        if isinstance(x, dict): q, ini, en = x, -.12, 0
        else:
            q = x[1]; ini = max(.01, seg(k, x[0]) - .1) if isinstance(x[0], str) else x[0]; en = round(ini / LIN[k]['dur'], 4)
        q = json.loads(json.dumps(q)); e = q.get('p', {}).get('ev')
        if e and e[0] == '@': q['p']['ev'] = [round(max(.02, (seg(k, w) if isinstance(w, str) else w) + e[2] - ini), 2) for w in e[1]]
        out.append({**q, 'en': en})
    return out
def CO(k, w, xy, dx, dy, icon, text=None, h='fin', mas=.05, **a): return {'c': 'callout', **at(k, w, mas), 'hasta': h, 'at': {'x': xy[0], 'y': xy[1]}, 'dx': dx, 'dy': dy, 'icon': icon, **({'text': text} if text else {}), **a}
def FX(k, s, w=None, gan=-9, mas=0.0, **a): return {'s': s, **(at(k, w, mas) if w is not None else {'en': 0, 'mas': mas}), 'gan': gan, **a}
def LAB(n, sub, icon, h='fin', y=690, x=90): return {'c': 'etiqueta', 'mode': 'lower', 'name': n, 'sub': sub, 'icon': icon, 'at': {'x': x, 'y': y}, 'en': .03, 'hasta': h}
def SUBS(k, *ps): return [{'en': en, 'es': es, 'desde': round(max(0, seg(k, w) - .05) / LIN[k]['dur'], 4) if w else 0} for w, en, es in ps]
def REC(k, i, icon, titulo, n, w, mas=-.3): return {'c': 'recibo', 'id': i, **at(k, w, mas), 'hasta': 'fin', 'icon': icon, 'no': '0602', 'max': n, 'width': 520, 'title': titulo, 'states': [{'t': 0, 'mode': 'big', 'x': 1660, 'y': 120, 's': .62}]}
def RL(k, i, w, icon, label, amount, mas=.05): return {'c': 'recibo_linea', 'id': i, 'icon': icon, 'label': label, 'amount': amount, **at(k, w, mas)}
def CJ(k, v, w, mas=.1): return {'v': v, **at(k, w, mas)}
def OCU(k, n, icon, w): return {'c': 'ocultos', 'en': 0, 'hasta': 'fin', 'ts': [0, 0, 0], 'y': 8, 'revela': [{'n': i, 't': 0, 'icon': c} for i, c in ((1, 'supplies'), (2, 'truck')) if i < n] + [{'n': n, 'icon': icon, 'linea': k, **at(k, w)}]}
nivel = lambda n, icon, en, es, toma: {'dur': 2.4, 'toma': toma['k'], 'p': toma.get('p', {}), 'hud': [{'c': 'nivel', 'n': n, 'icon': icon, 'sub': S(en, es), 'of': 7}], 'sfx': [{'s': 'whoosh'}, {'s': 'stinger_nivel', 'mas': .1}]}
sec = {
 '4': {'musica': 'tema_verano', 'musica_gan': -5, 'antes': nivel(3, 'cash', 'TOO CHEAP · APRIL', 'DEMASIADO BARATA · ABRIL', P_('porche', 'tarjeta'))},
 '5': {'musica': 'tema_tension', 'musica_gan': -4, 'antes': nivel(4, 'truck', 'HIDDEN COST #2 · THE TRUNK', 'COSTO OCULTO #2 · EL BAÚL', P_('julio', 'lleno'))},
 '6': {'musica': 'tema_tension', 'musica_gan': -5, 'antes': nivel(5, 'receipt', 'HIDDEN COST #3 · THE SIX PERCENT', 'COSTO OCULTO #3 · EL SEIS POR CIENTO', P_('priya', 'tarjeta'))},
}
L = {}
def linea(k, *tomas, sub=None, hud=(), sfx=(), caja=(), **a):
    L[k] = {'toma': T(k, *tomas), **({'sub': sub if isinstance(sub, list) else S(*sub)} if sub else {}), **({'hud': list(hud)} if hud else {}), **({'caja': list(caja)} if caja else {}), **({'sfx': list(sfx)} if sfx else {}), **a}

# ---------------- SECCIÓN 4 · LEVEL 3 · muy barata
k = 's04_l00'; linea(k, P_('porche', 'sienta', ev=W('sits', mas=0)), sub=('April. Lois sits you down.', 'Abril. Lois te sienta en el porche.'), caja=[CJ(k, CAJ['Mar'], 'April', .4)], sfx=[FX(k, 'ding', 'sits', -16)])
k = 's04_l01'; linea(k, P_('porche', 'lois'), ('My neighbors', P_('porche', 'senala')), hud=[LAB('LOIS', S('your best client', 'tu mejor clienta'), 'house', h=2.2)],
  sub=SUBS(k, (None, '“You’re too cheap.”', '“Sos demasiado barata.”'), ('My neighbors', '“My neighbors think something’s wrong with you.”', '“Mis vecinos creen que algo te pasa.”')), sfx=[FX(k, 'pop', 'too cheap', -13)])
k = 's04_l02'; linea(k, P_('precio', ev=W('a hundred fifty', mas=.05)), ('Your voice', P_('porche', 'quiebra', ev=W('word fifty', mas=0))), ('In this story', P_('porche', 'nadie')),
  sub=SUBS(k, (None, 'You go up…', 'Subís…'), ('a hundred fifty', '$120 → $150', '$120 → $150'), ('Your voice', 'Your voice cracks', 'Se te quiebra la voz'), ('In this story', 'Nobody leaves (in this story)', 'Nadie se va (en esta historia)')),
  sfx=[FX(k, 'ka_ching', 'a hundred fifty', -12), FX(k, 'pop', 'word fifty', -13)])
k = 's04_l03'; linea(k, P_('pines', 'lois', ev=W(.3)), ('The map', P_('pines', 'calle')), sub=SUBS(k, (None, 'A church, a book club, no filter', 'Iglesia, club de lectura, cero filtro'), ('The map', 'Her whole street', 'Toda su cuadra')),
  sfx=[FX(k, 'pop', 'church', -12), FX(k, 'pop', 'book', -12), FX(k, 'pop', 'filter', -12), FX(k, 'pop', 'The map', -10), FX(k, 'pop', 'street', -12)])
k = 's04_l04'; linea(k, P_('casa', 'reloj', ev=W('three and a half', mas=-.2)), ('Oven', P_('casa', 'horno')), ('beds', P_('casa', 'cama')), ('Then you', P_('carga', 'carga')), ('drive', P_('carga', 'maneja')), ('bag of', P_('trapos')),
  sub=SUBS(k, (None, 'One house: about 3½ hours', 'Una casa: unas 3 horas y media'), ('Oven', 'Oven, shower, beds, floors', 'Horno, ducha, camas, pisos'), ('Then you', 'Load the car, drive…', 'Cargás el auto, manejás…'), ('and wash', '…and wash rags at midnight', '…y lavás trapos a medianoche')),
  sfx=[FX(k, 'tic_tac', None, -13, hasta=1.8), FX(k, 'whoosh', 'Oven', -15), FX(k, 'whoosh', 'beds', -15), FX(k, 'pop', 'load', -13), FX(k, 'whoosh', 'drive', -13), FX(k, 'tic_tac', 'midnight', -13, hasta=.9)])
k = 's04_l05'; linea(k, P_('entrena', 'silla'), ('Top before', P_('entrena', 'arriba')), ('Dust before', P_('entrena', 'polvo')), ('Bathroom last', P_('entrena', 'bano')),
  sub=SUBS(k, (None, 'Lois trains you from a chair', 'Lois te entrena desde una silla'), ('Top before', 'Top before bottom.', 'De arriba hacia abajo.'), ('Dust before', 'Dust before floor.', 'Primero el polvo, después el piso.'), ('Bathroom last', 'Bathroom last.', 'El baño, al final.')),
  sfx=[FX(k, 'pop', 'Top before', -13), FX(k, 'pop', 'Dust before', -13), FX(k, 'ding', 'Bathroom last', -13)])
k = 's04_l06'; linea(k, P_('huele', 'huele'), ('lemon', P_('huele', 'corre')), hud=[LAB('TASHA', S('your roommate', 'tu compañera de casa'), 'heart')],
  sub=('“You smell like lemon and regret.”', '“Olés a limón y arrepentimiento.”'), sfx=[FX(k, 'whoosh', 'lemon', -15)], pausa=.7)
k = 's04_l07'; linea(k, P_('agenda', mes='APRIL', n=N.casas['Apr']), ('May', P_('agenda', mes='MAY', n=N.casas['May'])), ('June', P_('agenda', mes='JUNE', n=N.casas['Jun'])),
  sub=SUBS(k, (None, 'April: 22 houses', 'Abril: 22 casas'), ('May', 'May: 28 houses', 'Mayo: 28 casas'), ('June', 'June: 32 houses', 'Junio: 32 casas')),
  caja=[CJ(k, CAJ['Apr'], 'twenty-two'), CJ(k, CAJ['May'], 'twenty-eight'), CJ(k, CAJ['Jun'], 'thirty-two')], sfx=[FX(k, 'pop', None, -12), FX(k, 'pop', 'May', -12), FX(k, 'ka_ching', 'thirty-two', -12)])
k = 's04_l08'; linea(k, P_('plata', 'junio', ev=W('four thousand', mas=-.1)), ('Before costs', P_('plata', 'escritorio', ev=W('well over', 'half', mas=-.1))),
  sub=SUBS(k, (None, 'June brings in…', 'En junio entran…'), ('four thousand', 'June: $4,800', 'Junio: $4,800'), ('Before costs', 'Before costs…', 'Antes de gastos…'), ('well over', '…over 1½ months at the desk', '…más de 1½ meses de mostrador')),
  sfx=[FX(k, 'ka_ching', 'four thousand', -10), FX(k, 'monedas', None, -13), FX(k, 'pop', 'half', -13)])
k = 's04_l09'; linea(k, P_('noche', 'sofa'), (1.1, P_('cel', 'escribe')), ('Then you', P_('cel', 'borra')), ("You've", P_('noche', 'mira')),
  sub=SUBS(k, (None, 'You type it out to Gail', 'Se lo escribís a Gail'), ('Then you', 'Then you delete it', 'Y lo borrás'), ("You've", 'Every month since January', 'Todos los meses desde enero')),
  sfx=[FX(k, 'impresora', 'Gail', -20, hasta=.8), FX(k, 'whoosh', 'delete', -14)])
k = 's04_l10'; linea(k, P_('cel', 'vibra'), ('Your heart', P_('noche', 'vibra', ev=W('something', mas=-.4))), sub=SUBS(k, (None, 'In May, she actually calls', 'En mayo, llama ella'), ('Your heart', 'Your heart does something stupid', 'El corazón hace una tontería')),
  sfx=[FX(k, 'ding', None, -9), FX(k, 'ding', None, -9, .45), FX(k, 'golpe_grave', 'something', -14)])
k = 's04_l11'; linea(k, P_('gail', 'habla'), sub=('“The new girl can’t find the Henderson file.”', '“La chica nueva no encuentra la carpeta Henderson.”'), hud=[LAB('GAIL', S('your old boss', 'tu ex jefa'), 'store')])
k = 's04_l12'; linea(k, P_('noche', 'atiende'), sub=('Try your drawer, you say.', '“Probá en tu cajón”, decís.'))
k = 's04_l13'; linea(k, P_('gail', 'cajon'), sub=('“Not that drawer.”', '“Ese cajón no.”'), sfx=[FX(k, 'golpe_grave', None, -14, .1)], pausa=.7)
k = 's04_l14'; linea(k, P_('gail', 'cara'), sub=('“Are you eating?”', '“¿Estás comiendo?”'), pausa=1.0)
k = 's04_l15'; linea(k, P_('guantera'), (1.0, P_('cel', 'fin')), sub=('She hangs up before you can lie', 'Corta antes de que puedas mentir'), sfx=[FX(k, 'click_luz', 1.0, -9)], pausa=1.3)

# ---------------- SECCIÓN 5 · COSTO OCULTO #2 · el baúl
k = 's05_l00'; linea(k, P_('julio', 'lleno'), ('your lunchroom', P_('julio', 'almuerzo')), ('and your only', P_('julio', 'iman')),
  sub=SUBS(k, (None, 'July.', 'Julio.'), ('Your car', 'Your car is your warehouse…', 'Tu auto es tu depósito…'), ('your lunchroom', '…your lunchroom…', '…tu comedor…'), ('and your only', '…and your only way to work', '…y tu única forma de ir a trabajar')),
  sfx=[FX(k, 'pop', 'warehouse', -14), FX(k, 'pop', 'lunchroom', -14), FX(k, 'ding', 'only way', -15)])
k = 's05_l01'; linea(k, P_('julio', 'maneja'), ('every light', P_('tablero', ev=W('every light', mas=.1))), ('and the engine', P_('averia', 'muere', ev=W('quits', mas=-.3))),
  sub=SUBS(k, (None, 'Tuesday, 8:10. 3 houses booked.', 'Martes, 8:10. 3 casas agendadas.'), ('every light', 'Every light comes on…', 'Se prenden todas las luces…'), ('and the engine', '…and the engine quits', '…y el motor se apaga')),
  hud=[OCU(k, 2, 'truck', 'every light')], sfx=[FX(k, 'stinger_costo', 'every light', -6), FX(k, 'drain', 'quits', -9), FX(k, 'golpe_grave', 'quits', -7)], pausa=1.1)
k = 's05_l02'; linea(k, P_('averia', 'mecanico'), ('the part', P_('averia', 'pieza', ev=W('charges', mas=-.1))),
  sub=SUBS(k, (None, 'It’s the alternator', 'Es el alternador'), ('the part', 'It charges the battery', 'Carga la batería'), ("You didn't", 'You didn’t know you owned one', 'No sabías que tenías uno')), sfx=[FX(k, 'pop', 'alternator', -12), FX(k, 'ding', 'charges', -15)])
k = 's05_l03'; linea(k, P_('averia', 'cuenta'), ('plus ninety-five', P_('grua')), ('Nine hundred', P_('averia', 'cara')), ('In February', P_('febrero', ev=W('bigger', mas=0))),
  sub=SUBS(k, (None, 'In this story…', 'En esta historia…'), ('eight hundred', '$840 for the alternator', '$840 el alternador'), ('plus ninety-five', '+ $95 for the tow', '+ $95 la grúa'), ('Nine hundred', 'Total: $935', 'Total: $935'), ('In February', 'In February, bigger than every dollar you had', 'En febrero, más que toda tu plata')),
  hud=[REC(k, 'e6b_alt', 'truck', S('The repair', 'El arreglo'), 2, 'eight hundred'), RL(k, 'e6b_alt', 'eight hundred', 'repair', S('Alternator', 'Alternador'), -N.alternador), RL(k, 'e6b_alt', 'plus ninety-five', 'truck', S('Tow', 'Grúa'), -N.grua)],
  caja=[CJ(k, TRAS_ALT, 'Nine hundred')], sfx=[FX(k, 'impresora', 'eight hundred', -15, hasta=.6), FX(k, 'pop', 'plus ninety-five', -13), FX(k, 'drain', 'Nine hundred', -9), FX(k, 'golpe_grave', 'bigger', -12)], pausa=.8)
k = 's05_l04'; linea(k, P_('tasha', 'llega', ev=W('in a car', mas=-.1)), sub=('Tasha picks you up', 'Tasha te pasa a buscar'), sfx=[FX(k, 'puerta_campanita', 'in a car', -8), FX(k, 'puerta_campanita', 'in a car', -8, .25)])
k = 's05_l05'; linea(k, P_('tasha', 'habla'), ('I just', P_('tasha', 'techo')), hud=[LAB('TASHA', S('getaway driver', 'chofer de emergencia'), 'truck', h=2.0)],
  sub=SUBS(k, (None, '“I’m not touching a mop.”', '“Un trapeador no toco.”'), ('I just', '“I just have a sunroof.”', '“Solo tengo techo corredizo.”')), sfx=[FX(k, 'pop', 'sunroof', -12)])
k = 's05_l06'; linea(k, P_('tasha', 'palmas'), ('Your vacuum', P_('tasha', 'bus')),
  sub=SUBS(k, (None, 'She drives with her palms', 'Maneja con las palmas'), ('to protect', '…to protect the nails', '…para cuidar las uñas'), ('Your vacuum', 'Your vacuum waves at buses', 'La aspiradora saluda colectivos')), sfx=[FX(k, 'whoosh', 'Your vacuum', -13), FX(k, 'pop', 'waving', -13)])
k = 's05_l07'; linea(k, P_('banquina', 'llama'), ('Most of', P_('banquina', 'tacha')), ('One says', P_('banquina', 'otra', ev=W('a cleaner', mas=0))),
  sub=SUBS(k, (None, 'You call from the side of the road', 'Llamás desde la banquina'), ('Most of', 'Most of them move', 'Casi todas cambian de día'), ('One says', 'One finds a cleaner with a car', 'Una busca a alguien con auto'), ('She does', 'She does.', 'Y la encuentra.')),
  sfx=[FX(k, 'pop', 'Most', -13), FX(k, 'sello', 'She does', -10)], pausa=.6)
k = 's05_l08'; linea(k, P_('pines', 'apagan', ev=W('lose six', mas=-.1)), ('A cleaner', P_('agenda', titulo='JULY · 32 → 26', n=32, cruz=6, ev=W("doesn't get", mas=-.6))), ('July brings', P_('plata', 'julio', ev=W('thirty-nine', mas=-.1))),
  sub=SUBS(k, (None, 'You still lose 6 houses', 'Igual perdés 6 casas'), ('A cleaner', '32 booked → 26 done', '32 agendadas → 26 hechas'), ('July brings', 'July brings in…', 'En julio entran…'), ('thirty-nine', 'July: $3,900', 'Julio: $3,900')),
  caja=[CJ(k, CAJ['Jul'], 'thirty-nine')], sfx=[FX(k, 'drain', 'lose six', -11), FX(k, 'sello', "doesn't get", -11), FX(k, 'monedas', 'thirty-nine', -12)], pausa=.6)
k = 's05_l09'; linea(k, P_('millas', 'auto'), ('and you rebuild', P_('millas', 'calendario')), ('By December', P_('millas', 'total', ev=W('six thousand', mas=0))),
  sub=SUBS(k, (None, 'You start writing down every mile', 'Empezás a anotar cada milla'), ('and you rebuild', 'Older ones: from your calendar', 'Las viejas, desde la agenda'), ('By December', 'By December…', 'Para diciembre…'), ('six thousand', '6,744 miles', '6,744 millas')),
  sfx=[FX(k, 'impresora', None, -19, hasta=.8), FX(k, 'pop', 'rebuild', -13), FX(k, 'ka_ching', 'six thousand', -13)])
k = 's05_l10'; linea(k, P_('millas', 'total', ev=W(.02)), ("That's time", P_('lista', ev=W("That's time", 'and gas', mas=.1))),
  sub=SUBS(k, (None, 'Nobody pays you for a single one', 'Nadie te paga ni una'), ("That's time", 'Time and gas…', 'Tiempo y nafta…'), ('that never', '…never on a price list', '…que no están en ninguna lista de precios')),
  hud=[CO(k, .15, (760, 600), -260, -250, 'map', S('6,744 miles · unpaid', '6,744 millas · sin pagar'), h=2.0)], sfx=[FX(k, 'sello', 'single', -12)], pausa=.7)
k = 's05_l11'; linea(k, P_('agosto', 'beso'), ('thirty-two', P_('pines', 'prenden', ev=W('thirty-two', mas=0))), ("You've", P_('agosto', 'arranca')),
  sub=SUBS(k, (None, 'August…', 'Agosto…'), ('thirty-two', '32 houses again', '32 casas otra vez'), ("You've", 'Never loved a car part so much', 'Nunca quisiste tanto un repuesto')),
  caja=[CJ(k, CAJ['Aug'], 'thirty-two')], sfx=[FX(k, 'ding', None, -14), FX(k, 'ka_ching', 'thirty-two', -12)])
k = 's05_l12'; linea(k, P_('sobre', 'guarda'), ('Nobody', P_('sobre', 'marca')), sub=SUBS(k, (None, 'An envelope that says CAR', 'Un sobre que dice AUTO'), ('Nobody', 'Nobody had to tell you twice', 'No hizo falta que te lo repitan')),
  sfx=[FX(k, 'monedas', None, -12), FX(k, 'sello', 'Nobody', -11)], pausa=1.0)

# ---------------- SECCIÓN 6 · COSTO OCULTO #3 · el seis por ciento
k = 's06_l00'; linea(k, P_('priya', 'entra'), ('to look', P_('priya', 'caja')), ('She eats', P_('priya', 'pretzel')),
  sub=SUBS(k, (None, 'September. A tax preparer: Priya.', 'Septiembre. Una contadora: Priya.'), ('to look', 'She looks at your shoebox', 'Mira tu caja de zapatos'), ('She eats', 'One pretzel per receipt', 'Un pretzel por recibo')),
  hud=[LAB('PRIYA', S('tax preparer', 'contadora'), 'receipt', h=2.6, x=1360)], sfx=[FX(k, 'puerta_campanita', None, -14), FX(k, 'pop', 'She eats', -13), FX(k, 'pop', 'receipt', -13)])
k = 's06_l01'; linea(k, P_('priya', 'habla'), ("Where's", P_('priya', 'facturas')), sub=SUBS(k, (None, '“These are your invoices.”', '“Estas son tus facturas.”'), ("Where's", '“Where’s the sales tax?”', '“¿Dónde está el impuesto a las ventas?”')), sfx=[FX(k, 'golpe_grave', 'sales tax', -13)])
k = 's06_l02'; linea(k, P_('priya', 'tu'), sub=('On cleaning, you say.', '“¿En la limpieza?”, decís.'))
k = 's06_l03'; linea(k, P_('priya', 'cara'), sub=('“On cleaning.”', '“En la limpieza.”'), pausa=.8)
k = 's06_l04'; linea(k, P_('ley', 'sello', ev=W('six percent', mas=0)), ('and that', P_('ley', 'casas', ev=W(.02))),
  sub=SUBS(k, (None, 'Kentucky: 6% sales tax…', 'Kentucky: 6% de impuesto…'), ('cleaning services', '…on cleaning services', '…sobre la limpieza'), ('and that', 'Homes included.', 'Las casas también.')),
  hud=[OCU(k, 3, 'receipt', 'six percent')], sfx=[FX(k, 'stinger_costo', 'six percent', -7), FX(k, 'sello', 'six percent', -8)])
k = 's06_l05'; linea(k, P_('calendario', de=0, a=1.2), ('Your first', P_('calendario', de=1.2, a=4.2)),
  sub=SUBS(k, (None, 'A break for small newcomers', 'Un alivio para los que recién empiezan'), ('twelve thousand', 'First $12,000 of the year: exempt', 'Primeros $12,000 del año: exentos')), sfx=[FX(k, 'pop', 'twelve thousand', -12)])
k = 's06_l06'; linea(k, P_('calendario', de=4.2, a=5.9, campana=True, ev=W('June', 'Nobody', mas=0)), sub=SUBS(k, (None, 'You crossed it in June', 'Lo cruzaste en junio'), ('Nobody', 'Nobody rang a bell', 'Nadie tocó la campana')), sfx=[FX(k, 'golpe_grave', 'June', -12)], pausa=.7)
k = 's06_l07'; linea(k, P_('resumen', cifra='29,940'), ('Seventeen', P_('resumen', cifra='17,940')),
  sub=SUBS(k, (None, 'By the end of September…', 'A fin de septiembre…'), ('twenty-nine', 'Taken in: $29,940', 'Cobraste: $29,940'), ('Seventeen', '$17,940 is over the line', '$17,940 pasan la línea')),
  caja=[CJ(k, CAJ['Sep'], 'September')], hud=[{'c': 'barras', **at(k, 'twenty-nine', -.2), 'hasta': 'fin', 'x': 1290, 'y': 500, 'w': 760, 'h': 560, 'title': S('By September', 'Hasta septiembre'), 'icon': 'cash',
    'items': [{'v': N.hasta_sep, 'icon': 'cash', 'color': '#2FAE74', 'label': S('Taken in', 'Cobrado')}, {'v': N.exento, 'icon': 'check', 'color': '#F5B83D', 'label': S('Exempt', 'Exento')}]}],
  sfx=[FX(k, 'whoosh', 'twenty-nine', -14), FX(k, 'ka_ching', 'twenty-nine', -13), FX(k, 'pop', 'Seventeen', -12)], pausa=.7)
k = 's06_l08'; linea(k, P_('vendedor', 'seis'), ('You never', P_('vendedor', 'nunca')), ('The tax is', P_('vendedor', 'vendedor')),
  sub=SUBS(k, (None, '6% of it…', 'El 6% de eso…'), ('one thousand', '−$1,076', '−$1,076'), ('You never', 'You never charged it', 'Nunca lo cobraste'), ('The tax is', 'The tax is on the seller', 'El impuesto es del vendedor')),
  hud=[REC(k, 'e6b_tax', 'percent', S('6% of $17,940', '6% de $17,940'), 1, 'one thousand', -.35), RL(k, 'e6b_tax', 'one thousand', 'tax', S('Sales tax', 'Impuesto'), -N.deuda_impuesto)],
  caja=[CJ(k, TRAS_IMP, 'one thousand')], sfx=[FX(k, 'impresora', 'one thousand', -15, hasta=.6), FX(k, 'drain', 'one thousand', -10), FX(k, 'sello', 'seller', -10)], pausa=.7)
k = 's06_l09'; linea(k, P_('priya', 'buena'), ('enough', P_('priya', 'registradora')), sub=SUBS(k, (None, '“The good news is…', '“La buena noticia es…'), ('you made', '…you made enough to have the bad news.”', '…que ganaste lo suficiente para tener la mala.”')), pausa=.8)
k = 's06_l10'; linea(k, P_('factura', ev=W('plus nine', mas=-.35)), sub=SUBS(k, (None, 'From October, every invoice…', 'Desde octubre, cada factura…'), ('one hundred fifty', '$150…', '$150…'), ('plus nine', '$150 + $9', '$150 + $9')), sfx=[FX(k, 'pop', 'one hundred fifty', -13), FX(k, 'ka_ching', 'plus nine', -12)])
k = 's06_l11'; linea(k, P_('puertas', 'una', ev=W('nine dollars', mas=0)), ('is the principle', P_('cel', 'principio')), ('October', P_('agenda', titulo='OCTOBER · 32 HOUSES', n=32)),
  sub=SUBS(k, (None, 'Two houses say $9…', 'Dos casas dicen que $9…'), ('is the principle', '…is the principle of the thing', '…es una cuestión de principios'), ('October', 'October: 32 houses', 'Octubre: 32 casas')),
  caja=[CJ(k, CAJ['Oct'], 'thirty-two')], sfx=[FX(k, 'golpe_grave', 'nine dollars', -13), FX(k, 'ding', 'principle', -13), FX(k, 'pop', 'October', -12)], pausa=.6)
k = 's06_l12'; linea(k, P_('dolaruno', 'exento', ev=W('free', mas=-.1)), ('every dollar', P_('dolaruno', 'uno', ev=W('dollar is', mas=0))), ('from January', P_('puertas', 'otra', ev=W(.02))),
  sub=SUBS(k, (None, 'Next year: no free $12,000', 'El año que viene: sin los $12,000 libres'), ('every dollar', 'Every dollar is taxed…', 'Cada dólar paga…'), ('from January', '…from January first', '…desde el 1 de enero')),
  sfx=[FX(k, 'sello', 'free', -11), FX(k, 'pop', 'every dollar', -12), FX(k, 'golpe_grave', 'January', -12)], pausa=1.4)

assert set(L) == set(LIN), set(LIN) ^ set(L)
js = open(f'{AQ}/escenas/ep06_n2.js').read()
for t in [x for v in L.values() for x in v['toma']] + [{'k': s['antes']['toma'], 'p': s['antes']['p']} for s in sec.values()]:
    assert f"async {t['k']}(" in js, t; v = t.get('p', {}).get('v'); assert v is None or f"'{v}'" in js, t
# QA: la voz quedaba a menos de 6 dB sobre el fondo en estas frases
for _k, _g in {'s04_l01': -10, 's04_l06': -5, 's04_l13': -5, 's05_l05': -4}.items(): L[_k]['fondo_gan'] = [{'en': 0, 'dur': 'fin', 'gan': _g, 'rampa': .25}]
json.dump({'opciones': {'cerrar_en_corte': True, 'maestro': {'lufs': -14, 'tp': -2}}, 'secciones': sec, 'lineas': L}, open(f'{AQ}/guiones/ep06_plan_n2.json', 'w'), ensure_ascii=False, indent=1)
n = sum(len(v['toma']) for v in L.values()) + len(sec); total = sum(v['dur'] + L[k].get('pausa', .42) for k, v in LIN.items()) + 2.4 * len(sec)
print(len(L), 'líneas ·', n, f'tomas (con tarjetas) · {total:.0f} s · {total / n:.2f} s por toma')
for k, v in L.items():
    d = LIN[k]['dur']; c = [x['en'] * d for x in v['toma']] + [d + v.get('pausa', .42)]; q = [round(b - a, 1) for a, b in zip(c, c[1:])]
    if '-v' in sys.argv or min(q) < 1.0 or max(q) > 4.3: print(k, q, [x['k'][4:] + ':' + str(x.get('p', {}).get('v')) for x in v['toma']])
