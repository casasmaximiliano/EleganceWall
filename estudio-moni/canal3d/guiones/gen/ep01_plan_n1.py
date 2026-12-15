# genera guiones/ep01_plan_n1.json (secciones 1-3)
import json
AQ = '/home/user/EleganceWall/estudio-moni/canal3d'
L = {f"s{r['sec']:02d}_l{r['n']:02d}": r for r in json.load(open(f'{AQ}/voz/ep01/lineas.json'))}
def frac(k, w):
    t = L[k]['texto'].lower(); i = t.find(w.lower()); assert i >= 0, (k, w); return round(i / len(t), 3)
VERDE, ROJO, ORO, AZUL = '#2FAE74', '#E4513F', '#F5B83D', '#5AA9E6'
S = lambda en, es: {'en': en, 'es': es}
def imp(k, w, drain=True):
    r = [{'s': 'impresora', 'palabra': w, 'gan': -9}]
    if drain: r.append({'s': 'drain', 'palabra': w, 'gan': -13})
    return r
def rl(k, w, icon, label, amount): return {'c': 'recibo_linea', 'id': 'n1', 'icon': icon, 'label': label, 'amount': amount, 'palabra': w}
CO = lambda w, at, dx, dy, icon, text, color, hasta='fin': {'c': 'callout', 'palabra': w, 'hasta': hasta, 'at': at, 'dx': dx, 'dy': dy, 'icon': icon, 'text': text, 'color': color}
nivel = lambda n, icon, en, es, toma, p: {'dur': 2.4, 'toma': {'k': toma, 'p': p}['k'], 'p': p,
    'hud': [{'c': 'nivel', 'n': n, 'icon': icon, 'sub': S(en, es), 'of': 7}], 'sfx': [{'s': 'whoosh'}, {'s': 'stinger_nivel', 'mas': .1}]}
secciones = {
 '1': {'musica': 'tema_verano', 'musica_gan': -4},
 '2': {'musica': 'tema_construccion', 'antes': nivel(1, 'store', 'THE SETUP', 'EL ARMADO', 'n1_orbita', {'vacia': True, 'clima': 'lluvia'})},
 '3': {'musica': 'tema_apertura', 'musica_gan': -2, 'antes': nivel(2, 'cone', 'OPENING MONTH', 'EL PRIMER MES', 'n1_orbita', {'vacia': False, 'clima': 'lluvia'})},
}
l = {}
# ---------------- 1 · THE PREMISE
l['s01_l00'] = {'toma': 'n1_cocina_noche', 'caja': [{'v': 60000, 'en': 0, 'reset': True}], 'sfx': [{'s': 'click_luz', 'en': 0, 'gan': -10}],
                'sub': S('March · your kitchen table', 'Marzo · la mesa de tu cocina')}
l['s01_l01'] = {'toma': 'n1_laptop', 'sub': S('Sells for $5.00 · costs $0.90', 'Se vende a $5.00 · cuesta $0.90'),
                'hud': [CO('five dollars', {'x': 1290, 'y': 420}, -430, -150, 'cone', '$5.00', VERDE),
                        CO('ninety cents', {'x': 1290, 'y': 540}, -430, 110, 'receipt', '$0.90', ROJO)],
                'sfx': [{'s': 'pop', 'palabra': 'five dollars', 'gan': -8}, {'s': 'pop', 'palabra': 'ninety cents', 'gan': -8}]}
l['s01_l02'] = {'toma': [{'k': 'n1_cono_gira', 'en': 0}, {'k': 'n1_fila', 'p': {'cam': 'baja'}, 'en': frac('s01_l02', 'Just freezers')}],
                'sub': S('No cooking. No grill. No chef.', 'Sin cocina. Sin parrilla. Sin chef.')}
l['s01_l03'] = {'toma': 'n1_alcancia', 'sub': S('All your money: $60,000', 'Todo tu dinero: $60,000'),
                'hud': [{'c': 'recibo', 'id': 'n1a', 'en': 0, 'hasta': 'fin', 'icon': 'piggy', 'no': '0000', 'max': 2,
                         'states': [{'t': 0, 'mode': 'big', 'x': 1500, 'y': 200, 's': .72}]},
                        {'c': 'recibo_linea', 'id': 'n1a', 'icon': 'piggy', 'label': 'savings', 'amount': 60000, 'en': .12},
                        {'c': 'recibo_linea', 'id': 'n1a', 'icon': 'bank', 'label': S('Loan', 'Préstamo'), 'amount': 0, 'palabra': 'No bank'}],
                'sfx': [{'s': 'impresora', 'en': .12, 'gan': -10}, {'s': 'impresora', 'palabra': 'No bank', 'gan': -10}]}
l['s01_l04'] = {'toma': 'n1_mapa_playa', 'sub': S('2 blocks from the beach', 'A 2 cuadras de la playa'),
                'sfx': [{'s': 'pop', 'en': .2, 'gan': -6}, {'s': 'whoosh', 'en': 0, 'gan': -12}]}
l['s01_l05'] = {'toma': 'n1_tu_sonrie'}
l['s01_l06'] = {'toma': {'k': 'n1_orbita', 'p': {'vacia': True, 'clima': 'atardecer'}}, 'hud': [{'c': 'ocultos', 'en': 0, 'hasta': 'fin', 'ts': []}],
                'sfx': [{'s': 'tic_tac', 'en': 0, 'gan': -14, 'hasta': 4}, {'s': 'pop', 'en': .05, 'gan': -8}, {'s': 'pop', 'en': .35, 'gan': -8}, {'s': 'pop', 'en': .65, 'gan': -8}]}
# ---------------- 2 · LEVEL 1 · THE SETUP
l['s02_l00'] = {'toma': 'n1_abril_calle', 'sub': S('April · 55°F and windy', 'Abril · 55 °F y viento')}
l['s02_l01'] = {'toma': 'n1_ruth_vereda', 'sub': S('5-year lease · $2,500 a month', 'Contrato a 5 años · $2,500 por mes'),
                'hud': [{'c': 'etiqueta', 'en': 0, 'hasta': 'fin', 'mode': 'lower', 'name': S('RUTH', 'RUTH'), 'sub': S('LANDLORD', 'DUEÑA DEL LOCAL'), 'icon': 'key', 'at': {'x': 90, 'y': 830}}]}
l['s02_l02'] = {'toma': 'n1_garantia', 'sub': S("If the shop can't pay, you pay.", 'Si el local no paga, pagás vos.'), 'sfx': [{'s': 'golpe_grave', 'palabra': 'you pay', 'gan': -12}]}
l['s02_l03'] = {'toma': 'n1_llave', 'sub': S('Deposit + first month: $7,500', 'Depósito + primer mes: $7,500'),
                'hud': [{'c': 'recibo', 'id': 'n1', 'en': 0, 'hasta': 'linea:s02_l12', 'icon': 'store', 'no': '0001', 'max': 8,
                         'states': [{'t': 0, 'mode': 'big', 'x': 1600, 'y': 40, 's': .6}]},
                        rl('s02_l03', 'Seven thousand', 'key', S('Deposit', 'Depósito'), -7500)],
                'caja': [{'v': 52500, 'palabra': 'Seven thousand'}], 'sfx': imp('s02_l03', 'Seven thousand')}
l['s02_l04'] = {'toma': 'n1_techo_vacio',
                'hud': [CO('no sink', {'x': 700, 'y': 520}, -260, -170, 'x', S('NO SINK', 'SIN PILETA'), ROJO),
                        CO('no drain', {'x': 640, 'y': 760}, -300, 60, 'x', S('NO DRAIN', 'SIN DESAGÜE'), ROJO),
                        CO('no outlet', {'x': 1250, 'y': 560}, 120, -200, 'x', S('NO OUTLET', 'SIN ENCHUFE'), ROJO)],
                'sfx': [{'s': 'pop', 'palabra': 'no sink', 'gan': -8}, {'s': 'pop', 'palabra': 'no drain', 'gan': -8}, {'s': 'pop', 'palabra': 'no outlet', 'gan': -8}]}
l['s02_l05'] = {'toma': 'n1_obra', 'sub': S('Plumbing & build-out: $18,000', 'Plomería y obra: $18,000'),
                'hud': [rl('s02_l05', 'eighteen thousand', 'build', S('Build-out', 'Obra'), -18000)],
                'caja': [{'v': 34500, 'palabra': 'eighteen thousand'}], 'sfx': imp('s02_l05', 'eighteen thousand') + [{'s': 'pop', 'en': .1, 'gan': -12}, {'s': 'pop', 'en': .25, 'gan': -12}]}
l['s02_l06'] = {'toma': 'n1_vitrina', 'sub': S('Used: $4,500 · New: $8,500', 'Usada: $4,500 · Nueva: $8,500'),
                'hud': [rl('s02_l06', 'four thousand five hundred', 'fridge', S('Used cabinet', 'Vitrina usada'), -4500)],
                'caja': [{'v': 30000, 'palabra': 'four thousand five hundred'}], 'sfx': imp('s02_l06', 'four thousand five hundred') + [{'s': 'pop', 'palabra': 'eight thousand', 'gan': -8}]}
l['s02_l07'] = {'toma': 'n1_tu_guino', 'sub': S('You save $4,000.', 'Te ahorrás $4,000.'),
                'hud': [CO('four thousand', {'x': 560, 'y': 330}, -40, 230, 'piggy', '+$4,000', VERDE)], 'sfx': [{'s': 'ding', 'palabra': 'four thousand', 'gan': -8}]}
l['s02_l08'] = {'toma': [{'k': 'n1_permisos', 'en': 0}, {'k': 'n1_pos', 'en': frac('s02_l08', 'A point-of-sale')}],
                'sub': S('Permits $2,000 · POS $1,500', 'Permisos $2,000 · Caja y posnet $1,500'),
                'hud': [rl('s02_l08', 'two thousand', 'check', 'permits', -2000), rl('s02_l08', 'fifteen hundred', 'receipt', S('POS', 'Caja'), -1500)],
                'caja': [{'v': 28000, 'palabra': 'two thousand'}, {'v': 26500, 'palabra': 'fifteen hundred'}],
                'sfx': [{'s': 'sello', 'palabra': 'two thousand', 'gan': -6}] + imp('', 'two thousand', False) + imp('', 'fifteen hundred')}
l['s02_l09'] = {'toma': [{'k': 'n1_utensilios', 'en': 0}, {'k': 'n1_inventario', 'en': frac('s02_l09', 'Your first load')}],
                'sub': S('Equipment $3,000 · Inventory $4,000', 'Utensilios $3,000 · Mercadería $4,000'),
                'hud': [rl('', 'three thousand', 'supplies', 'supplies', -3000), rl('', 'four thousand', 'cone', S('Inventory', 'Mercadería'), -4000)],
                'caja': [{'v': 23500, 'palabra': 'three thousand'}, {'v': 19500, 'palabra': 'four thousand'}],
                'sfx': imp('', 'three thousand', False) + imp('', 'four thousand') + [{'s': 'pop', 'en': .08, 'gan': -12}, {'s': 'pop', 'en': .2, 'gan': -12}, {'s': 'pop', 'en': .62, 'gan': -12}, {'s': 'pop', 'en': .75, 'gan': -12}]}
l['s02_l10'] = {'toma': 'n1_muebles_cartel', 'sub': S('Tables, chairs & sign: $5,000', 'Mesas, sillas y cartel: $5,000'),
                'hud': [rl('', 'five thousand', 'store', S('Furniture & sign', 'Muebles y cartel'), -5000)],
                'caja': [{'v': 14500, 'palabra': 'five thousand'}], 'sfx': imp('', 'five thousand') + [{'s': 'click_luz', 'en': .52, 'gan': -6}]}
l['s02_l11'] = {'toma': 'n1_total', 'sub': S('$45,500 spent · $14,500 left', '$45,500 gastados · quedan $14,500'),
                'hud': [CO('safety net', {'x': 300, 'y': 140}, 150, 200, 'piggy', S('SAFETY NET', 'RED DE SEGURIDAD'), AZUL)],
                'sfx': [{'s': 'drain', 'palabra': 'Forty-five', 'gan': -8}, {'s': 'pop', 'palabra': 'safety net', 'gan': -8}]}
l['s02_l12'] = {'toma': 'n1_dani_entrevista',
                'hud': [{'c': 'etiqueta', 'palabra': 'Dani', 'hasta': 'fin', 'mode': 'lower', 'name': S('DANI', 'DANI'), 'sub': S('AGE 19 · 2 SUMMERS', '19 AÑOS · 2 VERANOS'), 'icon': 'staff', 'at': {'x': 90, 'y': 830}}]}
l['s02_l13'] = {'toma': 'n1_dani_habla',
                'hud': [{'c': 'etiqueta', 'en': 0, 'hasta': 'fin', 'mode': 'lower', 'name': S('DANI', 'DANI'), 'sub': S('YOUR FIRST HIRE', 'TU PRIMERA EMPLEADA'), 'icon': 'staff', 'at': {'x': 90, 'y': 830}}]}
l['s02_l14'] = {'toma': 'n1_staff', 'sub': S('2 employees · $15/h · 400 h/month', '2 empleados · $15/h · 400 h/mes'),
                'hud': [CO('fifteen dollars', {'x': 560, 'y': 640}, -60, -330, 'staff', S('$15/h', '$15/h'), ORO),
                        CO('Four hundred', {'x': 1330, 'y': 640}, 80, -330, 'clock', S('400 h/mo', '400 h/mes'), AZUL)],
                'sfx': [{'s': 'pop', 'palabra': 'fifteen dollars', 'gan': -8}, {'s': 'pop', 'palabra': 'Four hundred', 'gan': -8}]}
l['s02_l15'] = {'toma': 'n1_cartel_open', 'sub': S('May 1st.', '1 de mayo.'), 'sfx': [{'s': 'puerta_campanita', 'en': .35, 'gan': -6}]}
# ---------------- 3 · LEVEL 2 · OPENING MONTH
l['s03_l00'] = {'toma': 'n1_dia_apertura', 'sub': S('Opening day: 61°F · 38 cones', 'Día de apertura: 61 °F · 38 conos'),
                'hud': [CO('thirty-eight', {'x': 960, 'y': 470}, 160, -200, 'cone', S('38 cones', '38 conos'), ORO)],
                'sfx': [{'s': 'tic_tac', 'en': .05, 'gan': -14, 'hasta': 4}, {'s': 'pop', 'palabra': 'thirty-eight', 'gan': -8}]}
l['s03_l01'] = {'toma': [{'k': 'n1_reloj_mira', 'en': 0}, {'k': 'n1_dani_limpia', 'en': frac('s03_l01', 'Just keeping')}],
                'sub': S('$190 in · $333 a day out', 'Entran $190 · salen $333 por día'),
                'hud': [{'c': 'barras', 'palabra': 'hundred and ninety', 'hasta': 'fin', 'x': 1440, 'y': 470, 'w': 640, 'h': 560, 'title': S('PER DAY', 'POR DÍA'),
                         'items': [{'v': 190, 'icon': 'cone', 'color': VERDE, 'label': S('Sales', 'Ventas')}, {'v': 333, 'icon': 'store', 'color': ROJO, 'label': S('Costs', 'Costos')}], 'badge': '−$143'}],
                'sfx': [{'s': 'pop', 'palabra': 'hundred and ninety', 'gan': -8}, {'s': 'drain', 'palabra': 'three hundred thirty-three', 'gan': -10}]}
l['s03_l02'] = {'toma': 'n1_timelapse_sol', 'hud': [{'c': 'calendario', 'en': 0, 'dur': 2.1, 'n': 4, 'unit': 'days', 'from': 'rain', 'to': 'sun'}],
                'sfx': [{'s': 'whoosh', 'en': 0, 'gan': -8}]}
l['s03_l03'] = {'toma': 'n1_fila', 'sub': S('May average: 120 cones a day', 'Promedio de mayo: 120 conos por día'),
                'hud': [CO('a hundred and twenty', {'x': 1000, 'y': 600}, 140, -260, 'cone', S('120 cones/day', '120 conos/día'), VERDE)],
                'sfx': [{'s': 'ka_ching', 'palabra': 'a hundred and twenty', 'gan': -7}, {'s': 'puerta_campanita', 'en': .05, 'gan': -14}]}
l['s03_l04'] = {'toma': 'n1_cono_costo', 'sub': S('Price $5.00 · cost $0.90', 'Precio $5.00 · costo $0.90'),
                'hud': [CO('five dollars', {'x': 860, 'y': 300}, -360, -60, 'cash', '$5.00', VERDE), CO('ninety cents', {'x': 900, 'y': 640}, 330, 40, 'receipt', '$0.90', ROJO)],
                'sfx': [{'s': 'pop', 'palabra': 'five dollars', 'gan': -8}, {'s': 'pop', 'palabra': 'ninety cents', 'gan': -8}]}
l['s03_l05'] = {'toma': 'n1_cono_mano', 'sub': S('$4.10 profit per cone?', '¿$4.10 de ganancia por cono?'),
                'hud': [CO('four dollars', {'x': 560, 'y': 470}, -60, -270, 'coins', '+$4.10', VERDE)], 'sfx': [{'s': 'ka_ching', 'palabra': 'four dollars', 'gan': -9}]}
l['s03_l06'] = {'toma': 'n1_noche_libreta', 'sfx': [{'s': 'click_luz', 'en': 0, 'gan': -10}]}
l['s03_l07'] = {'toma': 'n1_facturas',
                'hud': [{'c': 'recibo', 'id': 'n1m', 'en': 0, 'hasta': 'linea:s03_l09', 'icon': 'receipt', 'no': '0005', 'max': 4, 'title': S('EVERY MONTH', 'CADA MES'),
                         'states': [{'t': 0, 'mode': 'big', 'x': 1460, 'y': 60, 's': .7}]}] +
                       [{'c': 'recibo_linea', 'id': 'n1m', 'icon': ic, 'label': lab, 'amount': a, 'palabra': w} for ic, lab, a, w in
                        [('key', 'rent', -2500, 'two thousand five hundred'), ('staff', 'staff', -6000, 'six thousand'), ('power', 'power', -900, 'nine hundred'), ('tax', S('Insurance+', 'Seguro y otros'), -600, 'six hundred')]],
                'sfx': [s for w in ['two thousand five hundred', 'six thousand', 'nine hundred', 'six hundred'] for s in imp('', w, False)]}
l['s03_l08'] = {'toma': 'n1_breakeven', 'sub': S('$10,000 a month = 85 cones a day', '$10,000 por mes = 85 conos por día'),
                'hud': [CO('eighty-five', {'x': 1080, 'y': 300}, -420, 40, 'flag', S('85 cones/day', '85 conos/día'), ORO),
                        CO('Including the cold ones', {'x': 1080, 'y': 640}, -460, 60, 'snow', S('EVERY month', 'TODOS los meses'), AZUL)],
                'sfx': [{'s': 'golpe_grave', 'palabra': 'Ten thousand', 'gan': -12}, {'s': 'pop', 'palabra': 'eighty-five', 'gan': -8}, {'s': 'pop', 'palabra': 'Including', 'gan': -8}]}
l['s03_l09'] = {'toma': 'n1_mayo_cierra', 'sub': S('May profit: +$4,098', 'Ganancia de mayo: +$4,098'),
                'caja': [{'v': 18598, 'palabra': 'four thousand'}], 'sfx': [{'s': 'ka_ching', 'palabra': 'four thousand', 'gan': -5}, {'s': 'stinger_nivel', 'palabra': 'four thousand', 'mas': .3, 'gan': -10}]}
l['s03_l10'] = {'toma': 'n1_brindis', 'sfx': [{'s': 'pop', 'en': .3, 'gan': -6}, {'s': 'monedas', 'en': .3, 'gan': -12}]}
for k, v in l.items():
    for ev in v.get('hud', []) + v.get('caja', []) + v.get('sfx', []):
        if 'palabra' in ev: frac(k, ev['palabra'])
# recibo_linea sin clave ('') se resuelve igual (palabra dentro de la línea)
faltan = [k for k in L if k[:3] in ('s01', 's02', 's03') and k not in l]
assert not faltan, faltan
json.dump({'secciones': secciones, 'lineas': l}, open(f'{AQ}/guiones/ep01_plan_n1.json', 'w'), ensure_ascii=False, indent=1)
print('ok', len(l))
