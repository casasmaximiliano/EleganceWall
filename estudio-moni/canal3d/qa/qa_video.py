#!/usr/bin/env python3
"""QA de un video del canal 3D ("You Open a Business"): técnica, flicker/pops, sync voz-HUD y revisión visual con Gemini.

    python3 qa/qa_video.py out/piloto/piloto_ep01_en.mp4 --edl escenas/ep01_piloto_hud.js \
        --voz-inicios voz/piloto_tiempos.json --voz voz/piloto.wav --voz-offset 0.3 --hud-dir out/piloto/hud_en

Salida: out/qa/<nombre>/informe.md + PNG (señal de diferencias, hojas de contacto) + datos.json + cache_gemini.json.
Si existe out/qa/<nombre>/revision.json (revisión del agente/humano: veredicto, arreglos, notas) se incorpora al informe.
Ver qa/README.md.
"""
import argparse, base64, hashlib, json, math, os, re, subprocess, sys, time, urllib.request

import numpy as np
from PIL import Image, ImageDraw, ImageFont

AQ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # canal3d/
FUENTE = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
API = 'https://generativelanguage.googleapis.com/v1beta/models/{}:generateContent'
M_VISUAL, M_LITE = 'gemini-3.8-flash', 'gemini-3.5-flash-lite'
HILOS = '2'  # CPU modesta


def sh(cmd, **kw):
    return subprocess.run(cmd, capture_output=True, **kw)


def fuente(n):
    try:
        return ImageFont.truetype(FUENTE, n)
    except Exception:
        return ImageFont.load_default()


def mmss(t):
    return f'{int(t // 60)}:{t % 60:05.2f}'


# ======================================================================= EDL / HUD (módulo ES del episodio)
def js_args(src, i):
    """devuelve el texto entre paréntesis balanceados que empieza en src[i] == '('"""
    d, j, q = 0, i, None
    while j < len(src):
        c = src[j]
        if q:
            if c == '\\':
                j += 1
            elif c == q:
                q = None
        elif c in '\'"`':
            q = c
        elif c == '(':
            d += 1
        elif c == ')':
            d -= 1
            if d == 0:
                return src[i + 1:j]
        j += 1
    return src[i + 1:]


def num_js(s):
    return float(s.replace('_', ''))


def alfa(p, size=None):
    """canal alfa de un PNG del HUD (los cuadros 100 % opacos se guardan sin alfa)"""
    im = Image.open(p)
    a = im.getchannel('A') if 'A' in im.getbands() else Image.new('L', im.size, 255)
    return a.resize(size, Image.BOX) if size else a


def leer_edl(p):
    src = open(p, encoding='utf8').read()
    dur = float(re.search(r'export const DUR\s*=\s*([\d.]+)', src).group(1))
    m = re.search(r'export const EDL\s*=\s*(\[[\s\S]*?\]\]);', src)
    edl = json.loads(m.group(1).replace("'", '"')) if m else [['?', 0]]
    ev = {'subs': [], 'montos': [], 'tiempos': []}  # tiempos: todos los t/t0/t1 del HUD (para clasificar pops)
    llamadas = [(m.group(1), m.end() - 1) for m in re.finditer(r'\bhud\.(\w+)\(', src)]
    llamadas += [(m.group(1), m.end() - 5) for m in re.finditer(r'\b(\w+)\(hud,', src) if not src[:m.start()].rstrip().endswith('function')]
    for tipo, k in llamadas:
        a = js_args(src, k)
        if tipo in ('add', 'lang') or a.startswith('t =>'):
            continue
        for x in re.findall(r'\bt[01s]?:\s*\[?([\d.]+)', a):
            ev['tiempos'].append((float(x), tipo))
        for x in re.findall(r'ts:\s*\[([\d.,\s]+)\]', a):
            ev['tiempos'] += [(float(y), tipo) for y in x.split(',') if y.strip()]
        if tipo == 'subtitulos':
            for c in re.finditer(r"\{t0:\s*([\d.]+),\s*t1:\s*([\d.]+),\s*text:\s*\{en:\s*(['\"])(.*?)\3", a):
                ev['subs'].append({'t0': float(c.group(1)), 't1': float(c.group(2)), 'texto': c.group(4)})
                t0, t1, txt = float(c.group(1)), float(c.group(2)), c.group(4)
                for v in montos_de_texto(txt):
                    ev['montos'].append({'t': t0, 'monto': v, 'que': f'subtítulo "{txt}"'})
                # resaltado karaoke (misma cuenta que subtitulos() en lib/hud.js: reparte la duración del cue por largo de palabra + 2)
                ws = txt.split(); lens = [len(w) + 2 for w in ws]; acc = t0
                for w, l in zip(ws, lens):
                    for v in montos_de_texto(w):
                        ev['montos'].append({'t': round(acc, 2), 'monto': v, 'que': f'karaoke resalta "{w}"'})
                    acc += (t1 - t0) * l / sum(lens)
        elif tipo == 'caja':
            ks = [(float(x), num_js(y)) for x, y in re.findall(r'\{t:\s*([\d.]+),\s*v:\s*(-?[\d_.]+)\}', a)]
            for (t0, v0), (t1, v1) in zip(ks, ks[1:]):
                ev['montos'].append({'t': t1, 'monto': abs(v1 - v0), 'que': f'caja {v0:,.0f}→{v1:,.0f}'})
        elif tipo == 'recibo':
            for t, lab, am in re.findall(r"\{t:\s*([\d.]+),[^{}]*?label:\s*\{en:\s*'([^']*)'[^{}]*?\},\s*amount:\s*(-?[\d_.]+)", a):
                ev['montos'].append({'t': float(t), 'monto': abs(num_js(am)), 'que': f'recibo "{lab}" {num_js(am):,.0f}'})
        else:
            t0 = re.search(r'\bt0:\s*([\d.]+)', a)
            if not t0:
                continue
            t0 = float(t0.group(1))
            for clave in ('value', 'amount'):
                for v in re.findall(rf'\b{clave}:\s*(-?[\d_.]+)', a):
                    ev['montos'].append({'t': t0, 'monto': abs(num_js(v)), 'que': f'{tipo} {num_js(v):,.0f}'})
            for txt in re.findall(r"(?:text|sub):\s*(?:\{en:\s*)?'([^']*)'", a):
                for v in montos_de_texto(txt):
                    ev['montos'].append({'t': t0, 'monto': v, 'que': f'{tipo} "{txt}"'})
    ev['montos'] = [x for x in ev['montos'] if x['monto'] >= 10]
    ev['montos'].sort(key=lambda x: x['t'])
    ev['tiempos'] = sorted(set(ev['tiempos']))
    return dur, edl, ev


def montos_de_texto(s):
    return [float(x.replace(',', '')) for x in re.findall(r'\$\s?([\d,]+(?:\.\d+)?)', s)]


# ======================================================================= números en palabras (inglés)
U = 'zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split()
D = 'x x twenty thirty forty fifty sixty seventy eighty ninety'.split()


def palabras(n):
    n = int(round(n))
    if n < 20:
        return U[n]
    if n < 100:
        return D[n // 10] + ('' if n % 10 == 0 else ' ' + U[n % 10])
    if n < 1000:
        return U[n // 100] + ' hundred' + ('' if n % 100 == 0 else ' ' + palabras(n % 100))
    if n < 1_000_000:
        return palabras(n // 1000) + ' thousand' + ('' if n % 1000 == 0 else ' ' + palabras(n % 1000))
    return palabras(n // 1_000_000) + ' million' + ('' if n % 1_000_000 == 0 else ' ' + palabras(n % 1_000_000))


def formas(n):
    f = {palabras(n)}
    n = int(round(n))
    if 1000 < n < 10000 and n % 100 == 0 and n % 1000:  # "twenty five hundred"
        f.add(palabras(n // 100) + ' hundred')
    return f


def norm(s):
    s = re.sub(r'\$?\d[\d,]*', lambda m: palabras(float(m.group(0).strip('$').replace(',', '') or 0)) if m.group(0).strip('$').replace(',', '') else ' ', s)
    return re.sub(r'\s+', ' ', re.sub(r'[^a-z ]', ' ', s.lower().replace('-', ' '))).strip()


# ======================================================================= Gemini (con cache)
class Gemini:
    def __init__(self, cache_p, max_visual, apagado):
        self.p, self.max, self.off = cache_p, max_visual, apagado
        self.c = json.load(open(cache_p)) if os.path.exists(cache_p) else {}
        self.usadas = {M_VISUAL: 0, M_LITE: 0}

    def __call__(self, modelo, parts, json_out=False, intentos=3):
        clave = hashlib.sha1((modelo + json.dumps(parts, sort_keys=True)).encode()).hexdigest()
        if clave in self.c:
            return self.c[clave]
        if self.off or (modelo == M_VISUAL and self.usadas[M_VISUAL] >= self.max):
            return None
        cfg = {'temperature': 0}
        if json_out:
            cfg['responseMimeType'] = 'application/json'
        body = json.dumps({'contents': [{'parts': parts}], 'generationConfig': cfg}).encode()
        for k in range(intentos):
            self.usadas[modelo] += 1
            try:
                r = urllib.request.Request(API.format(modelo), data=body, headers={'Content-Type': 'application/json'})
                out = json.load(urllib.request.urlopen(r, timeout=180))
                txt = ''.join(p.get('text', '') for p in out['candidates'][0]['content']['parts']).strip()
                self.c[clave] = txt
                json.dump(self.c, open(self.p, 'w'), indent=1)
                return txt
            except Exception as e:
                print('  gemini', modelo, 'falló:', str(e)[:160], file=sys.stderr)
                if modelo == M_VISUAL and self.usadas[M_VISUAL] >= self.max:
                    break
                time.sleep(4 + 6 * k)
        return None


def b64(p):
    return base64.b64encode(open(p, 'rb').read()).decode()


# ======================================================================= 1. técnico
def tecnico(video, A):
    r = {}
    pr = json.loads(sh(['ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', video], text=True).stdout)
    v = next((s for s in pr['streams'] if s['codec_type'] == 'video'), None)
    a = next((s for s in pr['streams'] if s['codec_type'] == 'audio'), None)
    r['dur'] = float(pr['format']['duration'])
    r['video'] = v and {'codec': v['codec_name'], 'perfil': v.get('profile'), 'w': v['width'], 'h': v['height'], 'fps': eval(v['r_frame_rate']),
                        'pix': v.get('pix_fmt'), 'frames': int(v.get('nb_frames', 0)), 'dur': float(v.get('duration', 0)), 'start': float(v.get('start_time', 0))}
    r['audio'] = a and {'codec': a['codec_name'], 'sr': int(a['sample_rate']), 'ch': a['channels'], 'dur': float(a.get('duration', 0)),
                        'start': float(a.get('start_time', 0)), 'kbps': int(a.get('bit_rate', 0)) // 1000}
    if a:
        e = sh(['ffmpeg', '-hide_banner', '-nostats', '-threads', HILOS, '-i', video, '-map', '0:a', '-af', 'ebur128=peak=true', '-f', 'null', '-'], text=True).stderr
        s = e[e.rfind('Summary:'):]
        g = lambda pat: float(re.search(pat, s).group(1)) if re.search(pat, s) else None
        r['lufs'], r['lra'], r['tp'] = g(r'I:\s+(-?[\d.]+) LUFS'), g(r'LRA:\s+(-?[\d.]+) LU'), g(r'Peak:\s+(-?[\d.inf]+) dBFS')
        e = sh(['ffmpeg', '-hide_banner', '-i', video, '-map', '0:a', '-af', 'silencedetect=noise=-50dB:d=1.5', '-f', 'null', '-'], text=True).stderr
        r['silencios'] = [(float(x), float(y)) for x, y in zip(re.findall(r'silence_start: (-?[\d.]+)', e), re.findall(r'silence_end: ([\d.]+)', e))]
        if len(re.findall(r'silence_start', e)) > len(r['silencios']):
            r['silencios'].append((float(re.findall(r'silence_start: (-?[\d.]+)', e)[-1]), r['dur']))
        x = A['mix']
        r['clip_muestras'] = int((np.abs(x) >= 0.999).sum())
        r['clip_rachas'] = int(((np.abs(x[1:]) >= 0.999) & (np.abs(x[:-1]) >= 0.999)).any(1).sum())
        r['dc'] = float(np.abs(x.mean(0)).max())
        # clicks: saltos de muestra a muestra enormes respecto del entorno
        d = np.abs(np.diff(x.mean(1)))
        lim = max(0.25, 12 * np.percentile(d, 99.9))
        r['clicks'] = [round(i / A['sr'], 3) for i in np.where(d > lim)[0][:20]]
    e = sh(['ffmpeg', '-hide_banner', '-threads', HILOS, '-i', video, '-map', '0:v', '-vf',
            'scale=480:270,blackdetect=d=0.1:pix_th=0.10,freezedetect=n=0.002:d=0.4', '-f', 'null', '-'], text=True).stderr
    r['negros'] = [(float(x), float(y)) for x, y in zip(re.findall(r'black_start:([\d.]+)', e), re.findall(r'black_end:([\d.]+)', e))]
    fs = [float(x) for x in re.findall(r'freeze_start: ([\d.]+)', e)]
    fe = [float(x) for x in re.findall(r'freeze_end: ([\d.]+)', e)]
    if len(fe) < len(fs):
        fe.append(r['dur'])
    r['congelados'] = list(zip(fs, fe))
    return r


# ======================================================================= audio
def leer_audio(p, sr=48000, ch=2):
    raw = sh(['ffmpeg', '-loglevel', 'error', '-i', p, '-map', '0:a:0', '-f', 'f32le', '-ac', str(ch), '-ar', str(sr), '-'], check=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, ch).copy()


def envolvente(x, sr, hz=100):
    m = x if x.ndim == 1 else x.mean(1)
    n = sr // hz
    m = m[:len(m) // n * n].reshape(-1, n)
    return np.sqrt((m ** 2).mean(1) + 1e-12)


def tramos_habla(wav_p, d=0.1, noise=-38, off=0.0):
    e = sh(['ffmpeg', '-hide_banner', '-i', wav_p, '-af', f'silencedetect=noise={noise}dB:d={d}', '-f', 'null', '-'], text=True).stderr
    dur = float(sh(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', wav_p], text=True).stdout)
    S = [(float(x), float(y)) for x, y in zip(re.findall(r'silence_start: (-?[\d.]+)', e), re.findall(r'silence_end: ([\d.]+)', e))]
    segs, a = [], 0.0
    for s0, s1 in S:
        if s0 - a > 0.03:
            segs.append((a + off, s0 + off))
        a = s1
    if dur and dur - a > 0.03:
        segs.append((a + off, dur + off))
    return segs


# ======================================================================= 2. flicker / pops
def señal_video(video, fps, W=320, H=180):
    raw = sh(['ffmpeg', '-loglevel', 'error', '-threads', HILOS, '-i', video, '-map', '0:v', '-vf', f'scale={W}:{H}:flags=area,format=gray', '-f', 'rawvideo', '-'], check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, H, W)


def flicker(F, fps, cortes, hud_t, hud_dir, toma_de):
    n = len(F)
    f = F.astype(np.int16)
    d1 = np.zeros(n); d2 = np.zeros(n)
    B = 20  # bloques de 20x20 px a 320x180 => 16x9 bloques
    nb = (F.shape[1] // B, F.shape[2] // B)
    bd1 = np.zeros((n, nb[0] * nb[1])); bd2 = np.zeros((n, nb[0] * nb[1]))
    blk = lambda x: x[:, :nb[0] * B, :nb[1] * B].reshape(-1, nb[0], B, nb[1], B).mean((2, 4)).reshape(len(x), -1)
    for i in range(1, n, 64):  # en tandas para no usar mucha memoria
        j = min(n, i + 64)
        a = np.abs(f[i:j] - f[i - 1:j - 1]).astype(np.float32)
        d1[i:j] = a.mean((1, 2)); bd1[i:j] = blk(a)
        k = min(n - 1, j)
        if i < k:
            b = np.abs(f[i + 1:k + 1] - f[i - 1:k - 1]).astype(np.float32)
            d2[i:k] = b.mean((1, 2)); bd2[i:k] = blk(b)
    luma = F.reshape(n, -1).mean(1)
    zona_corte = set()
    for c in cortes:
        zona_corte |= {c - 1, c, c + 1}
    hallazgos = []

    def es_hud(t, tol=0.2):
        return any(abs(t - x) <= tol for x, _ in hud_t)

    def hud_en_bloques(i, bloques):
        if not hud_dir:
            return None
        try:
            al = []
            for k in (i - 1, i):
                im = alfa(os.path.join(hud_dir, f'{k:05d}.png'), (nb[1] * B, nb[0] * B))
                al.append(np.asarray(im, np.float32))
            m = np.maximum(al[0], al[1])
            mb = m.reshape(nb[0], B, nb[1], B).max((1, 3)).reshape(-1)
            return float(np.mean([mb[b] > 20 for b in bloques]))
        except Exception:
            return None

    def hud_area(i):
        """fracción del cuadro donde el alfa del HUD cambia entre i-1 e i"""
        if not hud_dir:
            return None
        try:
            al = [np.asarray(alfa(os.path.join(hud_dir, f'{k:05d}.png'), (320, 180)), np.int16) for k in (i - 1, i)]
            return float((np.abs(al[1] - al[0]) > 25).mean())
        except Exception:
            return None

    # cortes del EDL: ¿hay salto donde dice?
    cortes_info = []
    for c in cortes:
        w = range(max(1, c - 2), min(n, c + 3))
        k = max(w, key=lambda i: d1[i]) if len(w) else c
        cortes_info.append({'frame': c, 't': c / fps, 'detectado': int(k), 'dif': round(float(d1[k]), 1), 'off_frames': int(k - c)})
    for i in range(2, n - 2):
        t = i / fps
        if i in zona_corte:
            continue
        loc = np.median(np.r_[d1[max(1, i - 8):i - 1], d1[i + 2:i + 9]])
        # (a) salto global aislado fuera de corte
        if d1[i] > max(4.0, 4 * loc) and d1[i] > 3:
            tipo = 'corte no previsto' if d1[i] > 25 else 'salto global'
            h = hud_area(i)
            origen = ('HUD' if h > 0.03 else '3D') if h is not None else ('HUD?' if es_hud(t) else '3D?')
            hallazgos.append({'frame': i, 't': t, 'tipo': tipo, 'dif': round(float(d1[i]), 1), 'base': round(float(loc), 2), 'origen': origen})
        # (b) cuadro único distinto de sus dos vecinos, que se parecen entre sí (flicker)
        T = max(1.5, 3 * loc)
        if d1[i] > T and d1[i + 1] > T and d2[i] < 0.5 * min(d1[i], d1[i + 1]):
            h = hud_area(i)
            hallazgos.append({'frame': i, 't': t, 'tipo': 'flicker 1 cuadro', 'dif': round(float(d1[i]), 1), 'base': round(float(loc), 2),
                              'origen': ('HUD' if h > 0.03 else '3D') if h is not None else '3D?'})
        # (c) luminancia: cuadro fuera de la recta de sus vecinos
        if abs(luma[i] - (luma[i - 1] + luma[i + 1]) / 2) > 2.5 and abs(luma[i - 1] - luma[i + 1]) < 1.0 and (i + 1) not in zona_corte:
            h = hud_area(i)
            hallazgos.append({'frame': i, 't': t, 'tipo': 'parpadeo de luz', 'dif': round(float(luma[i] - luma[i - 1]), 1), 'base': 0,
                              'origen': ('HUD' if h > 0.03 else '3D') if h is not None else '3D?'})
        # (d) pops locales: bloques que aparecen 1 cuadro, o cambian de golpe sin movimiento alrededor
        if (i + 1) in zona_corte:
            continue
        bl1 = np.where((bd1[i] > 28) & (bd1[i + 1] > 28) & (bd2[i] < 0.35 * np.minimum(bd1[i], bd1[i + 1])))[0]
        vec = np.median(np.r_[bd1[max(1, i - 6):i - 1], bd1[i + 2:i + 7]], axis=0)
        bl2 = np.where((bd1[i] > 40) & (vec < 5))[0]
        for bl, tipo in ((bl1, 'pop local 1 cuadro'), (bl2, 'aparición/desaparición brusca')):
            if len(bl):
                h = hud_en_bloques(i, list(bl))
                origen = 'HUD' if (h is not None and h > 0.5) else ('3D' if h is not None else ('HUD?' if es_hud(t) else '3D?'))
                hallazgos.append({'frame': i, 't': t, 'tipo': tipo, 'bloques': len(bl), 'origen': origen,
                                  'dif': round(float(bd1[i][bl].max()), 1), 'xy': [int(bl[0] % nb[1] * 120 + 60), int(bl[0] // nb[1] * 120 + 60)]})
    # agrupar cuadros consecutivos del mismo tipo
    hallazgos.sort(key=lambda h: (h['tipo'], h['frame']))
    grup = []
    for h in hallazgos:
        if grup and grup[-1]['tipo'] == h['tipo'] and h['frame'] - grup[-1]['frame_fin'] <= 2 and grup[-1].get('origen') == h.get('origen'):
            g = grup[-1]; g['frame_fin'] = h['frame']; g['n'] += 1; g['dif'] = max(g['dif'], h['dif'])
        else:
            grup.append({**h, 'frame_fin': h['frame'], 'n': 1})
    for g in grup:
        g['toma'] = toma_de(g['t'])
    grup.sort(key=lambda g: g['frame'])
    return {'d1': d1, 'd2': d2, 'luma': luma, 'hallazgos': grup, 'cortes': cortes_info}


def exposicion(F, edl_frames, nombres):
    out = []
    for (a, b), k in zip(edl_frames, nombres):
        x = F[a:b:3]
        if not len(x):
            continue
        out.append({'toma': k, 'media': round(float(x.mean()), 1), 'quemado%': round(float((x >= 250).mean() * 100), 2),
                    'negro%': round(float((x <= 8).mean() * 100), 2), 'contraste': round(float(x.std()), 1)})
    return out


def cobertura_hud(hud_dir, edl_frames, nombres, paso=6):
    """% medio del cuadro tapado por HUD opaco (alfa > 200) en cada toma"""
    out = {}
    if not hud_dir:
        return out
    for (a, b), k in zip(edl_frames, nombres):
        v = []
        for i in range(a, b, paso):
            try:
                v.append((np.asarray(alfa(os.path.join(hud_dir, f'{i:05d}.png')).reduce(8)) > 200).mean())
            except Exception:
                pass
        if v:
            out[k] = {'media': round(float(np.mean(v)) * 100, 1), 'max': round(float(np.max(v)) * 100, 1)}
    return out


def detalles(video, hallazgos, fps, outd, max_n=14):
    """tira de 3 cuadros (anterior, sospechoso, siguiente) + recorte a resolución completa donde cambió"""
    cand = [h for h in hallazgos if not str(h.get('origen', '')).startswith('HUD')]
    cand = sorted(cand, key=lambda h: -h['dif'])[:max_n]
    ft = fuente(20)
    for h in cand:
        i = h['frame']
        p = os.path.join(TMP, f'd_{i}_%d.png')
        sh(['ffmpeg', '-loglevel', 'error', '-y', '-ss', f'{(i - 1.5) / fps:.4f}', '-i', video, '-frames:v', '3', p])
        ims = [Image.open(p % k).convert('RGB') for k in (1, 2, 3) if os.path.exists(p % k)]
        if len(ims) < 3:
            continue
        W = 620; Hh = W * 9 // 16
        filas = 2 if h.get('xy') else 1
        lam = Image.new('RGB', (3 * W + 16, filas * (Hh + 8) + 8), '#222'); g = ImageDraw.Draw(lam)
        for k, im in enumerate(ims):
            lam.paste(im.resize((W, Hh)), (4 + k * (W + 4), 4))
            g.text((10 + k * (W + 4), 8), f'cuadro {i - 1 + k}  {mmss((i - 1 + k) / fps)}', fill='#ffe066', font=ft, stroke_width=2, stroke_fill='#000')
            if h.get('xy'):
                x, y = h['xy']; r = 180
                box = (max(0, x - r), max(0, y - r), min(1920, x + r), min(1080, y + r))
                lam.paste(im.crop(box).resize((Hh, Hh)), (4 + k * (W + 4) + (W - Hh) // 2, Hh + 12))
        nom = f'detalle_{i:05d}.jpg'
        lam.save(os.path.join(outd, nom), quality=88)
        h['detalle'] = nom


def grafico(path, d1, luma, fps, cortes, hallazgos, nombres_cortes):
    W, H, ml, mt = 1900, 640, 60, 30
    im = Image.new('RGB', (W, H), '#fbfaf7'); g = ImageDraw.Draw(im); ft = fuente(14); ftb = fuente(16)
    n = len(d1); T = n / fps
    X = lambda i: ml + (W - ml - 20) * i / max(1, n - 1)
    paneles = [('diferencia cuadro a cuadro (0-255)', d1, 30, 60), ('luminancia media', luma, 360, 250)]
    for tit, s, y0, h in [(paneles[0][0], d1, mt, 330), (paneles[1][0], luma, 400, 200)]:
        top = max(1e-6, float(np.percentile(s, 99.7)) * 1.15) if tit.startswith('dif') else 255
        lo = 0
        g.rectangle([ml, y0, W - 20, y0 + h], outline='#c9c4ba')
        g.text((ml + 6, y0 + 4), tit + (f'  (eje recortado a {top:.0f})' if tit.startswith('dif') else ''), fill='#333', font=ftb)
        for c, k in zip(cortes, nombres_cortes):
            x = X(c); g.line([x, y0, x, y0 + h], fill='#e4513f', width=1)
            if tit.startswith('dif'):
                g.text((x + 2, y0 + h - 18), k, fill='#e4513f', font=ft)
        pts = [(X(i), y0 + h - (min(top, s[i]) - lo) / (top - lo) * h) for i in range(n)]
        g.line(pts, fill='#2a6f97', width=1)
        if tit.startswith('dif'):
            for hh in hallazgos:
                x = X(hh['frame']); col = '#d62828' if not str(hh.get('origen', '')).startswith('HUD') else '#f4a261'
                g.ellipse([x - 5, y0 + 20, x + 5, y0 + 30], fill=col)
    for s in range(0, int(T) + 1, 5):
        x = X(s * fps); g.line([x, 605, x, 612], fill='#333'); g.text((x - 10, 614), f'{s}s', fill='#333', font=ft)
    g.text((W - 520, 4), 'rojo: cortes del EDL · puntos: hallazgos (rojo 3D, naranja HUD)', fill='#555', font=ft)
    im.save(path)


# ======================================================================= 3. sync
def correlacion(a, b, lag_max):
    """lag (en muestras de la envolvente) que mejor alinea b dentro de a: a[t+lag] ~ b[t]"""
    a = (a - a.mean()) / (a.std() + 1e-9); b = (b - b.mean()) / (b.std() + 1e-9)
    best, bl = -9, 0
    for L in range(-lag_max, lag_max + 1):
        if L >= 0:
            x, y = a[L:L + len(b)], b[:len(a) - L]
        else:
            x, y = a[:len(b) + L], b[-L:len(a) - L]
        m = min(len(x), len(y))
        if m < 20:
            continue
        c = float(np.dot(x[:m], y[:m]) / m)
        if c > best:
            best, bl = c, L
    return bl, best


def sync(A, args, ev, gem, frases, inicios, outd):
    r = {}
    if not args.voz:
        return r
    voz = leer_audio(args.voz, A['sr'], 1)[:, 0]
    ev_v = np.log(envolvente(voz, A['sr']) + 1e-4); ev_m = np.log(envolvente(A['mix'], A['sr']) + 1e-4)
    L, c = correlacion(ev_m, ev_v, 300)
    r['offset_medido'], r['offset_corr'] = L / 100, round(c, 3)
    off = args.voz_offset if args.voz_offset is not None else L / 100
    r['offset_usado'] = off
    # voz vs. fondo (música + SFX): restamos la voz alineada y medimos lo que queda mientras se habla
    mix = A['mix'].mean(1); vv = np.zeros_like(mix); o = int(round(off * A['sr'])); n = max(0, min(len(voz), len(mix) - o)); vv[o:o + n] = voz[:n]
    g = float(np.dot(mix, vv) / max(1e-9, np.dot(vv, vv))); resto = mix - g * vv
    e_v, e_r = envolvente(g * vv, A['sr'], 10), envolvente(resto, A['sr'], 10)
    hv = e_v > 0.02 * max(g, 1e-3)
    rel = lambda a, b: (round(float(20 * np.log10(np.median(e_v[a:b][hv[a:b]] / e_r[a:b][hv[a:b]]))), 1) if hv[a:b].any() else None)
    r['voz_fondo_db'] = rel(0, len(e_v))
    # deriva: correlación local por frase
    segs = tramos_habla(args.voz, 0.1, -38, off)
    r['tramos'] = segs
    fr = []
    for k, (t_ini, txt) in enumerate(zip(inicios, frases)):
        esp = t_ini + off
        # inicio real = primer tramo de habla que empieza cerca
        cand = [s for s in segs if s[1] > esp - 0.05]
        det = cand[0][0] if cand else None
        fin = inicios[k + 1] + off if k + 1 < len(inicios) else (segs[-1][1] if segs else esp + 3)
        habla = [s for s in segs if s[0] >= esp - 0.15 and s[1] <= fin + 0.05]
        fin_real = habla[-1][1] if habla else fin
        a0, a1 = max(int(off * 100), int(max(0, esp - 0.2) * 100)), int((fin_real + 0.2) * 100)
        lv = a0 - int(off * 100)
        loc = None
        if lv >= 0 and a1 <= len(ev_m):
            Lk, ck = correlacion(ev_m[a0 - 30 if a0 >= 30 else 0:a1 + 30], ev_v[lv:lv + (a1 - a0)], 30)
            loc = round((Lk - (30 if a0 >= 30 else 0)) / 100, 2)
            if ck < 0.45:
                loc = f'{loc}? (corr {ck:.2f})'
        fr.append({'n': k + 1, 'texto': txt, 'esperado': round(esp, 2), 'detectado': det and round(det, 2), 'fin': round(fin_real, 2), 'voz_fondo': rel(int(esp * 10), int(fin_real * 10)),
                   'delta': det and round(det - esp, 2), 'deriva_mezcla': loc, 'tramos': habla})
    r['frases'] = fr
    # momento en que se dice cada monto
    dichos = []
    for f in fr:
        nt = norm(f['texto'])
        cands = {}
        for m in ev['montos']:
            for fo in formas(m['monto']):
                if re.search(r'\b' + fo + r'\b', nt):
                    cands[fo] = m['monto']
        if not cands:
            continue
        subt = [s for s in tramos_habla_ventana(args.voz, f['esperado'] - off, f['fin'] - off + 0.1, off)] or f['tramos']
        trans = []
        subt = [x for x in subt if x[1] - x[0] >= 0.15]  # los tramos de 50 ms son respiraciones/clicks: Gemini inventa palabras
        for (s0, s1) in subt:
            tx = transcribir(gem, args.voz, s0 - off, s1 - off, outd)
            trans.append(norm(tx) if tx else None)
        for fo, monto in cands.items():
            t_dicho, metodo = None, ''
            if all(x is not None for x in trans) and any(re.search(r'\b' + fo.split()[0] + r'\b', x) for x in trans):
                # tramo donde arranca el número (buscamos la frase completa, o al menos su primera palabra seguida de la segunda)
                clave = ' '.join(fo.split()[:2])
                for (s0, s1), x in zip(subt, trans):
                    mm = re.search(r'\b' + re.escape(clave) + r'\b', x) or re.search(r'\b' + fo.split()[0] + r'\b', x)
                    if mm:
                        frac = len(x[:mm.start()].replace(' ', '')) / max(1, len(x.replace(' ', '')))
                        t_dicho = s0 + frac * (s1 - s0); metodo = 'transcripción por tramo'
                        break
            if t_dicho is None:  # reparto proporcional al texto sobre el habla de la frase
                pos = nt.find(fo)
                frac = len(nt[:pos].replace(' ', '')) / max(1, len(nt.replace(' ', '')))
                tot = sum(b - a for a, b in subt); acc = frac * tot
                for a, b in subt:
                    if acc <= b - a:
                        t_dicho = a + acc; break
                    acc -= b - a
                metodo = 'reparto proporcional'
            dichos.append({'monto': monto, 'palabras': fo, 't': round(t_dicho, 2), 'frase': f['n'], 'metodo': metodo})
    r['dichos'] = dichos
    # comparar cada evento del HUD con monto
    ch = []
    for m in ev['montos']:
        ds = [d for d in dichos if abs(d['monto'] - m['monto']) < 0.5]
        if not ds:
            ch.append({**m, 'dicho': None, 'dt': None, 'estado': 'no se dice (solo visual)'})
            continue
        d = min(ds, key=lambda d: abs(d['t'] - m['t']))
        dt = m['t'] - d['t']
        est = 'OK' if abs(dt) <= args.tol else ('adelantado' if dt < 0 else 'atrasado')
        if abs(dt) > 8:
            est = 'recordatorio (lejos de cuando se dice)'
        ch.append({**m, 'dicho': d['t'], 'dt': round(dt, 2), 'estado': est})
    r['montos'] = ch
    # subtítulos: ¿coinciden con la frase que se escucha?
    subs = []
    for s in ev['subs']:
        ws = set(norm(s['texto']).split())
        best = max(fr, key=lambda f: len(ws & set(norm(f['texto']).split())) / max(1, len(ws)))
        cov = len(ws & set(norm(best['texto']).split())) / max(1, len(ws))
        ini = best['detectado'] or best['esperado']
        est = 'OK'
        if s['t0'] < ini - args.tol:
            est = 'aparece antes de la frase'
        elif s['t0'] > best['fin']:
            est = 'aparece cuando la frase ya terminó'
        elif s['t1'] < ini:
            est = 'no se superpone con la frase'
        subs.append({**s, 'frase': best['n'], 'cobertura': round(cov, 2), 'frase_ini': ini, 'frase_fin': best['fin'], 'estado': est})
    r['subs'] = subs
    return r


def tramos_habla_ventana(wav, a, b, off):
    """tramos finos (pausas >= 80 ms) dentro de [a, b] del archivo de voz, en tiempo global"""
    tmp = os.path.join(TMP, f'v_{a:.2f}_{b:.2f}.wav')
    sh(['ffmpeg', '-loglevel', 'error', '-y', '-ss', f'{max(0, a):.3f}', '-to', f'{b:.3f}', '-i', wav, '-ac', '1', tmp])
    return [(s0 + max(0, a) + off, s1 + max(0, a) + off) for s0, s1 in tramos_habla(tmp, 0.08, -40)]


def transcribir(gem, wav, a, b, outd):
    tmp = os.path.join(TMP, f'c_{a:.2f}_{b:.2f}.mp3')
    sh(['ffmpeg', '-loglevel', 'error', '-y', '-ss', f'{max(0, a - 0.03):.3f}', '-to', f'{b + 0.03:.3f}', '-i', wav, '-ac', '1', '-b:a', '64k', tmp])
    return gem(M_LITE, [{'inlineData': {'mimeType': 'audio/mp3', 'data': b64(tmp)}},
                        {'text': 'Verbatim transcript of this short English audio clip: every word, including short words at the very start and end. Write numbers in words (e.g. forty-five thousand five hundred), never digits. Only the words, no labels. Empty answer if there is no speech.'}])


# ======================================================================= 4. hojas de contacto + Gemini
PROMPT_VISUAL = """You are a strict video QA reviewer for a YouTube channel made with 3D low-poly diorama scenes (three.js, characters are small mini figures) with a flat 2D HUD overlay (money counter pill top-left, receipts, callouts, subtitles at the bottom).
This contact sheet shows {n} frames of the final video; above each frame there is a yellow label "#k  m:ss.ss  shot X" on the dark background (added by QA, NOT part of the video).
List every visible DEFECT. Look specifically for: characters sunk into the floor or floating above it; characters or objects intersecting walls/counters; camera inside or clipping through geometry (half-cut walls, see-through objects); missing textures, black or pink surfaces, z-fighting, broken shadows; text overlapping other text, text cut off by the frame edge, HUD elements covering a character's face, unreadable text (low contrast, too small); aliasing/jagged edges or shimmer; shots overexposed or too dark; empty, confusing or boring framing (nothing to look at, subject out of frame).
Do NOT report the QA labels. Do NOT report stylistic choices (low-poly look, flat colors) as defects.
Answer ONLY a JSON array; each item: {{"frame": k, "severity": "alta"|"media"|"baja", "defect": "<short description in Spanish>", "fix": "<suggested fix in Spanish>"}}. Empty array if nothing is wrong."""


def hojas(video, tiempos, outd, toma_de, por_hoja=12, ancho=640):
    fts = fuente(22)
    rutas = []
    cuadros = []
    for k, (t, motivo) in enumerate(tiempos):
        p = os.path.join(TMP, f'f_{k:03d}.jpg')
        sh(['ffmpeg', '-loglevel', 'error', '-y', '-ss', f'{t:.3f}', '-i', video, '-frames:v', '1', '-vf', f'scale={ancho}:-2', '-q:v', '3', p])
        if os.path.exists(p):
            cuadros.append((k + 1, t, motivo, p))
    for h in range(0, len(cuadros), por_hoja):
        grupo = cuadros[h:h + por_hoja]
        cols = 3 if len(grupo) > 4 else 2
        filas = math.ceil(len(grupo) / cols)
        w0, h0, bh = ancho, ancho * 9 // 16, 30
        im = Image.new('RGB', (cols * w0 + (cols + 1) * 8, filas * (h0 + bh) + (filas + 1) * 8), '#222')
        g = ImageDraw.Draw(im)
        for j, (k, t, motivo, p) in enumerate(grupo):
            x, y = 8 + (j % cols) * (w0 + 8), 8 + (j // cols) * (h0 + bh + 8)
            g.text((x + 4, y + 3), f'#{k}  {mmss(t)}  shot {toma_de(t)}', fill='#ffe066', font=fts)
            im.paste(Image.open(p).resize((w0, h0)), (x, y + bh))
        ruta = os.path.join(outd, f'hoja_{h // por_hoja + 1:02d}.jpg')
        im.save(ruta, quality=88)
        rutas.append((ruta, grupo))
    return rutas


def revision_visual(gem, hs):
    out = []
    for ruta, grupo in hs:
        parts = [{'inlineData': {'mimeType': 'image/jpeg', 'data': b64(ruta)}}, {'text': PROMPT_VISUAL.format(n=len(grupo))}]
        txt = gem(M_VISUAL, parts, json_out=True)
        modelo = M_VISUAL
        if txt is None:
            txt = gem(M_LITE, parts, json_out=True); modelo = M_LITE
        items = []
        if txt is None:
            out.append({'frame': None, 't': None, 'severity': '?', 'defect': 'Gemini no respondió (cuota/red o --sin-gemini): revisar la hoja a mano', 'fix': '', 'hoja': os.path.basename(ruta)})
            continue
        try:
            items = json.loads(re.sub(r'^```(json)?|```$', '', (txt or '').strip()))
        except Exception:
            items = [{'frame': None, 'severity': '?', 'defect': f'respuesta no JSON: {(txt or "")[:200]}', 'fix': ''}]
        idx = {k: (t, p) for k, t, _, p in grupo}
        for it in items if isinstance(items, list) else []:
            k = it.get('frame')
            it['t'] = idx.get(k, (None,))[0] if isinstance(k, int) else None
            it['hoja'] = os.path.basename(ruta); it['modelo'] = modelo
            out.append(it)
    return out


# ======================================================================= informe
def veredicto_auto(T, FL, S, VIS, args):
    graves, obs = [], []
    if T['audio'] is None:
        graves.append('sin audio')
    else:
        if T['lufs'] is not None and abs(T['lufs'] + 14) > 1:
            obs.append(f"loudness {T['lufs']} LUFS (objetivo −14 ±1)")
        if T['tp'] is not None and T['tp'] > -1:
            obs.append(f"true peak {T['tp']} dBTP > −1")
        if T['clip_rachas'] > 0:
            graves.append(f"clipping ({T['clip_rachas']} muestras seguidas a fondo de escala)")
    if T['negros']:
        obs.append('cuadros negros')
    if any(b - a >= 1.0 for a, b in T['congelados']):
        obs.append('congelados ≥ 1 s')
    duros = [h for h in FL['hallazgos'] if h['tipo'] in ('flicker 1 cuadro', 'parpadeo de luz', 'corte no previsto', 'pop local 1 cuadro') and not str(h.get('origen', '')).startswith('HUD')]
    if duros:
        graves.append(f'{len(duros)} flicker/pops en el 3D')
    if any(abs(c['off_frames']) > 1 for c in FL['cortes']):
        obs.append('cortes corridos respecto del EDL')
    if S:
        if S.get('offset_usado') is not None and abs(S['offset_medido'] - S['offset_usado']) > 0.08:
            graves.append(f"voz corrida {S['offset_medido'] - S['offset_usado']:+.2f} s respecto de lo declarado")
        mal = [m for m in S.get('montos', []) if m['estado'] in ('adelantado', 'atrasado')]
        if mal:
            obs.append(f'{len(mal)} montos fuera de ±{args.tol} s de la voz')
        bajas = [f['n'] for f in S.get('frases', []) if f.get('voz_fondo') is not None and f['voz_fondo'] < 6]
        if bajas:
            obs.append(f'voz tapada por el fondo (< 6 dB) en frases {bajas}')
        if any(s['estado'] != 'OK' for s in S.get('subs', [])):
            obs.append('subtítulos fuera de su frase')
    if any(v.get('severity') == 'alta' for v in VIS):
        obs.append('defectos visuales de severidad alta (según Gemini, a confirmar)')
    v = 'RECHAZADO' if graves else ('APROBADO CON OBSERVACIONES' if obs else 'APROBADO')
    return v, graves, obs


def tabla(filas, cab):
    s = '| ' + ' | '.join(cab) + ' |\n|' + '---|' * len(cab) + '\n'
    for f in filas:
        s += '| ' + ' | '.join(str(x).replace('|', '/') for x in f) + ' |\n'
    return s


def informe(outd, nombre, video, T, FL, EXP, S, VIS, hs, rev, args, ev):
    v, graves, obs = veredicto_auto(T, FL, S, VIS, args)
    L = [f'# QA · {nombre}', '', f'Video: `{os.path.relpath(video, AQ)}` (modificado {time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(os.path.getmtime(video)))}) · generado {time.strftime("%Y-%m-%d %H:%M")} por `qa/qa_video.py`.', '']
    if rev and rev.get('veredicto'):
        L += [f'## Veredicto: **{rev["veredicto"]}**', '', f'(Automático: {v}. El veredicto final es de la revisión del agente, que vio las hojas.)', '']
    else:
        L += [f'## Veredicto automático: **{v}**', '', '(Falta la revisión del agente: `revision.json`.)', '']
    if graves or obs:
        L += ['Motivos automáticos: ' + '; '.join(graves + obs) + '.', '']
    if rev:
        if rev.get('resumen'):
            L += [rev['resumen'], '']
        if rev.get('arreglos'):
            L += ['## Arreglos, por prioridad', '']
            L += [tabla([(a.get('prioridad', ''), a.get('t', ''), a.get('toma', ''), a.get('problema', ''), a.get('arreglo', '')) for a in rev['arreglos']],
                         ['Prio', 'Tiempo', 'Toma', 'Problema', 'Arreglo sugerido']), '']
    # 1. técnico
    vi, au = T['video'], T['audio']
    L += ['## 1. Técnico', '']
    ok = lambda c: 'OK' if c else '**MAL**'
    filas = [('Duración', f"{T['dur']:.2f} s (video {vi['dur']:.2f}, audio {au['dur'] if au else '-'} s)", ok(not au or abs(vi['dur'] - au['dur']) < 0.1)),
             ('Video', f"{vi['codec']} {vi['perfil']} {vi['w']}x{vi['h']} {vi['fps']:.3f} fps {vi['pix']} · {vi['frames']} cuadros", ok(vi['w'] >= 1920 and vi['pix'] == 'yuv420p')),
             ('Audio', f"{au['codec']} {au['sr']} Hz {au['ch']} canales {au['kbps']} kbps" if au else 'NO HAY', ok(au))]
    if au:
        filas += [('Loudness integrado', f"{T['lufs']} LUFS (LRA {T['lra']})", ok(abs(T['lufs'] + 14) <= 1)),
                  ('True peak', f"{T['tp']} dBTP", ok(T['tp'] <= -1)),
                  ('Clipping', f"{T['clip_muestras']} muestras a fondo, {T['clip_rachas']} seguidas", ok(T['clip_rachas'] == 0)),
                  ('Clicks (saltos de muestra)', ', '.join(f'{c}s' for c in T['clicks'][:8]) or 'ninguno', ok(not T['clicks'])),
                  ('Silencios > 1,5 s (−50 dB)', ', '.join(f'{a:.1f}–{b:.1f}' for a, b in T['silencios']) or 'ninguno', ok(not T['silencios']))]
    filas += [('Cuadros negros', ', '.join(f'{a:.2f}–{b:.2f}' for a, b in T['negros']) or 'ninguno', ok(not T['negros'])),
              ('Congelados ≥ 1 s', ', '.join(f'{a:.2f}–{b:.2f} ({toma_global(a)})' for a, b in T['congelados'] if b - a >= 1) or 'ninguno', ok(not any(b - a >= 1 for a, b in T['congelados']))),
              ('Quietos 0,4–1 s (info)', ', '.join(f'{a:.2f}–{b:.2f}' for a, b in T['congelados'] if b - a < 1) or 'ninguno', '')]
    L += [tabla(filas, ['Chequeo', 'Valor', '']), '']
    # 2. flicker
    L += ['## 2. Flicker, saltos y pops', '', '![diferencias](diferencias.png)', '']
    corr = [c for c in FL['cortes'] if c['off_frames'] != 0 or c['dif'] < 6]
    L += [f"Cortes del EDL: {len(FL['cortes'])}. " + ('Todos caen en el cuadro previsto.' if not corr else 'Revisar: ' + '; '.join(
        f"{c['t']:.2f}s detectado {c['off_frames']:+d} cuadros (dif {c['dif']})" for c in corr)), '']
    hs_ = FL['hallazgos']
    if hs_:
        L += [tabla([(f"{mmss(h['t'])}" + (f"–{mmss(h['frame_fin'] / vi['fps'])}" if h['frame_fin'] != h['frame'] else ''), h['frame'], h['toma'], h['tipo'],
                      h.get('origen', '3D'), h['dif'], h.get('xy', ''), f"[ver]({h['detalle']})" if h.get('detalle') else '') for h in hs_[:60]],
                    ['Tiempo', 'Cuadro', 'Toma', 'Tipo', 'Origen', 'Dif', 'x,y (1080p)', 'Detalle']), '']
        if len(hs_) > 60:
            L += [f'(+{len(hs_) - 60} más en datos.json)', '']
    else:
        L += ['Sin saltos fuera de corte ni cuadros sueltos.', '']
    L += ['Exposición por toma (luma 0-255 a 320x180) y cuánto la tapa el HUD:', '', tabla([(e['toma'], e['media'], e['quemado%'], e['negro%'], e['contraste'],
          f"{e['hud']['media']} (máx {e['hud']['max']})" if e.get('hud') else '-') for e in EXP], ['Toma', 'Media', '% quemado', '% negro', 'Contraste', '% tapado por HUD']), '']
    tapadas = [e['toma'] for e in EXP if e.get('hud') and e['hud']['media'] > 60]
    if tapadas:
        L += [f"Tomas casi invisibles bajo el HUD (> 60 % tapado en promedio): {', '.join(tapadas)}. El 3D de esas tomas no se ve.", '']
    # 3. sync
    L += ['## 3. Sincronía voz / HUD', '']
    if S:
        L += [f"Voz dentro de la mezcla final: corrida {S['offset_medido']:.2f} s (correlación {S['offset_corr']}); declarado {args.voz_offset if args.voz_offset is not None else '—'} s.", '']
        L += [f"Voz sobre fondo (música+SFX) mientras se habla: {S.get('voz_fondo_db')} dB de mediana (recomendado ≥ 8 dB; < 6 dB cuesta entender en el celular).", '']
        L += [tabla([(f['n'], f['esperado'], f['detectado'], f['delta'], f['deriva_mezcla'], f.get('voz_fondo'), f['texto'][:60]) for f in S['frases']],
                    ['#', 'Esperado', 'Detectado', 'Δ', 'Deriva local en mezcla', 'Voz/fondo dB', 'Frase']), '']
        L += ['Montos en pantalla vs. cuando se dicen (tolerancia ±%.1f s; Δ<0 = aparece antes de decirlo):' % args.tol, '']
        L += [tabla([(mmss(m['t']), m['que'], f"${m['monto']:,.0f}", m['dicho'] and mmss(m['dicho']), m['dt'], m['estado']) for m in S['montos']],
                    ['En pantalla', 'Elemento', 'Monto', 'Se dice', 'Δ s', 'Estado']), '']
        L += ['Subtítulos vs. frase que suena:', '']
        L += [tabla([(f"{s['t0']}–{s['t1']}", s['texto'], s['frase'], f"{s['frase_ini']}–{s['frase_fin']}", s['estado']) for s in S['subs']],
                    ['Cue', 'Texto', 'Frase', 'Frase suena', 'Estado']), '']
        cortes_v = []
        ons = [f['detectado'] or f['esperado'] for f in S['frases']]
        for k, t0 in EDL_GLOBAL[1:]:
            o = min(ons, key=lambda x: abs(x - t0))
            cortes_v.append(f'{k} {t0:.2f} ({t0 - o:+.2f})')
        L += ['Cortes vs. inicio de frase más cercano: ' + ', '.join(cortes_v), '']
    else:
        L += ['Sin pista de voz (`--voz`): no se midió.', '']
    # 4. visual
    L += ['## 4. Revisión visual', '']
    L += [' · '.join(f'[{os.path.basename(r)}]({os.path.basename(r)})' for r, _ in hs), '']
    if VIS:
        L += ['Lo que marcó Gemini (asistente; el juez final es la revisión del agente):', '']
        L += [tabla([(v.get('t') is not None and mmss(v['t']) or '-', v.get('frame'), v.get('hoja'), v.get('severity'), v.get('defect'), v.get('fix')) for v in VIS],
                    ['Tiempo', '#', 'Hoja', 'Sev.', 'Defecto', 'Arreglo']), '']
    if rev and rev.get('notas_visuales'):
        L += ['Revisión del agente:', ''] + [f'- {x}' for x in rev['notas_visuales']] + ['']
    open(os.path.join(outd, 'informe.md'), 'w', encoding='utf8').write('\n'.join(L))
    return v


# ======================================================================= main
EDL_GLOBAL = []
TMP = None


def toma_global(t):
    k = EDL_GLOBAL[0][0] if EDL_GLOBAL else '?'
    for n, t0 in EDL_GLOBAL:
        if t >= t0 - 1e-6:
            k = n
    return k


def main():
    global EDL_GLOBAL, TMP
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('video')
    ap.add_argument('--edl', help='módulo HUD del episodio (escenas/xxx_hud.js) con EDL y DUR')
    ap.add_argument('--voz-inicios', help='json con "inicio" y "frases" (tiempos relativos a la pista de voz)')
    ap.add_argument('--voz', help='pista de voz sola (wav)')
    ap.add_argument('--voz-offset', type=float, help='dónde empieza la pista de voz en el video (s); si falta, se mide por correlación')
    ap.add_argument('--hud-dir', help='carpeta con los PNG del HUD (00000.png...) para separar pops del HUD y del 3D')
    ap.add_argument('--tol', type=float, default=0.4)
    ap.add_argument('--cada', type=float, default=1.5, help='muestreo de las hojas de contacto (s)')
    ap.add_argument('--max-gemini', type=int, default=6, help='máximo de pedidos a gemini-3.8-flash (los que sobran van a flash-lite)')
    ap.add_argument('--por-hoja', type=int, default=12, help='cuadros por hoja de contacto')
    ap.add_argument('--sin-gemini', action='store_true')
    ap.add_argument('--out', help='carpeta de salida (por defecto out/qa/<nombre>)')
    a = ap.parse_args()
    video = os.path.abspath(a.video)
    nombre = os.path.splitext(os.path.basename(video))[0]
    outd = os.path.abspath(a.out or os.path.join(AQ, 'out/qa', nombre)); os.makedirs(outd, exist_ok=True)
    TMP = os.path.join(outd, 'tmp'); os.makedirs(TMP, exist_ok=True)
    gem = Gemini(os.path.join(outd, 'cache_gemini.json'), a.max_gemini, a.sin_gemini)

    print('1/5 técnico')
    A = {'sr': 48000}
    try:
        A['mix'] = leer_audio(video)
    except Exception:
        A['mix'] = None
    T = tecnico(video, A)
    fps = T['video']['fps']
    if a.edl:
        dur, edl, ev = leer_edl(a.edl)
    else:
        dur, edl, ev = T['dur'], [['?', 0]], {'subs': [], 'montos': [], 'tiempos': []}
    EDL_GLOBAL = [(k, float(t)) for k, t in edl]
    cortes = [round(t * fps) for _, t in EDL_GLOBAL[1:]]

    print('2/5 flicker')
    F = señal_video(video, fps)
    FL = flicker(F, fps, cortes, ev['tiempos'], a.hud_dir, toma_global)
    lim = [round(t * fps) for _, t in EDL_GLOBAL] + [len(F)]
    EXP = exposicion(F, list(zip(lim, lim[1:])), [k for k, _ in EDL_GLOBAL])
    cob = cobertura_hud(a.hud_dir, list(zip(lim, lim[1:])), [k for k, _ in EDL_GLOBAL])
    for e in EXP:
        e['hud'] = cob.get(e['toma'])
    detalles(video, FL['hallazgos'], fps, outd)
    grafico(os.path.join(outd, 'diferencias.png'), FL['d1'], FL['luma'], fps, cortes, FL['hallazgos'], [k for k, _ in EDL_GLOBAL[1:]])
    del F

    print('3/5 sync')
    S = {}
    if a.voz and A['mix'] is not None:
        frases, inicios = [], []
        if a.voz_inicios:
            j = json.load(open(a.voz_inicios))
            inicios, frases = j['inicio'], j['frases']
        S = sync(A, a, ev, gem, frases, inicios, outd)

    print('4/5 hojas + Gemini')
    tiempos = [(t, 'muestreo') for t in np.arange(0.5, T['dur'] - 0.2, a.cada)]
    for _, t0 in EDL_GLOBAL[1:]:
        tiempos += [(t0 + 1.5 / fps, 'corte'), (t0 + 0.3, 'corte+0.3')]
    for h in FL['hallazgos']:
        if not str(h.get('origen', '')).startswith('HUD') and len(tiempos) < 90:
            tiempos.append((h['t'], h['tipo']))
    tiempos.sort()
    dedup = []
    for t, m in tiempos:
        if dedup and t - dedup[-1][0] < 0.25:
            if m != 'muestreo':
                dedup[-1] = (t, m)
            continue
        dedup.append((t, m))
    por_hoja = a.por_hoja
    hs = hojas(video, dedup, outd, toma_global, por_hoja=por_hoja)
    VIS = revision_visual(gem, hs)

    print('5/5 informe')
    rp = os.path.join(outd, 'revision.json')
    rev = json.load(open(rp)) if os.path.exists(rp) else None
    v = informe(outd, nombre, video, T, FL, EXP, S, VIS, hs, rev, a, ev)
    limpio = lambda o: {k: (x.tolist() if isinstance(x, np.ndarray) else x) for k, x in o.items()} if isinstance(o, dict) else o
    json.dump({'tecnico': T, 'cortes': FL['cortes'], 'hallazgos': FL['hallazgos'], 'exposicion': EXP, 'sync': S, 'visual': VIS,
               'hud_montos': ev['montos'], 'hud_subs': ev['subs'], 'gemini_pedidos': gem.usadas},
              open(os.path.join(outd, 'datos.json'), 'w'), indent=1, default=lambda o: o.tolist() if hasattr(o, 'tolist') else str(o), ensure_ascii=False)
    import shutil
    shutil.rmtree(TMP, ignore_errors=True)
    print('veredicto automático:', v, '·', os.path.join(outd, 'informe.md'), '· pedidos Gemini:', gem.usadas)


if __name__ == '__main__':
    main()
