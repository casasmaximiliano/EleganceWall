"""Toma las búsquedas guardadas, junta canales, baja estadísticas de canales y sus últimos videos (subidas).
Uso: python3 yt_enriquecer.py dir [--videos-por-canal 50] [--min-subs 0]
Costo: 1 unidad por cada 50 canales, 1 por página de subidas, 1 por cada 50 videos.
Salida: dir/canales.json, dir/videos.json (todos los videos con estadísticas y duración).
"""
import json, os, sys, glob, time, urllib.parse, urllib.request, urllib.error, re
API = "https://www.googleapis.com/youtube/v3/"
def get(ep, **p):
    for k in range(4):
        try:
            return json.load(urllib.request.urlopen(API + ep + "?" + urllib.parse.urlencode(p), timeout=60))
        except urllib.error.HTTPError as e:
            body = e.read().decode()[:300]
            if e.code == 403 and "quota" in body.lower(): raise SystemExit("CUOTA AGOTADA: " + body)
            if e.code == 404: return {"items": []}
            if k == 3: raise
            time.sleep(2 * (k + 1))
        except Exception:
            if k == 3: raise
            time.sleep(2 * (k + 1))
def dur(s):
    m = re.match(r"P(?:(\d+)D)?T?(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", s or "")
    if not m: return 0
    d, h, mi, se = (int(x or 0) for x in m.groups()); return d * 86400 + h * 3600 + mi * 60 + se
a = sys.argv[1:]; D = a[0]
vpc = int(a[a.index("--videos-por-canal") + 1]) if "--videos-por-canal" in a else 50
mins = int(a[a.index("--min-subs") + 1]) if "--min-subs" in a else 0
solo = set(open(a[a.index("--solo") + 1]).read().split()) if "--solo" in a else None
cf, vf = os.path.join(D, "canales.json"), os.path.join(D, "videos.json")
canales = json.load(open(cf)) if os.path.exists(cf) else {}
videos = json.load(open(vf)) if os.path.exists(vf) else {}
origen = {}
for f in glob.glob(os.path.join(D, "busquedas", "*.json")):
    d = json.load(open(f))
    for it in d.get("items", []):
        c = it["snippet"]["channelId"]; origen.setdefault(c, set()).add(d.get("_q", ""))
nuevos = [c for c in origen if c not in canales]
print("canales en búsquedas:", len(origen), "nuevos:", len(nuevos), flush=True)
for i in range(0, len(nuevos), 50):
    d = get("channels", part="snippet,statistics,contentDetails,brandingSettings", id=",".join(nuevos[i:i + 50]), maxResults=50)
    for it in d.get("items", []):
        s, sn = it["statistics"], it["snippet"]
        canales[it["id"]] = dict(id=it["id"], titulo=sn["title"], desc=sn.get("description", "")[:600], pais=sn.get("country", ""),
                                 creado=sn.get("publishedAt", "")[:10], subs=-1 if s.get("hiddenSubscriberCount") else int(s.get("subscriberCount", 0)),
                                 vistas=int(s.get("viewCount", 0)), nvideos=int(s.get("videoCount", 0)),
                                 uploads=it["contentDetails"]["relatedPlaylists"].get("uploads", ""), consultas=sorted(origen.get(it["id"], [])),
                                 idioma=sn.get("defaultLanguage", "") or it.get("brandingSettings", {}).get("channel", {}).get("defaultLanguage", ""))
json.dump(canales, open(cf, "w"), ensure_ascii=False)
pend = [c for c in canales.values() if not c.get("hecho") and c["subs"] >= mins and c["uploads"] and (solo is None or c["id"] in solo)]
print("canales a bajar subidas:", len(pend), flush=True)
for k, c in enumerate(pend):
    ids, tok = [], None
    while len(ids) < vpc:
        p = dict(part="contentDetails", playlistId=c["uploads"], maxResults=50)
        if tok: p["pageToken"] = tok
        d = get("playlistItems", **p)
        ids += [x["contentDetails"]["videoId"] for x in d.get("items", [])]
        tok = d.get("nextPageToken")
        if not tok: break
    ids = [i for i in ids[:vpc] if i not in videos]
    for i in range(0, len(ids), 50):
        d = get("videos", part="snippet,statistics,contentDetails", id=",".join(ids[i:i + 50]))
        for v in d.get("items", []):
            s, sn = v["statistics"], v["snippet"]
            videos[v["id"]] = dict(id=v["id"], canal=sn["channelId"], titulo=sn["title"], desc=sn.get("description", "")[:400],
                                   pub=sn["publishedAt"][:19], dur=dur(v["contentDetails"].get("duration")), vistas=int(s.get("viewCount", 0)),
                                   likes=int(s.get("likeCount", 0)), coms=int(s.get("commentCount", 0)), tags=sn.get("tags", [])[:20],
                                   idioma=sn.get("defaultAudioLanguage", "") or sn.get("defaultLanguage", ""), thumb=sn.get("thumbnails", {}).get("high", {}).get("url", ""))
    c["hecho"] = True
    if k % 25 == 0:
        json.dump(canales, open(cf, "w"), ensure_ascii=False); json.dump(videos, open(vf, "w"), ensure_ascii=False)
        print(f"{k + 1}/{len(pend)} canales · {len(videos)} videos", flush=True)
json.dump(canales, open(cf, "w"), ensure_ascii=False); json.dump(videos, open(vf, "w"), ensure_ascii=False)
print("total:", len(canales), "canales ·", len(videos), "videos")
