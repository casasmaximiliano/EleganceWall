"""Música con Lyria (Gemini API). Uso: python3 lyria.py salida "prompt" [modelo]"""
import json, sys, base64, urllib.request, urllib.error
out, prompt = sys.argv[1], sys.argv[2]
mods = [sys.argv[3]] if len(sys.argv) > 3 else ["lyria-3-clip-preview", "lyria-3.5", "lyria-3-pro-preview"]
for m in mods:
    body = {"contents": [{"parts": [{"text": prompt}]}]}
    try:
        r = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent", data=json.dumps(body).encode(), headers={"Content-Type": "application/json"})
        d = json.load(urllib.request.urlopen(r, timeout=600))
        for p in d["candidates"][0]["content"]["parts"]:
            if "inlineData" in p:
                ext = p["inlineData"]["mimeType"].split("/")[-1].replace("mpeg", "mp3")
                open(f"{out}.{ext}", "wb").write(base64.b64decode(p["inlineData"]["data"])); print("ok", m, p["inlineData"]["mimeType"], f"{out}.{ext}"); sys.exit(0)
            elif "text" in p: print("texto:", p["text"][:200])
    except urllib.error.HTTPError as e: print("falló", m, e.code, e.read()[:300].decode(errors="ignore"))
sys.exit(1)
