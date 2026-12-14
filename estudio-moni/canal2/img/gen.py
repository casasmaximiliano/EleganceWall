"""Genera una ilustración con Gemini. Uso: python3 img/gen.py salida.png "prompt" [--modelo M] [--ref ref.png ...]"""
import json,sys,base64,urllib.request,urllib.error
a=sys.argv[1:]; out,prompt=a[0],a[1]
mods=[a[a.index("--modelo")+1]] if "--modelo" in a else ["gemini-3.1-flash-image","gemini-2.5-flash-image","gemini-3.1-flash-lite-image","gemini-nano-banana-2.1"]
refs=[a[i+1] for i,x in enumerate(a) if x=="--ref"]
parts=[{"inlineData":{"mimeType":"image/png","data":base64.b64encode(open(r,"rb").read()).decode()}} for r in refs]+[{"text":prompt}]
body={"contents":[{"parts":parts}],"generationConfig":{"responseModalities":["IMAGE"],"imageConfig":{"aspectRatio":"16:9"}}}
for m in mods:
    try:
        r=urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent",data=json.dumps(body).encode(),headers={"Content-Type":"application/json"})
        d=json.load(urllib.request.urlopen(r,timeout=180))
        for p in d["candidates"][0]["content"]["parts"]:
            if "inlineData" in p: open(out,"wb").write(base64.b64decode(p["inlineData"]["data"])); print("ok",m,out); sys.exit(0)
        print("sin imagen",m,str(d)[:300])
    except urllib.error.HTTPError as e: print("err",m,e.code,e.read()[:300].decode(errors="ignore"))
sys.exit(1)
