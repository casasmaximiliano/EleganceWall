# genera guiones/ep07_plan_n1.json (EP07 expendedoras · secciones 0-3: COLD OPEN, THE PREMISE, LEVEL 1 THE HANDOVER, LEVEL 2 THE STICKER). Tomas: escenas/ep07_n1.js (e7a_*).
# Caja: 10,000 → 2,000 (Brock) → arranque 1,900 · 1,880 · 1,260 · 1,170 → enero 1,602 → febrero 1,103 (la parte 2 sigue desde acá).
# Cifras: guiones/ep07_numeros.py (se importa y se compara). Tiempos: seg(línea, palabra) usa las pausas reales del .wav.
import json, os, sys, contextlib, io
AQ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path[:0] = [f'{AQ}/guiones', os.path.dirname(os.path.abspath(__file__))]
with contextlib.redirect_stdout(io.StringIO()):
    import ep07_numeros as N
from hora_pausas import reloj
LIN = {f"s{r['sec']:02d}_l{r['n']:02d}": r for r in json.load(open(f'{AQ}/voz/ep07/lineas.json')) if r['sec'] <= 3}
assert (N.capital, N.precio_brock, N.sobra, N.res['Jan']['caja'], N.res['Feb']['caja']) == (10000, 8000, 1170, 1602, 1103)
assert (list(N.arranque.values()), N.censo_mes, N.libreta_por_maquina, N.por_maquina_brock, N.ventas_mes['Jan'], N.enero_por_maquina) == ([100, 20, 620, 90], 524, 400, 1600, 1250, 250)
assert (N.lata_costo, N.lata_precio, N.decal * 5, N.multa * 5, N.oculto_decal_feb) == (.53, 1.5, 375, 500, 875)
VERDE, ROJO, ORO, AZUL = '#2FAE74', '#E4513F', '#F5B83D', '#5AA9E6'
S = lambda en, es: {'en': en, 'es': es}
seg = reloj(LIN, f'{AQ}/voz/ep07')

# ---------------- atajos
fr = lambda k, s: round(max(0, s) / LIN[k]['dur'], 4)
def P_(t, v=None): return {'k': 'e7a_' + t, **({'p': {'v': v}} if v else {})}
def T(k, *c):   # la primera toma arranca con la línea; las otras con (palabra | segundo, toma[, corrimiento])
    out = []
    for x in c:
        if isinstance(x, dict): out.append({**x, 'en': 0})
        else: out.append({**x[1], 'en': fr(k, max(0, seg(k, x[0]) - .1 + (x[2] if len(x) > 2 else 0)) if isinstance(x[0], str) else x[0])})
    return out
def at(k, w, mas=0.0): return {'en': fr(k, w if isinstance(w, (int, float)) else seg(k, w)), 'mas': mas}
def SUBS(k, *ps): return [{'en': en, 'es': es, 'desde': fr(k, seg(k, w) - .05) if w else 0} for w, en, es in ps]
def CO(k, w, xy, dx, dy, icon, text, color, h='fin', mas=.05): return {'c': 'callout', **at(k, w, mas), 'hasta': h, 'at': {'x': xy[0], 'y': xy[1]}, 'dx': dx, 'dy': dy, 'icon': icon, 'text': text, 'color': color}
def FX(k, s, w=None, gan=-9, mas=0.0, **a): return {'s': s, **(at(k, w, mas) if w is not None else {'en': 0, 'mas': mas}), 'gan': gan, **a}
def LAB(n, sub, icon, y=690, h='fin'): return {'c': 'etiqueta', 'mode': 'lower', 'name': n, 'sub': sub, 'icon': icon, 'at': {'x': 90, 'y': y}, 'en': .03, 'hasta': h}
def REC(k, i, icon, titulo, n, w, mas=-.25, h='fin'): return {'c': 'recibo', 'id': i, **at(k, w, mas), 'hasta': h, 'icon': icon, 'no': '0701', 'max': n, 'width': 520, 'title': titulo, 'states': [{'t': 0, 'mode': 'big', 'x': 1660, 'y': 210, 's': .6}]}
def RL(k, i, w, icon, label, amount, mas=.05): return {'c': 'recibo_linea', 'id': i, 'icon': icon, 'label': label, 'amount': amount, **at(k, w, mas)}
def CJ(k, v, w, mas=.1, **a): return {'v': v, **at(k, w, mas), **a}
def OCU(k, w, **a): return {'c': 'ocultos', **at(k, w, -.1), 'hasta': 'fin', 'ts': [], 'y': 8, **a}
nivel = lambda n, icon, en, es, toma: {'dur': 2.4, 'toma': toma['k'], 'p': toma.get('p', {}), 'hud': [{'c': 'nivel', 'n': n, 'icon': icon, 'sub': S(en, es), 'of': 7}], 'sfx': [{'s': 'whoosh'}, {'s': 'stinger_nivel', 'mas': .1}]}
sec = {
 '0': {'musica': 'tema_apertura', 'musica_gan': -3},
 '1': {'musica': 'tema_verano', 'musica_gan': -5},
 '2': {'musica': 'tema_construccion', 'musica_gan': -5, 'antes': nivel(1, 'key', 'THE HANDOVER · JANUARY', 'LA ENTREGA · ENERO', P_('garaje', 'general'))},
 '3': {'musica': 'tema_tension', 'musica_gan': -5, 'antes': nivel(2, 'receipt', 'HIDDEN COST #1 · THE STICKER', 'COSTO OCULTO #1 · LA CALCOMANÍA', P_('lavado', 'tambores'))},
}
L = {}
def linea(k, *tomas, sub=None, hud=(), sfx=(), caja=(), **a):
    L[k] = {'toma': T(k, *tomas), **({'sub': sub if isinstance(sub, list) else S(*sub)} if sub else {}), **({'hud': list(hud)} if hud else {}), **({'caja': list(caja)} if caja else {}), **({'sfx': list(sfx)} if sfx else {}), **a}

# ---------------- 0 · COLD OPEN (planos de ~1,5 s)
k = 's00_l00'; linea(k, P_('llaves'), ('over your', P_('mesa')), ('her husband', P_('brock', 'ancho')),
  sub=SUBS(k, (None, 'Sunday, 8:15 PM.', 'Domingo, 20:15.'), ('over your', 'Your sister’s birthday cake.', 'La torta de cumpleaños de tu hermana.'), ('her husband', 'Her husband calls you broke.', 'Su marido te dice que sos pobre.')),
  hud=[LAB('SUNDAY', S('8:15 PM', '20:15'), 'clock', h=2.2)],
  sfx=[FX(k, 'monedas', None, -6, .52), FX(k, 'golpe_grave', None, -9, .56), FX(k, 'whoosh', 'over your', -11, -.15), FX(k, 'pop', 'broke', -9)], pausa=.25)
k = 's00_l01'; linea(k, P_('brock', 'pide'), (1.05, P_('tu', 'shock')), sub=('Then he asks for eight thousand dollars.', 'Después te pide ocho mil dólares.'),
  caja=[{'v': N.capital, 'en': 0, 'reset': True}],
  hud=[CO(k, 'eight', (1330, 760), 250, -500, 'cash', '$8,000', ROJO)],
  sfx=[FX(k, 'ka_ching', 'eight', -11), FX(k, 'golpe_grave', 1.05, -13)], pausa=.25)
k = 's00_l02'; linea(k, P_('brock', 'dedo'), ('in a savings', P_('ahorro'), -.15), ("That's not", P_('brock', 'habla')), ("That's broke", P_('brock', 'ancho')),
  sub=SUBS(k, (None, '“$10,000 asleep in a savings account?', '“¿$10,000 durmiendo en una caja de ahorro?'), ("That's not", 'That’s not careful.', 'Eso no es ser prudente.'), ("That's broke", 'That’s broke with manners.”', 'Eso es ser pobre con buenos modales.”')),
  hud=[LAB('BROCK', S('your sister’s husband', 'el marido de tu hermana'), 'staff', h=1.2)],
  sfx=[FX(k, 'pop', None, -12), FX(k, 'ding', 'asleep', -13), FX(k, 'golpe_grave', 'broke', -11)], pausa=.25)
k = 's00_l03'; linea(k, P_('libreta', 'abre'), ('two thousand', P_('jen', 'clic'), -.25), ('while', P_('sillon', 'antifaz'), -.1),
  sub=SUBS(k, (None, 'His 5 vending machines make…', 'Sus 5 expendedoras hacen…'), ('two thousand', '…$2,000 a month…', '…$2,000 por mes…'), ('while', '…while he naps.', '…mientras él duerme la siesta.')),
  hud=[CO(k, 'two thousand', (330, 760), 80, -330, 'cash', '$2,000 / month', VERDE)],
  sfx=[FX(k, 'whoosh', None, -13), FX(k, 'click_luz', 'two thousand', -8, .15), FX(k, 'click_luz', 'two thousand', -8, .55), FX(k, 'pop', 'naps', -12)], pausa=.25)
k = 's00_l04'; linea(k, P_('destello', 'maquina'), ('a sticker', P_('destello', 'calco'), -.15), ('a thermometer', P_('destello', 'termo'), -.1), ('and a padlock', P_('destello', 'candado'), -.1),
  sub=SUBS(k, (None, '3 hidden costs are inside them:', 'Adentro hay 3 costos ocultos:'), ('a sticker', 'a sticker,', 'una calcomanía,'), ('a thermometer', 'a thermometer', 'un termómetro'), ('and a padlock', 'and a padlock.', 'y un candado.')),
  hud=[OCU(k, 'hidden')],
  sfx=[FX(k, 'pop', 'hidden', -8), FX(k, 'tic_tac', None, -13, 0, hasta=2.4), FX(k, 'whoosh', 'sticker', -10), FX(k, 'stinger_costo', 'thermometer', -12), FX(k, 'sello', 'padlock', -8, .2)], pausa=.3)
k = 's00_l05'; linea(k, P_('libreta', 'cierra'), ('The two', P_('libreta', 'circulo'), -.1),
  sub=SUBS(k, (None, 'And the strange part?', '¿Y lo raro?'), ('The two', 'The $2,000 is real.', 'Los $2,000 son reales.')),
  sfx=[FX(k, 'golpe_grave', None, -8, .7), FX(k, 'ka_ching', 'two thousand', -10)])

# ---------------- 1 · THE PREMISE
k = 's01_l00'; linea(k, P_('comedor'), ('You work', P_('muebleria')), ('Your savings', P_('anios')), ('and a lot', P_('sandwich'), -.1),
  sub=SUBS(k, (None, 'You live in Tulsa.', 'Vivís en Tulsa.'), ('You work', 'You work days at a furniture store.', 'Trabajás de día en una mueblería.'), ('Your savings', 'Your savings took 6 years…', 'Tus ahorros te llevaron 6 años…'), ('and a lot', '…and a lot of sandwiches from home.', '…y muchos sándwiches de casa.')),
  hud=[LAB('TULSA', S('Oklahoma', 'Oklahoma'), 'house', h=1.4)], sfx=[FX(k, 'pop', 'furniture', -13), FX(k, 'monedas', 'Your savings', -12), FX(k, 'pop', 'sandwiches', -12)])
k = 's01_l01'; linea(k, P_('sillon', 'general'), ('He owns', P_('chaleco')), ('and he has', P_('passive'), -.1), ('since', P_('sillon', 'cara'), -.1),
  sub=SUBS(k, (None, 'Brock is your sister’s husband.', 'Brock es el marido de tu hermana.'), ('He owns', 'He owns a vest with 11 pockets…', 'Tiene un chaleco con 11 bolsillos…'), ('and he has', '…and he has said “passive” 4 times…', '…y dijo “pasivo” 4 veces…'), ('since', '…since the candles.', '…desde las velitas.')),
  sfx=[FX(k, 'pop', 'eleven', -12), FX(k, 'pop', 'passive', -10), FX(k, 'pop', 'four', -12), FX(k, 'drain', 'candles', -15)])
k = 's01_l02'; linea(k, P_('sillon', 'habla'), ("You don't", P_('brock', 'habla')), ('The money waits', P_('caja'), -.1),
  sub=SUBS(k, (None, '“Passive income.', '“Ingreso pasivo.'), ("You don't", 'You don’t go to the money.', 'Vos no vas a la plata.'), ('The money waits', 'The money waits for you in a box.”', 'La plata te espera en una caja.”')),
  sfx=[FX(k, 'monedas', 'money waits', -9), FX(k, 'ka_ching', 'box', -13)])
k = 's01_l03'; linea(k, P_('fila', 'arma'), ('Two in', P_('fila', 'recorre'), -.1), ('one in a laundromat', P_('mapa', 'siguiente'), -.1), ('and one at', P_('motel', 'general'), -.1), ('on Route', P_('motel', 'cartel'), -.1),
  sub=SUBS(k, (None, '5 used machines.', '5 máquinas usadas.'), ('Two in', '2 in a call center break room, 1 at a tire shop…', '2 en un call center, 1 en una gomería…'), ('one in a laundromat', '…1 in a laundromat…', '…1 en un lavadero…'), ('and one at', '…and 1 at a motel on Route 66.', '…y 1 en un motel de la Ruta 66.')),
  sfx=[FX(k, 'pop', None, -10, .1), FX(k, 'pop', None, -10, .45), FX(k, 'pop', None, -10, .8), FX(k, 'whoosh', 'one in a laundromat', -12), FX(k, 'ding', 'Route', -13)])
k = 's01_l04'; linea(k, P_('fila', 'precio'), ('Used ones', P_('aviso')),
  sub=SUBS(k, (None, '$1,600 a machine', '$1,600 por máquina'), ('Used ones', 'Used ones are listed for about that.', 'Las usadas se publican por eso.'), ('so the price', 'The price isn’t crazy.', 'El precio no es una locura.')),
  sfx=[FX(k, 'ka_ching', 'sixteen', -12), FX(k, 'pop', 'Used', -12)])
k = 's01_l05'; linea(k, P_('libreta', 'circulo'), ('Two thousand', P_('libreta', 'cada'), -.1),
  sub=SUBS(k, (None, 'The notebook is the crazy part.', 'La locura es la libreta.'), ('Two thousand', '$2,000 a month = $400 a machine', '$2,000 por mes = $400 por máquina')),
  hud=[CO(k, 'four hundred', (960, 640), 430, -380, 'coins', '$400 / machine', ORO)],
  sfx=[FX(k, 'whoosh', None, -14), FX(k, 'ding', 'four hundred', -11)])
k = 's01_l06'; linea(k, P_('censo', 'maquina'), ("The industry's", P_('censo', 'planilla'), -.1), ('around five', P_('censo', 'maquina'), -.15),
  sub=SUBS(k, (None, 'And it sounds possible.', 'Y suena posible.'), ("The industry's", 'The industry’s own census:', 'El censo del propio rubro:'), ('five hundred', 'average machine ≈ $524 a month', 'máquina promedio ≈ $524 por mes')),
  hud=[{'c': 'barras', **at(k, 'around', -.1), 'hasta': 'fin', 'x': 1580, 'y': 470, 'w': 600, 'h': 560, 'items': [{'v': 400, 'icon': 'receipt', 'color': ORO, 'label': S('NOTEBOOK', 'LIBRETA')}, {'v': N.censo_mes, 'icon': 'chart', 'color': VERDE, 'label': S('NATIONAL', 'PROMEDIO')}]}],
  sfx=[FX(k, 'pop', 'census', -12), FX(k, 'ding', 'five hundred', -11)])
k = 's01_l07'; linea(k, P_('tu', 'mira'), ('Is it', P_('jen', 'torta'), -.1), sub=SUBS(k, (None, 'You look at Jen.', 'Mirás a Jen.'), ('Is it', '“Is it good?”', '“¿Es buen negocio?”')), sfx=[FX(k, 'tic_tac', None, -14, 0, hasta=1.5)])
k = 's01_l08'; linea(k, P_('jen', 'habla'), sub=('“The machines are fine.”', '“Las máquinas están bien.”'), hud=[LAB('JEN', S('your sister', 'tu hermana'), 'heart')], sfx=[FX(k, 'click_luz', None, -14)])
k = 's01_l09'; linea(k, P_('tu', 'piensa'), ('You say', P_('firma')), ('mostly', P_('bolsillo'), -.1),
  sub=SUBS(k, (None, 'She said machines. You heard business.', 'Dijo máquinas. Vos escuchaste negocio.'), ('You say', 'You say yes…', 'Decís que sí…'), ('mostly', '…mostly so he’ll stop smiling.', '…más que nada para que deje de sonreír.')),
  sfx=[FX(k, 'ding', 'business', -10), FX(k, 'impresora', 'You say', -17, hasta=.8), FX(k, 'whoosh', 'mostly', -13)])

# ---------------- 2 · LEVEL 1 · THE HANDOVER
k = 's02_l00'; linea(k, P_('garaje', 'entrega'), ('coins are', P_('herencia'), -.1), ('everybody', P_('garaje', 'camioneta'), -.1),
  sub=SUBS(k, (None, '“Stickers are good,', '“Las calcomanías están bien,'), ('coins are', 'coins are in there,', 'las monedas están adentro,'), ('everybody', 'everybody loves me.', 'todos me quieren.'), ('Welcome', 'Welcome to our route.”', 'Bienvenida a nuestra ruta.”')),
  hud=[LAB('BROCK', S('in slippers', 'en pantuflas'), 'staff', h=2.0)], sfx=[FX(k, 'monedas', 'coins', -10), FX(k, 'pop', 'our', -11)])
k = 's02_l01'; linea(k, P_('garaje', 'nuestro'), sub=('“Our?”', '“¿Nuestra?”'), sfx=[FX(k, 'golpe_grave', None, -13)])
k = 's02_l02'; linea(k, P_('garaje', 'reposera'), sub=('“I’m here for moral support. From the chair.”', '“Estoy para dar apoyo moral. Desde la silla.”'), sfx=[FX(k, 'pop', 'chair', -11)])
k = 's02_l03'; linea(k, P_('banco'), sub=SUBS(k, (None, '$8,000 leaves your account.', 'Salen $8,000 de tu cuenta.'), ('Two thousand', '$2,000 stays.', 'Quedan $2,000.')),
  hud=[REC(k, 'e7a_brock', 'cart', S('Brock', 'Brock'), 1, 'Eight', 0), RL(k, 'e7a_brock', 'Eight', 'key', S('5 machines', '5 máquinas'), -N.precio_brock)],
  caja=[CJ(k, 2000, 'Eight', .35)], sfx=[FX(k, 'ka_ching', 'Eight', -9), FX(k, 'drain', 'Eight', -12, .35)], pausa=.9)
k = 's02_l04'; linea(k, P_('garaje', 'clase'), ('Rule two', P_('barra'), -.1),
  sub=SUBS(k, (None, '“Rule one.', '“Regla uno.'), ('Never', 'Never touch the machine more than you have to.', 'Nunca toques la máquina más de lo necesario.'), ('Rule two', 'Rule two.', 'Regla dos.'), ('Bring me', 'Bring me a Snickers.”', 'Traeme un Snickers.”')),
  sfx=[FX(k, 'pop', None, -12), FX(k, 'pop', 'Rule two', -12), FX(k, 'ding', 'Snickers', -12)])
k = 's02_l05'; linea(k, P_('arranque', 'llc'), ('The sales tax', P_('arranque', 'permiso'), -.1), ('Your first', P_('arranque', 'stock'), -.1), ('A dolly', P_('arranque', 'carro'), -.1), ('You have', P_('arranque', 'queda'), -.1),
  sub=SUBS(k, (None, 'Oklahoma company: $100', 'Sociedad en Oklahoma: $100'), ('The sales tax', 'Sales tax permit: $20', 'Permiso de impuesto a las ventas: $20'), ('Your first', 'First load of stock: $620', 'Primera compra de mercadería: $620'), ('A dolly', 'Dolly + new locks: $90', 'Carretilla y candados: $90'), ('You have', 'You have $1,170 left.', 'Te quedan $1,170.')),
  hud=[REC(k, 'e7a_arr', 'receipt', S('Startup', 'Arranque'), 4, 'hundred dollars'), RL(k, 'e7a_arr', 'hundred dollars', 'check', S('LLC', 'Sociedad'), -100), RL(k, 'e7a_arr', 'twenty', 'check', S('Tax permit', 'Permiso'), -20), RL(k, 'e7a_arr', 'six hundred', 'supplies', S('First stock', 'Mercadería'), -620), RL(k, 'e7a_arr', 'ninety', 'supplies', S('Dolly, locks', 'Carretilla'), -90)],
  caja=[CJ(k, 1900, 'hundred dollars'), CJ(k, 1880, 'twenty'), CJ(k, 1260, 'six hundred'), CJ(k, 1170, 'ninety')],
  sfx=[FX(k, 'sello', 'hundred dollars', -11), FX(k, 'pop', 'twenty', -11), FX(k, 'ka_ching', 'six hundred', -12), FX(k, 'pop', 'ninety', -11), FX(k, 'drain', 'You have', -13)])
k = 's02_l06'; linea(k, P_('deposito'), ('a can of', P_('lata', 'costo'), -.15), ('In your', P_('lata', 'venta'), -.1), ('You do', P_('genia'), -.1),
  sub=SUBS(k, (None, 'At the warehouse club…', 'En el mayorista…'), ('a can of', '…a can of Coke costs about $0.53.', '…una Coca cuesta unos $0.53.'), ('In your', 'In your machine: $1.50', 'En tu máquina: $1.50'), ('You do', 'You do that math twice and feel like a genius.', 'Hacés la cuenta dos veces y te sentís una genia.')),
  sfx=[FX(k, 'whoosh', None, -13), FX(k, 'pop', 'fifty-three', -10), FX(k, 'ka_ching', 'dollar fifty', -10), FX(k, 'ding', 'genius', -9)])
k = 's02_l07'; linea(k, P_('mapa', 'ruta'), ('Open', P_('rutina', 'abrir'), -.05), ('count', P_('rutina', 'contar'), -.05), ('fill', P_('rutina', 'llenar'), -.05), ('wipe', P_('rutina', 'limpiar'), -.05), ('lock', P_('rutina', 'cerrar'), -.05), ('Then the', P_('mapa', 'siguiente'), -.05),
  sub=SUBS(k, (None, 'Every Saturday you drive the route.', 'Cada sábado hacés la ruta.'), ('Open', 'Open, count, fill, wipe, lock.', 'Abrir, contar, llenar, limpiar, cerrar.'), ('Then the', 'Then the next one.', 'Y la siguiente.')),
  hud=[LAB('EVERY SATURDAY', S('the route', 'la ruta'), 'calendar', h=1.4)],
  sfx=[FX(k, 'click_luz', 'Open', -11), FX(k, 'monedas', 'count', -12), FX(k, 'pop', 'fill', -11), FX(k, 'whoosh', 'wipe', -13), FX(k, 'sello', 'lock', -11)])
k = 's02_l08'; linea(k, P_('cocina', 'lata'), ("That's", P_('cocina', 'billetes'), -.1),
  sub=SUBS(k, (None, 'January: $1,250', 'Enero: $1,250'), ("That's", 'That’s $250 a machine.', 'Son $250 por máquina.')),
  hud=[CO(k, 'twelve', (960, 520), 420, -260, 'calendar', 'JANUARY $1,250', VERDE, h=2.2), CO(k, 'two hundred fifty a', (1060, 640), 380, -400, 'coins', '$250 / machine', ORO)],
  sfx=[FX(k, 'monedas', None, -9), FX(k, 'ding', 'two hundred fifty a', -12)])
k = 's02_l09'; linea(k, P_('cocina', 'llama'), ("He doesn't", P_('sillon', 'general'), -.1), ('He naps', P_('sillon', 'antifaz'), -.1),
  sub=SUBS(k, (None, 'You call about the other $750.', 'Llamás por los otros $750.'), ("He doesn't", 'He doesn’t answer on Saturdays.', 'Los sábados no atiende.'), ('He naps', 'He naps on Saturdays.', 'Los sábados duerme la siesta.')),
  hud=[{'c': 'barras', **at(k, 'seven hundred', -.2), 'hasta': round(LIN[k]['dur'] - seg(k, 'seven hundred') + .2, 2), 'x': 1580, 'y': 470, 'w': 600, 'h': 560, 'items': [{'v': 2000, 'icon': 'receipt', 'color': ORO, 'label': S('NOTEBOOK', 'LIBRETA')}, {'v': N.ventas_mes['Jan'], 'icon': 'calendar', 'color': ROJO, 'label': S('JANUARY', 'ENERO')}]},
       CO(k, 'seven hundred', (1292, 330), -160, -190, 'alert', 'missing $750', ROJO, h=1.2, mas=-.15)],
  caja=[CJ(k, N.res['Jan']['caja'], 'He naps')],
  sfx=[FX(k, 'tic_tac', None, -14, 0, hasta=1.2), FX(k, 'drain', 'seven hundred', -12), FX(k, 'pop', 'He naps', -12)])

# ---------------- 3 · LEVEL 2 · HIDDEN COST #1 · THE STICKER
k = 's03_l00'; linea(k, P_('lavado', 'entra'), ('a man', P_('lavado', 'rodilla'), -.1), ('in front of', P_('calco', 'calco'), -.1),
  sub=SUBS(k, (None, 'February. At the laundromat…', 'Febrero. En el lavadero…'), ('a man', '…a man with a clipboard is on one knee…', '…un hombre con una planilla, rodilla en tierra…'), ('in front of', '…in front of your machine.', '…frente a tu máquina.')),
  fondo_gan=[{'en': 0, 'dur': 1.0, 'gan': -16, 'rampa': .2}], sfx=[FX(k, 'click_luz', 'man', -11), FX(k, 'pop', 'machine', -13)])
k = 's03_l01'; linea(k, P_('pruitt', 'decal'), ('Are you', P_('duena', 'duena'), -.1),
  sub=SUBS(k, (None, '“This decal expired in June.', '“Esta calcomanía venció en junio.'), ('Are you', 'Are you the owner?”', '¿Usted es la dueña?”')),
  hud=[LAB('PRUITT', S('tax commission inspector', 'inspector impositivo'), 'alert', h=2.0)], sfx=[FX(k, 'golpe_grave', 'expired', -10)])
k = 's03_l02'; linea(k, P_('duena', 'papitas'), sub=('You would love not to be.', 'Te encantaría no serlo.'), sfx=[FX(k, 'tic_tac', None, -13, 0, hasta=1.3)])
k = 's03_l03'; linea(k, P_('sella'), sub=('He stretches a red seal across the coin slot.', 'Estira un precinto rojo sobre la ranura de las monedas.'),
  sfx=[FX(k, 'whoosh', None, -7, .15), FX(k, 'stinger_costo', 'red', -8), FX(k, 'sello', 'slot', -8)], pausa=.7)
k = 's03_l04'; linea(k, P_('pruitt', 'rollo'), ('Seventy', P_('calco', 'nueva'), -.1), ('July to', P_('calco', 'meses'), -.15), ('You pay', P_('calco', 'impuesto'), -.1),
  sub=SUBS(k, (None, 'In Oklahoma, a coin machine needs a state decal.', 'En Oklahoma, una máquina a monedas necesita una calcomanía estatal.'), ('Seventy', '$75 a year,', '$75 por año,'), ('July to', 'July to June.', 'de julio a junio.'), ('You pay', 'You pay it instead of sales tax on its sales.', 'La pagás en vez del impuesto a las ventas.')),
  hud=[OCU(k, 'state decal', revela=[{'n': 1, 'icon': 'receipt', 'linea': k, **at(k, 'state decal')}])],
  sfx=[FX(k, 'pop', 'state decal', -10), FX(k, 'ka_ching', 'Seventy', -12), FX(k, 'pop', 'July', -12), FX(k, 'ding', 'instead', -13)])
k = 's03_l05'; linea(k, P_('cinco', 'numeros'), ("And if", P_('pruitt', 'cartel'), -.1), ('you owe', P_('cinco', 'multa'), -.1),
  sub=SUBS(k, (None, 'One sticker is the state’s whole cut.', 'Esa calcomanía es toda la parte del estado.'), ("And if", 'Caught without it,', 'Si te agarran sin ella,'), ('you owe', 'you owe the fee + $100 penalty.', 'debés la tasa + $100 de multa.'), ('Per machine', 'Per machine.', 'Por máquina.')),
  sfx=[FX(k, 'pop', None, -12, .2), FX(k, 'golpe_grave', 'caught', -11), FX(k, 'pop', 'penalty', -9), FX(k, 'golpe_grave', 'Per machine', -9)])
k = 's03_l06'; linea(k, P_('pruitt', 'lista'), ("I've got", P_('pruitt', 'rollo'), -.1),
  sub=SUBS(k, (None, '“Let’s see your list.', '“A ver su lista.'), ("I've got", 'I’ve got all afternoon, and a full roll of tape.”', 'Tengo toda la tarde y un rollo entero.”')),
  sfx=[FX(k, 'impresora', None, -18, hasta=.6), FX(k, 'whoosh', 'roll', -12)])
k = 's03_l07'; linea(k, P_('cinco', 'tilda'), ('Eight hundred', P_('duena', 'shock'), -.15),
  sub=SUBS(k, (None, 'He checks your list. All five.', 'Revisa tu lista. Las cinco.'), ('Eight hundred', '$875', '$875')),
  hud=[REC(k, 'e7a_dec', 'receipt', S('Hidden cost #1', 'Costo oculto #1'), 2, 'He checks', -.05, h=round(LIN[k]['dur'] + .7, 2)), RL(k, 'e7a_dec', 'All five', 'check', S('Decals 5 × $75', 'Calcos 5 × $75'), -375), RL(k, 'e7a_dec', 'Eight', 'alert', S('Penalty 5 × $100', 'Multa 5 × $100'), -500, 0)],
  caja=[CJ(k, N.res['Feb']['caja'], 'Eight', .5)], sfx=[FX(k, 'sello', 'All five', -10), FX(k, 'golpe_grave', 'Eight', -6), FX(k, 'drain', 'Eight', -10, .5)], pausa=1.1)
k = 's03_l08'; linea(k, P_('vereda', 'llama'), (1.35, P_('sillon', 'antifazhabla')), ('They never', P_('sillon', 'cara'), -.1),
  sub=SUBS(k, (None, '“I said the stickers were good.', '“Dije que las calcomanías estaban bien.'), ("They're good", 'They’re good stickers.', 'Son buenas calcomanías.'), ('They never', 'They never fell off.”', 'Nunca se despegaron.”')),
  sfx=[FX(k, 'click_luz', None, -11), FX(k, 'pop', 'fell off', -12)])
k = 's03_l09'; linea(k, P_('pruitt', 'cartel'), sub=('“Nobody reads the sticker. That’s why they hired me.”', '“Nadie lee la calcomanía. Por eso me contrataron.”'), sfx=[FX(k, 'golpe_grave', 'hired', -14)])
k = 's03_l10'; linea(k, P_('pega'), ('The laundromat', P_('cinco', 'sellada'), -.1), ('That night', P_('lee', 'lee'), -.1), ('including', P_('lee', 'tostadora'), -.1),
  sub=SUBS(k, (None, 'You pay it that week.', 'La pagás esa semana.'), ('The laundromat', 'The laundromat machine sits sealed until you do.', 'La del lavadero queda precintada hasta entonces.'), ('That night', 'That night you read every sticker you own…', 'Esa noche leés todas tus calcomanías…'), ('including', '…including the one on your toaster.', '…hasta la de la tostadora.')),
  sfx=[FX(k, 'sello', None, -14, .4), FX(k, 'click_luz', 'The laundromat', -11), FX(k, 'whoosh', 'That night', -13), FX(k, 'pop', 'toaster', -9)])

# ---------------- control y salida
falta = [q for q in LIN if q not in L]; assert not falta, falta
js = open(f'{AQ}/escenas/ep07_n1.js').read(); usadas = [(x['k'], x.get('p', {})) for v in L.values() for x in v['toma']] + [(s['antes']['toma'], s['antes']['p']) for s in sec.values() if 'antes' in s]
for c, p in usadas:
    assert f'async {c}(' in js, c
    assert 'v' not in p or f"'{p['v']}'" in js or f"{p['v']}:" in js, (c, p)
ks = list(L)
for i, q in enumerate(ks):   # duración de cada toma (0,8–4,3 s)
    d = LIN[q]['dur']; fin = d + (L[q].get('pausa', .42) if i + 1 < len(ks) and ks[i + 1][:3] == q[:3] else 1.3) - .12; e = [x['en'] * d - (0 if x['en'] else .12) for x in L[q]['toma']] + [fin]
    for a, b, x in zip(e, e[1:], L[q]['toma']):
        if not .8 <= b - a <= 4.3 or '-v' in sys.argv: print(f"  {q} {x['k']} {x.get('p', {}).get('v', '')} {b - a:.2f} s")
json.dump({'opciones': {'cerrar_en_corte': True, 'maestro': {'lufs': -14, 'tp': -2}}, 'secciones': sec, 'lineas': L}, open(f'{AQ}/guiones/ep07_plan_n1.json', 'w'), ensure_ascii=False, indent=1)
print(f'{len(L)} líneas, {len(usadas)} tomas ({len({json.dumps(u) for u in usadas})} distintas)')
