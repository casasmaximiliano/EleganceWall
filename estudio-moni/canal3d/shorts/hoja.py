import json, sys
from PIL import Image, ImageDraw
for s in sys.argv[2:]:
    P = json.load(open(f'out/shorts/{s}/plan.json')); n = len(P['tomas']); c = (n + 1) // 2 if n > 9 else n; H = Image.new('RGB', (c * 215, (2 if n > 9 else 1) * 380), 'white')
    for j, t in enumerate(P['tomas']):
        im = Image.open(f'out/shorts/{s}/fotos/{j:02d}.jpg').resize((210, 373)); x, y = (j % c) * 215, (j // c) * 380; H.paste(im, (x, y)); ImageDraw.Draw(H).text((x + 4, y + 4), f"{j} {t['i']} {t['k'][4:]}", fill='red')
    H.save(f'{sys.argv[1]}/hoja_{s}.jpg')
