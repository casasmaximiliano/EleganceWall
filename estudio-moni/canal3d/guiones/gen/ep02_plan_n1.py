# genera guiones/ep02_plan_n1.json (EP02 · secciones 0-3: COLD OPEN, THE PREMISE, LEVEL 1 THE SETUP, LEVEL 2 OPENING MONTH)
# Montos: guiones/ep02_numeros.py (caja arranca en 75,000; al final de abril 18,721)
import json
AQ = '/home/user/EleganceWall/estudio-moni/canal3d'
L = {f"s{r['sec']:02d}_l{r['n']:02d}": r for r in json.load(open(f'{AQ}/voz/ep02/lineas.json'))}
def frac(k, w):
    t = L[k]['texto'].lower(); i = t.find(w.lower()); assert i >= 0, (k, w); return round(i / len(t), 3)
VERDE, ROJO, ORO, AZUL = '#2FAE74', '#E4513F', '#F5B83D', '#5AA9E6'
S = lambda en, es: {'en': en, 'es': es}
def imp(w, drain=True):
    r = [{'s': 'impresora', 'palabra': w, 'gan': -9}]
    if drain: r.append({'s': 'drain', 'palabra': w, 'gan': -13})
    return r
def rl(w, icon, label, amount, rid='e2a1'): return {'c': 'recibo_linea', 'id': rid, 'icon': icon, 'label': label, 'amount': amount, 'palabra': w}
CO = lambda w, at, dx, dy, icon, text, color, hasta='fin': {'c': 'callout', 'palabra': w, 'hasta': hasta, 'at': at, 'dx': dx, 'dy': dy, 'icon': icon, 'text': text, 'color': color}
HS = lambda k, w0, w1: round((frac(k, w1) - (frac(k, w0) if w0 else 0)) * L[k]['dur'], 2)   # 'hasta' en segundos: de w0 a w1
POP = lambda w, g=-8: {'s': 'pop', 'palabra': w, 'gan': g}
def TARDE(k, ev, mas=.85):   # QA v2: el tiempo proporcional al texto adelanta algunos montos ~0,7–1,06 s → 'en' + 'mas' en lugar de 'palabra'
    ev = dict(ev); w = ev.pop('palabra'); ev['en'] = frac(k, w); ev['mas'] = mas; return ev
def T(k, *cortes):   # toma con cortes: T('s02_l05', 'e2a_a', ('Palabra', 'e2a_b', {p}), ...)
    out = []
    for c in cortes:
        if isinstance(c, str): out.append({'k': c, 'en': 0})
        else:
            w, kk, *pp = c; d = {'k': kk, 'en': frac(k, w) if w else 0}
            if pp: d['p'] = pp[0]
            out.append(d)
    return out
nivel = lambda n, icon, en, es, toma, p: {'dur': 2.4, 'toma': toma, 'p': p,
    'hud': [{'c': 'nivel', 'n': n, 'icon': icon, 'sub': S(en, es), 'of': 7}], 'sfx': [{'s': 'whoosh'}, {'s': 'stinger_nivel', 'mas': .1}]}
secciones = {
 '0': {'musica': 'tema_apertura', 'musica_gan': -3},
 '1': {'musica': 'tema_verano', 'musica_gan': -4},
 '2': {'musica': 'tema_construccion', 'antes': nivel(1, 'truck', 'THE SETUP', 'EL ARMADO', 'e2a_lote', {'v': 'orbita'})},
 '3': {'musica': 'tema_apertura', 'musica_gan': -2, 'antes': nivel(2, 'sun', 'OPENING MONTH', 'EL PRIMER MES', 'e2a_parque_orbita', {'clima': 'manana', 'gente': True})},
}
l = {}
# ---------------- 0 · COLD OPEN
l['s00_l00'] = {'toma': 'e2a_luz_camion',
                'hud': [{'c': 'gancho', 'en': 0, 'mas': -0.3, 'hasta': 'fin', 'y': 300, 'amount': 75000, 'icon': 'piggy', 'then': ['truck', 'fire', 'question']},
                        CO('forty-five', {'x': 1250, 'y': 720}, 260, 40, 'truck', '$45,000', ROJO)],
                'sfx': [{'s': 'golpe_grave', 'en': 0, 'mas': -0.25, 'gan': -5}, {'s': 'click_luz', 'en': 0, 'gan': -6}, POP('forty-five')]}
l['s00_l01'] = {'toma': T('s00_l01', 'e2a_ventanilla_dolly', ('Just you', 'e2a_tu_plancha')), 'caja': [{'v': 75000, 'en': 0}],
                'sub': S('No landlord. No lease.', 'Sin dueño de local. Sin contrato.'), 'sfx': [{'s': 'ding', 'en': 0, 'gan': -8}]}
l['s00_l02'] = {'toma': 'e2a_montaje_wrap', 'sub': S('A food truck in Austin, Texas.', 'Un food truck en Austin, Texas.'),
                'sfx': [{'s': 'pop', 'en': e, 'gan': -10 if i % 2 == 0 else -12} for i, e in enumerate([.05, .17, .29, .41, .55, .7, .82])]}
l['s00_l03'] = {'toma': 'e2a_tu_volante', 'sub': S('The truck is the cheap part.', 'El camión es lo barato.')}
l['s00_l04'] = {'toma': [{'k': 'e2a_teaser_commissary', 'en': 0}, {'k': 'e2a_teaser_calor', 'en': .34}, {'k': 'e2a_teaser_pulsera', 'en': .67}],
                'hud': [{'c': 'ocultos', 'en': 0, 'hasta': 'fin', 'ts': []}],
                'sfx': [{'s': 'tic_tac', 'en': 0, 'gan': -12, 'hasta': 4.5}, {'s': 'pop', 'en': .03, 'gan': -6}, {'s': 'pop', 'en': .36, 'gan': -6}, {'s': 'pop', 'en': .69, 'gan': -6}]}
l['s00_l05'] = {'toma': 'e2a_grua_parque', 'hud': [{'c': 'fuentes', 'en': .1, 'hasta': 'fin'}], 'sfx': [{'s': 'whoosh', 'en': .1, 'gan': -10}]}
# ---------------- 1 · THE PREMISE
l['s01_l00'] = {'toma': T('s01_l00', 'n1_cocina_noche', ("You're on", 'e2a_laptop')), 'caja': [{'v': 75000, 'en': 0, 'reset': True}],
                'sfx': [{'s': 'click_luz', 'en': 0, 'gan': -10}], 'sub': S('January · a Sunday night', 'Enero · un domingo a la noche')}
l['s01_l01'] = {'toma': T('s01_l01', 'e2a_tacos', ('The food costs', 'e2a_tacos', {'v': 'costo'})),
                'sub': S('Sells for $13 · food costs $4.16', 'Se vende a $13 · la comida cuesta $4.16'),
                'hud': [CO('thirteen dollars', {'x': 760, 'y': 420}, -380, -120, 'cash', '$13.00', VERDE, hasta=HS('s01_l01', 'thirteen dollars', 'The food costs')),
                        CO('four dollars', {'x': 1180, 'y': 430}, 330, -120, 'receipt', '$4.16', ROJO)],
                'sfx': [POP('thirteen dollars'), POP('four dollars')]}
l['s01_l02'] = {'toma': T('s01_l02', 'e2a_restaurante', ('A fitted', 'e2a_camion_gira'), ('A new one', 'e2a_camion_gira', {'nuevo': True})),
                'sub': S('Restaurant: $100,000s · used truck $45,000 · new ~$100,000', 'Restaurante: cientos de miles · camión usado $45,000 · nuevo ~$100,000'),
                'hud': [CO('hundreds of thousands', {'x': 1200, 'y': 380}, 280, -120, 'store', '$300,000+', ROJO, hasta=HS('s01_l02', 'hundreds of thousands', 'A fitted')),
                        CO('forty-five', {'x': 1200, 'y': 420}, 280, -140, 'truck', '$45,000', VERDE, hasta=HS('s01_l02', 'forty-five', 'A new one')),
                        CO('a hundred', {'x': 1200, 'y': 420}, 280, -140, 'truck', '~$100,000', ORO)],
                'sfx': [{'s': 'golpe_grave', 'palabra': 'hundreds of thousands', 'gan': -12}, POP('forty-five'), POP('a hundred'), {'s': 'whoosh', 'palabra': 'A fitted', 'gan': -12}]}
l['s01_l03'] = {'toma': 'e2a_alcancia', 'sub': S('All your money: $75,000', 'Todo tu dinero: $75,000'),
                'hud': [{'c': 'recibo', 'id': 'e2a0', 'en': 0, 'hasta': 'fin', 'icon': 'piggy', 'no': '0000', 'max': 2,
                         'states': [{'t': 0, 'mode': 'big', 'x': 1500, 'y': 200, 's': .72}]},
                        {'c': 'recibo_linea', 'id': 'e2a0', 'icon': 'piggy', 'label': 'savings', 'amount': 75000, 'en': .05},
                        {'c': 'recibo_linea', 'id': 'e2a0', 'icon': 'bank', 'label': S('Loan', 'Préstamo'), 'amount': 0, 'palabra': 'borrow'}],
                'sfx': [{'s': 'impresora', 'en': .05, 'gan': -10}, {'s': 'impresora', 'palabra': 'borrow', 'gan': -10}]}
l['s01_l04'] = {'toma': T('s01_l04', 'e2a_mapa_austin', ('If a spot', 'e2a_camion_maneja')), 'sub': S('Austin loves food trucks', 'Austin ama los food trucks'),
                'sfx': [{'s': 'whoosh', 'en': 0, 'gan': -12}, {'s': 'pop', 'en': .12, 'gan': -8}, {'s': 'pop', 'en': .25, 'gan': -10}, {'s': 'pop', 'en': .38, 'gan': -8}]}
l['s01_l05'] = {'toma': 'n1_tu_sonrie', 'sub': S('A restaurant on wheels.', 'Un restaurante con ruedas.')}
l['s01_l06'] = {'toma': T('s01_l06', ('', 'e2a_parque_orbita', {'clima': 'atardecer'}), ("But I'll", 'e2a_parque_lugar')), 'hud': [{'c': 'ocultos', 'en': 0, 'hasta': 'fin', 'ts': []}],
                'sfx': [{'s': 'tic_tac', 'en': 0, 'gan': -14, 'hasta': 4}, {'s': 'pop', 'en': .05, 'gan': -8}, {'s': 'pop', 'en': .35, 'gan': -8}, {'s': 'pop', 'en': .65, 'gan': -8}]}
# ---------------- 2 · LEVEL 1 · THE SETUP
l['s02_l00'] = {'toma': T('s02_l00', ('', 'e2a_lote', {'v': 'orbita'}), ('You find', 'e2a_camion_gira'), ('Grill', 'e2a_interior_pan')), 'sub': S('February · a 12-year-old step van', 'Febrero · una camioneta de 12 años'),
                'hud': [{'c': 'recibo', 'id': 'e2a1', 'palabra': 'Grill', 'hasta': 'linea:s02_l12', 'icon': 'truck', 'no': '0001', 'max': 7,
                         'states': [{'t': {'linea': 's02_l00', 'palabra': 'Grill'}, 'mode': 'big', 'x': 1600, 'y': 40, 's': .58}]}]}
l['s02_l01'] = {'toma': 'e2a_cheque', 'sub': S('The biggest check of your life: $45,000', 'El cheque más grande de tu vida: $45,000'),
                'hud': [rl('Forty-five thousand', 'truck', S('Used truck', 'Camión usado'), -45000)],
                'caja': [{'v': 30000, 'palabra': 'Forty-five thousand'}], 'sfx': imp('Forty-five thousand') + [{'s': 'golpe_grave', 'palabra': 'biggest', 'gan': -14}]}
l['s02_l02'] = {'toma': {'k': 'e2a_montaje_wrap', 'p': {'cam': 'lado'}}, 'sub': S('Wrap: $4,000', 'Ploteo: $4,000'),
                'hud': [rl('four thousand', 'ads', S('Wrap', 'Ploteo'), -4000)], 'caja': [{'v': 26000, 'palabra': 'four thousand'}],
                'sfx': imp('four thousand') + [{'s': 'pop', 'en': e, 'gan': -12} for e in [.05, .17, .29, .55]]}
l['s02_l03'] = {'toma': T('s02_l03', ('', 'e2a_permiso', {'v': 'estado'}), ('plus a five', 'e2a_permiso', {'v': 'insp'})),
                'sub': S('State permit $876 + inspection $500', 'Permiso estatal $876 + inspección $500'),
                'hud': [rl('eight hundred seventy-six', 'permits', S('Vendor permit', 'Permiso de venta'), -876), rl('five-hundred-dollar', 'check', S('Inspection', 'Inspección'), -500)],
                'caja': [{'v': 25124, 'palabra': 'eight hundred seventy-six'}, {'v': 24624, 'palabra': 'five-hundred-dollar'}],
                'sfx': [{'s': 'sello', 'palabra': 'eight hundred seventy-six', 'gan': -6}] + imp('eight hundred seventy-six', False) + imp('five-hundred-dollar')}
l['s02_l04'] = {'toma': T('s02_l04', 'e2a_propano', ('the fire department', 'e2a_bomberos')), 'sub': S('Fire inspection: $222', 'Inspección de bomberos: $222'),
                'hud': [rl('Two hundred twenty-two', 'fire', S('Fire inspection', 'Bomberos'), -222)], 'caja': [{'v': 24402, 'palabra': 'Two hundred twenty-two'}],
                'sfx': imp('Two hundred twenty-two')}
l['s02_l05'] = {'toma': T('s02_l05', 'e2a_insp_adentro', ('She points', 'e2a_linterna')), 'sub': S('Inspection day · 4 minutes', 'Día de inspección · 4 minutos'),
                'sfx': [{'s': 'tic_tac', 'en': 0, 'gan': -14, 'hasta': 3}, {'s': 'click_luz', 'palabra': 'She points', 'gan': -8}]}
l['s02_l06'] = {'toma': T('s02_l06', 'e2a_insp_habla', ("And it's not rated", 'e2a_freidora_x'), ('You fail', 'e2a_sello_fail')),
                'hud': [{'c': 'etiqueta', 'en': 0, 'hasta': HS('s02_l06', '', "And it's not rated"), 'mode': 'lower', 'name': S('FIRE INSPECTOR', 'INSPECTORA DE BOMBEROS'), 'sub': S('AUSTIN FIRE DEPT.', 'BOMBEROS DE AUSTIN'), 'icon': 'fire', 'at': {'x': 90, 'y': 830}}],
                'sfx': [{'s': 'pop', 'palabra': "And it's not rated", 'gan': -8}, {'s': 'sello', 'palabra': 'You fail', 'gan': -4}, {'s': 'stinger_costo', 'palabra': 'You fail', 'gan': -10}]}
l['s02_l07'] = {'toma': T('s02_l07', 'e2a_sistema_nuevo', ('The second', 'e2a_tu_shock')),
                'sub': S('New system $3,500 · re-inspection $296', 'Sistema nuevo $3,500 · reinspección $296'),
                'hud': [rl('three thousand five hundred', 'fire', S('Fire suppression', 'Sistema antiincendio'), -3500), rl('two hundred ninety-six', 'check', S('Re-inspection', 'Reinspección'), -296)],
                'caja': [{'v': 20902, 'palabra': 'three thousand five hundred'}, {'v': 20606, 'palabra': 'two hundred ninety-six'}],
                'sfx': imp('three thousand five hundred') + imp('two hundred ninety-six', False)}
l['s02_l08'] = {'toma': 'e2a_cerrado', 'sub': S("9 days you can't sell", '9 días sin poder vender'),
                'hud': [{'c': 'calendario', 'palabra': 'nine days', 'dur': 2.0, 'n': 9, 'unit': 'days', 'x': 960, 'y': 470}], 'sfx': [{'s': 'tic_tac', 'palabra': 'nine days', 'gan': -12, 'hasta': 2}]}
l['s02_l09'] = {'toma': T('s02_l09', 'e2a_papeles', ('A card reader', 'e2a_posnet'), ('Your first load', 'e2a_inventario'), ('And two thousand', 'e2a_commissary_puerta'), ("We'll get to that", 'e2a_teaser_commissary')),
                'sub': S('Paperwork $2,000 · card reader $800 · food $2,800 · commissary $2,000', 'Papeles $2,000 · posnet $800 · mercadería $2,800 · commissary $2,000'),
                'hud': [CO('add up to two thousand', {'x': 960, 'y': 300}, 300, -60, 'permits', S('$2,000 total', '$2,000 en total'), ORO, hasta=HS('s02_l09', 'add up to two thousand', 'A card reader')),
                        rl('add up to two thousand', 'staff', S('Food handler +', 'Carnet y otros'), -106), rl('eight hundred', 'receipt', S('Card reader', 'Posnet'), -800),
                        rl('twenty-eight hundred', 'supplies', 'supplies', -2800), rl('two thousand up front', 'key', S('Commissary', 'Commissary'), -2000)],
                'caja': [{'v': 20500, 'palabra': 'add up to two thousand'}, {'v': 19700, 'palabra': 'eight hundred'}, {'v': 16900, 'palabra': 'twenty-eight hundred'}, {'v': 14900, 'palabra': 'two thousand up front'}],
                'sfx': imp('add up to two thousand', False) + imp('eight hundred', False) + imp('twenty-eight hundred') + imp('two thousand up front') + [{'s': 'golpe_grave', 'palabra': 'get to that', 'gan': -12}]}
# $2,800 y −$2,000 (commissary) entraban ~1 s antes de la voz
for _k in ('hud', 'caja', 'sfx'):
    l['s02_l09'][_k] = [TARDE('s02_l09', e) if e.get('palabra') in ('twenty-eight hundred', 'two thousand up front') else e for e in l['s02_l09'][_k]]
l['s02_l10'] = {'toma': 'e2a_total', 'sub': S('$60,100 spent · $14,900 left', '$60,100 gastados · quedan $14,900'),
                'hud': [CO('Sixty thousand', {'x': 520, 'y': 300}, -120, -120, 'receipt', '−$60,100', ROJO), CO('fourteen thousand', {'x': 520, 'y': 520}, -120, 100, 'piggy', '$14,900', AZUL)],
                'sfx': [{'s': 'drain', 'palabra': 'Sixty thousand', 'gan': -8}, POP('fourteen thousand')]}
l['s02_l11'] = {'toma': T('s02_l11', 'e2a_camion_solo', ("And you haven't", 'e2a_ventanilla_vacia')),
                'sub': S('Truck $45,000 · everything else $15,100', 'Camión $45,000 · todo lo demás $15,100'),
                'hud': [{'c': 'barras', 'palabra': 'forty-five', 'hasta': 'fin', 'x': 1420, 'y': 470, 'w': 640, 'h': 560, 'title': S('TO OPEN', 'PARA ABRIR'),
                         'items': [{'v': 45000, 'icon': 'truck', 'color': AZUL, 'label': S('Truck', 'Camión')}, {'v': 15100, 'icon': 'receipt', 'color': ROJO, 'label': S('Everything else', 'Todo lo demás')}]}],
                'sfx': [POP('forty-five'), POP('fifteen thousand'), {'s': 'golpe_grave', 'palabra': "haven't sold", 'gan': -12}]}
l['s02_l12'] = {'toma': T('s02_l12', 'e2a_rosa_mesa', ('You hire Rosa', 'e2a_rosa_mesa', {'cam': 'rosa'})),
                'hud': [{'c': 'etiqueta', 'palabra': 'Rosa', 'hasta': 'fin', 'mode': 'lower', 'name': S('ROSA', 'ROSA'), 'sub': S('AGE 24 · BARBECUE LINE COOK', '24 AÑOS · PARRILLERA'), 'icon': 'staff', 'at': {'x': 90, 'y': 830}}]}
l['s02_l13'] = {'toma': T('s02_l13', 'e2a_rosa_habla', ('Just promise', 'e2a_rosa_habla', {'cam': 'ac'})),
                'hud': [{'c': 'etiqueta', 'en': 0, 'hasta': HS('s02_l13', '', 'Just promise'), 'mode': 'lower', 'name': S('ROSA', 'ROSA'), 'sub': S('YOUR COOK', 'TU COCINERA'), 'icon': 'staff', 'at': {'x': 90, 'y': 830}}]}
l['s02_l14'] = {'toma': 'e2a_trato', 'sub': S('$18/h · 40 h a week', '$18/h · 40 h por semana'),
                'hud': [CO('Eighteen dollars', {'x': 560, 'y': 330}, -60, -160, 'staff', '$18/h', ORO), CO('forty hours', {'x': 1360, 'y': 330}, 80, -160, 'clock', S('40 h/week', '40 h/semana'), AZUL)],
                'sfx': [POP('Eighteen dollars'), POP('forty hours')]}
# ---------------- 3 · LEVEL 2 · OPENING MONTH
l['s03_l00'] = {'toma': T('s03_l00', 'e2a_calendario', ('Seventy-eight', 'e2a_ventanilla_sube')), 'sub': S('April 1st · 78°F', '1 de abril · 78 °F'),
                'hud': [CO('Seventy-eight', {'x': 1380, 'y': 300}, 160, -80, 'sun', '78°F', ORO)],
                'sfx': [{'s': 'whoosh', 'palabra': 'You open on', 'gan': -10}, POP('Seventy-eight'), {'s': 'click_luz', 'palabra': 'perfect', 'gan': -12}]}
l['s03_l01'] = {'toma': T('s03_l01', 'e2a_primera_clienta', ('Five hundred', 'e2a_parque_dia')), 'sub': S('Day one: 41 customers · $533', 'Día uno: 41 clientes · $533'),
                'hud': [CO('forty-one', {'x': 1350, 'y': 320}, 180, -80, 'staff', S('41 customers', '41 clientes'), AZUL), CO('Five hundred', {'x': 1350, 'y': 520}, 180, 60, 'cash', '$533', VERDE)],
                'sfx': [{'s': 'puerta_campanita', 'en': .05, 'gan': -12}, POP('forty-one'), {'s': 'ka_ching', 'palabra': 'Five hundred', 'gan': -8}]}
for _k in ('hud', 'sfx'):   # $533 entraba ~0,9 s antes de la voz
    l['s03_l01'][_k] = [TARDE('s03_l01', e) if e.get('palabra') == 'Five hundred' else e for e in l['s03_l01'][_k]]
l['s03_l02'] = {'toma': T('s03_l02', 'e2a_generador', ('So day one', 'e2a_tu_alivio')),
                'sub': S('$533 in · $316 a day out', 'Entran $533 · salen $316 por día'),
                'hud': [{'c': 'barras', 'palabra': 'three hundred sixteen', 'hasta': 'fin', 'x': 1440, 'y': 470, 'w': 640, 'h': 560, 'title': S('DAY ONE', 'DÍA UNO'),
                         'items': [{'v': 533, 'icon': 'cash', 'color': VERDE, 'label': 'sales'}, {'v': 316, 'icon': 'truck', 'color': ROJO, 'label': S('Being open', 'Estar abierto')}], 'badge': '+$217'}],
                'sfx': [{'s': 'drain', 'palabra': 'three hundred sixteen', 'gan': -10}, {'s': 'ding', 'palabra': 'above water', 'gan': -10}]}
l['s03_l03'] = {'toma': T('s03_l03', 'e2a_ticket', ('When they pay', 'e2a_posnet_tap')), 'sub': S('Ticket $13 · food $4.16 · card fee $0.49', 'Ticket $13 · comida $4.16 · comisión $0.49'),
                'hud': [CO('thirteen dollars', {'x': 700, 'y': 300}, -320, -60, 'cash', '$13.00', VERDE), CO('four sixteen', {'x': 1220, 'y': 300}, 300, -60, 'receipt', '−$4.16', ROJO),
                        CO('forty-nine cents', {'x': 1220, 'y': 520}, 300, 60, 'percent', '−$0.49', ROJO)],
                'sfx': [POP('thirteen dollars'), POP('four sixteen'), {'s': 'ding', 'palabra': 'forty-nine cents', 'gan': -10}]}
l['s03_l04'] = {'toma': 'e2a_entrega', 'sub': S('$8.45 left on every order', 'Te quedan $8.45 por pedido'),
                'hud': [CO('eight dollars', {'x': 1250, 'y': 330}, 250, -80, 'coins', '+$8.45', VERDE)], 'sfx': [{'s': 'ka_ching', 'palabra': 'eight dollars', 'gan': -8}]}
l['s03_l05'] = {'toma': 'e2a_facturas', 'sfx': [{'s': 'pop', 'en': e, 'gan': -12} for e in [.05, .25, .45, .62]] + [{'s': 'golpe_grave', 'palabra': 'bills', 'gan': -12}]}
MES = [('a thousand a month', 'key', S('Park spot', 'Lugar en el parque'), -1000), ('three thousand three hundred fifty-nine', 'staff', S('Rosa + taxes', 'Rosa + cargas'), -3359),
       ('seven hundred', 'power', S('Fuel & propane', 'Nafta y propano'), -700), ('four hundred', 'check', S('Insurance', 'Seguro'), -400),
       ('Maintenance: three hundred', 'repairs', 'repairs', -300), ('two hundred', 'ads', S('Software & phone', 'Software y teléfono'), -200)]
l['s03_l06'] = {'toma': T('s03_l06', 'e2a_parque_lugar', ('Rosa', 'e2a_rosa_plancha'), ('Fuel', 'e2a_generador'), ('Insurance', 'e2a_camion_solo'),
                          ('Maintenance', 'e2a_mantenimiento'), ('Software', 'e2a_posnet_tap', {'v': 'tablet'})),
                'hud': [{'c': 'recibo', 'id': 'e2a2', 'en': 0, 'hasta': 'linea:s03_l08', 'icon': 'receipt', 'no': '0002', 'max': 6, 'title': S('EVERY MONTH', 'CADA MES'),
                         'states': [{'t': 0, 'mode': 'big', 'x': 1460, 'y': 60, 's': .66}]}] + [rl(w, ic, lab, a, 'e2a2') for w, ic, lab, a in MES],
                'sfx': [s for w, *_ in MES for s in imp(w, False)]}
l['s03_l07'] = {'toma': T('s03_l07', ('', 'e2a_tu_libreta', {'v': 'calc'}), ('You think', 'e2a_tu_libreta')), 'sub': S('$5,959 a month', '$5,959 por mes'),
                'hud': [CO('Five thousand nine hundred', {'x': 520, 'y': 640}, -120, 110, 'calendar', S('$5,959/mo', '$5,959/mes'), ROJO)],
                'sfx': [{'s': 'golpe_grave', 'palabra': 'Five thousand nine hundred', 'gan': -10}, {'s': 'ding', 'palabra': 'whole list', 'gan': -12}]}
l['s03_l08'] = {'toma': 'e2a_fila', 'sub': S('End of April: 58 customers a day', 'Fin de abril: 58 clientes por día'),
                'hud': [CO('fifty-eight', {'x': 1100, 'y': 420}, 200, -160, 'staff', S('58/day', '58/día'), VERDE)],
                'sfx': [{'s': 'ka_ching', 'palabra': 'fifty-eight', 'gan': -8}, {'s': 'puerta_campanita', 'en': .05, 'gan': -14}]}
l['s03_l09'] = {'toma': 'e2a_ganancia', 'sub': S('April profit: +$3,821', 'Ganancia de abril: +$3,821'),
                                'caja': [{'v': 18721, 'palabra': 'three thousand eight hundred'}],
                'sfx': [{'s': 'ka_ching', 'palabra': 'three thousand eight hundred', 'gan': -5}, {'s': 'stinger_nivel', 'palabra': 'three thousand eight hundred', 'mas': .3, 'gan': -10}]}
l['s03_l10'] = {'toma': 'e2a_palmas', 'sub': S('A business owner. With wheels.', 'Dueña de un negocio. Con ruedas.'),
                'sfx': [{'s': 'pop', 'en': .3, 'gan': -6}, {'s': 'monedas', 'en': .3, 'gan': -12}]}
for k, v in l.items():
    for ev in v.get('hud', []) + v.get('caja', []) + v.get('sfx', []):
        if 'palabra' in ev: frac(k, ev['palabra'])
faltan = [k for k in L if k[:3] in ('s00', 's01', 's02', 's03') and k not in l]
assert not faltan, faltan
# chequeo de montos contra ep02_numeros.py
assert 75000 - 45000 - 4000 - 876 - 500 - 222 - 3500 - 296 - 106 - 800 - 2800 - 2000 == 14900
assert sum(a for *_, a in MES) == -5959 and 14900 + 3821 == 18721 and round(13 - 4.16 - .8 * .49, 2) == 8.45   # 8 de cada 10 pagan con tarjeta
json.dump({'secciones': secciones, 'lineas': l}, open(f'{AQ}/guiones/ep02_plan_n1.json', 'w'), ensure_ascii=False, indent=1)
n = sum(len(v['toma']) if isinstance(v['toma'], list) else 1 for v in l.values()) + 2
print('ok', len(l), 'líneas ·', n, 'cortes')
