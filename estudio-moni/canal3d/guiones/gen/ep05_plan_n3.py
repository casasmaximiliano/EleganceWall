# EP05 (coffee shop, Pittsburgh) · plan de tomas y HUD de las secciones 7–9: HIDDEN COST #3 (impuestos) · YEAR ONE · LEVEL 7 y final.
# Genera guiones/ep05_plan_n3.json. Montos: guiones/ep05_numeros.py (se corre y se compara). Voz: voz/ep05/lineas.json (si cambian los cortes, volver a correr).
# Tomas: escenas/ep05_n3.js (e5c_*). p.ev = segundos desde el inicio de la toma hasta la palabra.
import json, os, subprocess, sys
AQ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hora_pausas import reloj
SAL = subprocess.run([sys.executable, f'{AQ}/guiones/ep05_numeros.py'], capture_output=True, text=True, check=True).stdout
for x in ('Feb', '43,929', 'saldo 43768', 'capital pagado 6232', 'deducciones 11114', 'base 24947', 'SE 3525 PA 766 PGH 748', '5039', 'pedidos 29430', 'ventas 206010', 'GANANCIA 29829',
          "'Ingredients': -61803", "'Card fees': -8256", "'Staff': -48048", "'Loan payment': -11424", "'The dead machine': -1650", 'LIMPIO 24790 | empleado 34322', 'POR HORA 8.44',
          'OPCIÓN 1 36000 - 28028 = 7972', 'OPCIÓN 2 49891 - 20020 = 29871 | dif 21899'):
    assert x in SAL, x
LIN = {f"s{r['sec']:02d}_l{r['n']:02d}": r for r in json.load(open(f'{AQ}/voz/ep05/lineas.json')) if r['sec'] >= 7}
segp = reloj(LIN, f'{AQ}/voz/ep05')

AZ, ORO, VERDE, ROJO = '#5AA9E6', '#F5B83D', '#2FAE74', '#E4513F'
def sub(en, es): return {"en": en, "es": es}
def at(k, w, antes=.05): return round(max(0, segp(k, w) - antes) / LIN[k]['dur'], 4)          # fracción de la línea en la palabra
def SUBS(k, *ps): return [{**sub(en, es), 'desde': at(k, w) if w else 0} for w, en, es in ps]
def T(k, v=None, en=0, **p): return {"k": "e5c_" + k, "p": {**({"v": v} if v else {}), **p}, "en": en}
def cortes(k, *tomas):
    """tomas: (palabra|None, toma, vista, {palabra_del_evento}) → lista de tomas; el corte cae en la palabra y ev se mide desde ahí"""
    out = []
    for w, toma, v, *resto in tomas:
        en = 0 if w is None else at(k, w, .15)
        p = {}
        if resto: p['ev'] = round(max(.2, segp(k, resto[0]) - en * LIN[k]['dur'] + (.12 if w is None else 0)), 2)
        out.append(T(toma, v, en, **p))
    return out
def sfx(s, k=None, w=None, gan=-12, **kw): return {"s": s, "gan": gan, **({"en": at(k, w)} if w else {"en": 0}), **kw}
def quien(ing, esp, icon): return {"c": "etiqueta", "mode": "lower", "name": sub(ing, esp), "icon": icon, "color": AZ, "en": 0.02, "hasta": "fin", "at": {"x": 90, "y": 690}}
def rec(id, k, w, hasta, title, icon, x, y, s, max=6):
    return {"c": "recibo", "id": id, "en": at(k, w), "mas": -.3, "hasta": hasta, "icon": icon, "no": "0509", "max": max, "width": 640, "title": title, "states": [{"t": 0, "mode": "big", "x": x, "y": y, "s": s}]}
def rl(id, k, w, icon, ing, esp, v): return {"c": "recibo_linea", "id": id, "icon": icon, "label": sub(ing, esp), "amount": v, "en": at(k, w)}

L = {}
# ===================== 7 · HIDDEN COST #3: THE TAX
k = 's07_l00'
L[k] = {"toma": cortes(k, (None, 'primavera', 'calle'), ('a day', 'primavera', 'mesas'), ('March', 'primavera', 'fila'), ('April', 'primavera', 'mejor'), ('your best', 'primavera', 'calle'), ('six thousand', 'primavera', 'mejor')),
    "sub": SUBS(k, (None, 'February: 72 orders a day', 'Febrero: 72 pedidos por día'), ('March', 'March: 94 a day', 'Marzo: 94 por día'), ('April', 'April: 108 a day', 'Abril: 108 por día'), ('six thousand', 'Best month: +$6,261', 'El mejor mes: +$6,261')),
    "hud": [{"c": "barras", "en": at(k, 'six thousand'), "mas": -.95, "hasta": "fin", "x": 1590, "y": 265, "w": 540, "h": 430,
             "items": [{"v": 1272, "icon": "flower", "label": "FEB", "color": AZ}, {"v": 4321, "icon": "flower", "label": "MAR", "color": VERDE}, {"v": 6261, "icon": "star", "label": "APR", "color": ORO}]}],
    "caja": [{"v": 33347, "en": at(k, 'February')}, {"v": 37668, "en": at(k, 'March')}, {"v": 43929, "en": at(k, 'six thousand')}],
    "sfx": [sfx("monedas", k, 'March'), sfx("ka_ching", k, 'six thousand', -10)]}
k = 's07_l01'
L[k] = {"toma": cortes(k, (None, 'cierre', 'ancho'), ('The account', 'cierre', 'cuenta', 'forty-three')),
    "sub": SUBS(k, (None, 'Twelve months', 'Doce meses'), ('forty-three', 'In the account: $43,929', 'En la cuenta: $43,929')), "sfx": [sfx("ding", k, 'forty-three')]}
k = 's07_l02'
L[k] = {"toma": cortes(k, (None, 'cierre', 'june'), ('You still', 'cierre', 'deuda', 'forty-three'), ('seven hundred', 'cierre', 'nada')),
    "sub": SUBS(k, (None, 'Cute.', 'Qué tierna.'), ('You still', 'You still owe the bank', 'Todavía le debés al banco'), ('forty-three', 'You owe: $43,768', 'Debés: $43,768')),
    "hud": [quien('JUNE', 'JUNE', 'staff')]}
k = 's07_l03'
L[k] = {"toma": cortes(k, (None, 'cierre', 'pilas'), ('the same', 'cierre', 'shock')), "sub": sub('$43,929 vs $43,768', '$43,929 contra $43,768'), "pausa": 1.3,
    "sfx": [sfx("golpe_grave", k, 'same height', -10)]}
k = 's07_l04'
L[k] = {"toma": cortes(k, (None, 'sobre', 'desliza'), ('Nobody', 'sobre', 'tu'), ('There is no', 'sobre', 'recibo'), ("There's just", 'sobre', 'sobra')),
    "sub": SUBS(k, (None, 'Who takes taxes out of your pay?', '¿Quién te retiene los impuestos?'), ('Nobody', 'Nobody has.', 'Nadie.'), ('There is no', 'There is no pay.', 'No hay sueldo.'), ("There's just", "Just whatever's left.", 'Solo lo que sobra.')),
    "hud": [{"c": "ocultos", "en": at(k, 'taxes'), "hasta": 2.6, "ts": [0, 0, 0], "y": 16, "dx": 600, "revela": [{"n": 1, "t": 0, "icon": "build"}, {"n": 2, "t": 0, "icon": "repair"}, {"n": 3, "linea": k, "en": at(k, 'taxes'), "icon": "receipt"}]}],
    "sfx": [{"s": "stinger_costo", "en": at(k, 'taxes'), "gan": -8}]}
k = 's07_l05'
L[k] = {"toma": cortes(k, (None, 'contador', 'sello', 'accountant'), ('writes', 'contador', 'maquina', 'slowly'), ('adds back', 'contador', 'suma', 'you paid'), ('and calls', 'contador', 'total', 'twenty-four')),
    "sub": SUBS(k, (None, 'For taxes, your accountant…', 'Para los impuestos, tu contador…'), ('writes', 'writes the equipment off slowly', 'descuenta los equipos de a poco'), ('adds back', 'adds back the loan you paid: $6,232', 'suma lo que pagaste del préstamo: $6,232'), ('twenty-four', 'Taxable profit: $24,947', 'Ganancia imponible: $24,947')),
    "sfx": [sfx("sello", k, 'accountant', -9), sfx("pop", k, 'adds back'), sfx("pop", k, 'twenty-four', -9)]}
TAX = sub('THE TAX BILL', 'LOS IMPUESTOS')
k = 's07_l06'
L[k] = {"toma": cortes(k, (None, 'dolar', 'dolar'), ('take fifteen', 'dolar', 'quince', 'fifteen'), ('of a little', 'dolar', 'noventa', 'ninety-two'), ('on each', 'dolar', 'frascos'), ('Three thousand', 'dolar', 'monto', 'Three thousand')),
    "sub": SUBS(k, (None, 'Social Security + Medicare', 'Seguridad Social + Medicare'), ('fifteen point', '15.3%', '15,3%'), ('of a little', '…of a little over 92¢ of each dollar', '…de un poco más de 92 ¢ de cada dólar'), ('Three thousand', '−$3,525', '−$3,525')),
    "hud": [rec("e5c_tax", k, 'Three thousand', "linea:s07_l09", TAX, "receipt", 1640, 40, .62, 4), rl("e5c_tax", k, 'Three thousand', "percent", "Self-employment 15.3%", "Autónomos 15,3%", -3525)],
    "sfx": [sfx("impresora", k, 'Three thousand', -13)]}
k = 's07_l07'
L[k] = {"toma": cortes(k, (None, 'estado', 'pa'), ('seven hundred sixty', 'estado', 'pafajo', 'seven hundred sixty'), ('Pittsburgh', 'estado', 'pgh'), ('seven hundred forty', 'estado', 'pghfajo', 'seven hundred forty')),
    "sub": SUBS(k, (None, 'Pennsylvania: 3.07%', 'Pennsylvania: 3,07%'), ('seven hundred sixty', '−$766', '−$766'), ('Pittsburgh', 'Pittsburgh: 3%', 'Pittsburgh: 3%'), ('seven hundred forty', '−$748', '−$748')),
    "hud": [rl("e5c_tax", k, 'seven hundred sixty', "house", "Pennsylvania 3.07%", "Pennsylvania 3,07%", -766), rl("e5c_tax", k, 'seven hundred forty', "store", "Pittsburgh 3%", "Pittsburgh 3%", -748)],
    "sfx": [sfx("monedas", k, 'seven hundred sixty'), sfx("monedas", k, 'seven hundred forty')]}
k = 's07_l08'
L[k] = {"toma": cortes(k, (None, 'total', 'cae', 'Five thousand'), ('before', 'total', 'tu')),
    "sub": SUBS(k, (None, 'Total: −$5,039', 'Total: −$5,039'), ('before', 'before federal income tax', 'antes del impuesto federal')), "sfx": [sfx("golpe_grave", k, 'Five', -10)]}
k = 's07_l09'
L[k] = {"toma": cortes(k, (None, 'retrato', 'mira', 'insult'), ('six thousand', 'retrato', 'manda', 'six thousand'), ("isn't", 'retrato', 'gasto', 'expense'), ('You owe tax', 'retrato', 'banco', 'money')),
    "sub": SUBS(k, (None, "And here's the insult.", 'Y acá viene el insulto.'), ('six thousand', '$6,232 paid on the loan', '$6,232 pagados del préstamo'), ("isn't", "isn't an expense", 'no son un gasto'), ('You owe tax', 'You pay tax on money the bank has', 'Pagás impuesto por plata del banco')),
    "sfx": [sfx("sello", k, 'expense', -8), sfx("whoosh", k, 'You owe tax', -13)], "pausa": 1.0}

# ===================== 8 · YEAR ONE
YR = sub('YEAR ONE', 'AÑO UNO')
def pyl(k, w): return rec("e5c_pyl", k, w, "linea:s08_l04", YR, "receipt", 1680, 30, .56, 6)
def rp(k, w, icon, ing, esp, v): return rl("e5c_pyl", k, w, icon, ing, esp, v)
k = 's08_l00'
L[k] = {"toma": cortes(k, (None, 'anio', 'barra'), ('Twenty-nine', 'anio', 'tazas', 'orders'), ('Two hundred', 'anio', 'ventas', 'Two hundred')),
    "sub": SUBS(k, (None, 'One year.', 'Un año.'), ('Twenty-nine', '29,430 orders', '29,430 pedidos'), ('Two hundred', 'Sales: $206,010', 'Ventas: $206,010')),
    "hud": [pyl(k, 'Two hundred'), rp(k, 'Two hundred', "income", "Sales", "Ventas", 206010)], "sfx": [sfx("ka_ching", k, 'Two hundred', -11)]}
k = 's08_l01'
L[k] = {"toma": cortes(k, (None, 'gasto', 'granos', 'sixty-one'), ('The card', 'gasto', 'tarjeta', 'eight thousand')),
    "sub": SUBS(k, (None, 'Ingredients', 'Ingredientes'), ('sixty-one', 'Ingredients: −$61,803', 'Ingredientes: −$61,803'), ('eight thousand', 'Card reader: −$8,256', 'Tarjetas: −$8,256')),
    "hud": [rp(k, 'sixty-one', "supplies", "Ingredients", "Ingredientes", -61803), rp(k, 'eight thousand', "percent", "Card fees", "Comisiones", -8256)], "sfx": [sfx("pop", k, 'sixty-one'), sfx("pop", k, 'eight thousand')]}
k = 's08_l02'
L[k] = {"toma": cortes(k, (None, 'gasto', 'equipo', 'forty-eight'), ('Rent', 'gasto', 'alquiler', 'twenty-four'), ('The loan', 'gasto', 'prestamo', 'eleven')),
    "sub": SUBS(k, (None, 'Your two people', 'Tus dos empleados'), ('forty-eight', 'Staff: −$48,048', 'Personal: −$48,048'), ('twenty-four', 'Rent: −$24,000', 'Alquiler: −$24,000'), ('eleven', 'Loan: −$11,424', 'Préstamo: −$11,424')),
    "hud": [rp(k, 'forty-eight', "staff", "Staff", "Personal", -48048), rp(k, 'twenty-four', "key", "Rent", "Alquiler", -24000), rp(k, 'eleven', "bank", "Loan", "Préstamo", -11424)],
    "sfx": [sfx("pop", k, 'forty-eight'), sfx("pop", k, 'twenty-four'), sfx("pop", k, 'eleven')]}
k = 's08_l03'
L[k] = {"toma": cortes(k, (None, 'gasto', 'luz', 'twenty-one'), ('The dead', 'gasto', 'maquina', 'sixteen'), ("What's left", 'gasto', 'queda', 'twenty-nine')),
    "sub": SUBS(k, (None, 'Utilities, insurance, everything else', 'Servicios, seguro y todo lo demás'), ('twenty-one', 'Everything else: −$21,000', 'Todo lo demás: −$21,000'), ('sixteen', 'Dead machine: −$1,650', 'La máquina muerta: −$1,650'), ('twenty-nine', 'Left for you: $29,829', 'Te quedan: $29,829')),
    "hud": [rp(k, 'twenty-one', "power", "Utilities", "Servicios", -9000), rp(k, 'twenty-one', "supplies", "Other", "Otros", -12000), rp(k, 'sixteen', "repair", "Dead machine", "Máquina", -1650)],
    "sfx": [sfx("pop", k, 'twenty-one'), sfx("golpe_grave", k, 'sixteen', -13), sfx("ding", k, 'twenty-nine', -9)]}
k = 's08_l04'
L[k] = {"toma": cortes(k, (None, 'horas', 'reloj', 'sixty-eight'), ("That's eight", 'horas', 'tu', 'eight dollars'), ('June makes', 'horas', 'june', 'fourteen'), ('Russ paid', 'horas', 'russ', 'seventeen')),
    "sub": SUBS(k, (None, '68 hours a week', '68 horas por semana'), ('eight dollars', 'You: $8.44 an hour', 'Vos: $8.44 la hora'), ('June makes', 'June: $14', 'June: $14'), ('Russ paid', 'Russ paid you: $17', 'Russ te pagaba: $17')),
    "sfx": [sfx("tic_tac", k, None, -14), sfx("golpe_grave", k, 'eight dollars', -8), sfx("pop", k, 'fourteen'), sfx("pop", k, 'seventeen')]}
k = 's08_l05'
L[k] = {"toma": cortes(k, (None, 'recibo_june', 'muestra'), ('in your own', 'recibo_june', 'tu')), "sub": sub('Lowest paid in your own shop', 'La peor paga de tu propio local'), "sfx": [sfx("whoosh", k, None, -15)]}
k = 's08_l06'
L[k] = {"toma": cortes(k, (None, 'comparar', 'viejo'), ('thirty-four', 'comparar', 'pilavieja', 'thirty-four'), ('Your shop', 'comparar', 'pilas', 'twenty-four')),
    "sub": SUBS(k, (None, 'After Social Security, state and city taxes', 'Después de Seguridad Social, estado y ciudad'), ('thirty-four', 'Old job: $34,322', 'Trabajo viejo: $34,322'), ('Your shop', 'Your shop paid…', 'Tu local te pagó…'), ('twenty-four', 'Your shop: $24,790', 'Tu local: $24,790')),
    "sfx": [sfx("pop", k, 'thirty-four'), sfx("golpe_grave", k, 'twenty-four', -11)]}
k = 's08_l07'
L[k] = {"toma": cortes(k, (None, 'puerta', 'puerta'), ('that door', 'puerta', 'maquina')), "pausa": 2.0, "sfx": [sfx("click_luz", k, 'unlocking', -10)]}

# ===================== 9 · LEVEL 7 · THE OFFER
k = 's09_l00'
L[k] = {"toma": cortes(k, (None, 'lunes', 'reloj', 'Six'), ('Russ walks', 'lunes', 'entra'), ('your old', 'lunes', 'apoya', 'keys')),
    "sub": SUBS(k, (None, 'The next Monday. 6:02.', 'El lunes siguiente. 6:02.'), ('Russ walks', 'Russ walks in…', 'Entra Russ…'), ('and sets', 'and sets your old keys down', 'y deja tus llaves viejas')),
    "sfx": [sfx("puerta_campanita", k, 'Six', -9), sfx("monedas", k, 'keys', -10)]}
k = 's09_l01'
L[k] = {"toma": cortes(k, (None, 'russ', 'habla'), ("He's not", 'russ', 'corey'), ('My doctor', 'russ', 'medico', 'doctor')), "hud": [quien('RUSS', 'RUSS', 'you')]}
k = 's09_l02'
L[k] = {"toma": cortes(k, (None, 'russ', 'ofrece'), ('Thirty-six', 'russ', 'sueldo', 'Thirty-six'), ('Corey works', 'russ', 'mando', 'under'), ('Or I', 'russ', 'candado', 'June')),
    "sub": SUBS(k, (None, 'Run mine too.', 'Manejá el mío también.'), ('Thirty-six', '$36,000 a year', '$36,000 por año'), ('Corey works', 'Corey works under you', 'Corey trabaja a tu cargo'), ('Or I', 'Or I lock the door in June', 'O cierro en junio')),
    "hud": [quien('RUSS', 'RUSS', 'you')]}
k = 's09_l03'
L[k] = {"toma": cortes(k, (None, 'uno', 'llaves', 'keys'), ('He pays', 'uno', 'cobra', 'thirty-six'), ('You spend', 'uno', 'cubre', 'twenty-eight'), ("You're up", 'uno', 'resta', 'seven thousand'), ('running', 'uno', 'dos'), ('and Corey', 'uno', 'corey', 'insurance')),
    "sub": SUBS(k, (None, 'Option 1: you take the keys', 'Opción 1: agarrás las llaves'), ('thirty-six', 'He pays you $36,000', 'Te paga $36,000'), ('twenty-eight', 'Extra staff: −$28,028', 'Personal extra: −$28,028'), ('seven thousand', "You're up $7,972 a year", 'Ganás $7,972 más por año'), ('running', 'running two places', 'manejando dos locales'), ('and Corey', 'Corey keeps his job and insurance', 'Corey conserva trabajo y seguro')),
    "hud": [rec("e5c_op1", k, 'thirty-six', "linea:s09_l04", sub('OPTION 1', 'OPCIÓN 1'), "key", 1650, 40, .58), rl("e5c_op1", k, 'thirty-six', "income", "Salary", "Sueldo", 36000), rl("e5c_op1", k, 'twenty-eight', "staff", "Extra staff", "Personal extra", -28028)],
    "sfx": [sfx("monedas", k, 'thirty-six'), sfx("pop", k, 'twenty-eight'), sfx("ka_ching", k, 'seven thousand', -11)]}
k = 's09_l04'
L[k] = {"toma": cortes(k, (None, 'dos', 'no'), ('His door', 'dos', 'cierra'), ('thirty', 'dos', 'cruzan', 'thirty'), ('After one', 'dos', 'ayuda', 'helper'), ("that's twenty-nine", 'dos', 'pila', 'twenty-nine'), ('And his', 'dos', 'cartel', 'sign')),
    "sub": SUBS(k, (None, 'Option 2: you say no', 'Opción 2: decís que no'), ('His door', 'His door closes', 'Su puerta cierra'), ('and in this', 'In this story: 30 regulars cross daily', 'En esta historia: cruzan 30 habituales por día'), ('After one', 'One more helper', 'Un ayudante más'), ('twenty-nine', '+$29,871 a year', '+$29,871 por año'), ('And his', 'And his sign comes down', 'Y su cartel se baja')),
    "hud": [rec("e5c_op2", k, 'thirty', "linea:s09_l05", sub('OPTION 2', 'OPCIÓN 2'), "flag", 1650, 40, .58), rl("e5c_op2", k, 'thirty', "income", "30 orders/day", "30 pedidos/día", 49891), rl("e5c_op2", k, 'twenty-nine', "staff", "Extra staff", "Personal extra", -20020)],
    "sfx": [sfx("drain", k, 'His door', -13), sfx("puerta_campanita", k, 'cross', -13), sfx("ka_ching", k, 'twenty-nine', -11), sfx("golpe_grave", k, 'sign', -8)]}
k = 's09_l05'
L[k] = {"toma": cortes(k, (None, 'dif', 'numero', 'twenty-two'), ("That's what", 'dif', 'mira'), ('the man', 'dif', 'vidrio')),
    "sub": SUBS(k, (None, 'The difference…', 'La diferencia…'), ('twenty-two', '$21,899 a year', '$21,899 por año'), ("That's what", 'the price of saving your replacement', 'el precio de salvar a tu reemplazo')), "sfx": [sfx("pop", k, 'twenty-two', -9)]}
k = 's09_l06'
L[k] = {"toma": cortes(k, (None, 'eleccion', 'llaves'), ('One,', 'eleccion', 'uno'), ('Two,', 'eleccion', 'dos'), ('Put your', 'eleccion', 'numero')),
    "hud": [{"c": "pregunta", "en": at(k, 'Put your'), "mas": -.1, "hasta": "fin", "y": 350, "icon": "key", "q": sub('Would you take the keys?', '¿Agarrarías las llaves?'), "disclaimer": False, "options": [{"icon": "check", "color": VERDE}, {"icon": "x", "color": ROJO}]}],
    "sub": SUBS(k, (None, 'So would you?', '¿Vos qué harías?'), ('One,', '1: take the keys', '1: agarrás las llaves'), ('Two,', '2: let the door close', '2: dejás que cierre'), ('Put your', 'Comment 1 or 2', 'Comentá 1 o 2')),
    "sfx": [sfx("pop", k, 'One,'), sfx("pop", k, 'Two,'), sfx("ding", k, 'Put your', -10)], "pausa": .9}
k = 's09_l07'
L[k] = {"toma": cortes(k, (None, 'corey', 'asoma')), "sfx": [sfx("puerta_campanita", k, None, -8)]}
k = 's09_l08'
L[k] = {"toma": cortes(k, (None, 'corey', 'habla'), ('will you', 'corey', 'bebe')), "hud": [quien('COREY', 'COREY', 'you')], "pausa": .6}
k = 's09_l09'
# la pausa larga es el momento mudo: JUNE cruza los brazos, TÚ descuelga un delantal y se lo tira a la cara
P9, D9 = 3.2, LIN[k]['dur']
L[k] = {"toma": [T('final', 'larga'), T('final', 'june', round((D9 + .1) / D9, 3)), T('final', 'descuelga', round((D9 + 1.0) / D9, 3)), T('final', 'vuela', round((D9 + 2.0) / D9, 3), ev=.65)],
    "pausa": P9, "sfx": [{"s": "whoosh", "en": 1.0, "mas": 2.25, "gan": -9}, {"s": "pop", "en": 1.0, "mas": 2.7, "gan": -8}],
    "hud": [{"c": "fuentes", "en": .1, "hasta": "linea:s09_l10", "bottom": 70, "text": sub('Illustrative story · Not financial advice', 'Historia ilustrativa · No es asesoramiento financiero')}]}
k = 's09_l10'
L[k] = {"toma": cortes(k, (None, 'final', 'sonrisa'), ('Fifteen', 'final', 'quince', 'Fifteen'), ('This time', 'final', 'mano')),
    "sub": SUBS(k, (None, 'Sure.', 'Claro.'), ('Fifteen', '$15 an hour.', '$15 la hora.'), ('This time', "This time, you're paying.", 'Esta vez pagás vos.')),
    "sfx": [sfx("ka_ching", k, 'paying', -9), sfx("puerta_campanita", k, 'paying', -12)], "pausa": -.9}   # corte seco: el video termina acá

S = {"7": {"musica": "tema_tension", "musica_gan": -4, "antes": {"dur": 2.4, "toma": "e5c_buzon", "p": {},
          "hud": [{"c": "nivel", "n": 6, "icon": "receipt", "sub": sub('HIDDEN COST #3', 'COSTO OCULTO #3'), "of": 7}],
          "sfx": [{"s": "whoosh"}, {"s": "stinger_nivel", "mas": .1}, {"s": "sello", "mas": .75, "gan": -9}]}},
     "8": {"musica": "tema_apertura", "musica_gan": -6},
     "9": {"musica": "tema_cierre", "musica_gan": -4, "antes": {"dur": 2.4, "toma": "e5c_lunes", "p": {"v": "calle"},
          "hud": [{"c": "nivel", "n": 7, "icon": "key", "sub": sub('THE OFFER', 'LA OFERTA'), "of": 7}],
          "sfx": [{"s": "whoosh"}, {"s": "stinger_nivel", "mas": .1}]}}}

assert set(L) == set(LIN), set(LIN) ^ set(L)
json.dump({"opciones": {"cerrar_en_corte": True, "caja_fuera_al_final": True}, "secciones": S, "lineas": L}, open(f'{AQ}/guiones/ep05_plan_n3.json', 'w'), ensure_ascii=False, indent=1)
n = sum(len(v['toma']) for v in L.values()); d = sum(r['dur'] for r in LIN.values())
print(f'{len(L)} líneas · {n} tomas + 2 de nivel · voz {d:.0f} s · {d / n:.2f} s por toma')
