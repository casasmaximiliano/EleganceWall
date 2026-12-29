# genera guiones/ep05_plan_n2.json (EP05 coffee shop · secciones 4-6). Cifras: guiones/ep05_numeros.py (se importa y se compara).
# 4 · LEVEL 3 el día de la apertura · 5 · COSTO OCULTO #2 la máquina · 6 · LEVEL 5 la guerra de los dos dólares. Tomas: escenas/ep05_n2.js (e5b_*).
# Caja: apertura 14,100 (n1) → mayo 13,016 → junio 14,011 → julio 15,560 → agosto 13,796 → sep 16,731 → oct 21,606 → nov 26,204 → dic 31,634 → enero 32,075.
# Tiempos: seg(línea, palabra) reparte el texto entre las pausas REALES del .wav; si cambian los cortes de voz, alcanza con volver a correr este archivo (-v: duración de cada toma).
import json, os, sys
AQ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path[:0] = [f'{AQ}/guiones', os.path.dirname(os.path.abspath(__file__))]
import contextlib, io
with contextlib.redirect_stdout(io.StringIO()):
    import ep05_numeros as N
from hora_pausas import reloj
LIN = {f"s{r['sec']:02d}_l{r['n']:02d}": r for r in json.load(open(f'{AQ}/voz/ep05/lineas.json')) if 4 <= r['sec'] <= 6}
CAJ = {m: x['caja'] for m, x in N.res.items()}; G = N.ganancia
assert N.colchon == 14100 and [CAJ[m] for m in N.meses[:9]] == [13016, 14011, 15560, 13796, 16731, 21606, 26204, 31634, 32075]
assert [G[m] for m in ('May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Dec', 'Jan')] == [-1084, 995, 1549, -1764, 2935, 4875, 5430, 441]
assert (N.fijos_mes, N.equilibrio, N.equipo_mes, N.cuota, N.insumos, N.fee_tarjeta, N.costo_latte, N.reparacion, N.queda_guerra, N.equilibrio_guerra) == (8706, 63, 4004, 952, 2.1, .33, 1.05, 1650, .78, 373)
assert (N.por_dia['May'], N.por_dia['Jun'], N.por_dia['Jul'], N.por_dia['Aug'], N.por_dia['Sep'], N.por_dia['Oct'], N.por_dia['Jan']) == (55, 70, 74, 62, 84, 98, 66)
assert round(N.precio_guerra - N.costo_latte - N.queda_guerra, 2) == .17

seg = reloj(LIN, f'{AQ}/voz/ep05')
def at(k, w, mas=0.0): return {'en': round((w if isinstance(w, (int, float)) else seg(k, w)) / LIN[k]['dur'], 4), 'mas': round(mas, 3)}
S = lambda en, es: {'en': en, 'es': es}
W = lambda *ps, mas=0.0: ('@', ps, mas)      # momentos de la toma (p.ev): se calculan contra el corte en que empieza
def P_(t, v=None, **p): return {'k': 'e5b_' + t, **({'p': {**({'v': v} if v else {}), **p}} if v or p else {})}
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
def dura(k, a, b=None, m=.2): f = lambda w: seg(k, w) if isinstance(w, str) else w; return round((LIN[k]['dur'] if b is None else f(b)) - f(a) - m, 2)
def CO(k, w, xy, dx, dy, icon, text=None, h='fin', mas=.05, **a): return {'c': 'callout', **at(k, w, mas), 'hasta': h, 'at': {'x': xy[0], 'y': xy[1]}, 'dx': dx, 'dy': dy, 'icon': icon, **({'text': text} if text else {}), **a}
def FX(k, s, w=None, gan=-9, mas=0.0, **a): return {'s': s, **(at(k, w, mas) if w is not None else {'en': 0, 'mas': mas}), 'gan': gan, **a}
def LAB(n, sub, icon, h='fin', y=690, x=90): return {'c': 'etiqueta', 'mode': 'lower', 'name': n, 'sub': sub, 'icon': icon, 'at': {'x': x, 'y': y}, 'en': .03, 'hasta': h}
def SUBS(k, *ps): return [{'en': en, 'es': es, 'desde': round(max(0, seg(k, w) - .05) / LIN[k]['dur'], 4) if w else 0} for w, en, es in ps]
def REC(k, i, no, icon, titulo, n, w=None, x=1560, y=110, s=.72, h='fin', ancho=560, mas=-.3): return {'c': 'recibo', 'id': i, **(at(k, w, mas) if w is not None else {'en': 0}), 'hasta': h, 'icon': icon, 'no': no, 'max': n, 'width': ancho, 'title': titulo, 'states': [{'t': 0, 'mode': 'big', 'x': x, 'y': y, 's': s}]}
def RL(k, i, w, icon, label, amount, mas=.05): return {'c': 'recibo_linea', 'id': i, 'icon': icon, 'label': label, 'amount': amount, **at(k, w, mas)}
def CJ(k, m, w, mas=.1): return {'v': CAJ[m], **at(k, w, mas)}
nivel = lambda n, icon, en, es, toma: {'dur': 2.4, 'toma': toma['k'], 'p': toma.get('p', {}), 'hud': [{'c': 'nivel', 'n': n, 'icon': icon, 'sub': S(en, es), 'of': 7}], 'sfx': [{'s': 'whoosh'}, {'s': 'stinger_nivel', 'mas': .1}]}
sec = {
 '4': {'musica': 'tema_verano', 'musica_gan': -5, 'antes': nivel(3, 'store', 'MAY 1', '1 DE MAYO', P_('mayo', 'tarjeta'))},
 '5': {'musica': 'tema_tension', 'musica_gan': -4, 'antes': nivel(4, 'repair', 'HIDDEN COST #2 · THE MACHINE', 'COSTO OCULTO #2 · LA MÁQUINA', P_('averia', 'tarjeta'))},
 '6': {'musica': 'tema_invierno', 'musica_gan': -4, 'antes': nivel(5, 'coins', 'THE TWO DOLLAR WAR', 'LA GUERRA DE LOS 2 DÓLARES', P_('otono', 'tarjeta'))},
}
L = {}
def linea(k, *tomas, sub=None, hud=(), sfx=(), caja=(), **a):
    L[k] = {'toma': T(k, *tomas), **({'sub': sub if isinstance(sub, list) else S(*sub)} if sub else {}), **({'hud': list(hud)} if hud else {}), **({'caja': list(caja)} if caja else {}), **({'sfx': list(sfx)} if sfx else {}), **a}

# ---------------- SECCIÓN 4 · el día de la apertura
k = 's04_l00'; linea(k, P_('mayo', 'llega', ev=W(1.7)), ('Dot stops', P_('mayo', 'cenital')), ('She looks at his', P_('mayo', 'su')), ('She looks at yours', P_('mayo', 'tuya')),
  sub=SUBS(k, (None, 'May 1, 6:02. Dot stops in the street.', '1 de mayo, 6:02. Dot frena en la calle.'), ('She looks at his', 'She looks at his door…', 'Mira la puerta de él…'), ('She looks at yours', '…and at yours.', '…y la tuya.')),
  caja=[{'v': N.colchon, 'en': 0}], sfx=[FX(k, 'puerta_campanita', None, -18), FX(k, 'whoosh', 'She looks at his', -15)])
k = 's04_l01'; linea(k, P_('dot', 'su'), ("I'm not", P_('dot', 'cara')), ("I'm just", P_('dot', 'dos', ev=W('twice', mas=-.35))), hud=[LAB('DOT', S('retired mail carrier', 'cartera jubilada'), 'heart', h=2.8)],
  sub=SUBS(k, (None, '“Six years over there.”', '“Seis años ahí enfrente.”'), ("I'm not", '“I’m not leaving him, hon.”', '“No lo voy a dejar, querida.”'), ("I'm just", '“I’ll just drink twice.”', '“Voy a tomar el doble.”')), sfx=[FX(k, 'pop', 'twice', -13)], pausa=.6)
k = 's04_l02'; linea(k, P_('june', 'calculadora'), ('plus a', P_('june', 'equipo')), ('Fourteen', P_('june', 'horas', ev=W('Fourteen', 'sixty'))), hud=[LAB('JUNE', S('barista', 'barista'), 'staff', h=round(seg(k, 'plus a') - .3, 2))],
  sub=SUBS(k, (None, 'You’ve hired June', 'Contrataste a June'), ('plus a', '+ a part-timer', '+ alguien part-time'), ('Fourteen', '$14 an hour', '$14 la hora'), ('sixty', '$14/h · 60 h a week', '$14/h · 60 h por semana')), sfx=[FX(k, 'pop', 'Fourteen', -12), FX(k, 'pop', 'sixty', -13)])
k = 's04_l03'; linea(k, P_('latte', 'taza'), ('A latte', P_('latte', 'precio', ev=W('five twenty', mas=.05))), ('and the coffee', P_('latte', 'costo', ev=W('coffee, milk', 'milk and', 'cup cost', 'about a dollar', mas=0))),
  sub=SUBS(k, (None, 'Here’s what fools everyone', 'Acá está lo que engaña a todos'), ('five twenty', 'A latte: $5.25', 'Un latte: $5.25'), ('about a dollar', 'Coffee, milk, cup: $1.05', 'Café, leche y vaso: $1.05')), sfx=[FX(k, 'ka_ching', 'five twenty', -13), FX(k, 'pop', 'about a dollar', -12)])
k = 's04_l04'; linea(k, P_('ticket', 'entero', ev=W('average', mas=0)), ('Ingredients', P_('ticket', 'insumos', ev=W('two ten', mas=-.1))), ('When they', P_('ticket', 'tarjeta', ev=W('thirty-three', mas=-.3))),
  sub=SUBS(k, (None, 'Your average order…', 'Tu pedido promedio…'), ('seven dollars', 'Average order: $7.00', 'Pedido promedio: $7.00'), ('two ten', 'Ingredients: −$2.10', 'Ingredientes: −$2.10'), ('thirty-three', 'Card reader: −$0.33', 'Lector de tarjeta: −$0.33')),
  sfx=[FX(k, 'pop', 'seven dollars', -12), FX(k, 'drain', 'two ten', -13), FX(k, 'ding', 'When they', -15), FX(k, 'monedas', 'thirty-three', -12)])
k = 's04_l05'; linea(k, P_('ticket', 'queda', ev=W('average', mas=0)), sub=SUBS(k, (None, 'Not everyone taps…', 'No todos pagan con tarjeta…'), ('four sixty', 'You keep $4.62 per order', 'Te quedan $4.62 por pedido')), sfx=[FX(k, 'ka_ching', 'four sixty', -11)], pausa=.6)
k = 's04_l06'; linea(k, P_('mes', 'caen', ev=W('Rent', 'staff', 'the loan', 'utilities', 'insurance', 'supplies')), ('utilities', P_('mes', 'tu')), ('Eight thousand', P_('mes', 'pila', ev=W('Eight thousand'))),
  sub=SUBS(k, (None, 'Then the month arrives', 'Entonces llega el mes'), ('Eight thousand', 'Fixed costs: −$8,706 a month', 'Costos fijos: −$8,706 por mes')),
  hud=[REC(k, 'e5b_mes', '0501', 'calendar', S('One month', 'Un mes'), 5, 'Rent', mas=-.4), RL(k, 'e5b_mes', 'Rent', 'house', S('Rent', 'Alquiler'), -2000), RL(k, 'e5b_mes', 'staff', 'staff', S('Staff', 'Sueldos'), -N.equipo_mes), RL(k, 'e5b_mes', 'the loan', 'loan', S('Loan', 'Préstamo'), -N.cuota),
       RL(k, 'e5b_mes', 'utilities', 'power', S('Utilities', 'Servicios'), -750), RL(k, 'e5b_mes', 'Eight thousand', 'supplies', S('Everything else', 'Todo lo demás'), -1000)],
  sfx=[FX(k, 'impresora', 'Rent', -15, hasta=.5), FX(k, 'pop', 'staff', -14), FX(k, 'pop', 'the loan', -14), FX(k, 'pop', 'utilities', -14), FX(k, 'pop', 'insurance', -14), FX(k, 'pop', 'supplies', -14), FX(k, 'golpe_grave', 'Eight thousand', -9)], pausa=.7)
k = 's04_l07'; linea(k, P_('pizarra', 'june', ev=W('Sixty', mas=-.1)), ("That's how", P_('pizarra', 'rodea', ev=W('many orders', mas=0))), ('seven days', P_('pizarra', 'semana', ev=W('seven days'))), ('just to', P_('pizarra', 'cero', ev=W('zero', mas=-.2))),
  sub=SUBS(k, (None, 'June writes on the chalkboard', 'June escribe en la pizarra'), ('Sixty', '63', '63'), ("That's how", '63 orders a day', '63 pedidos por día'), ('seven days', '63 a day, 7 days a week', '63 por día, los 7 días'), ('just to', '…just to make zero', '…solo para empatar')),
  sfx=[FX(k, 'tic_tac', None, -17, hasta=1.8), FX(k, 'sello', 'Sixty', -10), FX(k, 'golpe_grave', 'zero', -11)], pausa=.7)
k = 's04_l08'; linea(k, P_('dia', 'ancho', mes='MAY', a=55, n=3, ev=W('fifty-five', mas=-.5)), ('You lose', P_('frasco', 'ancho', de=N.colchon, a=CAJ['May'], ev=W('one thousand', mas=-.2))),
  sub=SUBS(k, (None, 'May: 55 orders a day', 'Mayo: 55 pedidos por día'), ('one thousand', 'May: −$1,084', 'Mayo: −$1,084')), caja=[CJ(k, 'May', 'one thousand')],
  hud=[CO(k, 'one thousand', (1190, 640), 250, -150, 'calendar', value=G['May'])], sfx=[FX(k, 'monedas', 'You lose', -11), FX(k, 'drain', 'one thousand', -11)])
k = 's04_l09'; linea(k, P_('dia', 'fila', mes='JUNE', de=55, a=70, n=7, ev=W('seventy a', mas=0)), ('plus nine', P_('frasco', 'ancho', de=CAJ['May'], a=CAJ['Jun'], ev=W('plus nine'))), ('July', P_('dia', 'larga', mes='JULY', de=70, a=74, n=10, ev=W('seventy-four', mas=0))), ('plus fifteen', P_('frasco', 'tu', de=CAJ['Jun'], a=CAJ['Jul'], ev=W('plus fifteen'))),
  sub=SUBS(k, (None, 'June: 70 a day…', 'Junio: 70 por día…'), ('plus nine', 'June: +$995', 'Junio: +$995'), ('July', 'July: 74 a day…', 'Julio: 74 por día…'), ('plus fifteen', 'July: +$1,549', 'Julio: +$1,549')), caja=[CJ(k, 'Jun', 'plus nine'), CJ(k, 'Jul', 'plus fifteen')],
  hud=[CO(k, 'plus nine', (1190, 640), 250, -150, 'calendar', value=G['Jun'], h=dura(k, 'plus nine', 'July')), CO(k, 'plus fifteen', (1170, 700), 260, -170, 'calendar', value=G['Jul'])],
  sfx=[FX(k, 'ka_ching', 'plus nine', -12), FX(k, 'ka_ching', 'plus fifteen', -11), FX(k, 'puerta_campanita', 'July', -16)], pausa=.8)
k = 's04_l10'; linea(k, P_('espia', 'june'), ('A hundred', P_('espia', 'lente', ev=W('A hundred', mas=.3))), ('You did', P_('antes', 'adentro', ev=W('ninety', mas=0))),
  sub=SUBS(k, (None, '“I counted their door.”', '“Conté su puerta.”'), ('A hundred', '“A hundred and ten.”', '“Ciento diez.”'), ('You did', '“You did 190 in there.”', '“Vos hacías 190 ahí.”')),
  sfx=[FX(k, 'pop', 'A hundred', -12), FX(k, 'golpe_grave', 'ninety', -13)], pausa=.9)

# ---------------- SECCIÓN 5 · la máquina
k = 's05_l00'; linea(k, P_('sabado', 'puerta'), ('eight forty', P_('sabado', 'reloj')), ('Twelve', P_('sabado', 'fila')), ('Your best', P_('sabado', 'palanca')),
  sub=SUBS(k, (None, 'A Saturday in August', 'Un sábado de agosto'), ('eight forty', '8:40 a.m.', '8:40 de la mañana'), ('Twelve', '12 people in line', '12 personas en la fila'), ('Your best', 'Your best line ever', 'Tu mejor fila')),
  sfx=[FX(k, 'puerta_campanita', None, -14), FX(k, 'tic_tac', 'eight forty', -12, hasta=1.6), FX(k, 'ding', 'Your best', -14)], pausa=.3)
k = 's05_l01'; linea(k, P_('averia', 'tose', ev=W('noise', mas=-.3)), ('like a kettle', P_('averia', 'manometro', ev=W('like a kettle', mas=-.05))), (3.55, P_('tu_cara', 'cara')),
  sub=('Your used machine gives up', 'Tu máquina usada se rinde'), hud=[{'c': 'ocultos', **at(k, 'noise'), 'hasta': 'fin', 'ts': [0, 0, 0], 'y': 60, 'revela': [{'n': 1, 't': 0, 'icon': 'build'}, {'n': 2, 'icon': 'repair', 'linea': k, **at(k, 'kettle')}]}],
  sfx=[FX(k, 'golpe_grave', 'noise', -6), FX(k, 'stinger_costo', 'like a kettle', -5), FX(k, 'click_luz', 'kettle', -8, .3)], pausa=1.3)
k = 's05_l02'; linea(k, P_('tecnico', 'pieza', ev=W(.15)), ('Minerals', P_('caldera', 'agua')), ('by years', P_('caldera', 'anios')),
  sub=SUBS(k, (None, 'Scale.', 'Sarro.'), ('Minerals', 'Minerals from the water…', 'Minerales del agua…'), ('by years', '…years of mornings', '…años de mañanas')), sfx=[FX(k, 'pop', None, -12, .2), FX(k, 'tic_tac', 'by years', -14, hasta=1.5)])
k = 's05_l03'; linea(k, P_('factura', 'horas', ev=W('a hundred thirty-five', mas=-.2)), ('plus eight', P_('factura', 'partes', ev=W('eight hundred', mas=-.05))), ('Sixteen', P_('factura', 'total', ev=W('dollars. And', mas=-.3))), ('And the parts', P_('factura', 'semana', ev=W('next week', mas=-.1))),
  sub=SUBS(k, (None, '6 hours of a technician…', '6 horas de técnico…'), ('a hundred thirty-five', '6 h × $135', '6 h × $135'), ('eight hundred', '+ $840 in parts', '+ $840 en repuestos'), ('Sixteen', 'Total: −$1,650', 'Total: −$1,650'), ('And the parts', 'Parts: next week', 'Los repuestos: la semana que viene')),
  sfx=[FX(k, 'tic_tac', None, -13, hasta=1.8), FX(k, 'pop', 'a hundred thirty-five', -12), FX(k, 'monedas', 'eight hundred', -12), FX(k, 'drain', 'Sixteen', -10), FX(k, 'golpe_grave', 'next week', -11)], pausa=.6)
k = 's05_l04'; linea(k, P_('russ', 'campana', ev=W('bell', mas=-.1)), ("It's ", P_('russ', 'entra')), ('breathing', P_('russ', 'jadea')),
  sub=SUBS(k, (None, 'Then the bell rings', 'Entonces suena la campanita'), ("It's ", 'It’s Russ, with a machine', 'Es Russ, con una máquina'), ('breathing', '…and a cardiologist', '…y un cardiólogo')),
  sfx=[FX(k, 'puerta_campanita', 'bell', -7), FX(k, 'whoosh', "It's ", -15)], pausa=.4)
k = 's05_l05'; linea(k, P_('russ', 'habla'), ('You said', P_('russ', 'habla2')), hud=[LAB('RUSS', S('your old boss', 'tu ex jefe'), 'store', h=2.2)],
  sub=SUBS(k, (None, '“You made me buy this.”', '“Vos me hiciste comprar esto.”'), ('You said', '“Something would die on a Saturday.”', '“Algo se iba a morir un sábado.”')))
k = 's05_l06'; linea(k, P_('etiqueta', 'etiqueta'), sub=('Your handwriting', 'Tu letra'), sfx=[FX(k, 'ding', 'handwriting', -15)], pausa=1.6)
k = 's05_l07'; linea(k, P_('chica', 'june'), ('half your line', P_('chica', 'mitad', ev=W('half your line', mas=.1))), ('August', P_('chica', 'agosto', ev=W('August', 'sixty-two'))), ('you lose', P_('frasco', 'cerca', de=CAJ['Jul'], a=CAJ['Aug'], ev=W('one thousand', mas=-.2))),
  sub=SUBS(k, (None, 'One group head', 'Una sola boca'), ('speed', 'Half the speed', 'La mitad de velocidad'), ('half your line', 'Half your line walks', 'Media fila se va'), ('August', 'August: 62 a day', 'Agosto: 62 por día'), ('one thousand', 'August: −$1,764', 'Agosto: −$1,764')),
  caja=[CJ(k, 'Aug', 'one thousand')], hud=[CO(k, 'one thousand', (1150, 620), 260, -120, 'calendar', value=G['Aug'])], sfx=[FX(k, 'whoosh', 'half your line', -13), FX(k, 'drain', 'one thousand', -10)])
k = 's05_l08'; linea(k, P_('rojos', ev=W('red', 'red', mas=-.3)), ("You're down", P_('frasco', 'tu', de=CAJ['Aug'], a=CAJ['Aug'], ev=W(.1))),
  sub=SUBS(k, (None, 'Your second red month', 'Tu segundo mes en rojo'), ('thirteen thousand', '$13,796 left', 'Te quedan $13,796')), sfx=[FX(k, 'sello', 'second', -10), FX(k, 'golpe_grave', 'thirteen', -11)], pausa=1.0)

# ---------------- SECCIÓN 6 · la guerra de los dos dólares
k = 's06_l00'; linea(k, P_('otono', 'calle'), ('Students', P_('otono', 'buzos')), ('a wall', P_('jarros', 'pared')), ("Dot's is", P_('jarros', 'feo')),
  sub=SUBS(k, (None, 'Then September happens', 'Entonces llega septiembre'), ('Students', 'Students, sweaters…', 'Estudiantes, buzos…'), ('a wall', 'A wall of named mugs', 'Una pared de jarros con nombre'), ("Dot's is", 'Dot’s is the ugly one', 'El de Dot es el feo')),
  sfx=[FX(k, 'puerta_campanita', 'Students', -13), FX(k, 'pop', 'a wall', -13), FX(k, 'ding', 'ugly', -13)], pausa=.6)
k = 's06_l01'; linea(k, P_('dia', 'mostrador', mes='SEPTEMBER', de=62, a=84, n=10, ev=W(.05)), ('then ninety', P_('dia', 'ancho', mes='OCTOBER', de=84, a=98, n=12, ev=W('ninety-eight', mas=-.6))), ('October makes', P_('ganancia', 'oct', ev=W('four thousand', mas=-.55))), ('December', P_('ganancia', 'dic', ev=W('five thousand', mas=-.55))),
  sub=SUBS(k, (None, '84 orders a day…', '84 pedidos por día…'), ('ninety-eight', '…then 98', '…después 98'), ('four thousand', 'October: +$4,875', 'Octubre: +$4,875'), ('five thousand', 'December: +$5,430', 'Diciembre: +$5,430')),
  caja=[CJ(k, 'Sep', 'then ninety'), CJ(k, 'Oct', 'four thousand'), CJ(k, 'Nov', 'December'), CJ(k, 'Dec', 'five thousand')], sfx=[FX(k, 'ka_ching', 'four thousand', -11), FX(k, 'ka_ching', 'five thousand', -10)], pausa=.8)
k = 's06_l02'; linea(k, P_('poster', 'nieve'), ('Exactly', P_('poster', 'llaves')), ('Corey tapes', P_('poster', 'pega', ev=W('poster', mas=0))), ('Any drink', P_('poster', 'dos')),
  sub=SUBS(k, (None, 'Then January', 'Entonces, enero'), ('Exactly', 'One year after the keys', 'Un año después de las llaves'), ('Corey tapes', 'Corey tapes a poster', 'Corey pega un cartel'), ('two dollars', 'ANY DRINK $2', 'CUALQUIER BEBIDA $2')),
  hud=[LAB('COREY', S('the boss’s son', 'el hijo del jefe'), 'store', h=round(seg(k, 'Any drink') - .3, 2)) | at(k, 'Corey')], sfx=[FX(k, 'sello', 'poster', -8), FX(k, 'golpe_grave', 'two dollars', -7)], pausa=.8)
k = 's06_l03'; linea(k, P_('cruzan', 'salen'), ('Even ', P_('cruzan', 'dot')), sub=SUBS(k, (None, 'Your line crosses the road', 'Tu fila cruza la calle'), ('Even ', 'Even Dot.', 'Hasta Dot.')), sfx=[FX(k, 'whoosh', None, -14), FX(k, 'golpe_grave', 'Even ', -12)], pausa=1.1)
k = 's06_l04'; linea(k, P_('dot', 'nieve'), ('but ', P_('dot', 'gob')), sub=SUBS(k, (None, '“Two dollars, hon. I love you…”', '“Dos dólares, querida. Te quiero…”'), ('but ', '“…but I was a government employee.”', '“…pero fui empleada pública.”')), sfx=[FX(k, 'pop', 'government', -13)])
k = 's06_l05'; linea(k, P_('match'), sub=('“Do we match it?”', '“¿Lo igualamos?”'), pausa=1.0)
k = 's06_l06'; linea(k, P_('cuenta', 'precio', ev=W('two dollars', mas=0)), ('after the', P_('cuenta', 'resta', ev=W('the coffee', 'the card', 'you keep', mas=-.1))), ('seventy-eight', P_('cuenta', 'queda')),
  sub=SUBS(k, (None, 'Do the math first', 'Primero, la cuenta'), ('two dollars', 'At $2.00…', 'A $2.00…'), ('after the', '− $1.05 coffee, milk, cup', '− $1.05 café, leche, vaso'), ('the card', '− $0.17 card reader', '− $0.17 tarjeta'), ('seventy-eight', 'You keep $0.78', 'Te quedan $0.78')),
  sfx=[FX(k, 'pop', 'two dollars', -12), FX(k, 'sello', 'the coffee', -13), FX(k, 'sello', 'the card', -13), FX(k, 'monedas', 'seventy-eight', -10)], pausa=.7)
k = 's06_l07'; linea(k, P_('373', 'mar', ev=W('seventy-three', mas=0)), ("Russ's", P_('373', 'russ', ev=W('never', mas=0))), ('Nobody', P_('373', 'calle')),
  sub=SUBS(k, (None, 'You’d need…', 'Necesitarías…'), ('three hundred', '373 customers a day', '373 clientes por día'), ("Russ's", "Russ's place has never seen that", 'Lo de Russ nunca vio eso'), ('Nobody', 'Nobody on this street has', 'Nadie en esta calle')),
  sfx=[FX(k, 'golpe_grave', 'three hundred', -7), FX(k, 'pop', 'never', -13)])
k = 's06_l08'; linea(k, P_('borra', 'borra', ev=W(.45)), ('You keep', P_('borra', 'saluda')), sub=SUBS(k, (None, 'So you don’t match it', 'Así que no lo igualás'), ('You keep', 'Same prices, more names', 'Los mismos precios, más nombres')), sfx=[FX(k, 'whoosh', None, -15, .45), FX(k, 'pop', 'learn', -13)], pausa=.6)
k = 's06_l09'; linea(k, P_('dia', 'fila', mes='JANUARY', de=98, a=66, n=4, ev=W('sixty', mas=-.4)), ('You clear', P_('frasco', 'cerca', frio=1, de=CAJ['Dec'], a=CAJ['Jan'], ev=W('four hundred', mas=-.2))),
  sub=SUBS(k, (None, 'January: 66 a day', 'Enero: 66 por día'), ('four hundred', 'January: +$441', 'Enero: +$441'), ('For a', '+$441. For a month.', '+$441. En todo un mes.')), caja=[CJ(k, 'Jan', 'four hundred')],
  hud=[CO(k, 'four hundred', (1150, 620), 260, -120, 'calendar', value=G['Jan'])], sfx=[FX(k, 'monedas', 'four hundred', -12)], pausa=.9)
k = 's06_l10'; linea(k, P_('corey', 'reloj'), (1.3, P_('corey', 'toca')), sub=SUBS(k, (None, 'One night at nine…', 'Una noche, a las nueve…'), ("It's ", 'It’s Corey.', 'Es Corey.')),
  sfx=[FX(k, 'tic_tac', None, -14, hasta=.8), FX(k, 'golpe_grave', 'someone', -13, .2), FX(k, 'golpe_grave', 'glass', -13)], pausa=.7)
k = 's06_l11'; linea(k, P_('corey', 'habla'), sub=('“How do you make money at $2?”', '“¿Cómo ganás plata a $2?”'))
k = 's06_l12'; linea(k, P_('corey', 'libros'), ("I can't", P_('corey', 'cara')), sub=SUBS(k, (None, '“Keys and books, same day.”', '“Las llaves y los libros, el mismo día.”'), ("I can't", '“I can’t read the books.”', '“No entiendo los libros.”')), pausa=.8)
k = 's06_l13'; linea(k, P_('puerta', 'duda'), ('It would', P_('puerta', 'meses')), sub=SUBS(k, (None, 'You could let him drown', 'Podrías dejar que se hunda'), ('It would', 'About three more months', 'Unos tres meses más')), sfx=[FX(k, 'tic_tac', 'It would', -13, hasta=1.4)], pausa=1.3)
k = 's06_l14'; linea(k, P_('puerta', 'abre', ev=W(.2)), (1.5, P_('napkin', 'dibuja', ev=W('seventy-eight', mas=-.6))), ('For free', P_('napkin', 'corey')), ('Russ was', P_('napkin', 'gratis')), ('fifteen', P_('napkin', 'russ', ev=W('fifteen', mas=.05))),
  sub=SUBS(k, (None, 'Instead…', 'Pero no…'), ('you pull', 'You pull out a napkin', 'Sacás una servilleta'), ('seventy-eight', 'The 78 cents', 'Los 78 centavos'), ('For free', 'For free.', 'Gratis.'), ('fifteen', 'Russ offered $15 an hour for this', 'Russ te ofrecía $15 la hora por esto')),
  sfx=[FX(k, 'click_luz', None, -12, .2), FX(k, 'whoosh', 'you pull', -15), FX(k, 'ding', 'For free', -13), FX(k, 'pop', 'fifteen', -12)], pausa=.7)
k = 's06_l15'; linea(k, P_('arranca', ev=W(.25)), sub=('The poster is gone by morning', 'A la mañana, el cartel no está'), sfx=[FX(k, 'whoosh', None, -11, .2), FX(k, 'ding', 'morning', -13)], pausa=1.6)

assert set(L) == set(LIN), set(LIN) ^ set(L)
js = open(f'{AQ}/escenas/ep05_n2.js').read()
for t in [x for v in L.values() for x in v['toma']] + [{'k': s['antes']['toma'], 'p': s['antes']['p']} for s in sec.values()]:
    assert f"async {t['k']}(" in js, t; v = t.get('p', {}).get('v'); assert v is None or f"'{v}'" in js, t
json.dump({'opciones': {'cerrar_en_corte': True, 'maestro': {'lufs': -14, 'tp': -2}}, 'secciones': sec, 'lineas': L}, open(f'{AQ}/guiones/ep05_plan_n2.json', 'w'), ensure_ascii=False, indent=1)
n = sum(len(v['toma']) for v in L.values()) + len(sec); total = sum(v['dur'] + L[k].get('pausa', .42) for k, v in LIN.items()) + 2.4 * len(sec)
print(len(L), 'líneas ·', n, f'tomas (con tarjetas) · {total:.0f} s · {total / n:.2f} s por toma')
ks = list(L)
for k, v in L.items():
    d = LIN[k]['dur']; c = [x['en'] * d for x in v['toma']] + [d + v.get('pausa', .42)]; q = [round(b - a, 1) for a, b in zip(c, c[1:])]
    if '-v' in sys.argv or min(q) < 1.0 or max(q) > 4.3: print(k, q, [x['k'][4:] + ':' + str(x.get('p', {}).get('v')) for x in v['toma']])
