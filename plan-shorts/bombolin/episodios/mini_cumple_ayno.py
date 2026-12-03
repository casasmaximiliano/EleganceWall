import sys
sys.path.insert(0, "/home/user/EleganceWall/plan-shorts/bombolin/episodios")
import thumbs as T
out = sys.argv[1]; W, H = T.W, T.H
cx, cy = W * 0.68, H * 0.36
im = T.radial_bg("amarillo", cx, cy); T._glow(im, cx, cy, H * 0.45)
T.place_char(im, ("LULA", "sad"), cx, cy, T.FACE_H["LULA"] * H * 0.95, tilt=-5)
T.place_prop(im, "cake_wet", W * 0.66, H * 0.78, 300, tilt=0)
T.words(im, ["¡AY,", "NO!"], W * 0.24, H * 0.30, 170, maxw=W * 0.42)
T.place_prop(im, "cake", W * 0.22, H * 0.76, 230, tilt=-6)
T.finish(im).convert("RGB").save(out, quality=92)
