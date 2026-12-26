# genera guiones/ep04_plan_n3.json (EP04 gym, Milwaukee · secciones 7–10). Cifras: guiones/ep04_numeros.py (se importa y se compara).
# 7 · LEVEL 6 HIDDEN COST #3 THE ONES WHO SHOW UP (enero) · 8 · LEVEL 7 THE PHONE CALLS · 9 · YEAR ONE · 10 · CLOSE. Tomas: escenas/ep04_n3.js (e4c_*).
# Caja: recibe diciembre 1,417 (n2) → enero 17,775 → febrero 16,609 → marzo 18,774 → abril 19,973. Oculto que se destapa: #3 'staff' (#1 'alert' y #2 'build', el martillo).
# La tarjeta del nivel 6 va en la mitad de la sección 7: es un evento 'nivel' de la línea s07_l04, después de la voz, con 1 s de silencio antes (la pausa larga de esa línea le hace lugar).
# Tiempos: pausas REALES del .wav (hora_pausas); si cambian los cortes de voz, alcanza con volver a correr este archivo.
import importlib.util, json, os, re, sys
AQ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
LIN = {f"s{r['sec']:02d}_l{r['n']:02d}": r for r in json.load(open(f'{AQ}/voz/ep04/lineas.json')) if r['sec'] >= 7}
_s = importlib.util.spec_from_file_location('num04', f'{AQ}/guiones/ep04_numeros.py'); N = importlib.util.module_from_spec(_s); _s.loader.exec_module(N)
CAJ = {m: x['caja'] for m, x in N.res.items()}; GAN = N.ganancia
assert [CAJ[m] for m in ('Dec', 'Jan', 'Feb', 'Mar', 'Apr')] == [1417, 17775, 16609, 18774, 19973]
assert [GAN[m] for m in N.meses] == [-3909, -3529, -3271, -2769, -10516, -1151, -1232, -2391, 16358, -1166, 2165, 1199]   # las 12 tarjetas del mural (GAN en ep04_n3.js)
assert (N.anual, N.facturacion, N.socios_fin, N.oferta, N.callado, N.callado_dif, N.oferta_despierta, N.despierto, N.despierto_dif) == (-10212, 168894, 316, 94800, 114773, 14773, 80100, 100073, 73)
assert (N.prepago_total, N.prepago_neto, N.enero_sin_prepago, N.arreglos_ene_feb, N.refuerzo_total, N.costo_3) == (17640, 17128, -770, 3480, 3350, 6830)
assert (N.enero_pct_altas, N.altas['Jan'], N.prepagos['Jan'], N.enero_cubre, N.baja_mensual_llamadas, N.no_atienden, N.se_dan_baja, N.vuelven, N.llamadas) == (18, 96, 36, 57, 980, 14, 20, 26, 60)
assert (N.dormidos_abr, N.se_irian, N.altas_total, N.siguen_pct, N.retencion_media, N.horas_anio, N.por_hora, N.hora_tess, N.hal_anio) == (148, 49, 520, 61, 66, 2860, -3.57, 17.95, 588)
assert N.alquiler_mes == 5805 and -N.pl['Rent'] == 69660 and N.personas_530 == 44 and N.espera_hal == 25 and N.oferta - N.oferta_despierta == 14700

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hora_pausas import reloj
seg = reloj(LIN, f'{AQ}/voz/ep04')   # segundo de la línea k en que empieza la palabra w
def sg(k, w): return w if isinstance(w, (int, float)) else seg(k, w)
def at(k, w, mas=0.0): return {'en': round(sg(k, w) / LIN[k]['dur'], 4), 'mas': mas}
S = lambda en, es: {'en': en, 'es': es}
def P_(k, v=None, **p): return {'k': 'e4c_' + k, 'p': {**({'v': v} if v else {}), **p}}
def T(k, *c): return [{**x, 'en': 0} if isinstance(x, dict) else {**x[1], 'en': round(max(.01, sg(k, x[0]) - .1) / LIN[k]['dur'], 4)} for x in c]
def ev(k, w, corte=None): return round(max(.1, sg(k, w) - (sg(k, corte) - .1 if corte is not None else -.12)), 2)   # segundos desde que empieza la toma (cortada en `corte`) hasta la palabra
def entre(k, a, b, menos=.25): return round(sg(k, b) - sg(k, a) - menos, 2)
def CO(k, w, xy, dx, dy, icon, text=None, h='fin', mas=0.0, **a): return {'c': 'callout', **at(k, w, mas), 'hasta': h, 'at': {'x': xy[0], 'y': xy[1]}, 'dx': dx, 'dy': dy, 'icon': icon, **({'text': text} if text else {}), **a}
def FX(k, s, w=0, gan=-11, mas=0.0, **a): return {'s': s, **at(k, w, mas), 'gan': gan, **a}
def LAB(n, sub, icon, h='fin', y=690, en=.03): return {'c': 'etiqueta', 'mode': 'lower', 'name': n, 'sub': sub, 'icon': icon, 'at': {'x': 90, 'y': y}, 'en': en, 'hasta': h}
def SUBS(k, *ps): return [{'en': en, 'es': es, 'desde': round(max(0, sg(k, w) - .05) / LIN[k]['dur'], 4)} for w, en, es in ps]   # subtítulo por partes: cada monto entra al decirlo
def REC(k, i, no, icon, titulo, n, w=0, mas=-.35, x=1500, y=130, s=.8, h='fin', ancho=560): return {'c': 'recibo', 'id': i, **at(k, w, mas if w else 0), 'hasta': h, 'icon': icon, 'no': no, 'max': n, 'width': ancho, 'title': titulo, 'states': [{'t': 0, 'mode': 'big', 'x': x, 'y': y, 's': s}]}
def RL(k, i, w, icon, label, amount, mas=0.0): return {'c': 'recibo_linea', 'id': i, 'icon': icon, 'label': label, 'amount': amount, **at(k, w, mas)}
def FU(k, w, en, es, h='fin'): return {'c': 'fuentes', **at(k, w), 'hasta': h, 'bottom': 170, 'text': S(en, es)}
OCU = [{'n': 1, 't': 0, 'icon': 'alert'}, {'n': 2, 't': 0, 'icon': 'build'}]
L = {}
def linea(k, *tomas, sub=None, sw=None, hud=(), sfx=(), caja=(), **a):   # sw: el subtítulo entra con esa palabra
    L[k] = {'toma': T(k, *tomas), **({'sub': sub} if isinstance(sub, list) else {'sub': S(*sub), **({'sub_en': at(k, sw)['en']} if sw else {})} if sub else {}), **({'hud': list(hud)} if hud else {}), **({'caja': list(caja)} if caja else {}), **({'sfx': list(sfx)} if sfx else {}), **a}
d = lambda k: LIN[k]['dur']

# ---------------- SECCIÓN 7 · enero
k = 's07_l00'; linea(k, P_('fila', 'espalda'), ('Eight degrees', P_('fila', 'frio')), ("There's a line", P_('fila', 'alta')), pausa=1.0, sub=SUBS(k, ('January', 'January 1st · 5 a.m.', '1 de enero · 5 de la mañana'), ('Eight', '8°F outside', '13 °C bajo cero')),
  sfx=[FX(k, 'whoosh', d(k) + .1, -14)])
k = 's07_l01'; c1, c2 = 'more than any', 'yours brings'; linea(k, P_('discos', 'otros', ev=ev(k, 'ten to')), (c1, P_('discos', 'meses')), (c2, P_('discos', 'tuyo', ev=ev(k, 'eighteen', c2))), ('Ninety-six', P_('entran', 'altas')), pausa=1.0,
  sub=SUBS(k, ('ten to', "January: 10–12% of a gym's sign-ups", 'Enero: 10–12% de las altas del año'), ('eighteen', 'January: 18% of yours', 'Enero: 18% de las tuyas'), ('Ninety-six', '96 new members', '96 socios nuevos')),
  hud=[FU(k, 'ten to', 'Surveys: GymMaster, IHRSA', 'Encuestas: GymMaster, IHRSA', h=entre(k, 'ten to', c1, .5)), CO(k, 'Ninety-six', (900, 470), 260, -190, 'staff', '96')],
  sfx=[FX(k, 'pop', 'ten to', -11), FX(k, 'pop', 'eighteen', -10), FX(k, 'puerta_campanita', d(k) - .05, -14)])
k = 's07_l02'; linea(k, P_('mostrador', 'pizarra'), ('Four hundred', P_('mostrador', 'cobra')), ('Wisconsin makes', P_('garantia', 'plata')), (7.7, P_('garantia', 'sello', ev=ev(k, 'So you', 7.7) - .35)), ('So you file', P_('mostrador', 'certificado')), pausa=.8,
  sub=SUBS(k, (.3, '12 months for the price of 10', '12 meses al precio de 10'), ('Four hundred', '$490 up front', '$490 por adelantado'), ('Wisconsin makes', 'State guarantee: on file', 'Garantía del estado: presentada')),
  hud=[CO(k, 'Four hundred', (1310, 560), 190, -270, 'cash', '$490', h=entre(k, 'Four hundred', 'Wisconsin makes', .4))], sfx=[FX(k, 'ka_ching', 'up front', -14, .5), FX(k, 'sello', 'So you', -9, -.35)])
k = 's07_l03'; linea(k, P_('treinta'), ('One of them', P_('brandt', 'guardapolvo')), ('She deadlifts', P_('brandt', 'pesas')), pausa=1.1, sub=SUBS(k, (0, '36 people say yes', '36 personas dicen que sí'), ('One of them', 'One of them: Dr. Brandt', 'Una de ellas: la Dra. Brandt')),
  hud=[CO(k, 0, (960, 420), 330, -170, 'staff', '36', h=entre(k, 0, 'One of them', .4))], sfx=[FX(k, 'pop', 0, -12, .1), FX(k, 'golpe_grave', d(k) + .1, -10)])
k = 's07_l04'; D4 = d(k); linea(k, P_('mostrador', 'plata'), ('The rent gets', P_('alquiler')), ('Even your', P_('mostrador', 'mama', ev=ev(k, 'goes through', 'Even your'))), (D4 + 1.55, P_('vacio', 'enero')), pausa=3.6,
  sub=SUBS(k, ('six hundred', '36 × $490 = $17,640', '36 × $490 = $17,640'), ('The rent gets', ' ', ' '), ('Even your', "Mom's card: approved", 'La tarjeta de mamá: aprobada')),
  hud=[REC(k, 'e4c_prep', '0101', 'calendar', S('Prepaid years', 'Años prepagos'), 2, x=1600, y=50, s=.72, h=entre(k, 0, 'The rent gets', .6)), RL(k, 'e4c_prep', 0, 'staff', S('36 × $490', '36 × $490'), 17640, .1),
       {'c': 'nivel', **at(k, D4, 1.0), 'dur': 2.5, 'n': 6, 'icon': 'staff', 'sub': S('HIDDEN COST #3', 'COSTO OCULTO #3'), 'of': 7}],
  sfx=[FX(k, 'ka_ching', 'forty dollars', -10, .7), FX(k, 'whoosh', 'The rent gets', -13, .45), FX(k, 'ding', 'goes through', -12), FX(k, 'whoosh', D4, -8, 1.0), FX(k, 'stinger_nivel', D4, -6, 1.1)], fondo_gan=[{'en': 1, 'mas': .15, 'dur': .7, 'gan': -30, 'rampa': .1}])
k = 's07_l05'; linea(k, P_('entran', 'caras'), ('they all come', P_('entran', 'avalancha')), (d(k) + .6, P_('entran', 'alta')), pausa=2.0, sub=('They all come back.', 'Vuelven todos.'), sw='they all come', sfx=[FX(k, 'puerta_campanita', 'they all', -11, .1), FX(k, 'golpe_grave', d(k), -9, .55)])
k = 's07_l06'; c1, c2, c3 = 'Forty-four', 'Six tread', "That's hidden"; linea(k, P_('reloj', de=[5, 29], a=1), (c1, P_('44', 'alta')), (c2, P_('44', 'cintas')), (c3, P_('44', 'tu', ev=ev(k, 'number three', c3))), ('the members who', P_('44', 'cola')), pausa=.9,
  sub=SUBS(k, (0, '5:30 p.m.', '17:30'), (c1, '44 people', '44 personas'), (c2, '44 people · 6 treadmills', '44 personas · 6 cintas'), ('the members who', 'The members who show up', 'Los socios que sí vienen')),
  hud=[CO(k, c1, (960, 480), 380, -260, 'staff', '44', h=entre(k, c1, c2, .4)), {'c': 'ocultos', **at(k, c3), 'hasta': entre(k, c3, 'the members who', .45), 'ts': [0, 0, 0], 'y': 60, 'dx': 330, 'revela': OCU + [{'n': 3, 'icon': 'staff', 'linea': k, **at(k, 'number three')}]}],
  sfx=[FX(k, 'tic_tac', 0, -14, hasta=1.2), FX(k, 'pop', c1, -11), FX(k, 'stinger_costo', 'number three', -7, .75)])
k = 's07_l07'; linea(k, P_('cinta4', 'muere', ev=1.75), pausa=1.6, sub=('Treadmill #4', 'La cinta n.º 4'), sfx=[FX(k, 'drain', d(k), -9, -.1), FX(k, 'golpe_grave', d(k), -8, .72)])
k = 's07_l08'; linea(k, P_('cinta4', 'abierta'), ('three thousand four', P_('cinta4', 'repuestos')), ('An extra', P_('refuerzo')), sub=SUBS(k, ('three thousand four', 'Repairs, 2 months: −$3,480', 'Arreglos, 2 meses: −$3,480'), ('three thousand three', 'Evening help: −$3,350', 'Refuerzo de tarde: −$3,350')),
  hud=[REC(k, 'e4c_c3', '0228', 'staff', S('The ones who show up', 'Los que vienen'), 3, 'three thousand four', x=1520, y=120, s=.76, ancho=640), RL(k, 'e4c_c3', 'three thousand four', 'repair', S('Belts, motor, cables', 'Bandas, motor, cables'), -3480), RL(k, 'e4c_c3', 'three thousand three', 'staff', S('Evening help', 'Refuerzo de tarde'), -3350)],
  sfx=[FX(k, 'impresora', 'three thousand four', -12), FX(k, 'impresora', 'three thousand three', -12), FX(k, 'drain', d(k), -12)], pausa=.9)
k = 's07_l09'; linea(k, P_('levantadores', 'miran'), (seg(k, 'and quit') - .25, P_('levantadores', 'salen')), ('The ones you', P_('levantadores', 'piso')), sub=('Your lifters quit.', 'Tus levantadores se dan de baja.'), sw='and quit', pausa=1.0, sfx=[FX(k, 'puerta_campanita', 'The ones', -14, -.5), FX(k, 'golpe_grave', d(k), -13, .1)])
k = 's07_l10'; linea(k, P_('hal', 'calle'), ('Hal walks', P_('hal', 'entra')), ('With a cane', P_('hal', 'pies')), pausa=.6, sub=SUBS(k, (0, 'A Thursday', 'Un jueves'), ('at five', 'A Thursday, 5:40 p.m.', 'Un jueves, 17:40')), sfx=[FX(k, 'puerta_campanita', 'Hal walks', -14, -.3)], fondo_gan=[{'en': .2, 'dur': 'fin', 'gan': -5, 'rampa': 1.0}])
k = 's07_l11'; linea(k, P_('hal', 'espera'), ('He looks at', P_('reloj', de=[6, 4], a=1, quien='hal', hora='tarde')), ('He zips', P_('hal', 'cierre')), pausa=1.0, sub=SUBS(k, ('twenty-five', '25 minutes, waiting for a bike', '25 minutos esperando una bici'), ('He zips', ' ', ' ')),
  hud=[CO(k, 'twenty-five', (780, 330), -210, -110, 'clock', S('25 min', '25 min'), h=entre(k, 'twenty-five', 'He looks', .4))], sfx=[FX(k, 'tic_tac', 0, -13, hasta=2.6)], fondo_gan=[{'en': 0, 'dur': 'fin', 'gan': -5, 'rampa': .3}])
k = 's07_l12'; linea(k, P_('llegoTarde', 'cable'), ('All you see', P_('llegoTarde', 'puerta')), (d(k) + .75, P_('hal', 'afuera')), pausa=2.7, fondo_gan=[{'en': 0, 'dur': d(k) + 2.4, 'gan': -7, 'rampa': .3}], sfx=[FX(k, 'puerta_campanita', d(k), -10, .1), FX(k, 'golpe_grave', d(k), -14, .55)])
k = 's07_l13'; linea(k, P_('mural', 'ancho', mes=8, ev=ev(k, 'plus')), (3.0, P_('mural', 'cerca', mes=8, ev=-1)), ('Your first', P_('mostrador', 'plata')), sub=('January: +$16,358', 'Enero: +$16,358'), sw='sixteen', caja=[{'v': CAJ['Jan'], **at(k, 'sixteen', .1)}],
  sfx=[FX(k, 'ka_ching', 'thousand', -13, .3)], pausa=.6)
k = 's07_l14'; c1, c2, c3 = 'and the busiest', 'loses seven', 'That cash'; linea(k, P_('prepago', 'saca', ev=.9), (c1, P_('44', 'casi')), (c2, P_('prepago', 'queda', ev=ev(k, 'seven hundred', c2))), (c3, P_('vales')), pausa=.8,
  sub=SUBS(k, ('seven hundred', 'January without the prepaid: −$770', 'Enero sin los prepagos: −$770'), (c3, 'A year of workouts you still owe', 'Un año de clases que todavía debés')),
  hud=[REC(k, 'e4c_ene', '0131', 'calendar', S('January', 'Enero'), 3, c2, x=1600, y=40, s=.7, h=entre(k, c2, c3, .7), ancho=620), RL(k, 'e4c_ene', c2, 'up', S('The month', 'El mes'), GAN['Jan'], -.2), RL(k, 'e4c_ene', 'seven hundred', 'staff', S('36 prepaid years', '36 años prepagos'), -N.prepago_neto)],
  sfx=[FX(k, 'whoosh', c1, -12, -.75), FX(k, 'drain', 'seven hundred', -11, 1.2)])
k = 's07_l15'; linea(k, P_('dolar', 'anio', ev=1.6), ('It paid', P_('dolar', 'dolar', ev=ev(k, 'fifty-seven', 'It paid'))), sub=SUBS(k, (0, "January vs. eight months of losses", 'Enero contra ocho meses de pérdidas'), ('fifty-seven', '57¢ of every $1 you lost', '57¢ de cada $1 que perdiste')), sfx=[FX(k, 'drain', d(k), -11, -.2)], pausa=1.0)
# ---------------- SECCIÓN 8 · las llamadas
k = 's08_l00'; linea(k, P_('desague'), ('The line is', P_('vacio', 'barre')), ('The clock is', P_('reloj', de=[2, 10], a=2, hora='dia')), sub=('February: −$1,166', 'Febrero: −$1,166'), sw='eleven', caja=[{'v': CAJ['Feb'], **at(k, 'eleven', .1)}], pausa=.9, sfx=[FX(k, 'drain', 'sixty-six', -11, .4), FX(k, 'tic_tac', 'The clock', -13, .4, hasta=1.8)])
k = 's08_l01'; linea(k, P_('llamar', 'duda'), ('You print', P_('lista', 'marca')), (seg(k, 'You print') + 1.25, P_('llamar', 'llaman')), pausa=.7, sub=('March: you call the sleepers', 'Marzo: llamás a los dormidos'), sw='you do the', sfx=[FX(k, 'impresora', 'You print', -13, -.1)])
k = 's08_l02'; linea(k, P_('diez', 'pizarra'), ('Six empty', P_('diez', 'seis')), ('no music', P_('diez', 'nadie')), pausa=.7, sub=SUBS(k, ('ten in', '10 a.m. · the slow hour', '10 de la mañana · la hora lenta'), ('Six empty', '10 a.m. · 6 free treadmills', '10 de la mañana · 6 cintas libres')))
k = 's08_l03'; linea(k, P_('mostrador', 'chicle'), hud=[LAB('TESS', S('front desk', 'recepción'), 'staff')], pausa=1.0, sfx=[FX(k, 'pop', d(k), -10, .72)])
k = 's08_l04'; c = [0, 'Sixty', 'Fourteen', 'Twenty quit', "That's nine", 'gone']; linea(k, P_('llamar', 'encoge'), (c[1], P_('tablero', 'sesenta', ev=.5)), (c[2], P_('noAtiende')), (c[3], P_('tablero', 'bajas', ev=.15)), (c[4], P_('cuotas')), (c[5], P_('llamar', 'cortes', ev=.7)), pausa=.8,
  sub=SUBS(k, (c[1], '60 calls', '60 llamadas'), (c[2], '14 don’t pick up', '14 no atienden'), (c[3], '20 quit', '20 se dan de baja'), ('nine hundred', '20 × $49 = −$980 a month', '20 × $49 = −$980 por mes')),
  hud=[CO(k, 'nine hundred', (1180, 420), 220, -190, 'calendar', value=-980, unit=S('/month', '/mes'), h=entre(k, 'nine hundred', c[5], .4))], sfx=[FX(k, 'ding', c[2], -13, -.2), FX(k, 'pop', c[3], -12, .9), FX(k, 'drain', c[5], -12, -.9)])
k = 's08_l05'; linea(k, P_('despiertan', ev=.35), ('Tuesday', P_('vuelve', 'puerta')), ("He's four", P_('reloj', de=[9, 56], a=.4, quien='hal', hora='manana', clima='sol')), (d(k) + .75, P_('vuelve', 'saludo')), pausa=2.2, sub=SUBS(k, ('twenty-six', '26 come back', '26 vuelven'), ('Tuesday', 'Tuesday · 10 a.m.', 'Martes · 10 de la mañana'), ("four minutes", '9:56 · four minutes early', '9:56 · cuatro minutos antes')),
  sfx=[FX(k, 'pop', 'come back', -12, .5), FX(k, 'puerta_campanita', 'the first', -14, -.3), FX(k, 'tic_tac', d(k), -13, .05, hasta=1.2)])
k = 's08_l06'; c1, c2 = 'April', 'No banner'; linea(k, P_('mural', 'cerca', mes=10, ev=ev(k, 'two thousand')), (c1, P_('mural', 'ancho', mes=11, ev=ev(k, 'eleven', c1))), (c2, P_('normal', 'cartel', ev=.35, ev2=ev(k, 'no prepaid', c2) + .1)), ('Just two', P_('normal', 'normal')), pausa=.7,
  sub=SUBS(k, ('two thousand', 'March: +$2,165', 'Marzo: +$2,165'), ('eleven', 'April: +$1,199', 'Abril: +$1,199'), (c2, ' ', ' '), ('Just two', 'Two normal months that work', 'Dos meses normales que funcionan')), caja=[{'v': CAJ['Mar'], **at(k, 'two thousand', .1)}, {'v': CAJ['Apr'], **at(k, 'eleven', .1)}], sfx=[FX(k, 'ka_ching', c1, -13, -.7), FX(k, 'ka_ching', c2, -13, -.8), FX(k, 'whoosh', c2, -14, .35)])
k = 's08_l07'; linea(k, P_('diane', 'cuenta'), ('Diane owns', P_('diane', 'once')), pausa=.8, hud=[LAB('DIANE', S('owns 11 gyms', 'tiene 11 gimnasios'), 'business', y=300, h=round(d(k) - seg(k, 'Diane owns') + .4, 2), en=at(k, 'Diane owns', .1)['en'])], sfx=[FX(k, 'puerta_campanita', .02, -16), FX(k, 'pop', d(k), -12, .1)])
k = 's08_l08'; linea(k, P_('diane', 'cinta'), ('I buy members', P_('diane', 'socios')), ('Three hundred', P_('diane', 'precio')), ('counted on', P_('diane', 'contador')), pausa=.6, sub=SUBS(k, ('Three hundred', '$300 per member', '$300 por socio'), ('counted on', '$300 per member, on closing day', '$300 por socio, el día del cierre')), hud=[LAB('DIANE', S('the buyer', 'la compradora'), 'business', h=entre(k, .1, 'Three hundred', .5))], sfx=[FX(k, 'pop', 'counted', -12, -.5)])
k = 's08_l09'; c1, c2 = "That's ninety", 'and she takes'; linea(k, P_('fichas', '316'), (c1, P_('oferta', 'oferta', ev=ev(k, 'ninety-four', c1) + .35)), (c2, P_('bultos', ev=.45)), pausa=.6, sub=SUBS(k, ('three hundred', 'Your members: 316', 'Tus socios: 316'), ('ninety-four', '316 × $300 = $94,800', '316 × $300 = $94,800'), (c2, '+ she takes the lease and the loan', '+ se queda con el alquiler y el préstamo')), sfx=[FX(k, 'monedas', c2, -13, -.6), FX(k, 'whoosh', c2, -13, .4)])
k = 's08_l10'; c1, c2 = 'a hundred fourteen', 'Fourteen thousand seven hundred seventy-three more'; linea(k, P_('noche', 'cuentas', hora='manana'), (1.75, P_('oferta', 'suma', ev=ev(k, c1, 1.75) + .4)), (c2, P_('oferta', 'mas', ev=.5)), pausa=.7,
  sub=SUBS(k, (0, '$19,973 + $94,800', '$19,973 + $94,800'), (c1, '$19,973 + $94,800 = $114,773', '$19,973 + $94,800 = $114,773'), (c2, '+$14,773 vs. your savings', '+$14,773 contra tus ahorros')), sfx=[FX(k, 'ka_ching', c2, -12, -1.0), FX(k, 'ding', d(k), -13, .05)])
k = 's08_l11'; linea(k, P_('diane', 'condicion'), ('No more', P_('cuelga', ev=.5)), pausa=.8, hud=[LAB('DIANE', S('one condition', 'una condición'), 'business', h=entre(k, .1, 'No more', .5))], sfx=[FX(k, 'click_luz', d(k), -10, .1)])
k = 's08_l12'; linea(k, P_('diane', 'mira'), ('He used', P_('duenoViejo')), (d(k) + .55, P_('reloj', de=[10, 26], a=.3, hora='manana', clima='sol')), pausa=2.0, sfx=[FX(k, 'tic_tac', d(k), -9, .1, hasta=1.8)], fondo_gan=[{'en': .4, 'dur': 'fin', 'gan': -6, 'rampa': .4}])
k = 's08_l13'; c1, c2 = 'If one', 'her offer'; linea(k, P_('lista', 'lista'), (c1, P_('fichas', 'tercio', ev=ev(k, 'three quits', c1))), (c2, P_('oferta', 'baja', ev=ev(k, 'eighty', c2))), pausa=.7, sub=SUBS(k, ('a hundred', "148 sleepers you haven't called", '148 dormidos sin llamar'), (c1, 'If 1 in 3 quits: −49 members', 'Si se va 1 de cada 3: −49 socios'), ('eighty', 'Her offer: $80,100', 'Su oferta: $80,100')),
  sfx=[FX(k, 'pop', c1, -12, .9), FX(k, 'drain', d(k), -11, -.1)])
k = 's08_l14'; c1 = 'One year'; linea(k, P_('oferta', 'setenta', ev=ev(k, 'a hundred thousand') + .4, ev2=ev(k, 'seventy-three')), (c1, P_('noche', 'cuentas')), pausa=.9, sub=SUBS(k, ('a hundred', '$19,973 + $80,100 = $100,073', '$19,973 + $80,100 = $100,073'), ('seventy-three bucks', 'One year of your life: +$73', 'Un año de tu vida: +$73')), sfx=[FX(k, 'monedas', d(k), -9, .05)])
k = 's08_l15'; linea(k, P_('diane', 'noche'), pausa=2.0, sub=('One night.', 'Una noche.'), sw='one night', fondo_gan=[{'en': 0, 'dur': 'fin', 'gan': -6, 'rampa': .3}], sfx=[FX(k, 'click_luz', d(k), -12, .9)])
# ---------------- SECCIÓN 9 · el año
k = 's09_l00'; c1, c2 = 'A hundred sixty', 'Rent alone'
pl = N.pl; assert sum(pl.values()) == N.anual
gast = [('Rent', 'Rent', 'Alquiler', 'key'), ('Tess', 'Tess', 'Tess', 'staff'), ('Evening help (Jan–Feb)', 'Evening help', 'Refuerzo', 'staff'), ('Equipment loan', 'Equipment loan', 'Equipos', 'bank'), ('Utilities', 'Utilities', 'Servicios', 'power'), ('Insurance', 'Insurance', 'Seguro', 'business'), ('Software & card fees', 'Software & fees', 'Software y tarjetas', 'percent'), ('The new floor', 'The new floor', 'El piso nuevo', 'build'), ('Repairs', 'Repairs', 'Arreglos', 'repair'), ('Ads', 'Ads', 'Publicidad', 'ads'), ('Everything else', 'Everything else', 'Lo demás', 'supplies')]
ing = [('Monthly dues collected', 'Monthly dues', 'Cuotas', 'income'), ('Join fees', 'Join fees', 'Inscripciones', 'income'), ('Prepaid years', 'Prepaid years', 'Años prepagos', 'income')]
kk = 's09_l01'; t_r = seg(k, 'sixty-nine'); t_fin = d(k) + .9 + seg(kk, 'ten thousand') - .75; paso = (t_fin - t_r - .5) / 10   # los 10 gastos restantes se imprimen seguidos hasta el total
rl = lambda q, t: RL(k, 'e4c_pyl', 0, q[3], S(q[1], q[2]), pl[q[0]], round(t, 2))
linea(k, P_('munecas', 'baja'), (c1, P_('ventas', 'entra', ev=ev(k, 'sixty-eight', c1) + .5)), (c2, P_('ventas', 'alquiler', ev=ev(k, 'sixty-nine', c2))), pausa=.9, sub=SUBS(k, (c1, 'Year one, in: $168,894', 'Año uno, entró: $168,894'), ('sixty-nine', 'Rent alone: −$69,660', 'Solo el alquiler: −$69,660')),
  hud=[{'c': 'recibo', 'id': 'e4c_pyl', **at(k, c1, -.3), 'hasta': 'linea:s09_l02', 'icon': 'receipt', 'no': '0365', 'max': 9, 'width': 680, 'title': S('YEAR ONE', 'AÑO UNO'), 'states': [{'t': 0, 'mode': 'big', 'x': 1580, 'y': 30, 's': .78}]}] + [rl(q, seg(k, c1) + .1 + i * .3) for i, q in enumerate(ing)] + [rl(gast[0], t_r)] + [rl(q, t_r + .5 + (i + 1) * paso) for i, q in enumerate(gast[1:])],
  sfx=[FX(k, 'click_luz', 0, -12), FX(k, 'ka_ching', c2, -12, -.8), FX(k, 'impresora', d(k), -12, -.05)])
k = 's09_l01'; linea(k, P_('mural', 'todo', ev=ev(k, 'ten thousand')), sub=('Year one: −$10,212', 'Año uno: −$10,212'), sw='ten thousand', pausa=1.2, sfx=[FX(k, 'monedas', d(k), -10, .05), FX(k, 'golpe_grave', d(k), -11, .25)])
k = 's09_l02'; c1, c2 = 'Three hundred', 'The average'; linea(k, P_('fichas', '520'), (c1, P_('fichas', 'quedan', ev=.3)), (c2, P_('retencion', 'tres', ev=ev(k, 'two out', c2) - .3)), ('in a year', P_('retencion', 'cerca')), pausa=.9, sub=SUBS(k, (0, '520 signed up', '520 se anotaron'), (c1, '316 still here: 61%', '316 siguen: 61%'), ('two out', 'Average club: 66% stay', 'Club promedio: queda el 66%')),
  hud=[{**FU(k, 'in a year', 'Source: Health & Fitness Association', 'Fuente: Health & Fitness Association', h=1.5), 'mas': .15}], sfx=[FX(k, 'whoosh', c1, -13, -.3)])
k = 's09_l03'; c1, c2 = "That's minus", 'Tess makes'; linea(k, P_('noche', 'horas', b=1), (c1, P_('hora', 'tu', ev=ev(k, 'three fifty', c1))), (c2, P_('hora', 'tess', ev=ev(k, 'seventeen', c2))), pausa=.8, sub=SUBS(k, ('two thousand', '2,860 hours', '2.860 horas'), ('three fifty', 'You: −$3.57 an hour', 'Vos: −$3.57 por hora'), ('seventeen', 'Tess: $17.95 an hour', 'Tess: $17.95 por hora')), sfx=[FX(k, 'tic_tac', 0, -14, hasta=2.4), FX(k, 'pop', d(k), -12, .45)])
k = 's09_l04'; c1, c2 = 'mostly to', 'You paid'; linea(k, P_('sillon', 'vacio'), (c1, P_('sillon', 'gancho')), (c2, P_('noche', 'duerme')), pausa=1.4, sub=SUBS(k, ('five hundred', 'Hal paid $588 to not be here', 'Hal pagó $588 para no venir'), (c2, ' ', ' '), ('ten thousand', 'You paid $10,212 to never leave', 'Vos pagaste $10,212 para no irte nunca')))
# ---------------- SECCIÓN 10 · cierre
k = 's10_l00'; linea(k, P_('lenta', 'general'), ('Hal is on', P_('lenta', 'cerca')), ("like he's got", P_('lenta', 'pasajeros')), pausa=1.1, sub=SUBS(k, (0, '10 a.m. · the slow hour', '10 de la mañana · la hora lenta'), ('one and a half', '1.5 miles an hour', '2,4 km por hora')))
k = 's10_l01'; linea(k, P_('fila4', 'papeles'), ('a phone', P_('fila4', 'telefono')), pausa=.7, sub=('148 names', '148 nombres'), sw='a hundred forty', sfx=[FX(k, 'tic_tac', d(k), -12, .05, hasta=.8)])
k = 's10_l02'; linea(k, P_('decision', 'mano'), pausa=1.5, sfx=[FX(k, 'tic_tac', d(k), -10, .05, hasta=.75)], fondo_gan=[{'en': 1, 'mas': .85, 'dur': .5, 'gan': -30, 'rampa': .06}])
k = 's10_l03'; c1, c2, c3 = 'One: you', 'Two: you', 'Put your'; linea(k, P_('opcion', 'uno'), (c2, P_('opcion', 'dos')), (c3, P_('decision', 'final')), pausa=2.0, sub=SUBS(k, (c1, '1 · Sell, let them sleep', '1 · Vender y dejarlos dormir'), (c2, '2 · Keep it, keep calling', '2 · Quedártelo y seguir llamando'))[:2] + SUBS(k, (c3, ' ', ' ')),
  hud=[LAB(S('OPTION 1', 'OPCIÓN 1'), S('sell', 'vender'), 'check', y=250, h=entre(k, c1, c2, .5), en=at(k, c1)['en']), LAB(S('OPTION 2', 'OPCIÓN 2'), S('keep it', 'quedártelo'), 'phone', y=250, h=entre(k, c2, c3, .5), en=at(k, c2)['en']),
       {'c': 'pregunta', **at(k, c3, -.1), 'hasta': d(k) - seg(k, c3) + 1.6, 'amount': N.oferta, 'icon': 'question', 'q': S('Would you sell?', '¿Lo venderías?'), 'options': [{'icon': 'check', 'color': '#2FAE74'}, {'icon': 'phone', 'color': '#E4513F'}]}],
  sfx=[FX(k, 'pop', c1, -12, -.1), FX(k, 'pop', c2, -12, -.1), FX(k, 'ding', d(k), -12, .1)])
k = 's10_l04'; linea(k, P_('mama', 'chau'), (seg(k, 'She used') - .35, P_('mama', 'form', ev=.7)), ('She took', P_('mama', 'caramelo')), pausa=.9, sub=('MOM · CANCELED', 'MAMÁ · SE DIO DE BAJA'), sw='canceled', sfx=[FX(k, 'ding', .02, -14), FX(k, 'sello', 'She took', -10, -.35), FX(k, 'pop', d(k), -12, .1)])
k = 's10_l05'; c1, c2 = 'where everybody', 'and one small'; linea(k, P_('cafe', 'grua'), (c1, P_('cafe', 'mesas')), (c2, P_('cafe', 'taza')), (d(k) + .15, P_('cafe', 'final', ev=.8)), pausa=2.6, sub=SUBS(k, ('you open', 'Next: a coffee shop', 'Próximo: una cafetería'), (c2, 'One small latte = 4 hours', 'Un café con leche chico = 4 horas')), sfx=[FX(k, 'click_luz', d(k), -8, .95), FX(k, 'stinger_nivel', d(k), -9, 1.2)])

tar = lambda n, icon, en, es, toma, dur=2.4: {'dur': dur, **toma, 'hud': [{'c': 'nivel', 'n': n, 'icon': icon, 'sub': S(en, es), 'of': 7}], 'sfx': [{'s': 'whoosh'}, {'s': 'stinger_nivel', 'mas': .1}]}
antes = lambda q: {'toma': q['k'], 'p': q['p']}
SEC = {
 '7': {'musica': 'tema_tension', 'musica_gan': -3, 'antes': {'dur': 2.6, **antes(P_('fila', 'llega', ev=1.6)), 'sfx': [{'s': 'golpe_grave', 'mas': 1.65, 'gan': -10}]}},
 '8': {'musica': 'tema_invierno', 'musica_gan': -3, 'antes': tar(7, 'phone', 'MARCH', 'MARZO', antes(P_('vacio', 'cerca')))},
 '9': {'musica': 'tema_cierre', 'musica_gan': -3, 'antes': {'dur': 2.4, **antes(P_('munecas', 'techo')), 'sfx': [{'s': 'whoosh', 'mas': .1, 'gan': -10}]}},
 '10': {},
}

# ---------- controles
falta = set(LIN) ^ set(L)
if falta: raise SystemExit(f'líneas sin plan o de más: {sorted(falta)}')
hay = set(re.findall(r'^  async (\w+)\(M', open(f'{AQ}/escenas/ep04_n3.js').read(), re.M)); n = 0
for s in SEC.values():
    if 'antes' in s: n += 1; assert s['antes']['toma'] in hay, s['antes']['toma']
for k, v in L.items():
    ens = [t['en'] for t in v['toma']]; n += len(ens); assert ens == sorted(set(ens)), (k, ens); fin = LIN[k]['dur'] + v.get('pausa', .42); c = [e * LIN[k]['dur'] for e in ens] + [fin]
    for t, a, b in zip(v['toma'], c, c[1:]):
        assert t['k'] in hay, (k, t['k'])
        if not 1.2 <= b - a <= 5: print(f"AVISO {k}: {t['k']} {t['p'].get('v', '')} dura {b - a:.1f} s")
    for e in v.get('hud', []):
        if isinstance(e.get('hasta'), (int, float)) and e['hasta'] < .9: print(f"AVISO {k}: {e['c']} dura {e['hasta']} s")
json.dump({'opciones': {'cerrar_en_corte': True, 'caja_fuera_al_final': True, 'maestro': {'lufs': -14, 'tp': -2}}, 'secciones': SEC, 'lineas': L}, open(f'{AQ}/guiones/ep04_plan_n3.json', 'w'), ensure_ascii=False, indent=1)
seg_tot = sum(r['dur'] + L[k].get('pausa', .42) for k, r in LIN.items()) + sum(s['antes']['dur'] for s in SEC.values() if 'antes' in s) + 2.7
print('ep04_plan_n3.json:', len(L), 'líneas,', n, 'tomas,', round(seg_tot / 60, 2), 'min')
