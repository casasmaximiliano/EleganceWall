"""Voces de un episodio con Gemini TTS a partir de voz/epNN/bloques.json (partir_guion.py).
- Narrador (Charon): en tandas de secciones (pocas llamadas: el plan gratis da ~10 por día).
- Personajes: de a dos por llamada con multi-speaker ("Nombre: texto"; las etiquetas no se leen).
Cada tanda se guarda en voz/epNN/tanda_K.wav + tanda_K.json (líneas que contiene, en orden). Si el .wav ya existe, no se repite la llamada.
Uso: python3 voces_ep.py ep01 [--solo K]
"""
import json, sys, os, base64, urllib.request, urllib.error, subprocess, time

EP = sys.argv[1]
SOLO = int(sys.argv[sys.argv.index('--solo') + 1]) if '--solo' in sys.argv else None
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), EP)
NARRADOR = 'Charon'
VOCES = {'RUTH': 'Gacrux', 'DANI': 'Leda', 'LA INSPECTORA': 'Kore', 'WALT': 'Algenib', 'EL HOMBRE DE LA OFERTA': 'Sadaltager',
         'ROSA': 'Leda', 'LA INSPECTORA DE BOMBEROS': 'Kore', 'GRANT': 'Sadaltager',
         'FRANK': 'Algenib', 'DENISE': 'Aoede', 'LA OFICIAL DEL BANCO': 'Kore', 'MARCUS': 'Sadaltager',
         'HAL': 'Umbriel', 'TESS': 'Zephyr', 'DR. BRANDT': 'Erinome', 'KYLE': 'Puck', 'DIANE': 'Vindemiatrix',
         'RUSS': 'Orus', 'COREY': 'Fenrir', 'DOT': 'Sulafat', 'JUNE': 'Laomedeia', 'RAY': 'Iapetus',
         'GAIL': 'Gacrux', 'LOIS': 'Achernar', 'TASHA': 'Callirrhoe', 'PRIYA': 'Despina',
         'BROCK': 'Zubenelgenubi', 'JEN': 'Autonoe', 'PRUITT': 'Schedar', 'DALE': 'Algenib'}
NOMBRE = {'RUTH': 'Ruth', 'DANI': 'Dani', 'LA INSPECTORA': 'Inspector', 'WALT': 'Walt', 'EL HOMBRE DE LA OFERTA': 'Buyer',
          'ROSA': 'Rosa', 'LA INSPECTORA DE BOMBEROS': 'Inspector', 'GRANT': 'Grant',
          'FRANK': 'Frank', 'DENISE': 'Denise', 'LA OFICIAL DEL BANCO': 'Officer', 'MARCUS': 'Marcus',
          'HAL': 'Hal', 'TESS': 'Tess', 'DR. BRANDT': 'Brandt', 'KYLE': 'Kyle', 'DIANE': 'Diane',
          'RUSS': 'Russ', 'COREY': 'Corey', 'DOT': 'Dot', 'JUNE': 'June', 'RAY': 'Ray',
          'GAIL': 'Gail', 'LOIS': 'Lois', 'TASHA': 'Tasha', 'PRIYA': 'Priya',
          'BROCK': 'Brock', 'JEN': 'Jen', 'PRUITT': 'Inspector', 'DALE': 'Dale'}
# tandas del narrador: índices de secciones
TANDAS_NARR = [[0, 1, 2], [3, 4], [5, 6], [7], [8, 9, 10]]
PARES = {'ep01': [['RUTH', 'DANI'], ['LA INSPECTORA', 'WALT'], ['EL HOMBRE DE LA OFERTA']],
         'ep02': [['ROSA', 'LA INSPECTORA DE BOMBEROS'], ['GRANT']],
         'ep03': [['FRANK', 'DENISE'], ['LA OFICIAL DEL BANCO', 'MARCUS']],
         'ep04': [['HAL', 'TESS'], ['DR. BRANDT', 'KYLE'], ['DIANE']],
         'ep05': [['RUSS', 'RAY'], ['DOT', 'JUNE'], ['COREY']],
         'ep06': [['GAIL', 'PRIYA'], ['LOIS', 'TASHA']],
         'ep07': [['BROCK', 'JEN'], ['PRUITT', 'DALE']]}[EP]
MODELOS = ['gemini-3.8-flash-tts', 'gemini-3.1-flash-tts-preview', 'gemini-2.5-flash-preview-tts']

secs = json.load(open(f'{D}/bloques.json'))
for s in secs:
    s['lineas'] = [l for l in s['lineas'] if l['texto'].strip('- ')]


def pedir(texto, speech):
    body = {'contents': [{'parts': [{'text': texto}]}], 'generationConfig': {'responseModalities': ['AUDIO'], 'speechConfig': speech}}
    for m in MODELOS:
        try:
            r = urllib.request.Request(f'https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent', data=json.dumps(body).encode(),
                                       headers={'Content-Type': 'application/json'})
            d = json.load(urllib.request.urlopen(r, timeout=900))
            return m, base64.b64decode(d['candidates'][0]['content']['parts'][0]['inlineData']['data'])
        except urllib.error.HTTPError as e:
            print('  falló', m, e.code, e.read()[:160])
    raise SystemExit('sin cuota en ningún modelo')


def guardar(raw, out):
    fmt = [] if raw[:4] == b'RIFF' else ['-f', 's16le', '-ar', '24000', '-ac', '1']
    open(out + '.raw', 'wb').write(raw)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', *fmt, '-i', out + '.raw', '-ar', '48000', out], check=True)
    os.remove(out + '.raw')
    return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', out], capture_output=True, text=True).stdout)


tandas = []
for idx in TANDAS_NARR:
    lin = [{'sec': i, 'n': j, **l} for i in idx if i < len(secs) for j, l in enumerate(secs[i]['lineas']) if l['quien'] == 'NARRADOR']
    tandas.append({'tipo': 'narrador', 'lineas': lin})
for par in PARES:
    lin = [{'sec': i, 'n': j, **l} for i, s in enumerate(secs) for j, l in enumerate(s['lineas']) if l['quien'] in par]
    tandas.append({'tipo': 'personajes', 'par': par, 'lineas': lin})

for k, t in enumerate(tandas):
    if SOLO is not None and k != SOLO:
        continue
    out = f'{D}/tanda_{k}.wav'
    json.dump(t, open(f'{D}/tanda_{k}.json', 'w'), ensure_ascii=False, indent=1)
    if os.path.exists(out):
        print(k, 'ya existe'); continue
    if t['tipo'] == 'narrador':
        texto = '\n'.join(l['texto'] for l in t['lineas'])
        speech = {'voiceConfig': {'prebuiltVoiceConfig': {'voiceName': NARRADOR}}}
    else:
        texto = '\n'.join(f"{NOMBRE[l['quien']]}: {l['texto']}" for l in t['lineas'])
        if len(t['par']) == 1:
            speech = {'voiceConfig': {'prebuiltVoiceConfig': {'voiceName': VOCES[t['par'][0]]}}}
            texto = '\n'.join(l['texto'] for l in t['lineas'])
        else:
            speech = {'multiSpeakerVoiceConfig': {'speakerVoiceConfigs': [
                {'speaker': NOMBRE[q], 'voiceConfig': {'prebuiltVoiceConfig': {'voiceName': VOCES[q]}}} for q in t['par']]}}
    t0 = time.time()
    m, raw = pedir(texto, speech)
    dur = guardar(raw, out)
    pal = len(texto.split())
    print(f'{k} {t["tipo"]:10} {len(t["lineas"]):3} líneas {pal:4} palabras → {dur:6.1f} s ({pal / dur * 60:.0f} ppm) {m} {time.time() - t0:.0f}s')
