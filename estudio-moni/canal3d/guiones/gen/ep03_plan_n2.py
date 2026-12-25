# genera guiones/ep03_plan_n2.json (EP03 laundromat · secciones 4-6). Cifras: guiones/ep03_numeros.py (se corre y se compara).
# 4 · HIDDEN COST #1 THE MACHINES · 5 · HIDDEN COST #2 THE QUARTERS · 6 · THE MATH. Tomas: escenas/ep03_n2.js (e3b_*).
# Caja: marzo 32,087 (n1) → abril 32,528 → mayo 29,230 → junio 6,226 → julio 6,936 → agosto 5,406 → septiembre 5,518.
# Ocultos: #1 las máquinas = 'repair' (se destapa cuando la 17 inunda el piso); #2 el robo = 'key' (cuando cede la puerta de la máquina de cambio).
# Tiempos: at(línea, palabra) reparte el texto entre las pausas REALES del .wav de esa línea; si cambian los cortes de voz, alcanza con volver a correr este archivo.
import json, os, re, subprocess, sys
AQ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
LIN = {f"s{r['sec']:02d}_l{r['n']:02d}": r for r in json.load(open(f'{AQ}/voz/ep03/lineas.json')) if 4 <= r['sec'] <= 6}
SAL = subprocess.run([sys.executable, f'{AQ}/guiones/ep03_numeros.py'], capture_output=True, text=True, check=True).stdout
CAJ = {m: int(c) for m, c in re.findall(r'^([A-Z][a-z]{2}) vueltas.*? caja\s+(-?\d+)', SAL, re.M)}
GAN = {m: int(g) for m, g in re.findall(r'^([A-Z][a-z]{2}) vueltas.*? g\s+(-?\d+) caja', SAL, re.M)}
assert [CAJ[m] for m in ('Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep')] == [32528, 29230, 6226, 6936, 5406, 5518], CAJ
assert (GAN['Jun'], GAN['Aug'], GAN['Sep']) == (-23004, -1530, 112)
for x in ('mar-jun 8385 visitas 21', 'reemplazo 18550', 'lavados perdidos 3400 = 20400', 'robo: 4700 | BluKey 4797', 'fees app año 2853', 'fee por cliente $6: 0.3',
          'cuota 5531 /mes = 66372', 'intereses 10 años 245220', 'intereses año 1 40694', 'capital pagado 25678', 'antes de deuda 15735 vs aviso 7 meses 72830', 'precio 440000'): assert x in SAL, x
assert 7 * 2300 + 7 * 350 == 18550 and 800 + 2500 + 1400 == 4700 and round(60 * 79.95) == 4797 and 66372 - 40694 == 25678

# ---------------- hora de cada palabra: fronteras de frase = pausas del audio
letras = lambda s: len(re.sub(r'[^a-z0-9 ]', '', s.lower().replace('-', ' ')))
def pausas(k):
    f = f"{AQ}/voz/ep03/{LIN[k]['wav']}"
    if not os.path.exists(f): return []
    e = subprocess.run(['ffmpeg', '-hide_banner', '-i', f, '-af', 'silencedetect=noise=-36dB:d=0.14', '-f', 'null', '-'], capture_output=True, text=True).stderr
    return [(a, b) for a, b in zip(map(float, re.findall(r'silence_start: (-?[\d.]+)', e)), map(float, re.findall(r'silence_end: ([\d.]+)', e))) if a > .15 and b < LIN[k]['dur'] - .15]
def anclas(k):   # [(posición en el texto, segundo)] con cada frontera de frase pegada a su pausa (programación dinámica)
    r = LIN[k]; t, d = r['texto'], r['dur']; cor = [m.end() for m in re.finditer(r'[.,:?](?=\s)', t)]; ps = pausas(k); A = [(0, 0.0, 0.0)]; tot = letras(t)
    hab = d - sum(b - a for a, b in ps); N, M = len(cor), len(ps)
    esp = [letras(t[:c]) / tot * hab for c in cor]; voz = [ps[j][0] - sum(b - a for a, b in ps[:j]) for j in range(M)]   # segundos de voz hasta cada pausa
    best = {(0, 0): (0.0, [])}
    for i in range(N + 1):
        for j in range(M + 1):
            if (i, j) not in best: continue
            c, l = best[(i, j)]
            for q, w, ll in (((i + 1, j), .55, l), ((i, j + 1), (ps[j][1] - ps[j][0]) if j < M else 0, l), ((i + 1, j + 1), abs(esp[i] - voz[j]) if i < N and j < M else 0, l + [(i, j)])):
                if q[0] <= N and q[1] <= M and (q not in best or c + w < best[q][0]): best[q] = (c + w, ll)
    return A + [(cor[i], *ps[j]) for i, j in best[(N, M)][1]] + [(len(t), d, d)]
ANC = {k: anclas(k) for k in LIN}
def seg(k, w):   # segundo de la línea k en que empieza la palabra w
    t = LIN[k]['texto']; i = t.lower().find(w.lower()); assert i >= 0, f'{k}: no está «{w}» en «{t}»'
    for (c0, _, s0), (c1, s1, _) in zip(ANC[k], ANC[k][1:]):
        if c0 <= i < c1: return s0 + (s1 - s0) * letras(t[c0:i]) / max(1, letras(t[c0:c1]))
def at(k, w, mas=0.0): return {'en': round(seg(k, w) / LIN[k]['dur'], 4), 'mas': mas}

# ---------------- atajos
S = lambda en, es: {'en': en, 'es': es}
def P_(k, **p): return {'k': k, 'p': p} if p else {'k': k}
def T(k, *c): return [{**x, 'en': 0} if isinstance(x, dict) else {**x[1], 'en': round(max(.01, seg(k, x[0]) - .1) / LIN[k]['dur'], 4)} for x in c]
def CO(k, w, xy, dx, dy, icon, text=None, h='fin', **a): return {'c': 'callout', **at(k, w, .1), 'hasta': h, 'at': {'x': xy[0], 'y': xy[1]}, 'dx': dx, 'dy': dy, 'icon': icon, **({'text': text} if text else {}), **a}
def FX(k, s, w=None, gan=-9, mas=0.0, **a): return {'s': s, **(at(k, w, mas) if w else {'en': 0, 'mas': mas}), 'gan': gan, **a}
def LAB(n, sub, icon, h='fin', y=690): return {'c': 'etiqueta', 'mode': 'lower', 'name': n, 'sub': sub, 'icon': icon, 'at': {'x': 90, 'y': y}, 'en': .03, 'hasta': h}
def REC(k, i, no, icon, titulo, n, w=None, x=1500, y=130, s=.8, h='fin', ancho=560): return {'c': 'recibo', 'id': i, **(at(k, w, -.35) if w else {'en': 0}), 'hasta': h, 'icon': icon, 'no': no, 'max': n, 'width': ancho, 'title': titulo, 'states': [{'t': 0, 'mode': 'big', 'x': x, 'y': y, 's': s}]}
def RL(k, i, w, icon, label, amount, mas=.1): return {'c': 'recibo_linea', 'id': i, 'icon': icon, 'label': label, 'amount': amount, **at(k, w, mas)}
def OCU(*rev): return {'c': 'ocultos', 'en': 0, 'hasta': 'fin', 'ts': [0, 0, 0], 'y': 60, 'revela': list(rev)}
def FU(en, es): return {'c': 'fuentes', 'en': .05, 'hasta': 'fin', 'bottom': 170, 'text': S(en, es)}
nivel = lambda n, icon, en, es, toma, p: {'dur': 2.4, 'toma': toma, 'p': p, 'hud': [{'c': 'nivel', 'n': n, 'icon': icon, 'sub': S(en, es), 'of': 7}], 'sfx': [{'s': 'whoosh'}, {'s': 'stinger_nivel', 'mas': .1}]}
sec = {
 '4': {'musica': 'tema_tension', 'musica_gan': -4, 'antes': nivel(3, 'repair', 'HIDDEN COST #1', 'COSTO OCULTO #1', 'e3b_inunda', {'v': 'tu'})},
 '5': {'musica': 'tema_tension', 'musica_gan': -3, 'antes': nivel(4, 'key', 'HIDDEN COST #2', 'COSTO OCULTO #2', 'e3b_robo', {'v': 'cerca'})},
 '6': {'musica': 'tema_invierno', 'musica_gan': -4, 'antes': nivel(5, 'scale', 'THE MATH', 'LA CUENTA', 'e3b_noche', {'v': 'tambores'})},
}
L = {}
def linea(k, *tomas, sub=None, sw=None,   # sw: el subtítulo entra con esa palabra (no adelanta el monto)
          hud=(), sfx=(), caja=(), **a):
    L[k] = {'toma': T(k, *tomas), **({'sub': S(*sub), **({'sub_en': at(k, sw)['en']} if sw else {})} if sub else {}), **({'hud': list(hud)} if hud else {}), **({'caja': list(caja)} if caja else {}), **({'sfx': list(sfx)} if sfx else {}), **a}

# ---------------- SECCIÓN 4 · las máquinas
k = 's04_l00'; linea(k, P_('e3b_inunda', v='charco'), ('Then number nine', P_('e3b_moneda')), ('Then four more', P_('e3b_rotas', v='cuatro')),
  sub=('April: #17 floods. #9 dies. Then four more.', 'Abril: la 17 inunda. La 9 muere. Después, cuatro más.'), caja=[{'v': CAJ['Apr'], 'en': 0}],
  hud=[{**OCU({'n': 1, 'icon': 'repair', 'linea': k, **at(k, 'floods')}), 'hasta': round(seg(k, 'Then number nine') - .15, 2)}],
  sfx=[FX(k, 'stinger_costo', 'floods', -4), FX(k, 'golpe_grave', 'floods', -10, .1), FX(k, 'monedas', 'stops', -14), FX(k, 'pop', 'Then four', -10, .2), FX(k, 'pop', 'Then four', -10, .5)], pausa=1.0)
k = 's04_l01'; linea(k, P_('e3b_vida'), sub=("Frank's washers: 14 years old", 'Los lavarropas de Frank: 14 años'),
  hud=[FU('Commercial washer lifespan: ~10–15 years · trycents.com, lowes.com', 'Vida útil de un lavarropas comercial: ~10–15 años · trycents.com, lowes.com')], sfx=[FX(k, 'pop', 'ten to', -11), FX(k, 'golpe_grave', 'fourteen', -9)])
k = 's04_l02'; linea(k, P_('e3b_tecnico', v='piso'), ('twenty-one', P_('e3b_visitas')), ('A hundred eighty-five', P_('e3b_tecnico', v='visita')),
  sw='twenty-one', sub=('21 visits × $185, plus parts', '21 visitas × $185, más repuestos'),
  hud=[CO(k, 'twenty-one', (1500, 260), 90, -90, 'repair', '21', h=round(seg(k, 'A hundred') - seg(k, 'twenty-one') - .25, 2), unit=S('visits', 'visitas')), CO(k, 'hundred eighty-five', (330, 790), -20, -290, 'repair', value=-185)],
  sfx=[FX(k, 'tic_tac', 'comes twenty', -14, hasta=1.8), FX(k, 'impresora', 'A hundred', -11)])
k = 's04_l03'; linea(k, P_('e3b_facturas'), ("Frank's books", P_('e3b_libro', v='tres')), sw='Eight', sub=('Technician + parts: −$8,385', 'Técnico + repuestos: −$8,385'),
  hud=[{**REC(k, 'e3b_tec', '0630', 'repair', S('Technician', 'Técnico'), 2), 'hasta': round(seg(k, "Frank's books") - .3, 2)}, RL(k, 'e3b_tec', 'Eight thousand', 'repair', S('21 visits + parts', '21 visitas + repuestos'), -8385, .05),
       CO(k, 'three thousand, for', (1425, 500), 50, -210, 'receipt', value=3000, sign=False, unit=S('/year', '/año'))],
  sfx=[FX(k, 'impresora', 'Eight', -10), FX(k, 'drain', 'Eight', -13, .5), FX(k, 'whoosh', "Frank's books", -14, -.1)])
k = 's04_l04'; linea(k, P_('e3b_llamada'), sfx=[FX(k, 'ding', gan=-13)], pausa=.5)
k = 's04_l05'; linea(k, P_('e3b_frank', v='habla'), ('Every Sunday', P_('e3b_frank', v='domingo')), hud=[LAB('FRANK', S('the previous owner', 'el dueño anterior'), 'house', h=round(seg(k, 'Every Sunday') - .3, 2))],
  sfx=[FX(k, 'click_luz', 'Every Sunday', -10)])
k = 's04_l06'; linea(k, P_('e3b_libro', v='sinfrank'), sub=("Frank's free labor: not in the books", 'El trabajo gratis de Frank: no estaba en los libros'), sfx=[FX(k, 'sello', "didn't include", -9)], pausa=.7)
k = 's04_l07'; linea(k, P_('e3b_rotas', v='siete'), ("Customers", P_('e3b_competencia')), sw='seven', sub=('June: 7 machines dead', 'Junio: 7 máquinas muertas'), caja=[{'v': CAJ['May'], 'en': 0}],
  hud=[CO(k, 'seven machines', (1250, 600), 60, -270, 'repair', '7', h=round(seg(k, 'Customers') - seg(k, 'seven machines') - .25, 2), unit=S('out of order', 'fuera de servicio'))],
  sfx=[FX(k, 'golpe_grave', 'seven', -10), FX(k, 'puerta_campanita', 'They walk', -14)])
k = 's04_l08'; linea(k, P_('e3b_recambio', v='camion'), ('Twenty-three', P_('e3b_recambio', v='fila')), ('plus installation', P_('e3b_recambio', v='total')),
  sw='Eighteen', sub=('7 refurbished washers: −$18,550', '7 lavarropas reacondicionados: −$18,550'),
  hud=[REC(k, 'e3b_reemp', '0611', 'cart', S('Replacements', 'Reemplazos'), 2, 'plus installation', y=190), RL(k, 'e3b_reemp', 'plus installation', 'cart', S('7 × $2,300', '7 × $2,300'), -16100, 0), RL(k, 'e3b_reemp', 'plus installation', 'repair', S('7 × $350 install', '7 × $350 instalación'), -2450, .7)],
  sfx=[FX(k, 'pop', 'Twenty-three', -9, .4), FX(k, 'pop', 'Twenty-three', -10, .9), FX(k, 'impresora', 'plus installation', -10), FX(k, 'drain', 'Eighteen', -11)])
k = 's04_l09'; linea(k, P_('e3b_estudiantes', v='se_van'), ('June ends', P_('e3b_verano')), sw='minus', sub=('June: −$23,004', 'Junio: −$23,004'), caja=[{'v': CAJ['Jun'], **at(k, 'minus', .1)}],
  hud=[CO(k, 'minus', (330, 560), 60, -230, 'calendar', value=-23004)], sfx=[FX(k, 'whoosh', gan=-14), FX(k, 'drain', 'minus', -8), FX(k, 'golpe_grave', 'minus', -8, .1)])
k = 's04_l10'; linea(k, P_('e3b_banco', v='tel', de=CAJ['May'], a=CAJ['Jun']), sw='six thousand', sub=('In the bank: $6,226', 'En el banco: $6,226'), sfx=[FX(k, 'monedas', 'drops', -12)])
k = 's04_l11'; linea(k, P_('e3b_rotas', v='pasillo'), ('three thousand', P_('e3b_perdidos', v='canastos')), ('Twenty thousand', P_('e3b_perdidos', v='billetes')),
  sw='three thousand', sub=('3,400 washes, gone', '3,400 lavados, perdidos'), sfx=[FX(k, 'whoosh', 'three thousand', -14, -.1), FX(k, 'tic_tac', 'three thousand', -14, hasta=1.4), FX(k, 'drain', 'Twenty thousand', -10), FX(k, 'puerta_campanita', 'walked out', -12)])
# ---------------- SECCIÓN 5 · las monedas
k = 's05_l00'; linea(k, P_('e3b_robo', v='cctv'), ('Your phone', P_('e3b_alarma')), sub=('August · 3:12 a.m.', 'Agosto · 3:12 de la mañana'), caja=[{'v': CAJ['Jul'], 'en': 0}],
  sfx=[FX(k, 'golpe_grave', gan=-9), FX(k, 'tic_tac', 'Three twelve', -14, hasta=1.5), FX(k, 'ding', 'phone', -9), FX(k, 'ding', 'alarm', -9)])
k = 's05_l01'; linea(k, P_('e3b_pijama', v='maneja'), ('The police', P_('e3b_pijama', v='policia')), ("They're polite", P_('e3b_pijama', v='agente')), sub=('A police report. Nobody is ever caught.', 'Una denuncia. Nunca agarran a nadie.'),
  sfx=[FX(k, 'whoosh', gan=-14), FX(k, 'golpe_grave', 'Nobody', -11)])
k = 's05_l02'; linea(k, P_('e3b_cambio', v='llena'), ('Yours was', P_('e3b_cambio', v='cede')), sw='eight hundred', sub=('Up to $800 in quarters. Yours was full.', 'Hasta $800 en monedas. La tuya estaba llena.'), pausa=1.1,
  hud=[{**OCU({'n': 1, 't': 0, 'icon': 'repair'}, {'n': 2, 'icon': 'key', 'linea': k, **at(k, 'was full')}), **at(k, 'Yours was', -.1), 'hasta': 1.45}],
  sfx=[FX(k, 'monedas', 'eight hundred', -12), FX(k, 'stinger_costo', 'was full', -4), FX(k, 'golpe_grave', 'was full', -7), FX(k, 'monedas', 'was full', -6, .3)])
k = 's05_l03'; linea(k, P_('e3b_manana', v='maquina'), ('minus a', P_('e3b_manana', v='barre')), ('The door', P_('e3b_manana', v='camaras')), ('Four thousand', P_('e3b_manana', v='cerrado')),
  sw='Four thousand', sub=('Break-in: −$4,700 and a day closed', 'El robo: −$4,700 y un día cerrado'),
  hud=[REC(k, 'e3b_robo', '0819', 'alert', S('Break-in', 'Robo'), 3, y=240), RL(k, 'e3b_robo', 'covers the', 'coins', S('Quarters', 'Monedas'), -800), RL(k, 'e3b_robo', 'twenty-five hundred', 'receipt', S('Deductible', 'Franquicia'), -2500), RL(k, 'e3b_robo', 'fourteen hundred', 'key', S('Door + cameras', 'Puerta + cámaras'), -1400)],
  sfx=[FX(k, 'impresora', 'covers the', -12), FX(k, 'impresora', 'twenty-five', -11), FX(k, 'impresora', 'fourteen', -11), FX(k, 'drain', 'Four thousand', -10), FX(k, 'sello', 'day closed', -9)])
k = 's05_l04'; linea(k, P_('e3b_colorado', v='mapa'), ('several times', P_('e3b_colorado', v='golpe')), ('Eighteen thousand', P_('e3b_colorado', v='danos')), sw='Eighteen', sub=('Colorado: $18,000 in damages', 'Colorado: $18,000 en daños'),
  hud=[FU('Source: CBS News Colorado', 'Fuente: CBS News Colorado'), CO(k, 'Eighteen thousand', (1330, 640), 60, -330, 'alert', value=-18000, unit=S('damages', 'en daños'))],
  sfx=[FX(k, 'pop', 'One Colorado', -11), FX(k, 'golpe_grave', 'several', -10, .2), FX(k, 'golpe_grave', 'several', -11, .8), FX(k, 'drain', 'Eighteen', -11)])
k = 's05_l05'; linea(k, P_('e3b_denise'), hud=[LAB('DENISE', S('runs your store', 'atiende tu local'), 'staff')])
k = 's05_l06'; linea(k, P_('e3b_app', v='instala'), ('app readers', P_('e3b_app', v='ola')), sub=('App readers on all 60 machines', 'Lectores de app en las 60 máquinas'), sfx=[FX(k, 'pop', 'stop being', -11)] + [FX(k, 'pop', 'app readers', -13, i * .35) for i in range(4)])
k = 's05_l07'; linea(k, P_('e3b_app', v='precio'), ('Four thousand', P_('e3b_app', v='sesenta')), sw='Four thousand', sub=('60 × $79.95 = −$4,797', '60 × $79.95 = −$4,797'), hud=[CO(k, 'Four thousand', (1330, 190), 90, 60, 'receipt', value=-4797)], sfx=[FX(k, 'pop', 'Seventy', -10), FX(k, 'drain', 'Four thousand', -11)])
k = 's05_l08'; linea(k, P_('e3b_app', v='paga'), ('plus two', P_('e3b_app', v='paga', cerca=1)), ('About thirty', P_('e3b_seis')), sw='three point', sub=('The app takes 3.95% + 2¢ a tap', 'La app se lleva 3.95% + 2¢ por pago'),
  hud=[CO(k, 'three point', (800, 510), -130, -190, 'percent', '3.95%', h=round(seg(k, 'plus two') - seg(k, 'three point') - .25, 2)), CO(k, 'two cents', (1010, 470), -230, -210, 'percent', '3.95% + 2¢', h=round(seg(k, 'About') - seg(k, 'two cents') - .25, 2))],
  sfx=[FX(k, 'ding', 'three point', -12), FX(k, 'pop', 'two cents', -10), FX(k, 'drain', 'thirty cents', -12, .4)])
k = 's05_l09'; linea(k, P_('e3b_comisiones'), sw='two thousand', sub=('App fees, Sep–Feb: −$2,853', 'Comisiones de la app, sep–feb: −$2,853'), hud=[CO(k, 'two thousand', (1090, 330), 130, -130, 'percent', value=-2853)], sfx=[FX(k, 'monedas', gan=-12), FX(k, 'drain', 'two thousand', -12)])
k = 's05_l10'; linea(k, P_('e3b_ladrones', v='encapuchado'), ('for one', P_('e3b_ladrones', v='app')), sub=('One thief a year → one every day, politely', 'Un ladrón por año → uno todos los días, con modales'), sfx=[FX(k, 'pop', 'once a year', -10), FX(k, 'monedas', 'every day', -11)], pausa=.6)
k = 's05_l11'; linea(k, P_('e3b_agosto'), ('Your account', P_('e3b_banco', v='tu', hora='tarde')), ('five thousand', P_('e3b_banco', v='tel', de=CAJ['Jul'], a=CAJ['Aug'])), sw='minus', sub=('August: −$1,530', 'Agosto: −$1,530'),
  caja=[{'v': CAJ['Aug'], **at(k, 'five thousand', .1)}], hud=[CO(k, 'minus', (1330, 560), 60, -190, 'calendar', value=-1530, h=round(seg(k, 'Your account') - seg(k, 'minus') - .2, 2))], sfx=[FX(k, 'drain', 'minus', -11), FX(k, 'golpe_grave', 'five thousand', -8)])
# ---------------- SECCIÓN 6 · la cuenta
k = 's06_l00'; linea(k, P_('e3b_estudiantes', v='vuelven'), ('Four point', P_('e3b_estudiantes', v='tambores')), sw='Four point', sub=('September: 4.8 washes per machine, per day', 'Septiembre: 4.8 lavados por máquina, por día'),
  hud=[CO(k, 'Four point', (1250, 480), 110, 170, 'up', '4.8', unit=S('per machine/day', 'por máquina/día'))], sfx=[FX(k, 'puerta_campanita', 'The students', -12), FX(k, 'pop', 'Four point', -10)])
k = 's06_l01'; linea(k, P_('e3b_ciento_doce'), sw='a hundred', sub=('September: +$112', 'Septiembre: +$112'), caja=[{'v': CAJ['Sep'], **at(k, 'a hundred twelve', .1)}], hud=[CO(k, 'a hundred twelve', (1110, 560), 130, -270, 'cash', value=112)], sfx=[FX(k, 'ka_ching', 'a hundred', -12)], pausa=.8)
k = 's06_l02'; linea(k, P_('e3b_noche', v='ancho'), ('and add', P_('e3b_noche', v='libreta')), sub=('That night: seven months, on paper', 'Esa noche: siete meses, en papel'), sfx=[FX(k, 'click_luz', gan=-10)], pausa=.9)
k = 's06_l03'; linea(k, P_('e3b_prometido'), ('before the loan', P_('e3b_noche', v='tu')), ('You have', P_('e3b_prometido', v='tuyo')), sw='seventy-two', sub=('Promised by now: $72,830 (before the loan)', 'Prometido a esta altura: $72,830 (antes del préstamo)'),
  hud=[CO(k, 'seventy-two', (930, 200), 170, -40, 'receipt', value=72830, sign=False, h=round(seg(k, 'before the') - seg(k, 'seventy-two') - .25, 2)), CO(k, 'fifteen thousand', (1110, 560), 20, -300, 'you', value=15735, sign=False)],
  sfx=[FX(k, 'pop', 'seventy-two', -9), FX(k, 'drain', 'fifteen', -11)])
k = 's06_l04'; linea(k, P_('e3b_cuota', v='calendario'), ('whether', P_('e3b_cuota', v='secarropas')), sw='Five thousand', sub=('Loan payment: −$5,531 on the 1st, every month', 'Cuota: −$5,531 el día 1, todos los meses'), sfx=[FX(k, 'sello', 'Five thousand', -9), FX(k, 'sello', 'on the first', -10), FX(k, 'sello', 'every month', -11), FX(k, 'golpe_grave', 'or not', -11)])
k = 's06_l05'; linea(k, P_('e3b_banco_anio'), ('Forty thousand', P_('e3b_banco_anio', v='parte')), sw='sixty-six', sub=('Year 1: −$66,372 to the bank', 'Año 1: −$66,372 al banco'), sfx=[FX(k, 'golpe_grave', 'sixty-six', -9), FX(k, 'drain', 'Forty', -11)])
k = 's06_l06'; linea(k, P_('e3b_diez_anios', v='torres'), ('More than', P_('e3b_diez_anios', v='local')), sw='two hundred', sub=('10 years of interest: $245,220', '10 años de intereses: $245,220'),
  hud=[CO(k, 'half', (1330, 400), -90, -170, 'percent', '56%')], sfx=[FX(k, 'tic_tac', gan=-14, hasta=2.0), FX(k, 'golpe_grave', 'two hundred', -9), FX(k, 'pop', 'half', -9)])
k = 's06_l07'; linea(k, P_('e3b_noche', v='vacio'), ('Every month', P_('e3b_carrera')), sub=("It isn't passive. It's leveraged.", 'No es pasivo. Es apalancado.'), sfx=[FX(k, 'click_luz', gan=-12), FX(k, 'golpe_grave', 'leveraged', -9), FX(k, 'tic_tac', 'the machines', -13, hasta=2.4)], pausa=.9)

assert set(L) == set(LIN), set(LIN) ^ set(L)
json.dump({'secciones': sec, 'lineas': L}, open(f'{AQ}/guiones/ep03_plan_n2.json', 'w'), ensure_ascii=False, indent=1)
n = sum(len(v['toma']) for v in L.values()) + len(sec); print(len(L), 'líneas ·', n, 'tomas (con tarjetas)')
if '-v' in sys.argv:
    for k, v in L.items(): d = LIN[k]['dur']; c = [x['en'] * d for x in v['toma']] + [d + v.get('pausa', .42)]; print(k, [round(b - a, 1) for a, b in zip(c, c[1:])], [(c0, round(a, 2), round(b, 2)) for c0, a, b in ANC[k][1:-1]])
