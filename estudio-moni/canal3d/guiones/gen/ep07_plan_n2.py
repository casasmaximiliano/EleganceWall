# genera guiones/ep07_plan_n2.json (EP07 expendedoras · secciones 4-6). Cifras: guiones/ep07_numeros.py (se importa y se compara).
# 4 · LEVEL 3 no es pasivo · 5 · COSTO OCULTO #2 el termómetro · 6 · COSTO OCULTO #3 el candado. Tomas: escenas/ep07_n2.js (e7b_*).
# Caja: la parte 1 termina en febrero 1,103 → marzo 1,579 → lectores (abril) 1,142 → validador (mayo) 1,611 → junio 2,274 → julio 1,762 → agosto 2,439 → septiembre 2,248.
# Tiempos: seg(línea, palabra) usa las pausas REALES del .wav (-v: duración de cada toma).
import json, os, sys
AQ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path[:0] = [f'{AQ}/guiones', os.path.dirname(os.path.abspath(__file__))]
import contextlib, io
with contextlib.redirect_stdout(io.StringIO()):
    import ep07_numeros as N
from hora_pausas import reloj
LIN = {f"s{r['sec']:02d}_l{r['n']:02d}": r for r in json.load(open(f'{AQ}/voz/ep07/lineas.json')) if 4 <= r['sec'] <= 6}
CAJ = {m: x['caja'] for m, x in N.res.items()}
assert [CAJ[m] for m in N.meses[1:9]] == [1103, 1579, 1142, 1611, 2274, 1762, 2439, 2248]
assert (N.lectores * N.lector_precio, N.validador, N.compresor, N.decal_julio, N.mudanza_maq * 2, N.deposito, N.mudanza) == (987, 149, 780, 375, 600, 90, 690)
assert [N.ventas_mes[m] for m in ('Mar', 'Apr', 'Jun')] == [1350, 1700, 1970]
assert (N.ventas['call center drinks'][5], N.ventas['call center drinks'][6], N.horas_semana) == (580, 380, 8)

seg = reloj(LIN, f'{AQ}/voz/ep07')
def at(k, w, mas=0.0): return {'en': round((w if isinstance(w, (int, float)) else seg(k, w)) / LIN[k]['dur'], 4), 'mas': round(mas, 3)}
S = lambda en, es: {'en': en, 'es': es}
W = lambda *ps, mas=0.0: ('@', ps, mas)      # momentos de la toma (p.ev): se calculan contra el corte en que empieza
def P_(t, v=None, **p): return {'k': 'e7b_' + t, **({'p': {**({'v': v} if v else {}), **p}} if v or p else {})}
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
def FX(k, s, w=None, gan=-9, mas=0.0, **a): return {'s': s, **(at(k, w, mas) if w is not None else {'en': 0, 'mas': mas}), 'gan': gan, **a}
def LAB(n, sub, icon, h='fin', y=690, x=90): return {'c': 'etiqueta', 'mode': 'lower', 'name': n, 'sub': sub, 'icon': icon, 'at': {'x': x, 'y': y}, 'en': .03, 'hasta': h}
def SUBS(k, *ps): return [{'en': en, 'es': es, 'desde': round(max(0, seg(k, w) - .05) / LIN[k]['dur'], 4) if w else 0} for w, en, es in ps]
def REC(k, i, icon, titulo, n, w, mas=-.3, h='fin'): return {'c': 'recibo', 'id': i, **at(k, w, mas), 'hasta': h, 'icon': icon, 'no': '0702', 'max': n, 'width': 520, 'title': titulo, 'states': [{'t': 0, 'mode': 'big', 'x': 1645, 'y': 200, 's': .74}]}
def RL(k, i, w, icon, label, amount, mas=.05): return {'c': 'recibo_linea', 'id': i, 'icon': icon, 'label': label, 'amount': amount, **at(k, w, mas)}
def CJ(k, v, w, mas=.1): return {'v': v, **at(k, w, mas)}
# ocultos: #1 lo revela la parte 1 (ícono 'receipt', la calcomanía); #2 'sun' (el termómetro); #3 'key' (el candado)
ICO = {1: 'receipt', 2: 'sun', 3: 'key'}
def OCU(k, n, w): return {'c': 'ocultos', 'en': 0, 'hasta': 'fin', 'ts': [0, 0, 0], 'y': 8, 'revela': [{'n': i, 't': 0, 'icon': ICO[i]} for i in range(1, n)] + [{'n': n, 'icon': ICO[n], 'linea': k, **at(k, w)}]}
nivel = lambda n, icon, en, es, toma: {'dur': 2.4, 'toma': toma['k'], 'p': toma.get('p', {}), 'hud': [{'c': 'nivel', 'n': n, 'icon': icon, 'sub': S(en, es), 'of': 7}], 'sfx': [{'s': 'whoosh'}, {'s': 'stinger_nivel', 'mas': .1}]}
sec = {
 '4': {'musica': 'tema_verano', 'musica_gan': -5, 'antes': nivel(3, 'coins', 'NOT PASSIVE · SPRING', 'NADA PASIVO · PRIMAVERA', P_('dale', 'tarjeta'))},
 '5': {'musica': 'tema_tension', 'musica_gan': -4, 'antes': nivel(4, 'sun', 'HIDDEN COST #2 · THE THERMOMETER', 'COSTO OCULTO #2 · EL TERMÓMETRO', P_('julio', 'tarjeta'))},
 '6': {'musica': 'tema_tension', 'musica_gan': -5, 'antes': nivel(5, 'key', 'HIDDEN COST #3 · THE PADLOCK', 'COSTO OCULTO #3 · EL CANDADO', P_('puertas', 'tarjeta'))},
}
L = {}
def linea(k, *tomas, sub=None, hud=(), sfx=(), caja=(), **a):
    L[k] = {'toma': T(k, *tomas), **({'sub': sub if isinstance(sub, list) else S(*sub)} if sub else {}), **({'hud': list(hud)} if hud else {}), **({'caja': list(caja)} if caja else {}), **({'sfx': list(sfx)} if sfx else {}), **a}

# ---------------- SECCIÓN 4 · LEVEL 3 · no es pasivo
k = 's04_l00'; linea(k, P_('dale', 'general'), ('He takes', P_('dale', 'cero', ev=W('no commission', mas=0))), ('He has', P_('lugnut', ev=W('quarters', mas=-.2))),
  sub=SUBS(k, (None, 'Dale runs the tire shop', 'Dale tiene la gomería'), ('He takes', 'He takes no commission', 'No cobra comisión'), ('He has', 'Lugnut can hear quarters through a wall', 'Lugnut oye monedas a través de la pared')),
  caja=[CJ(k, CAJ['Mar'], 'Dale', .3)], sfx=[FX(k, 'pop', 'no commission', -13), FX(k, 'monedas', 'quarters', -11)])
k = 's04_l01'; linea(k, P_('dale_habla', 'habla'), ('The other one never', P_('dale_habla', 'naranja', ev=W('orange', mas=-.1))), ('The other one brought', P_('dale', 'galleta')),
  sub=SUBS(k, (None, '“You’re late.', '“Llegás tarde.'), ('The other one never', 'The other one never ran out of orange.', 'El otro nunca se quedaba sin naranja.'), ('The other one brought', 'The other one brought Lugnut a cracker.”', 'El otro le traía una galletita a Lugnut.”')),
  hud=[LAB('DALE', S('tire shop', 'gomería'), 'store', h=2.0)], sfx=[FX(k, 'golpe_grave', 'orange', -15), FX(k, 'pop', 'cracker', -13)])
k = 's04_l02'; linea(k, P_('dale', 'recibo'), sub=('What other one? Lugnut is eating your receipt.', '¿Qué otro? Lugnut se está comiendo tu recibo.'), sfx=[FX(k, 'impresora', 'eating', -17, hasta=.7)])
k = 's04_l03'; linea(k, P_('notas', 'dale', ev=W(1.2)), ('Motel wants', P_('notas', 'notas')), ('If it eats', P_('notas', 'patada')), ('You had no', P_('lee', ev=W('thoughtful', mas=-.6))),
  sub=SUBS(k, (None, 'The notebook is full of purple notes', 'La libreta está llena de notas violetas'), ('Dale likes', 'Dale likes orange.', 'A Dale le gusta la naranja.'), ('Motel wants', 'Motel wants water.', 'En el motel quieren agua.'), ('If it eats', 'If it eats a dollar, kick low left.', 'Si se traga un dólar, patada abajo a la izquierda.'), ('You had no', 'Brock could be this thoughtful?', '¿Brock podía ser tan atento?')),
  hud=[LAB('MARGIN NOTE', S('in purple ink', 'en tinta violeta'), 'flag', h=2.4, y=250)], sfx=[FX(k, 'whoosh', None, -15), FX(k, 'pop', 'Dale likes', -15), FX(k, 'pop', 'Motel', -15), FX(k, 'pop', 'If it', -15)])
k = 's04_l04'; linea(k, P_('patada', ev=W(.3)), sub=('It works.', 'Funciona.'), sfx=[FX(k, 'golpe_grave', .3, -8), FX(k, 'whoosh', .48, -10)], pausa=1.5)
k = 's04_l05'; linea(k, P_('bolsillos', 'general'), ('Nobody', P_('bolsillos', 'bolsillos', ev=W('coins', mas=-.2))),
  sub=SUBS(k, (None, 'At the call center they pat their pockets…', 'En el call center se palpan los bolsillos…'), ('and walk', '…and walk away', '…y se van'), ('Nobody', 'Nobody carries coins', 'Nadie lleva monedas')), sfx=[FX(k, 'pop', 'coins', -13)])
k = 's04_l06'; linea(k, P_('instala', ev=W('card readers', mas=0)), ('Nine hundred', P_('lectores', ev=W(.05))), ('Each one', P_('cargo', 'mes', ev=W('nine ninety-five', mas=0))), ('and almost', P_('cargo', 'pct', ev=W('six cents', mas=0))),
  sub=SUBS(k, (None, 'April: card readers on 3 machines', 'Abril: lectores de tarjeta en 3 máquinas'), ('Nine hundred', '−$987', '−$987'), ('Each one', 'Each one also takes $9.95 a month…', 'Cada uno además cobra $9.95 por mes…'), ('and almost', '…and almost 6¢ of every card dollar', '…y casi 6 centavos de cada dólar con tarjeta')),
  hud=[REC(k, 'e7b_lec', 'cart', S('Card readers', 'Lectores'), 1, 'Nine hundred', -.25, h=2.9), RL(k, 'e7b_lec', 'Nine hundred', 'cart', S('3 × $329', '3 × $329'), -N.lectores * N.lector_precio)],
  caja=[CJ(k, CAJ['Apr'], 'Nine hundred', .6)], sfx=[FX(k, 'pop', 'card readers', -12), FX(k, 'impresora', 'Nine hundred', -15, hasta=.6), FX(k, 'drain', 'Nine hundred', -11, .6), FX(k, 'pop', 'nine ninety-five', -13), FX(k, 'monedas', 'six cents', -14)])
k = 's04_l07'; linea(k, P_('beep', ev=W(.15)), ('Clunk', P_('clunk', ev=W('Clunk', mas=0))), ('Sales go', P_('ventas', ev=W('thirteen', 'seventeen', 'nineteen', mas=0))), ('In June', P_('junio', ev=W('nineteen', mas=0))), ('and you can', P_('casi', ev=W('almost', mas=0))),
  sub=SUBS(k, (None, 'Beep.', 'Bip.'), ('Clunk', 'Clunk.', 'Clonc.'), ('Sales go', 'Sales climb…', 'Las ventas suben…'), ('thirteen', 'March: $1,350', 'Marzo: $1,350'), ('seventeen', 'April: $1,700', 'Abril: $1,700'), ('nineteen', 'June: $1,970', 'Junio: $1,970'), ('and you can', 'You can almost taste Brock’s number', 'Casi saboreás el número de Brock')),
  sfx=[FX(k, 'ding', .15, -11), FX(k, 'golpe_grave', 'Clunk', -12, .12), FX(k, 'pop', 'thirteen', -12), FX(k, 'pop', 'seventeen', -12), FX(k, 'ka_ching', 'nineteen', -11)])
k = 's04_l08'; linea(k, P_('motel', 'traga', ev=W('eating', mas=-.1)), ('A used', P_('motel', 'roto', ev=W('hundred forty', mas=-.2))), ('forty-nine', P_('motel', 'pieza')), ('The five', P_('motel', 'nunca', ev=W('never', mas=-.2))),
  sub=SUBS(k, (None, 'May: the motel’s bill reader dies eating a $5', 'Mayo: el lector de billetes del motel muere comiéndose $5'), ('A used', 'A used one: $149', 'Uno usado: $149'), ('The five', 'The $5 was never recovered', 'Los $5 nunca volvieron')),
  hud=[REC(k, 'e7b_val', 'repair', S('Bill reader', 'Lector de billetes'), 1, 'hundred forty', -.25, h=3.0), RL(k, 'e7b_val', 'hundred forty', 'repair', S('Used', 'Usado'), -N.validador)],
  caja=[CJ(k, CAJ['May'], 'hundred forty', .6)], sfx=[FX(k, 'drain', 'eating', -13), FX(k, 'impresora', 'hundred forty', -15, hasta=.6), FX(k, 'golpe_grave', 'never', -13)], pausa=.6)
k = 's04_l09'; linea(k, P_('comision', 'gerente', ev=W('fifteen', mas=-.2)), ('of every', P_('comision', 'monedas', ev=W(.05, 'ten', mas=0))),
  sub=SUBS(k, (None, 'The call center takes 15¢…', 'El call center se queda 15 centavos…'), ('of every', '…of every dollar', '…de cada dólar'), ('The motel', 'Motel and laundromat: 10¢', 'Motel y lavandería: 10 centavos')), sfx=[FX(k, 'monedas', 'of every', -12), FX(k, 'pop', 'ten', -12)])
k = 's04_l10'; linea(k, P_('brock', 'pasivo'), (1.35, P_('msj', 'pasivo')), sub=('“How’s my passive income? Asking as family.”', '“¿Cómo va mi ingreso pasivo? Pregunto como familia.”'),
  hud=[LAB('BROCK', S('your brother-in-law', 'tu cuñado'), 'house', h=1.3)], sfx=[FX(k, 'ding', 1.3, -8)])
k = 's04_l11'; linea(k, P_('once', 'escribe'), ('with a quarter', P_('once', 'moneda')), ('Between', P_('once', 'horas', ev=W('driving', 'shopping', 'counting', 'eight hours', mas=-.05))),
  sub=SUBS(k, (None, '“It’s fine,” you type…', '“Todo bien”, escribís…'), ('with a quarter', '…with a quarter stuck to your elbow', '…con una moneda pegada al codo'), ('Between', 'Driving, shopping, counting…', 'Manejar, comprar, contar…'), ('eight hours', '8 hours a week', '8 horas por semana')),
  caja=[CJ(k, CAJ['Jun'], 'eight hours')], sfx=[FX(k, 'impresora', None, -20, hasta=.8), FX(k, 'pop', 'quarter', -12), FX(k, 'pop', 'driving', -13), FX(k, 'pop', 'shopping', -13), FX(k, 'pop', 'counting', -13), FX(k, 'tic_tac', 'eight hours', -13, hasta=1.0)], pausa=1.0)

# ---------------- SECCIÓN 5 · COSTO OCULTO #2 · el termómetro
k = 's05_l00'; linea(k, P_('julio', 'general'), ('The normal', P_('julio', 'sube', ev=W('ninety-four', mas=-.1))), ('and your best', P_('julio', 'muere', ev=W('a hot one', mas=-.3))),
  sub=SUBS(k, (None, 'July in Tulsa', 'Julio en Tulsa'), ('The normal', 'Normal high: about 94°F', 'Máxima normal: unos 34 °C (94 °F)'), ('and your best', 'Your best machine picks a hot one', 'Tu mejor máquina elige uno caluroso')),
  hud=[OCU(k, 2, 'July')], sfx=[FX(k, 'stinger_costo', None, -7), FX(k, 'tic_tac', 'ninety-four', -14, hasta=1.0), FX(k, 'drain', 'a hot one', -9)], pausa=.7)
k = 's05_l01'; linea(k, P_('caliente', ev=W('warm', mas=-.1)), sub=('The sodas are warm enough to shave with', 'Las gaseosas están tan calientes que podrías afeitarte'), sfx=[FX(k, 'puerta_campanita', .2, -15), FX(k, 'whoosh', 'warm', -12)])
rid = 'e7b_comp'
k = 's05_l02'; linea(k, P_('tecnico', 'piso'), ('the thing', P_('compresor', ev=W('cold', mas=-.4))), ('In this story', P_('tecnico', 'saca', ev=W('seven hundred', mas=0))), ('and twelve', P_('tecnico', 'dias', ev=W('twelve', mas=0))),
  sub=SUBS(k, (None, 'It’s the compressor…', 'Es el compresor…'), ('the thing', '…the thing that makes cold', '…lo que hace el frío'), ('In this story', 'In this story: $780', 'En esta historia: $780'), ('and twelve', '12 days before he can fit you in', '12 días hasta que te puede atender')),
  hud=[REC(k, rid, 'repair', S('July', 'Julio'), 2, 'seven hundred', -.25, h='linea:s05_l04'), RL(k, rid, 'seven hundred', 'repair', S('Compressor', 'Compresor'), -N.compresor)],
  sfx=[FX(k, 'pop', 'compressor', -12), FX(k, 'impresora', 'seven hundred', -15, hasta=.6), FX(k, 'golpe_grave', 'twelve', -13)])
k = 's05_l03'; linea(k, P_('julio_calco', 'vence', ev=W('expire', mas=-.1)), ('Three hundred', P_('julio_calco', 'cinco')), ('This time', P_('julio_calco', 'temprano', ev=W('early', mas=-.4))),
  sub=SUBS(k, (None, 'Same month, your new stickers expire: July', 'El mismo mes vencen las calcomanías nuevas: julio'), ('Three hundred', '$375 more', '$375 más'), ('This time', 'This time you’re early', 'Esta vez llegás temprano')),
  hud=[RL(k, rid, 'Three hundred', 'receipt', S('Decals again', 'Calcomanías otra vez'), -N.decal_julio)],
  caja=[CJ(k, CAJ['Jul'], 'Three hundred', .5)], sfx=[FX(k, 'sello', 'expire', -11), FX(k, 'impresora', 'Three hundred', -15, hasta=.6), FX(k, 'drain', 'Three hundred', -11, .5), FX(k, 'ding', 'early', -14)], pausa=.9)
k = 's05_l04'; linea(k, P_('caida', 'junio', ev=W('five hundred', mas=-.1)), ('to three', P_('caida', 'julio', ev=W('three hundred', mas=-.1))), ('Office workers', P_('caida', 'asco', ev=W('forgive', mas=-.2))),
  sub=SUBS(k, (None, 'That machine drops…', 'Esa máquina cae…'), ('five hundred', 'June: $580', 'Junio: $580'), ('three hundred', 'July: $380', 'Julio: $380'), ('Office workers', 'Offices do not forgive a warm soda', 'En la oficina no perdonan una gaseosa tibia')),
  sfx=[FX(k, 'ka_ching', 'five hundred', -13), FX(k, 'drain', 'three hundred', -11), FX(k, 'golpe_grave', 'forgive', -13)])
k = 's05_l05'; linea(k, P_('why', 'una', ev=W('note', mas=0)), ('By Friday', P_('why', 'cuatro', ev=W(.2))), ('and one is', P_('why', 'dibujo', ev=W('of you', mas=-.2))),
  sub=SUBS(k, (None, 'Someone tapes a note: “WHY”', 'Alguien pega un cartel: “POR QUÉ”'), ('By Friday', 'By Friday there are four', 'El viernes ya son cuatro'), ('and one is', 'One is a drawing of you', 'Uno es un dibujo tuyo')),
  sfx=[FX(k, 'sello', 'tapes', -12), FX(k, 'pop', 'four', -12), FX(k, 'pop', 'drawing', -12)])
k = 's05_l06'; linea(k, P_('rejilla', 'pregunta', ev=W('You say', mas=0)), ('what coils', P_('rejilla', 'limpia', ev=W(2.9))),
  sub=SUBS(k, (None, '“When did you last clean the coils?”', '“¿Cuándo limpiaste los serpentines?”'), ('what coils', '“What coils?”', '“¿Qué serpentines?”')), sfx=[FX(k, 'pop', 'what coils', -13), FX(k, 'whoosh', 2.9, -13)], pausa=1.6)
k = 's05_l07'; linea(k, P_('coils', 'pagina', ev=W(.4)), ('You skipped', P_('coils', 'salteada', ev=W('skipped', mas=0))),
  sub=SUBS(k, (None, 'Page 9, in purple', 'Página 9, en violeta'), ('You skipped', 'You skipped it', 'Te la salteaste')), sfx=[FX(k, 'whoosh', None, -15), FX(k, 'sello', 'skipped', -10)], pausa=1.2)

# ---------------- SECCIÓN 6 · COSTO OCULTO #3 · el candado
k = 's06_l00'; linea(k, P_('puertas', 'llega'), ('and find', P_('puertas', 'candado', ev=W('chain', mas=0))),
  sub=SUBS(k, (None, 'September. 40 cans…', 'Septiembre. 40 latas…'), ('and find', '…and a chain on the door', '…y una cadena en la puerta')),
  caja=[CJ(k, CAJ['Aug'], 'September', .3)], hud=[OCU(k, 3, 'chain')], sfx=[FX(k, 'golpe_grave', 'chain', -7), FX(k, 'stinger_costo', 'chain', -7), FX(k, 'click_luz', 'chain', -9)], pausa=.7)
k = 's06_l01'; linea(k, P_('vidrio', 'nadie', ev=W('home', mas=-.2)), ('Your two', P_('vidrio', 'vidrio')), ('glowing', P_('vidrio', 'adentro')),
  sub=SUBS(k, (None, 'Everybody was sent home to work', 'Mandaron a todos a trabajar desde la casa'), ('Your two', 'Your two best machines are inside…', 'Tus dos mejores máquinas están adentro…'), ('glowing', '…glowing at nobody', '…brillando para nadie')), sfx=[FX(k, 'drain', 'home', -14)])
k = 's06_l02'; linea(k, P_('msj', 'heard'), (1.5, P_('brock', 'heard')), sub=SUBS(k, (None, '“I heard they might do that.', '“Escuché que capaz lo hacían.'), ('Somebody', 'Somebody said. In December. Maybe.”', 'Alguien lo dijo. En diciembre. Capaz.”')),
  hud=[LAB('BROCK', S('your brother-in-law', 'tu cuñado'), 'house')], sfx=[FX(k, 'ding', None, -9)])
k = 's06_l03'; linea(k, P_('diciembre', 'lata', ev=W('He sold', mas=.1)), ('in January', P_('diciembre', 'enero', ev=W('January', mas=-.05))),
  sub=SUBS(k, (None, 'December.', 'Diciembre.'), ('He sold', 'He sold you the route in January', 'Te vendió la ruta en enero')), sfx=[FX(k, 'golpe_grave', 'He sold', -10), FX(k, 'sello', 'January', -10)], pausa=1.1)
rid = 'e7b_mud'
k = 's06_l04'; linea(k, P_('mudanza', 'peso', ev=W('five hundred', mas=0)), ('and yours', P_('mudanza', 'nada', ev=W('never', mas=-.2))), ('Movers', P_('guarda', 'movers', ev=W('six hundred', mas=-.1))), ('A month', P_('guarda', 'deposito', ev=W('ninety', mas=-.1))), ('Six hundred ninety', P_('mudanza', 'camioneta', ev=W('dollars to move', mas=0))), ('two boxes', P_('guarda', 'total', ev=W('two boxes', mas=0))),
  sub=SUBS(k, (None, 'A machine can weigh over 500 pounds…', 'Una máquina puede pesar más de 225 kilos…'), ('and yours', '…and yours has never once helped', '…y la tuya nunca ayudó'), ('Movers', 'Movers: $600', 'Fleteros: $600'), ('A month', 'A month of storage: $90', 'Un mes de depósito: $90'), ('Six hundred ninety', '$690…', '$690…'), ('to move', '…to move 2 boxes that used to pay you', '…para mover 2 cajas que antes te pagaban')),
  hud=[REC(k, rid, 'truck', S('The move', 'La mudanza'), 2, 'six hundred', -.25), RL(k, rid, 'six hundred', 'truck', S('Movers 2 × $300', 'Fleteros 2 × $300'), -N.mudanza_maq * 2), RL(k, rid, 'ninety', 'house', S('Storage', 'Depósito'), -N.deposito)],
  caja=[CJ(k, CAJ['Sep'], 'Six hundred ninety')], sfx=[FX(k, 'golpe_grave', 'five hundred', -11), FX(k, 'impresora', 'six hundred', -15, hasta=.6), FX(k, 'pop', 'ninety', -13), FX(k, 'drain', 'Six hundred ninety', -9)], pausa=.9)
k = 's06_l05'; linea(k, P_('golpea', 'puertas', ev=W(.05, .3, .55)), ('You offer', P_('golpea', 'diez', ev=W('ten percent', mas=-.1))), ('You bring', P_('golpea', 'muestras', ev=W('free', mas=-.1))), ('You say', P_('golpea', 'trafico', ev=W('foot', mas=-.1))),
  sub=SUBS(k, (None, 'Then you go find them a home', 'Después les buscás casa'), ('You offer', 'You offer 10%', 'Ofrecés el 10%'), ('You bring', 'You bring free samples', 'Llevás muestras gratis'), ('You say', 'You say “foot traffic” like a pro', 'Decís “tránsito de gente” como si nada')),
  sfx=[FX(k, 'golpe_grave', .05, -10), FX(k, 'golpe_grave', .3, -10), FX(k, 'golpe_grave', .55, -10), FX(k, 'pop', 'ten percent', -13), FX(k, 'pop', 'free', -13), FX(k, 'ding', 'foot', -14)])
k = 's06_l06'; linea(k, P_('si', 'chapa', ev=W('one', mas=-.1)), ('A dance', P_('si', 'danza')), ('as long', P_('si', 'tutus', ev=W('nothing', mas=-.2))),
  sub=SUBS(k, (None, 'A body shop takes one', 'Un taller de chapa se queda una'), ('A dance', 'A dance studio takes the other…', 'Un estudio de danza, la otra…'), ('as long', '…no orange near the tutus', '…sin naranja cerca de los tutús')), sfx=[FX(k, 'ding', 'body', -13), FX(k, 'ding', 'dance', -13), FX(k, 'pop', 'orange', -12)])
k = 's06_l07'; linea(k, P_('ruta', 'tacha', ev=W(.4)), (1.25, P_('ruta', 'cruza')), ('Nobody', P_('video', ev=W('videos', mas=-.4))),
  sub=SUBS(k, (None, 'Your Saturday route crosses town twice', 'La ruta del sábado cruza la ciudad dos veces'), ('Nobody', 'Nobody mentions that on the money-fan videos', 'Nadie lo cuenta en los videos del abanico de billetes')),
  hud=[LAB('5 MACHINES', S('5 addresses', '5 direcciones'), 'map', h=2.6)], sfx=[FX(k, 'sello', .4, -11), FX(k, 'whoosh', 1.25, -13), FX(k, 'pop', 'videos', -12)])
k = 's06_l08'; linea(k, P_('noche_motel', 'cartel'), ('people want', P_('noche_motel', 'una', ev=W('water', mas=-.1))),
  sub=SUBS(k, (None, 'The motel keeps paying', 'El motel sigue pagando'), ('people want', 'People want water at 1 a.m.', 'La gente quiere agua a la 1 de la mañana')), sfx=[FX(k, 'golpe_grave', 'water', -13)], pausa=1.4)

assert set(L) == set(LIN), set(LIN) ^ set(L)
js = open(f'{AQ}/escenas/ep07_n2.js').read()
for t in [x for v in L.values() for x in v['toma']] + [{'k': s['antes']['toma'], 'p': s['antes']['p']} for s in sec.values()]:
    assert f"async {t['k']}(" in js, t; v = t.get('p', {}).get('v'); assert v is None or f"'{v}'" in js, t
json.dump({'opciones': {'cerrar_en_corte': True, 'maestro': {'lufs': -14, 'tp': -2}}, 'secciones': sec, 'lineas': L}, open(f'{AQ}/guiones/ep07_plan_n2.json', 'w'), ensure_ascii=False, indent=1)
n = sum(len(v['toma']) for v in L.values()) + len(sec); total = sum(v['dur'] + L[k].get('pausa', .42) for k, v in LIN.items()) + 2.4 * len(sec)
print(len(L), 'líneas ·', n, f'tomas (con tarjetas) · {total:.0f} s · {total / n:.2f} s por toma')
for k, v in L.items():
    d = LIN[k]['dur']; c = [x['en'] * d for x in v['toma']] + [d + v.get('pausa', .42)]; q = [round(b - a, 1) for a, b in zip(c, c[1:])]
    if '-v' in sys.argv or min(q) < 1.0 or max(q) > 4.3: print(k, q, [x['k'][4:] + ':' + str(x.get('p', {}).get('v')) for x in v['toma']])
