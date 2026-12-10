"""Genera una canción con ElevenLabs Music a partir de canciones/ID/_req.json y revisa la letra.

Uso:
  python3 generar_cancion.py ID musica     -> cancion.mp3 (UNA sola generación: no pisa si ya existe)
  python3 generar_cancion.py ID stt        -> _stt.json (lo que se oye, para comparar con la letra)
  python3 generar_cancion.py ID alinear    -> plan.json (si no existe), _texto.txt y cancion_align.json
La clave la pone el proxy (header xi-api-key).
"""
import json
import os
import sys

import requests

API = "https://api.elevenlabs.io/v1"
H = {"xi-api-key": "x"}


def main():
    sid, paso = sys.argv[1], sys.argv[2]
    d = os.path.join(os.path.dirname(os.path.abspath(__file__)), sid)
    req = json.load(open(os.path.join(d, "_req.json")))
    mp3 = os.path.join(d, "cancion.mp3")
    if paso == "musica":
        if os.path.exists(mp3):
            raise SystemExit("ya existe cancion.mp3 (una sola generación por canción)")
        r = requests.post(f"{API}/music?output_format=mp3_44100_128", headers={**H, "Content-Type": "application/json"},
                          json=dict(composition_plan=req["composition_plan"], model_id="music_v1"), timeout=900)
        if r.status_code != 200:
            raise SystemExit(f"error {r.status_code}: {r.text[:500]}")
        open(mp3, "wb").write(r.content)
        print("OK", mp3, len(r.content))
    elif paso == "stt":
        with open(mp3, "rb") as f:
            r = requests.post(f"{API}/speech-to-text", headers=H, files={"file": f},
                              data={"model_id": "scribe_v1", "language_code": "spa"}, timeout=600)
        if r.status_code != 200:
            raise SystemExit(f"error {r.status_code}: {r.text[:500]}")
        out = r.json()
        json.dump(out, open(os.path.join(d, "_stt.json"), "w"), ensure_ascii=False, indent=1)
        print(out.get("text", ""))
    elif paso == "alinear":
        pp = os.path.join(d, "plan.json")
        if not os.path.exists(pp):
            json.dump(req, open(pp, "w"), ensure_ascii=False, indent=1)
        plan = json.load(open(pp))
        lineas = [l for s in plan["composition_plan"]["sections"] for l in s["lines"]]
        txt = "\n".join(lineas)
        open(os.path.join(d, "_texto.txt"), "w").write(txt + "\n")
        open(os.path.join(d, "letra.txt"), "w").write(txt + "\n")
        with open(mp3, "rb") as f:
            r = requests.post(f"{API}/forced-alignment", headers=H, files={"file": f}, data={"text": txt}, timeout=600)
        if r.status_code != 200:
            raise SystemExit(f"error {r.status_code}: {r.text[:500]}")
        json.dump(r.json(), open(os.path.join(d, "cancion_align.json"), "w"), ensure_ascii=False)
        w = r.json()["words"]
        print("OK", len(w), "palabras, de", w[0]["start"], "a", w[-1]["end"])


if __name__ == "__main__":
    main()
