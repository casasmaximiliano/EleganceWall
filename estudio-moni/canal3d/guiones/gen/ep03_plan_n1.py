# genera guiones/ep03_plan_n1.json (EP03 · secciones 0-3: COLD OPEN, THE PREMISE, LEVEL 1 THE DEAL, LEVEL 2 OPENING MONTH)
# Montos: guiones/ep03_numeros.py. Caja: 60,000 → 13,500 (pagás 46,500) → 28,500 (se suman los 15,000 para la caja que trae el préstamo) → 32,087 (marzo +3,587).
# Tiempos: at(línea, palabra) usa las frases con hora real de voz/ep03/trans_*.json (cuenta las pausas); si no encuentra la línea ahí, reparte por el texto.
import json, os, re, glob, difflib, sys
AQ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
LIN = {f"s{r['sec']:02d}_l{r['n']:02d}": r for r in json.load(open(f'{AQ}/voz/ep03/lineas.json'))}
VERDE, ROJO, ORO, AZUL = '#2FAE74', '#E4513F', '#F5B83D', '#5AA9E6'
S = lambda en, es: {'en': en, 'es': es}
norm = lambda s: re.sub(r'[^a-z0-9 ]', '', s.lower().replace('-', ' ')).strip()

# ---------------- hora real de cada frase dentro de su línea
MAL = {'over 10 years 625240': 'over ten years six hundred twenty five thousand two hundred forty dollars', 'one hundred fifty three thousand seven hundred thirty seven': 'but rent', 'tennis': 'denise', 'four thousand five hundred forty five amo': 'four thousand five hundred forty five a month'}   # frases que la transcripción oyó mal
SEG = [(kt, *map(float, k.split('-')), MAL.get(norm(v), norm(v))) for kt, f in enumerate(sorted(glob.glob(f'{AQ}/voz/ep03/trans_*.json'))) for k, v in json.load(open(f)).items()]
def tramos(k):   # [(t0, t1, letras)] relativos al inicio de la línea
    r = LIN[k]; o = norm(r['texto']); mejor = None
    for i in range(len(SEG)):
        j, ac = i, ''
        while j < len(SEG) and SEG[j][0] == SEG[i][0] and SEG[j][2] - SEG[i][1] < r['dur'] + .5: ac = (ac + ' ' + SEG[j][3]).strip(); j += 1
        if j == i or ac[:3] != o[:3] and o[:3] != 'buy': continue
        q = difflib.SequenceMatcher(None, ac, o, autojunk=False).ratio()
        if q > .85 and abs((SEG[j - 1][2] - SEG[i][1]) - r['dur']) < .8 and (mejor is None or q > mejor[0]): mejor = (q, i, j)
    if not mejor: return None
    _, i, j = mejor; dif = (r['dur'] - (SEG[j - 1][2] - SEG[i][1])) / 2
    return [(SEG[x][1] - SEG[i][1] + dif, SEG[x][2] - SEG[i][1] + dif, len(SEG[x][3])) for x in range(i, j)]
TR = {k: tramos(k) for k in LIN if k < 's04'}
def seg(k, w):   # segundo de la línea k en que empieza la palabra w
    r = LIN[k]; t = r['texto'].lower(); i = t.find(w.lower()); assert i >= 0, f'{k}: no está «{w}» en «{r["texto"]}»'
    a, tot = len(norm(t[:i])), len(norm(t)); T_ = TR.get(k)
    if not T_: return r['dur'] * a / tot
    c = a / tot * sum(x[2] for x in T_)
    for n, (t0, t1, L) in enumerate(T_):
        if c < L - 1.5 or n == len(T_) - 1: return max(0, min(r['dur'], t0 + (t1 - t0) * max(0, min(1, c / L))))
        c -= L
# seg() manda en los CORTES de toma (no tocar: cambia el edl); segp() mide con las pausas reales del .wav y manda en montos, subtítulos y sonidos
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hora_pausas import reloj
segp = reloj({k: v for k, v in LIN.items() if k < 's04'}, f'{AQ}/voz/ep03')
def at(k, w, mas=0.0, s=None): return {'en': round((s or segp)(k, w) / LIN[k]['dur'], 4), 'mas': mas}
def hasta(k, w0, w1): return round(seg(k, w1) - (segp(k, w0) if w0 else 0) - .2, 2)
def SUBS(k, *ps): return [{'en': en, 'es': es, 'desde': round(max(0, segp(k, w) - .05) / LIN[k]['dur'], 4) if w else 0} for w, en, es in ps]   # subtítulo por partes: cada monto entra al decirlo

# ---------------- atajos (todos reciben la línea como primer argumento)
P_ = lambda k, **p: {'k': k, 'p': p} if p else {'k': k}
def T(k, *c):   # T('s02_l02', P_('a'), ('palabra', P_('b', v='x')), ...)
    return [{**x, 'en': 0} if isinstance(x, dict) else {**x[1], 'en': round(max(0, seg(k, x[0]) - .1) / LIN[k]['dur'], 4)} for x in c]
def CO(k, w, xy, dx, dy, icon, text=None, color=None, h='fin', **a): return {'c': 'callout', **at(k, w, .1), 'hasta': h, 'at': {'x': xy[0], 'y': xy[1]}, 'dx': dx, 'dy': dy, 'icon': icon, **({'text': text} if text else {}), **({'color': color} if color else {}), **a}
def FX(k, s, w=None, gan=-9, mas=0.0, **a): return {'s': s, **(at(k, w, mas, seg if s == 'whoosh' else None) if w else {'en': 0, 'mas': mas}), 'gan': gan, **a}
def LAB(n, sub, icon, y=690, **a): return {'c': 'etiqueta', 'mode': 'lower', 'name': n, 'sub': sub, 'icon': icon, 'at': {'x': 90, 'y': y}, 'en': .03, 'hasta': 'fin', **a}
def REC(i, no, icon, titulo, n, x=1480, y=130, s=.78, h='fin', w=560): return {'c': 'recibo', 'id': i, 'en': 0, 'hasta': h, 'icon': icon, 'no': no, 'max': n, 'width': w, 'title': titulo, 'states': [{'t': 0, 'mode': 'big', 'x': x, 'y': y, 's': s}]}
def RL(k, i, w, icon, label, amount, mas=.1): return {'c': 'recibo_linea', 'id': i, 'icon': icon, 'label': label, 'amount': amount, **at(k, w, mas)}
OCU = {'c': 'ocultos', 'en': 0, 'hasta': 'fin', 'ts': []}
nivel = lambda n, icon, en, es, toma, p: {'dur': 2.4, 'toma': toma, 'p': p, 'hud': [{'c': 'nivel', 'n': n, 'icon': icon, 'sub': S(en, es), 'of': 7}], 'sfx': [{'s': 'whoosh'}, {'s': 'stinger_nivel', 'mas': .1}]}

secciones = {
 '0': {'musica': 'tema_apertura', 'musica_gan': -3},
 '1': {'musica': 'tema_verano', 'musica_gan': -5},
 '2': {'musica': 'tema_construccion', 'musica_gan': -2, 'antes': nivel(1, 'key', 'THE DEAL · $440,000', 'EL TRATO · $440,000', 'e3a_fachada', {'v': 'orbita'})},
 '3': {'musica': 'tema_apertura', 'musica_gan': -2, 'antes': nivel(2, 'calendar', 'OPENING MONTH · MARCH', 'EL PRIMER MES · MARZO', 'e3a_local', {'v': 'manana'})},
}
l = {}
def linea(k, *tomas, sub=None, hud=(), sfx=(), caja=(), **a):
    l[k] = {'toma': T(k, *tomas), **({'sub': sub if isinstance(sub, list) else S(*sub)} if sub else {}), **({'hud': list(hud)} if hud else {}), **({'caja': list(caja)} if caja else {}), **({'sfx': list(sfx)} if sfx else {}), **a}

# ---------------- 0 · COLD OPEN
k = 's00_l00'; linea(k, P_('e3a_tubos'),
    hud=[{'c': 'gancho', 'en': 0, 'mas': -.3, 'hasta': 'fin', 'y': 300, 'amount': 60000, 'icon': 'piggy', 'then': ['key', 'arrow', 'question']}],
    sfx=[FX(k, 'golpe_grave', gan=-5, mas=-.25)] + [FX(k, 'click_luz', gan=-8 - i, mas=-.1 + i * .34) for i in range(5)])
k = 's00_l01'; linea(k, P_('e3a_local', v='ola'), sub=('“Buy a laundromat. Passive income.”', '“Comprá una lavandería. Ingreso pasivo.”'), caja=[{'v': 60000, 'en': 0}], sfx=[FX(k, 'ding', gan=-9), FX(k, 'whoosh', 'The machines', -13)])
k = 's00_l02'; linea(k, P_('e3a_fachada', v='llega'), sub=('A laundromat in Columbus, Ohio', 'Una lavandería en Columbus, Ohio'),
    hud=[CO(k, 'laundromat', (1010, 560), 470, -130, 'store', '$440,000', ROJO)], sfx=[FX(k, 'whoosh', gan=-12), FX(k, 'pop', 'laundromat', -8)])
k = 's00_l03'; linea(k, P_('e3a_tu_cu', v='llaves'), sub=SUBS(k, ('sixty', "Your $60,000 + the bank's money", 'Tus $60,000 + la plata del banco')), sfx=[FX(k, 'monedas', gan=-10), FX(k, 'pop', 'the bank', -9)])
k = 's00_l04'; linea(k, P_('e3a_teaser', v='llave'), ('in the listing', P_('e3a_teaser', v='forzada')), ('One of them', P_('e3a_teaser', v='reloj')), hud=[OCU],
    sfx=[FX(k, 'tic_tac', gan=-12, hasta=4.6), FX(k, 'pop', gan=-7, mas=.15), FX(k, 'pop', 'in the listing', -7), FX(k, 'pop', 'One of them', -7), FX(k, 'golpe_grave', 'is you', -9)])
k = 's00_l05'; linea(k, P_('e3a_fachada', v='grua'), hud=[{'c': 'fuentes', 'en': .08, 'hasta': 'fin'}], sfx=[FX(k, 'whoosh', gan=-10, mas=.1)])

# ---------------- 1 · THE PREMISE
k = 's01_l00'; linea(k, P_('n1_cocina_noche'), ("You're on", P_('e3a_cocina', v='laptop')), sub=('January · a Sunday night', 'Enero · un domingo a la noche'), sfx=[FX(k, 'click_luz', gan=-10)])
k = 's01_l01'; linea(k, P_('e3a_cocina', v='cara'), ('A wash costs', P_('e3a_local', v='precio')), ('With the bigger', P_('e3a_local', v='secadoras')), sub=SUBS(k, ('A wash', 'What a wash costs', 'Cuánto cuesta un lavado'), ('three fifty', 'Wash: $3.50', 'Lavado: $3.50'), ('With the bigger', 'Bigger machines + the dryer', 'Máquinas más grandes + el secado'), ('six dollars', 'Average customer: $6.00', 'Cliente promedio: $6.00')),
    hud=[CO(k, 'three fifty', (700, 350), 460, 260, 'cash', S('$3.50 / wash', '$3.50 / lavado'), VERDE, h=hasta(k, 'three fifty', 'With the bigger')), CO(k, 'six dollars', (760, 420), 420, -190, 'income', S('$6.00 / customer', '$6.00 / cliente'), VERDE, mas=-.2)],
    sfx=[FX(k, 'pop', 'three fifty', -8), FX(k, 'ka_ching', 'six dollars', -10)])
k = 's01_l02'; linea(k, P_('e3a_nada'), ('Nobody returns', P_('e3a_nada', v='camisa')), sub=('No food. No chef. No returns.', 'Sin comida. Sin chef. Sin devoluciones.'), sfx=[FX(k, 'pop', gan=-9, mas=.3), FX(k, 'ding', 'Nobody returns', -10)])
k = 's01_l03'; linea(k, P_('e3a_maqueta', v='compra'), sub=('Buying one that already works', 'Comprar una que ya funciona'), sfx=[FX(k, 'monedas', gan=-11, mas=.8)])
k = 's01_l04'; linea(k, P_('e3a_mapa'), ('The seller', P_('e3a_cocina', v='semi')), sub=SUBS(k, (None, '30 washers', '30 lavarropas'), ('thirty dryers', '30 washers · 30 dryers', '30 lavarropas · 30 secarropas'), ('near the', '30 washers · 30 dryers · near the campus', '30 lavarropas · 30 secarropas · cerca del campus')), sfx=[FX(k, 'whoosh', gan=-12), FX(k, 'pop', gan=-8, mas=.9)])
k = 's01_l05'; linea(k, P_('e3a_cocina', v='lee', expr='wow'), sub=('“Semi-absentee”', '“Semiausente”: el dueño casi no va'), sfx=[FX(k, 'pop', 'You read', -13), FX(k, 'pop', 'three', -13), FX(k, 'pop', 'times', -13)])
k = 's01_l06'; linea(k, P_('e3a_celular'), ('Buy the', P_('e3a_celular', v='cerca')), ('check the cameras', P_('e3a_playa', v='cerca')), sub=('Buy the machines. Hire one person. Go to the beach.', 'Comprá las máquinas. Contratá a una persona. Andá a la playa.'), sfx=[FX(k, 'whoosh', gan=-14), FX(k, 'pop', 'Buy the', -12), FX(k, 'pop', 'hire one', -12), FX(k, 'whoosh', 'check the', -13)])
k = 's01_l07'; linea(k, P_('e3a_tapados'), sub=('3 hidden costs', '3 costos ocultos'), hud=[OCU], sfx=[FX(k, 'golpe_grave', gan=-9, mas=.1), FX(k, 'tic_tac', "But I'll", -13, hasta=2.2)])

# ---------------- 2 · LEVEL 1 · THE DEAL
k = 's02_l00'; linea(k, P_('e3a_frank'), sub=('Frank · owner for 14 years', 'Frank · dueño hace 14 años'), sfx=[FX(k, 'puerta_campanita', gan=-11)])
k = 's02_l01'; linea(k, P_('e3a_frank', v='habla'), ('I come by', P_('e3a_cuartos')), hud=[LAB('FRANK', S('SELLER', 'VENDEDOR'), 'store', hasta=hasta(k, None, 'I come by'))], sfx=[FX(k, 'monedas', 'I come by', -9)])
k = 's02_l02'; linea(k, P_('e3a_papel', v='libros'), ('A hundred twenty-four', P_('e3a_frank', v='dos')), ('before any loan', P_('e3a_tu_cu', expr='canchera', lado=-1)),
    sub=('Before any loan. Before paying an owner.', 'Antes del préstamo. Antes de pagarle a un dueño.'), sub_en=round(seg(k, 'before any loan') / LIN[k]['dur'], 3),
    hud=[CO(k, 'two hundred', (880, 560), 150, -230, 'income', '$291,600', VERDE, h=hasta(k, 'two hundred', 'A hundred twenty-four')),
         {**REC('e3a_lib', '0014', 'receipt', S("Frank's books", 'Los libros de Frank'), 2, x=1640, s=.7), **at(k, 'A hundred twenty-four', -.1)}, RL(k, 'e3a_lib', 'A hundred twenty-four', 'income', S('Sales', 'Ventas'), 291600, .15), RL(k, 'e3a_lib', 'A hundred twenty-four', 'cash', S('All costs', 'Todos los gastos'), -166748, 1.0)],
    sfx=[FX(k, 'impresora', 'two hundred', -9), FX(k, 'impresora', 'A hundred twenty-four', -9, mas=-.3), FX(k, 'ka_ching', 'fifty-two left', -12)])
k = 's02_l03'; linea(k, P_('e3a_maqueta', v='precio'), ('About three', P_('e3a_maqueta', v='veces')), sub=SUBS(k, ('four hundred', 'Price: $440,000', 'Precio: $440,000'), ('three and a half', 'About 3.5× the cash flow', 'Unas 3.5 veces la ganancia')),
    hud=[CO(k, 'three and a half', (1330, 400), -90, -270, 'scale', '3.5×', ORO)], sfx=[FX(k, 'sello', 'four hundred', -9), FX(k, 'pop', 'three and a half', -8)])
k = 's02_l04'; linea(k, P_('e3a_tu_facturas', v='ancho'), ('So you do', P_('e3a_papel', v='agua')), sub=('The standard test: his water bills', 'La prueba clásica: sus facturas de agua'), sfx=[FX(k, 'impresora', 'You check', -11)])
k = 's02_l05'; linea(k, P_('e3a_papel', v='lavados'), ('Four and a half', P_('e3a_local', v='frente')), ('It matches', P_('e3a_tu_facturas', v='cerca', expr='feliz')), sub=SUBS(k, ('forty-eight', '48,600 washes a year', '48,600 lavados por año'), ('Four and a half', '4.5 per machine, per day', '4.5 por máquina, por día')),
    hud=[CO(k, 'forty-eight', (880, 640), 120, -470, 'receipt', S('48,600 washes/yr', '48,600 lavados/año'), AZUL, h=hasta(k, 'forty-eight', 'Four and a half')), CO(k, 'Four and a half', (980, 470), 150, -300, 'clock', S('4.5 / machine / day', '4.5 / máquina / día'), AZUL, h=hasta(k, 'Four and a half', 'It matches')), CO(k, 'matches', (1180, 700), 260, -430, 'check', S('It matches', 'Coincide'), VERDE)],
    sfx=[FX(k, 'pop', 'forty-eight', -9), FX(k, 'pop', 'Four and a half', -9), FX(k, 'ding', 'matches', -8)])
k = 's02_l06'; linea(k, P_('e3a_papel', v='agua'), ('On January', P_('e3a_enero')), ('raised water', P_('e3a_papel', v='aumento', ev=.22)), ('On his volume', P_('e3a_tu_facturas', v='cerca')), ('a year Frank', P_('e3a_frank', v='hombros')),
    sub=SUBS(k, ('raised water', 'Water…', 'Agua…'), ('eighteen', 'Water +18%', 'Agua +18%'), ('eight.', 'Water +18% · sewer +8%', 'Agua +18% · cloaca +8%'), ('one thousand three', 'Water +18% · sewer +8% = −$1,348 a year', 'Agua +18% · cloaca +8% = −$1,348 por año')),
    hud=[{**CO(k, 'a year Frank', (1345, 470), 110, -200, 'alert', '−$1,348', ROJO, unit=S('/ year', '/ año')), **at(k, 'a year Frank', 0, seg)}], sfx=[FX(k, 'whoosh', 'On January', -12, mas=.4), FX(k, 'pop', 'eighteen', -8), FX(k, 'pop', 'eight.', -8), FX(k, 'drain', 'one thousand three', -10)])
k = 's02_l07'; linea(k, P_('e3a_banco'), sub=('An SBA loan', 'Un préstamo SBA (con garantía del Estado)'), sfx=[FX(k, 'puerta_campanita', gan=-13)])
k = 's02_l08'; linea(k, P_('e3a_banco', v='habla'), ('your lease', P_('e3a_maqueta', v='alquiler')), hud=[LAB('LOAN OFFICER', S('10% down', '10% de entrada'), 'bank', hasta=hasta(k, None, 'your lease')), CO(k, 'at least as long', (1240, 560), 160, 170, 'calendar', S('lease ≥ loan', 'alquiler ≥ préstamo'), AZUL)], sfx=[FX(k, 'pop', gan=-10, mas=.1), FX(k, 'sello', 'Ten years', -10)])
k = 's02_l09'; linea(k, P_('e3a_local', v='cambio'), ('the deal is', P_('e3a_papel', v='proyecto')), sub=SUBS(k, ('change machine', 'Price + $15,000 till', 'Precio + $15,000 de caja'), ('closing costs', 'Price + $15,000 till + $10,000 closing', 'Precio + $15,000 de caja + $10,000 de cierre'), ('four hundred', 'Price + $15,000 till + $10,000 closing = $465,000', 'Precio + $15,000 de caja + $10,000 de cierre = $465,000')),
    hud=[CO(k, 'change machine', (980, 330), -330, 40, 'coins', '$15,000', ORO, h=hasta(k, 'change machine', 'the deal is')), CO(k, 'four hundred', (1330, 640), 110, -300, 'receipt', '$465,000', ROJO)], sfx=[FX(k, 'monedas', 'change machine', -11), FX(k, 'sello', 'four hundred', -8)])
k = 's02_l10'; linea(k, P_('e3a_pilas', v='tuya'), ('The bank', P_('e3a_pilas', v='banco')), sub=SUBS(k, ('forty-six', 'You: $46,500', 'Vos: $46,500'), ('four hundred', 'You: $46,500 · Bank: $418,500', 'Vos: $46,500 · Banco: $418,500'), ('ten percent', 'You: $46,500 · Bank: $418,500 at 10%', 'Vos: $46,500 · Banco: $418,500 al 10%'), ('ten years', 'You: $46,500 · Bank: $418,500 at 10%, 10 years', 'Vos: $46,500 · Banco: $418,500 al 10%, 10 años')), caja=[{'v': 13500, **at(k, 'forty-six', .15)}],
    hud=[CO(k, 'forty-six', (980, 640), 420, -190, 'piggy', '−$46,500', ROJO, h=hasta(k, 'forty-six', 'The bank')), CO(k, 'four hundred', (1330, 500), 160, -190, 'bank', '$418,500', AZUL)], sfx=[FX(k, 'drain', 'forty-six', -9), FX(k, 'pop', 'four hundred', -8), FX(k, 'sello', 'at ten percent', -11)])
k = 's02_l11'; linea(k, P_('e3a_cuota'), sub=SUBS(k, ('five thousand', 'Loan: −$5,531 a month', 'Préstamo: −$5,531 por mes')), hud=[CO(k, 'five thousand', (1300, 600), 70, -330, 'loan', '−$5,531', ROJO, unit=S('/ month', '/ mes'))], sfx=[FX(k, 'sello', 'five thousand', -9)])
k = 's02_l12'; linea(k, P_('e3a_fachada', v='alquiler'), ('four thousand', P_('e3a_papel', v='alquiler')), ('Over ten', P_('e3a_papel', v='torre')), ('twenty-five thousand', P_('e3a_tu_cu', expr='shock')), ('With your', P_('e3a_papel', v='garantia')), sub=SUBS(k, ('four thousand', 'Rent: −$4,545 a month', 'Alquiler: −$4,545 por mes'), ('six hundred', 'Rent, 10 years: $625,240', 'Alquiler, 10 años: $625,240')),
    hud=[CO(k, 'four thousand', (1300, 230), 90, 60, 'key', '−$4,545', ROJO, h=hasta(k, 'four thousand', 'Over ten'), unit=S('/ month', '/ mes')), CO(k, 'six hundred', (1200, 480), 340, -230, 'receipt', '$625,240', ROJO, h=hasta(k, 'six hundred', 'With your'))],
    sfx=[FX(k, 'pop', 'four thousand', -9), FX(k, 'drain', 'six hundred', -10), FX(k, 'golpe_grave', 'personal', -8)])
k = 's02_l13'; linea(k, P_('e3a_pilas', v='poco', ev=.3), sub=SUBS(k, ('thirteen', 'Left of your own: $13,500', 'Te quedan, tuyos: $13,500')), sfx=[FX(k, 'monedas', 'thirteen', -10)])
k = 's02_l14'; linea(k, P_('e3a_pilas', v='queda', ev=.1), ('For doing', P_('e3a_playa')), sub=SUBS(k, (None, 'On paper, after the loan', 'En los papeles, después del préstamo'), ('fifty-eight', 'On paper: $58,480 a year', 'En los papeles: $58,480 por año')),
    hud=[CO(k, 'On paper', (700, 560), 110, -340, 'cash', '$124,852', VERDE, h=hasta(k, 'On paper', "Frank's store")), CO(k, "after the loan", (1480, 730), 40, 90, 'loan', '−$66,372', ROJO, h=hasta(k, 'after the loan', 'For doing')), CO(k, 'fifty-eight', (740, 560), 90, -340, 'star', '$58,480', VERDE, h=hasta(k, 'fifty-eight', 'For doing'), unit=S('/ year', '/ año'))],
    sfx=[FX(k, 'drain', 'after the loan', -12), FX(k, 'ka_ching', 'fifty-eight', -9), FX(k, 'whoosh', 'For doing', -13)])

# ---------------- 3 · LEVEL 2 · OPENING MONTH
k = 's03_l00'; linea(k, P_('e3a_fachada', v='persiana'), ('Denise has', P_('e3a_denise')), sub=SUBS(k, (None, 'March 1', '1 de marzo'), ('six.', 'March 1 · 6 a.m.', '1 de marzo · 6 de la mañana')), caja=[{'v': 28500, **at(k, 'You open', .1)}],
    hud=[CO(k, 'You open', (1330, 330), 60, 110, 'bank', S('$15,000 till', '$15,000 de caja'), ORO, h=hasta(k, 'You open', 'Denise has'))], sfx=[FX(k, 'whoosh', gan=-12), FX(k, 'monedas', 'You open', -13), FX(k, 'puerta_campanita', 'Denise has', -10)])
k = 's03_l01'; linea(k, P_('e3a_denise', v='habla'), ('Seventeen', P_('e3a_mania', v='diecisiete')), ('Frank knew', P_('e3a_mania', v='nueve')), hud=[LAB('DENISE', S('ATTENDANT', 'ENCARGADA'), 'staff', hasta=hasta(k, None, 'Seventeen'))], sfx=[FX(k, 'monedas', 'quarters', -12), FX(k, 'pop', 'leaks', -12), FX(k, 'monedas', 'Frank knew', -12)])
k = 's03_l02'; linea(k, P_('e3a_denise', v='dobla'), ('Forty hours', P_('e3a_denise', v='carro')), sub=SUBS(k, ('Forty hours', 'Denise: 40 hours a week', 'Denise: 40 horas por semana'), ('sixteen', 'Denise: 40 hours a week · $16.78 an hour', 'Denise: 40 horas por semana · $16.78 la hora')), hud=[CO(k, 'sixteen', (960, 430), 400, -190, 'staff', '$16.78 / h', ORO)], sfx=[FX(k, 'pop', 'sixteen', -9)])
k = 's03_l03'; linea(k, P_('e3a_sabado'), ('Seven hundred', P_('e3a_sabado', v='fila')), sub=SUBS(k, (None, 'First Saturday', 'Primer sábado'), ('a hundred eighteen', 'First Saturday: 118 washes', 'Primer sábado: 118 lavados'), ('Seven hundred', 'First Saturday: 118 washes = $708', 'Primer sábado: 118 lavados = $708')), hud=[CO(k, 'a hundred eighteen', (900, 520), 420, -300, 'clock', S('118 washes', '118 lavados'), AZUL, h=hasta(k, 'a hundred eighteen', 'Seven hundred')), CO(k, 'Seven hundred', (930, 560), 380, -400, 'income', '$708', VERDE)],
    sfx=[FX(k, 'tic_tac', gan=-13, hasta=2.2), FX(k, 'pop', 'a hundred eighteen', -9), FX(k, 'ka_ching', 'Seven hundred', -7)])
k = 's03_l04'; linea(k, P_('e3a_seis'), ('Water', P_('e3a_seis', v='servicios', ev=.25)), sub=SUBS(k, ('six dollars', '$6.00', '$6.00'), ('a dollar', '$6.00 − $1.29', '$6.00 − $1.29'), ('four seventy', '$6.00 − $1.29 = $4.71', '$6.00 − $1.29 = $4.71')), hud=[CO(k, 'six dollars', (1000, 560), 380, -300, 'income', '$6.00', VERDE, h=round(hasta(k, 'six dollars', 'Water') + .3, 2), mas=-.2), CO(k, 'a dollar', (1180, 380), 420, 200, 'power', '−$1.29', ROJO), CO(k, 'four seventy', (520, 640), -190, -330, 'cash', '$4.71', VERDE, mas=-.2)],
    sfx=[FX(k, 'monedas', 'six dollars', -9), FX(k, 'drain', 'a dollar', -11), FX(k, 'ka_ching', 'four seventy', -9)])
k = 's03_l05'; linea(k, P_('e3a_fachada', v='noche'), ('four hundred', P_('e3a_local', v='noche')), sub=SUBS(k, (None, 'Fixed costs', 'Gastos fijos'), ('four hundred', 'Fixed costs: −$469 a day, open or closed', 'Gastos fijos: −$469 por día, abierto o cerrado')),
    hud=[REC('e3a_fij', '0301', 'key', S('Every month', 'Todos los meses'), 5, x=1530, y=120, s=.66)] + [RL(k, 'e3a_fij', w, ic, la, a, 0) for w, ic, la, a in [('rent', 'key', 'rent', -4545), ('Denise', 'staff', 'Denise', -3131), ('insurance', 'check', S('Insurance', 'Seguro'), -367), ('the loan', 'loan', S('Loan', 'Préstamo'), -5531), ('small stuff', 'supplies', S('Small stuff', 'Varios'), -500)]] + [CO(k, 'four hundred', (620, 470), -60, 150, 'calendar', '−$469', ROJO, unit=S('/ day', '/ día'))],
    sfx=[FX(k, 'impresora', w, -12) for w in ('rent', 'insurance', 'the loan')] + [FX(k, 'golpe_grave', 'four hundred', -8)])
k = 's03_l06'; linea(k, P_('e3a_local', v='alta'), sub=SUBS(k, (None, 'Break-even', 'Para empatar'), ('a hundred', 'Break-even: 100 washes a day', 'Para empatar: 100 lavados por día'), ('Three point', 'Break-even: 100 washes a day · 3.3 per machine', 'Para empatar: 100 lavados por día · 3.3 por máquina')), hud=[CO(k, 'a hundred', (960, 500), 240, -260, 'scale', S('100 washes / day', '100 lavados / día'), ORO), CO(k, 'Three point', (700, 560), -110, -230, 'clock', S('3.3 / machine', '3.3 / máquina'), ORO)], sfx=[FX(k, 'pop', 'a hundred', -8), FX(k, 'pop', 'Three point', -9)])
k = 's03_l07'; linea(k, P_('e3a_mirar'), ('You sit', P_('e3a_mirar', v='frente')), sub=('You sit. The machines work.', 'Vos sentada. Las máquinas trabajan.'), sfx=[FX(k, 'whoosh', 'You sit', -15)])
k = 's03_l08'; linea(k, P_('e3a_mama'), ('takes six', P_('e3a_mama', v='seis')), ('You love', P_('e3a_mama', v='cerca')), sub=SUBS(k, ('six machines', '6 machines at once', '6 máquinas a la vez'), ('Thirty-six', '6 machines · $36', '6 máquinas · $36'), ('ninety', '6 machines · $36 · 90 minutes', '6 máquinas · $36 · 90 minutos')), hud=[CO(k, 'Thirty-six', (960, 430), 380, -190, 'income', '$36', VERDE, h=hasta(k, 'Thirty-six', 'You love'))], sfx=[FX(k, 'puerta_campanita', gan=-11), FX(k, 'monedas', 'takes six', -11), FX(k, 'ka_ching', 'Thirty-six', -8), FX(k, 'ding', 'You love', -11)])
k = 's03_l09'; linea(k, P_('e3a_marzo'), sub=SUBS(k, (None, 'March, after the loan', 'Marzo, después del préstamo'), ('three thousand', 'March: +$3,587 after the loan', 'Marzo: +$3,587 después del préstamo')), caja=[{'v': 32087, **at(k, 'three thousand', .15)}], hud=[CO(k, 'three thousand', (600, 560), -210, -170, 'income', '+$3,587', VERDE)], sfx=[FX(k, 'ka_ching', 'three thousand', -6)])
k = 's03_l10'; linea(k, P_('e3a_denise', v='punos'), sub=('Passive income.', 'Ingreso pasivo.'), sfx=[FX(k, 'pop', gan=-7, mas=.4), FX(k, 'ding', "It's working", -10)])

# ---------------- control y salida
falta = [q for q in LIN if q < 's04' and q not in l]; assert not falta, falta
js = open(f'{AQ}/escenas/ep03_n1.js').read(); usadas = [(x['k'], x.get('p', {})) for v in l.values() for x in v['toma']] + [(s['antes']['toma'], s['antes']['p']) for s in secciones.values() if 'antes' in s]
for c, p in usadas:
    assert not c.startswith('e3a_') or f'async {c}(' in js, c
    assert 'v' not in p or re.search(rf"\b{p['v']}\b", js), (c, p)
for q, v in l.items():
    d = LIN[q]['dur']; e = [x['en'] * d for x in v['toma']] + [d + .42]; assert all(b - a > .7 for a, b in zip(e, e[1:])), (q, e)
json.dump({'opciones': {'cerrar_en_corte': True, 'maestro': {'lufs': -14, 'tp': -2}}, 'secciones': secciones, 'lineas': l}, open(f'{AQ}/guiones/ep03_plan_n1.json', 'w'), ensure_ascii=False, indent=1)
print(f'{len(l)} líneas, {len(usadas)} tomas ({len({json.dumps(u) for u in usadas})} distintas) · {len([1 for q in l if TR[q]])} líneas con hora real')
print('sin hora real:', [q for q in l if not TR[q]])
