"""Ver shorts por dentro: portada vertical y 3 cuadros reales (25 %, 50 %, 75 %) de cada video, en una hoja.
Uso: python3 shorts_ver.py HOJA.jpg id1 id2 …"""
import sys, io, urllib.request
from concurrent.futures import ThreadPoolExecutor as T
from PIL import Image, ImageDraw
def b(u):
    for n in (u if isinstance(u, list) else [u]):
        try: return Image.open(io.BytesIO(urllib.request.urlopen(n, timeout=25).read())).convert('RGB')
        except Exception: pass
def recorta(im):
    w, h = im.size
    return im if h > w else im.crop((int(w / 2 - h * 9 / 32), 0, int(w / 2 + h * 9 / 32), h))
ids = sys.argv[2:]; J = [(i, k) for i in ids for k in range(4)]
def f(a):
    i, k = a; B = f'https://i.ytimg.com/vi/{i}/'
    return b([B + n for n in ([['oardefault.jpg', 'hq720.jpg', 'hqdefault.jpg'], ['oar1.jpg', 'maxres1.jpg', 'hq1.jpg', '1.jpg'], ['oar2.jpg', 'maxres2.jpg', 'hq2.jpg', '2.jpg'], ['oar3.jpg', 'maxres3.jpg', 'hq3.jpg', '3.jpg']][k])])
with T(12) as p: R = dict(zip(J, p.map(f, J)))
cw, ch, C = 170, 302, 3; fil = (len(ids) + C - 1) // C
H = Image.new('RGB', (C * (4 * cw + 16), fil * (ch + 22)), (20, 20, 20)); d = ImageDraw.Draw(H)
for n, i in enumerate(ids):
    x, y = (n % C) * (4 * cw + 16), (n // C) * (ch + 22); d.text((x + 4, y + 4), f'{n + 1}. {i}', fill=(255, 255, 0))
    for k in range(4):
        if R[(i, k)]: H.paste(recorta(R[(i, k)]).resize((cw, ch)), (x + k * cw, y + 20))
H.save(sys.argv[1], quality=88)
