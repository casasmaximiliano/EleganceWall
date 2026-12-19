"""Adapta un episodio (out/EP/edl.json, timeline.json, hud_datos.js) a lo que espera qa_video.py.
Escribe en out/EP/qa_in/: modulo.js (EDL, DUR y llamadas hud.* con tiempos absolutos),
voz.wav (solo voz, tiempos absolutos) e inicios.json.
Uso: python3 qa/adaptar_ep.py ep01   → después:
python3 qa/qa_video.py out/ep01/ep01_en.mp4 --edl out/ep01/qa_in/modulo.js --voz out/ep01/qa_in/voz.wav \
   --voz-inicios out/ep01/qa_in/inicios.json --voz-offset 0 --hud-dir out/ep01/hud_en --out out/qa/ep01
"""
import json, sys, os, subprocess
import numpy as np

EP = sys.argv[1]
AQ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
O = f'{AQ}/out/{EP}'; Q = f'{O}/qa_in'; os.makedirs(Q, exist_ok=True)
edl = json.load(open(f'{O}/edl.json')); tl = json.load(open(f'{O}/timeline.json'))
s = open(f'{O}/hud_datos.js').read(); d = json.loads(s.split('export default', 1)[1].strip().rstrip(';'))
q = lambda x: str(x).replace("'", "’")

L = [f"export const DUR = {d['dur']:.3f};",
     'export const EDL = [' + ', '.join(f"['{t['k']}', {t['t0']:.3f}]" for t in edl['tomas']) + '];']
cues = [f"{{t0: {h['t0']:.3f}, t1: {h['t1']:.3f}, text: {{en: '{q(h['text']['en'])}'}}}}" for h in d['hud'] if h['c'] == 'sub']
L.append('hud.subtitulos({cues: [' + ', '.join(cues) + ']});')
seg = [[]]
for k in d['caja']:
    if k.get('reset'): seg.append([])
    seg[-1].append(f"{{t: {k['t']:.3f}, v: {k['v']}}}")
for sg in seg:
    if len(sg) > 1: L.append('hud.caja({keys: [' + ', '.join(sg) + ']});')
for h in d['hud']:
    if h['c'] == 'recibo_linea':
        L.append(f"hud.recibo({{lines: [{{t: {h['t0']:.3f}, label: {{en: '{q(h['label'])}'}}, amount: {h['amount']}}}]}});")
    elif h['c'] in ('callout', 'etiqueta', 'gancho', 'pregunta', 'nivel', 'barras', 'linea', 'calendario', 'ocultos'):
        txt = h.get('text', ''); txt = txt.get('en', '') if isinstance(txt, dict) else txt
        L.append(f"hud.{h['c']}({{t0: {h['t0']:.3f}, text: '{q(txt)}'}});")
open(f'{Q}/modulo.js', 'w').write('\n'.join(L) + '\n')

SR = 48000; N = int((d['dur'] + 1) * SR); voz = np.zeros(N, np.float32)
for r in tl['lineas']:
    a = subprocess.run(['ffmpeg', '-v', 'error', '-i', f"{AQ}/voz/{EP}/{r['wav']}", '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'],
                       capture_output=True).stdout
    x = np.frombuffer(a, np.float32); i = int(r['t0'] * SR); voz[i:i + len(x)] += x[:N - i]
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', f'{Q}/voz.wav'], input=voz.tobytes())
json.dump({'inicio': [r['t0'] for r in tl['lineas']], 'frases': [r['texto'] for r in tl['lineas']]}, open(f'{Q}/inicios.json', 'w'))
print('listo', Q, len(cues), 'subtítulos', len(L), 'líneas js')
