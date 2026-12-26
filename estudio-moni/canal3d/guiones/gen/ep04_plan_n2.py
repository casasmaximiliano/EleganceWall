# genera guiones/ep04_plan_n2.json (EP04 gimnasio · secciones 4-6). Cifras: guiones/ep04_numeros.py (se importa y se compara).
# 4 · HIDDEN COST #1 las tarjetas · 5 · HIDDEN COST #2 el piso y la dentista · 6 · LEVEL 5 la lista de diciembre. Tomas: escenas/ep04_n2.js (e4b_*).
# Caja: mayo 26,276 (n1) → junio 22,747 → julio 19,476 → agosto 16,707 → septiembre 6,191 → octubre 5,040 → noviembre 3,808 → diciembre 1,417.
# Ocultos: #1 = 'alert' (rebotan las 17 tarjetas); #2 = 'build' (el martillo de hud_iconos) (la barra cae y salta el consultorio).
# Tiempos: seg(línea, palabra) reparte el texto entre las pausas REALES del .wav; si cambian los cortes de voz, alcanza con volver a correr este archivo.
import json, os, sys
AQ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path[:0] = [f'{AQ}/guiones', os.path.dirname(os.path.abspath(__file__))]
import ep04_numeros as N
from hora_pausas import reloj
LIN = {f"s{r['sec']:02d}_l{r['n']:02d}": r for r in json.load(open(f'{AQ}/voz/ep04/lineas.json')) if 4 <= r['sec'] <= 6}
CAJ = {m: x['caja'] for m, x in N.res.items()}; GAN = N.ganancia
assert [CAJ[m] for m in N.meses[:8]] == [26276, 22747, 19476, 16707, 6191, 5040, 3808, 1417], CAJ
assert [GAN[m] for m in N.meses[1:8]] == [-3529, -3271, -2769, -10516, -1151, -1232, -2391], GAN
assert (N.res['Jun']['M'], N.res['Jun']['rechazadas'], N.rechazadas_total, N.cuotas_perdidas, N.rechazos_total) == (192, 17, 266, 133, 6517)
assert (N.zona_pies, N.baldosa, N.baldosas, N.base_instal, N.piso_nuevo) == (400, 15.17, 6068, 3000, 9068)
assert (N.dormidos_dic, N.res['Dec']['total'], N.dormidos_pct, N.hal_pagos, N.hal_visitas, N.hal_total, N.hal_por_visita, N.bandera, N.alquiler_mes) == (139, 247, 56, 8, 2, 392, 196, 800, 5805)

seg = reloj(LIN, f'{AQ}/voz/ep04')   # segundo de la línea k en que empieza la palabra w
def at(k, w, mas=0.0): return {'en': round((w if isinstance(w, (int, float)) else seg(k, w)) / LIN[k]['dur'], 4), 'mas': round(mas, 3)}
S = lambda en, es: {'en': en, 'es': es}
W = lambda *ps, mas=0.0: ('@', ps, mas)      # momentos de la toma (p.ev): se calculan contra el corte en que empieza
def P_(k, **p): return {'k': k, 'p': p} if p else {'k': k}
def T(k, *c):                                # tomas de una línea: la primera arranca con la línea; las otras con (palabra | segundo, toma)
    out = []
    for x in c:
        q, ini, en = (x, -.12, 0) if isinstance(x, dict) else (x[1], None, None)
        if ini is None: ini = max(.01, seg(k, x[0]) - .1) if isinstance(x[0], str) else x[0]; en = round(ini / LIN[k]['dur'], 4)
        q = json.loads(json.dumps(q)); e = q.get('p', {}).get('ev')
        if e and e[0] == '@': q['p']['ev'] = [round(max(.02, (seg(k, w) if isinstance(w, str) else w) + e[2] - ini), 2) for w in e[1]]
        out.append({**q, 'en': en})
    return out
def dura(k, a, b, m=.2): f = lambda w: seg(k, w) if isinstance(w, str) else w; return round(f(b) - f(a) - m, 2)   # duración de un gráfico entre dos palabras
def CO(k, w, xy, dx, dy, icon, text=None, h='fin', mas=.05, **a): return {'c': 'callout', **at(k, w, mas), 'hasta': h, 'at': {'x': xy[0], 'y': xy[1]}, 'dx': dx, 'dy': dy, 'icon': icon, **({'text': text} if text else {}), **a}
def FX(k, s, w=None, gan=-9, mas=0.0, **a): return {'s': s, **(at(k, w, mas) if w is not None else {'en': 0, 'mas': mas}), 'gan': gan, **a}
def LAB(n, sub, icon, h='fin', y=690, x=90): return {'c': 'etiqueta', 'mode': 'lower', 'name': n, 'sub': sub, 'icon': icon, 'at': {'x': x, 'y': y}, 'en': .03, 'hasta': h}
def SUBS(k, *ps): return [{'en': en, 'es': es, 'desde': round(max(0, seg(k, w) - .05) / LIN[k]['dur'], 4) if w else 0} for w, en, es in ps]   # subtítulo por partes: cada monto entra al decirlo
def REC(k, i, no, icon, titulo, n, w=None, x=1500, y=130, s=.8, h='fin', ancho=560, mas=-.3): return {'c': 'recibo', 'id': i, **(at(k, w, mas) if w is not None else {'en': 0}), 'hasta': h, 'icon': icon, 'no': no, 'max': n, 'width': ancho, 'title': titulo, 'states': [{'t': 0, 'mode': 'big', 'x': x, 'y': y, 's': s}]}
def RL(k, i, w, icon, label, amount, mas=.05): return {'c': 'recibo_linea', 'id': i, 'icon': icon, 'label': label, 'amount': amount, **at(k, w, mas)}
def OCU(*rev, **a): return {'c': 'ocultos', 'en': 0, 'hasta': 'fin', 'ts': [0, 0, 0], 'y': 60, 'revela': list(rev), **a}
def FU(en, es, **a): return {'c': 'fuentes', 'en': .05, 'hasta': 'fin', 'bottom': 170, 'text': S(en, es), **a}
def CJ(k, m, w=None, mas=.05): return {'v': CAJ[m], **(at(k, w, mas) if w else {'en': 0})}
nivel = lambda n, icon, en, es, toma, p: {'dur': 2.4, 'toma': toma, 'p': p, 'hud': [{'c': 'nivel', 'n': n, 'icon': icon, 'sub': S(en, es), 'of': 7}], 'sfx': [{'s': 'whoosh'}, {'s': 'stinger_nivel', 'mas': .1}]}
sec = {
 '4': {'musica': 'tema_tension', 'musica_gan': -4, 'antes': nivel(3, 'alert', 'HIDDEN COST #1', 'COSTO OCULTO #1', 'e4b_rebote', {'v': 'piso'})},
 '5': {'musica': 'tema_construccion', 'musica_gan': -4, 'antes': nivel(4, 'build', 'HIDDEN COST #2', 'COSTO OCULTO #2', 'e4b_corte', {'v': 'losa', 'ev': [.5]})},
 '6': {'musica': 'tema_invierno', 'musica_gan': -4, 'antes': nivel(5, 'snow', 'DECEMBER', 'DICIEMBRE', 'e4b_reloj', {'v': 'ancho'})},
}
L = {}
def linea(k, *tomas, sub=None, sw=None,   # sw: el subtítulo entra con esa palabra (no adelanta el monto)
          hud=(), sfx=(), caja=(), **a):
    L[k] = {'toma': T(k, *tomas), **({'sub': sub} if isinstance(sub, list) else {'sub': S(*sub), **({'sub_en': at(k, sw)['en']} if sw else {})} if sub else {}), **({'hud': list(hud)} if hud else {}), **({'caja': list(caja)} if caja else {}), **({'sfx': list(sfx)} if sfx else {}), **a}

# ---------------- SECCIÓN 4 · las tarjetas que dicen que no
k = 's04_l00'; linea(k, P_('e4b_boton', v='tu'), (2.33, P_('e4b_boton', v='aprieta', ev=W('one button', mas=.12))), (3.6, P_('e4b_vuelo')),
  sub=SUBS(k, (None, 'June 1. Billing day.', '1 de junio. Día de cobro.'), ('You press', 'You press one button…', 'Apretás un botón…'), ('a hundred', '192 cards get charged', 'Se cobran 192 tarjetas')), caja=[CJ(k, 'May')],
  sfx=[FX(k, 'ding', 'Billing', -15, -.25), FX(k, 'click_luz', 'one button', -8, .1), FX(k, 'whoosh', 'and a hundred', -14)])
k = 's04_l01'; linea(k, P_('e4b_rebote', v='lector'), sw='Seventeen', sub=('17 of them say no', '17 dicen que no'), pausa=1.65,
  hud=[OCU({'n': 1, 'icon': 'alert', 'linea': k, **at(k, 'no', .2)}, hasta=3.15)], sfx=[FX(k, 'stinger_costo', 1.68, -4)] + [FX(k, 'pop', 1.7 + i * .17, -15) for i in range(6)])
k = 's04_l02'; linea(k, P_('e4b_tres', ev=W('Expired', 'Replaced', 'Empty', mas=.08)), ('Billing companies', P_('e4b_porcentaje', ev=W('seven', 'twelve', mas=.05))),
  sub=SUBS(k, (None, 'Expired. Replaced. Empty.', 'Vencida. Cambiada. Vacía.'), ('Billing', 'Gym dues that fail every month…', 'Cuotas que fallan cada mes…'), ('seven', '7–12% of gym dues fail, every month', '7–12% de las cuotas falla, todos los meses')),
  hud=[{**FU('Source: ABC Fitness', 'Fuente: ABC Fitness'), **at(k, 'percent')}], sfx=[FX(k, 'sello', w, -12, .05) for w in ('Expired', 'Replaced', 'Empty')] + [FX(k, 'pop', 'percent', -13)])
k = 's04_l03'; linea(k, P_('e4b_yoga', v='ancho'), ('They just', P_('e4b_yoga', v='cerca')), sub=("Nobody quit. They just stopped paying.", 'Nadie se fue. Solo dejaron de pagar.'), sfx=[FX(k, 'pop', 'They just', -13, -.2)])
k = 's04_l04'; linea(k, P_('e4b_cobrador', v='deposito'), ("You're the", P_('e4b_cobrador', v='puerta')), sub=('Your second job: polite debt collector', 'Tu segundo trabajo: cobradora con modales'), sfx=[FX(k, 'puerta_campanita', "You're the", -15, -.25)], pausa=.6)
k = 's04_l05'; linea(k, P_('e4b_lista14', ev=W('list', mas=.1)), (1.62, P_('e4b_mama')), sub=('#14 on the list: Mom', '#14 de la lista: mamá'), sfx=[FX(k, 'tic_tac', None, -16, hasta=.9), FX(k, 'golpe_grave', 2.0, -10)], pausa=1.35)
k = 's04_l06'; linea(k, P_('e4b_mitad', v='vuelven', ev=W('half')), ('A quarter', P_('e4b_mitad', v='evapora', ev=W('quarter', mas=.3))), ('New card', P_('e4b_adios')),
  sub=SUBS(k, (None, 'About half fix it', 'La mitad lo arregla'), ('A quarter', 'A quarter just evaporate', 'Un cuarto se evapora'), ('New card', 'No goodbye', 'Sin despedirse')), sfx=[FX(k, 'ding', 'fix it', -14), FX(k, 'whoosh', 'evaporate', -14, .5), FX(k, 'puerta_campanita', 'no goodbye', -15, .75)])
k = 's04_l07'; linea(k, P_('e4b_trampa', ev=W('trap', mas=.28)), ('To fix', P_('e4b_chat', v='escribe', ev=W('fix the', 'to the person'))), ('And sometimes', P_('e4b_chat', v='puntos')), ('wait', P_('e4b_chat', v='respuesta', ev=W('wait', 'I still'))), (8.55, P_('e4b_kyle', v='no')),
  sub=SUBS(k, (None, "Here's the trap", 'Acá está la trampa'), ('To fix', 'To fix the card, you have to write', 'Para arreglarla, tenés que escribir'), ('And sometimes', 'And sometimes they write back…', 'Y a veces contestan…'), ('wait', '“Wait, I still have a membership?”', '“Pará, ¿sigo siendo socia?”')),
  sfx=[FX(k, 'golpe_grave', 'trap', -9, .3), FX(k, 'ding', 'wait', -12, -.12), FX(k, 'golpe_grave', 8.45, -10)], pausa=1.8)
k = 's04_l08'; linea(k, P_('e4b_lluvia'), ('A hundred thirty', P_('e4b_nunca', ev=W('A hundred thirty'))), ('Six thousand', P_('e4b_red')), ('from people', P_('e4b_orgulloso')),
  sub=SUBS(k, (None, 'In this story, over the year…', 'En esta historia, en el año…'), ('two hundred', '266 charges bounce', 'Rebotan 266 cobros'), ('A hundred thirty', '133 never get paid', '133 no se pagan nunca'), ('Six thousand', '133 × $49 = −$6,517', '133 × $49 = −$6,517'), ('from people', "They still think they're members", 'Todavía se creen socios')),
  hud=[CO(k, 'two hundred', (1250, 780), 130, -300, 'x', '266', h=dura(k, 'two hundred', 'A hundred thirty'), unit=S('declined', 'rechazados')), CO(k, 'Six thousand', (1330, 420), 190, 270, 'cash', value=-6517, h=dura(k, 'Six thousand', 'from people'))],
  sfx=[FX(k, 'drain', 'dollars', -13, .3), FX(k, 'pop', 'from people', -14, -.2)])
k = 's04_l09'; linea(k, P_('e4b_tres_meses', v='suben', ev=W('June', 'July', 'August')), ('But a little', P_('e4b_tres_meses', v='baja')), ('At a gym', P_('e4b_cardio')), caja=[CJ(k, 'Jun', 'June'), CJ(k, 'Jul', 'July'), CJ(k, 'Aug', 'August', .1)],
  sub=SUBS(k, (None, 'June, July, August: all red', 'Junio, julio, agosto: todo en rojo'), ('But a little', 'A little less red each time', 'Cada vez un poco menos rojo'), ('At a gym', 'That counts as cardio', 'Eso cuenta como cardio')), sfx=[FX(k, 'golpe_grave', 'all red', -11), FX(k, 'tic_tac', 'At a gym', -16, hasta=1.4)], pausa=.8)

# ---------------- SECCIÓN 5 · el piso y la dentista
k = 's05_l00'; linea(k, P_('e4b_levantadores', v='entra'), ('They come', P_('e4b_levantadores', v='dias')), (3.62, P_('e4b_levantadores', v='pagan')), ('And they', P_('e4b_cae', ev=W('things', mas=.22))),
  sub=SUBS(k, (None, 'September: the lifters find you', 'Septiembre: te encuentran los levantadores'), ('They come', 'Every day. Never miss a payment.', 'Todos los días. Nunca deben una cuota.'), ('And they', 'And they drop things', 'Y se les caen cosas')),
  sfx=[FX(k, 'puerta_campanita', None, -14), FX(k, 'ding', 'payment', -14), FX(k, 'golpe_grave', 6.2, -5)], pausa=1.0)
k = 's05_l01'; linea(k, P_('e4b_corte', v='pared', ev=[.02]), (1.72, P_('e4b_consultorio', v='salta', ev=[.18])), sub=('Next door: Dr. Brandt, dentist', 'Al lado: la Dra. Brandt, dentista'), pausa=1.6,
  hud=[OCU({'n': 1, 't': 0, 'icon': 'alert'}, {'n': 2, 'icon': 'build', 'linea': k, **at(k, 1.9)}, **at(k, 1.6), hasta=1.75, y=50)], sfx=[FX(k, 'golpe_grave', 1.9, -5), FX(k, 'stinger_costo', 1.95, -5), FX(k, 'monedas', 1.95, -13)])
k = 's05_l02'; linea(k, P_('e4b_vecina', v='dos'), ('my patient', P_('e4b_consultorio', v='dolor', ev=[.55])), hud=[LAB('DR. BRANDT', S('next door', 'la vecina'), 'heart', h=2.3)], sub=[{**S('“My patient thinks I did something.”', '“Mi paciente cree que fui yo.”'), 'desde': round(seg(k, 'my patient') / LIN[k]['dur'], 4)}], pausa=.6)
k = 's05_l03'; linea(k, P_('e4b_huevos', ev=W('wall.', mas=.1)), ("It isn't", P_('e4b_corte', v='losa', ev=W("It's the slab", mas=-.32))), ('The hit', P_('e4b_corte', v='onda', ev=W('goes down', mas=-.32))), ('and comes', P_('e4b_corte', v='sillon', ev=W('through her', mas=-1.0))),
  sub=SUBS(k, (None, 'You offer to soundproof the wall', 'Ofrecés aislar la pared'), ("It isn't", "It isn't the wall. It's the slab.", 'No es la pared. Es la losa.'), ('The hit', 'Down, through the concrete…', 'Baja, viaja por el hormigón…'), ('and comes', '…and up through her chair', '…y sube por su sillón')),
  sfx=[FX(k, 'golpe_grave', 'slab', -10, .35), FX(k, 'golpe_grave', 'goes down', -9, .35), FX(k, 'monedas', 7.62, -14)], pausa=.7)
k = 's05_l04'; linea(k, P_('e4b_contrato', v='lupa'), ('Fix it', P_('e4b_contrato', v='renglon')), sub=SUBS(k, (None, 'One sentence about noise', 'Una sola línea sobre el ruido'), ('Fix it', 'Fix it, or leave', 'Arreglalo o andate')), sfx=[FX(k, 'sello', 3.95, -10)], pausa=.6)
k = 's05_l05'; linea(k, P_('e4b_baldosa', v='regla', ev=W('two and')), ('six thousand', P_('e4b_baldosa', v='pila')), ('The layer', P_('e4b_baldosa', v='capas')), ('Nine thousand', P_('e4b_baldosa', v='billetes')), sub=SUBS(k, (None, 'Drop tiles, 2.5 inches thick', 'Baldosas de goma de 6 cm'), ('six thousand', '400 sq ft × $15.17 = −$6,068', '37 m² (400 ft² × $15.17) = −$6,068'), ('The layer', 'The layer underneath + the crew', 'La capa de abajo + los obreros'), ('three thousand', 'Layer + crew: −$3,000', 'Capa + obreros: −$3,000'), ('Nine thousand', 'Total: −$9,068', 'Total: −$9,068')),
  hud=[REC(k, 'e4b_piso', '0912', 'build', S('New floor', 'Piso nuevo'), 2, 'six thousand', y=180), RL(k, 'e4b_piso', 'six thousand', 'cart', S('Drop tiles', 'Baldosas'), -6068), RL(k, 'e4b_piso', 'three thousand', 'staff', S('Layer + crew', 'Capa + obreros'), -3000)],
  sfx=[FX(k, 'pop', 'two and', -13), FX(k, 'impresora', 3.8, -14, hasta=.5), FX(k, 'impresora', 6.65, -14, hasta=.5), FX(k, 'drain', 8.75, -12)], pausa=.7)
k = 's05_l06'; linea(k, P_('e4b_piso_piso', ev=W('for your', mas=.1)), sub=('A floor for your floor', 'Un piso para tu piso'), sfx=[FX(k, 'sello', 1.5, -11)], pausa=.9)
k = 's05_l07'; linea(k, P_('e4b_corte', v='nuevo_ancho'), ('One lifter', P_('e4b_corte', v='nuevo_barra', ev=[9])), ('and Doctor', P_('e4b_consultorio', v='cara', ev=[9])), (4.4, P_('e4b_corte', v='nuevo', ev=[.45])), (5.95, P_('e4b_consultorio', v='quieto')),
  sub=SUBS(k, (None, 'Then comes the test', 'Llega la prueba'), ('One lifter', 'One lifter…', 'Un levantador…'), ('four hundred', 'One lifter. 400 pounds.', 'Un levantador. 180 kilos.'), ('and Doctor', 'And Dr. Brandt in her own chair', 'Y la Dra. Brandt en su propio sillón')),
  sfx=[FX(k, 'tic_tac', 'and Doctor', -16, hasta=1.5), FX(k, 'golpe_grave', 5.15, -8)], fondo_gan=[{'en': 1, 'mas': 1.3, 'dur': 1.6, 'gan': -14, 'rampa': .15}], pausa=3.1)
k = 's05_l08'; linea(k, P_('e4b_consultorio', v='cara', ev=W('I say')), ("It's the first", P_('e4b_consultorio', v='fiesta')), sub=SUBS(k, (None, '“I didn’t feel a thing.”', '“No sentí nada.”'), ('I say', '“I say that all day.”', '“Lo digo todo el día.”'), ("It's the first", '“First time it’s been true.”', '“Es la primera vez que es verdad.”')), sfx=[FX(k, 'ding', 5.0, -11)], pausa=.7)
k = 's05_l09'; linea(k, P_('e4b_frasco', v='tu', de=CAJ['Aug'], a=CAJ['Sep'], ev=W('minus')), ('You have', P_('e4b_frasco', v='cerca', de=CAJ['Aug'], a=CAJ['Sep'], ev=[-9])), caja=[CJ(k, 'Sep', 'minus', .1)],
  sub=SUBS(k, ('minus', 'September: −$10,516', 'Septiembre: −$10,516'), ('six thousand', 'Left in the bank: $6,191', 'Quedan en el banco: $6,191')), sfx=[FX(k, 'drain', 3.2, -12)])
k = 's05_l10'; linea(k, P_('e4b_otono', v='oct'), ('November', P_('e4b_otono', v='nov')), (4.05, P_('e4b_luces', v='apaga', ev=W('turning'))), ('Which is', P_('e4b_luces', v='oscuro')), caja=[CJ(k, 'Oct', 'eleven', .05), CJ(k, 'Nov', 'twelve', .05)],
  sub=SUBS(k, ('eleven', 'October: −$1,151', 'Octubre: −$1,151'), ('November', 'October: −$1,151 · November…', 'Octubre: −$1,151 · Noviembre…'), ('twelve', 'November: −$1,232', 'Noviembre: −$1,232'), ('You start', 'You start turning off lights', 'Empezás a apagar luces'), ('Which is', 'Which is often', 'O sea, seguido')),
  sfx=[FX(k, 'click_luz', 'turning', -13, i * .26) for i in range(6)], pausa=1.0)

# ---------------- SECCIÓN 6 · la lista
k = 's06_l00'; linea(k, P_('e4b_diciembre'), ('and the clock', P_('e4b_reloj', v='cerca')), sub=SUBS(k, (None, 'December. Dark at 4:30.', 'Diciembre. Oscuro a las 4:30.'), ('and the clock', 'The clock is the loudest thing again', 'El reloj vuelve a ser lo que más se oye')), sfx=[FX(k, 'whoosh', None, -17), FX(k, 'tic_tac', 'and the clock', -13, hasta=3.2)], pausa=.8)
k = 's06_l01'; linea(k, P_('e4b_lista', v='imprime'), ('Everyone', P_('e4b_lista', v='cae')), sub=SUBS(k, (None, "The report you've been avoiding", 'El informe que venías evitando'), ('Everyone', 'No scan in 30 days', '30 días sin venir')), sfx=[FX(k, 'impresora', 1.7, -14, hasta=.7), FX(k, 'impresora', 4.3, -13, hasta=.8)], pausa=.7)
k = 's06_l02'; linea(k, P_('e4b_dormidos', v='aparecen', ev=W("that's")), ('out of', P_('e4b_dormidos', v='filas')), ('Fifty-six', P_('e4b_hal001', v='lejos')), sub=SUBS(k, ('a hundred', '139 members asleep', '139 socios dormidos'), ('two hundred', '139 of 247 members', '139 de 247 socios'), ('Fifty-six', '56% are asleep', 'El 56% está dormido')),
  hud=[CO(k, 'Fifty-six', (960, 330), 330, -60, 'alert', '56%', unit=S('asleep', 'dormidos'))], sfx=[FX(k, 'golpe_grave', 5.95, -12)], pausa=.8)
k = 's06_l03'; linea(k, P_('e4b_dormidos', v='cintas'), ("They don't break", P_('e4b_dormidos', v='pesas')), ('They have', P_('e4b_dormidos', v='musica')), sub=SUBS(k, (None, 'Your best customers', 'Tus mejores clientes'), ("They don't sweat", "They don't sweat", 'No transpiran'), ("They don't break", "They don't break anything", 'No rompen nada'), ('They have', 'Zero complaints about the music', 'Cero quejas por la música')), pausa=.7)
k = 's06_l04'; linea(k, P_('e4b_hal001', v='dedo'), ('Last visit', P_('e4b_cinta4')), ('Eight payments', P_('e4b_ocho', ev=W('Eight', 'two visits'))), sub=SUBS(k, ('member zero', 'Member 001: Hal', 'Socio 001: Hal'), ('Last visit', 'Last visit: May', 'Última visita: mayo'), ('Eight', '8 payments', '8 pagos'), ('two visits', '8 payments, 2 visits', '8 pagos, 2 visitas')),
  sfx=[FX(k, 'pop', 1.42, -13), FX(k, 'golpe_grave', 'May', -13, .4)], pausa=.6)
k = 's06_l05'; linea(k, P_('e4b_joya', ev=W('A hundred', mas=.05)), ('You know', P_('e4b_llamada', v='conoces')), ('That was', P_('e4b_febrero')), sub=SUBS(k, (None, '8 × $49 ÷ 2 = $196 a workout', '8 × $49 ÷ 2 = $196 por visita'), ('You know', 'You know the type', 'Conocés el tipo'), ('That was', 'That was you, in February', 'Eras vos, en febrero')), sfx=[FX(k, 'ding', 2.2, -13)], pausa=.8)
k = 's06_l06'; linea(k, P_('e4b_kyle', v='grito'), (1.72, P_('e4b_llamada', v='llama')), sub=SUBS(k, (None, 'You break rule #1', 'Rompés la regla n.º 1'), ('You call', 'You call him', 'Lo llamás')), sfx=[FX(k, 'ding', 2.5, -14), FX(k, 'ding', 2.9, -15)], pausa=1.2)
k = 's06_l07'; linea(k, P_('e4b_hal', v='general'), ('Figured', P_('e4b_hal', v='cara')), ('and then', P_('e4b_hal', v='llavero', ev=W('no excuse', mas=.3))), hud=[LAB('HAL', S('member 001', 'socio 001'), 'key', h=2.7)],
  sub=[{**S('“If I quit, you’d close…”', '“Si me iba, cerrabas…”'), 'desde': round(seg(k, 'if I quit') / LIN[k]['dur'], 4)}, {**S('“…and I’d have no excuse.”', '“…y me quedaba sin excusa.”'), 'desde': round(seg(k, 'and then') / LIN[k]['dur'], 4)}], sfx=[FX(k, 'click_luz', None, -14, -.1)], pausa=1.2)
k = 's06_l08'; linea(k, P_('e4b_llamada', v='devuelve'), ('He sounds', P_('e4b_hal', v='ofendido')), sub=SUBS(k, (None, 'You offer to refund every dollar', 'Le ofrecés devolverle todo'), ('He sounds', 'He sounds insulted', 'Suena ofendido')), pausa=.75)
k = 's06_l09'; linea(k, P_('e4b_hal', v='enero', ev=W('January')), ("You'll see", P_('e4b_hal', v='zapatillas')), (4.15, P_('e4b_llamada', v='cuelga')), sub=[{**S('“Leave it.”', '“Dejalo así.”'), 'desde': 0}, {**S('“January.”', '“Enero.”'), 'desde': round(seg(k, 'January') / LIN[k]['dur'], 4)}, {**S('“You’ll see me in January.”', '“En enero me vas a ver.”'), 'desde': round(seg(k, "You'll") / LIN[k]['dur'], 4)}], sfx=[FX(k, 'click_luz', 4.3, -13)], pausa=2.2)
k = 's06_l10'; linea(k, P_('e4b_todos'), ('So you', P_('e4b_cartel', v='paga')), ('on a banner', P_('e4b_cartel', v='cartel', ev=W('banner', mas=.1))), sub=SUBS(k, (None, 'Everybody says January', 'Todos dicen enero'), ('eight hundred', 'Banner + ads: −$800', 'Cartel + publicidad: −$800')), hud=[CO(k, 'eight hundred', (1290, 560), 90, -240, 'ads', value=-800, h=dura(k, 'eight hundred', 'on a banner'))], sfx=[FX(k, 'whoosh', 5.15, -12)], pausa=.9)
k = 's06_l11'; linea(k, P_('e4b_frasco', v='tu', frio=1, de=CAJ['Nov'], a=CAJ['Dec'], ev=W('minus')), ('You have', P_('e4b_frasco', v='cerca', frio=1, de=CAJ['Nov'], a=CAJ['Dec'], ev=[-9])), ("Tomorrow's", P_('e4b_frasco', v='renta', frio=1, de=CAJ['Dec'], a=CAJ['Dec'], ev=W('five thousand', mas=-.15))), caja=[CJ(k, 'Dec', 'minus', .1)],
  sub=SUBS(k, ('minus', 'December: −$2,391', 'Diciembre: −$2,391'), ('one thousand', 'You have $1,417', 'Tenés $1,417'), ("Tomorrow's", "Tomorrow's rent…", 'El alquiler de mañana…'), ('five thousand', 'Rent, tomorrow: $5,805', 'Alquiler, mañana: $5,805')), sfx=[FX(k, 'drain', 3.45, -13), FX(k, 'golpe_grave', 9.0, -8)], pausa=1.1)

assert set(L) == set(LIN), set(LIN) ^ set(L)
json.dump({'opciones': {'cerrar_en_corte': True, 'maestro': {'lufs': -14, 'tp': -2}}, 'secciones': sec, 'lineas': L}, open(f'{AQ}/guiones/ep04_plan_n2.json', 'w'), ensure_ascii=False, indent=1)
n = sum(len(v['toma']) for v in L.values()) + len(sec); print(len(L), 'líneas ·', n, 'tomas (con tarjetas)')
for k, v in L.items():
    d = LIN[k]['dur']; c = [x['en'] * d for x in v['toma']] + [d + v.get('pausa', .42)]; q = [round(b - a, 1) for a, b in zip(c, c[1:])]
    if '-v' in sys.argv or min(q) < 1.2 or max(q) > 5: print(k, q)
