"""Control de los efectos: un modelo abierto (CLAP, corre aquí, gratis) compara cada sonido con descripciones simples y dice a cuál se parece.
Uso: python3 sfx/reconocer.py [nombre …]     --tomas N nombre …: graba N tomas nuevas (ElevenLabs), las compara con la que hay y deja la mejor.
Modelo (se baja solo, 600 MB; pip install onnxruntime "tokenizers<1"): CLAP_DIR, por defecto $BOMBOLIN_BASE/../clap.
«puesto» = lugar de su propia descripción entre todas (1 = la reconoce). Orienta, no decide: los sonidos de dibujo animado muy cortos los confunde."""
import os, sys, urllib.request
import numpy as np
H = os.path.dirname(os.path.abspath(__file__))
D = os.environ.get("CLAP_DIR") or os.path.join(os.environ.get("BOMBOLIN_BASE", "/tmp"), "..", "clap")
QUE = {  # descripción corta en inglés (el modelo solo entiende inglés)
 "boing": "cartoon spring boing", "plop": "soft thud of something falling", "whoosh": "whoosh swish", "nam": "munching and eating food", "mordisco": "biting a crunchy apple",
 "pasos": "footsteps walking", "paso_nieve": "footsteps in snow", "paso_gigante": "a big heavy footstep thump", "aplauso": "hands clapping", "abrazo": "soft cloth rustling", "temblor": "rattling shaking",
 "rodar": "a ball rolling", "deslizar": "sliding whoosh going down", "frenar": "tire or shoe squeak brake", "choque": "a soft bump", "trepar": "steps climbing a ladder", "agacharse": "rubber squeak toy",
 "campanita": "a small bell or glockenspiel", "resorte": "a spring wobbling", "soplido": "a puff of air", "zumbido": "a bee buzzing", "baston": "wood tap", "servir_helado": "squishy squirting", "sorbo": "slurping a drink through a straw",
 "pop": "a cork pop", "globo": "a balloon deflating", "columpio": "a creaking swing", "puerta": "a door creaking open", "toctoc": "knocking on a door", "agua": "water pouring", "cascara": "cracking egg shell", "papel": "tearing paper",
 "pelota": "a ball bouncing", "burbuja": "a bubble popping", "idea": "a bright ding", "magia": "magical sparkle harp glissando", "error": "a sad trombone wrong answer", "latido": "a heartbeat", "viento_golpe": "a gust of wind",
 "cascabeles": "sleigh bells jingling", "camello": "a camel grunting", "cofre": "a wooden chest creaking open", "ronquido": "snoring", "splash": "a water splash", "trueno": "thunder", "tambor": "a toy drum", "trompeta": "a toy trumpet", "rugido": "a dinosaur roaring",
 "silbido": "a whistling firework going up", "pum": "a firework explosion", "chispitas": "crackling fireworks", "tictac": "a clock ticking", "riing": "an alarm clock ringing", "risa": "a child laughing", "grito": "a person screaming",
 "amb_playa": "sea waves on a beach", "amb_plaza": "birds chirping in a park", "amb_valle": "jungle birds", "amb_noche": "crickets chirping at night", "amb_nieve": "winter wind", "amb_lluvia": "rain falling", "amb_agua": "a stream of water", "golpe_ceramica": "a ceramic pot being hit", "golpe_metal": "a metal bucket being hit", "golpe_madera": "knocking on a wooden box", "golpe_carton": "a cardboard box falling on the floor", "golpe_tela": "a soft cloth bag dropping", "golpe_vidrio": "a glass clink", "golpe_plastico": "a plastic toy falling", "golpe_piedra": "two stones hitting", "golpe_coco": "a hollow coconut knock", "patada_pelota": "kicking a soccer ball", "pique_pelota": "a rubber ball bouncing", "cae_arena": "sand falling", "roce_hojas": "leaves rustling in a bush", "arrastra_arena": "dragging something heavy on sand", "ruedas": "wooden cart wheels rolling", "chispas_fuego": "a campfire crackling", "burbuja_lava": "thick bubbles in mud", "goteo": "a water drop", "amb_fuego": "a fireplace burning", "amb_lava": "a deep low rumble", "amb_viento": "wind blowing through trees", "motor": "an engine humming", "estatica": "static noise hiss"}
IGUAL = {"paso_suave": "pasos", "paso_gordito": "pasos", "paso_madera": "pasos", "paso_arena": "pasos", "saltito": "boing", "hojas": "pasos", "crac": "cascara"}
def modelo():
    import onnxruntime as o
    from tokenizers import Tokenizer
    os.makedirs(D, exist_ok=True)
    for f in ("tokenizer.json", "onnx/audio_model.onnx", "onnx/text_model.onnx"):
        p = os.path.join(D, os.path.basename(f))
        if not os.path.exists(p):
            urllib.request.urlretrieve("https://huggingface.co/Xenova/clap-htsat-unfused/resolve/main/" + f, p)
    return Tokenizer.from_file(D + "/tokenizer.json"), o.InferenceSession(D + "/audio_model.onnx"), o.InferenceSession(D + "/text_model.onnx")
def filtros(n=64, a=50.0, b=14000.0):  # mel de Slaney, como el modelo
    hz2 = lambda f: np.where(f < 1000, f * 3 / 200, 15 + np.log(np.maximum(f, 1e-9) / 1000) * 27 / np.log(6.4))
    mel = np.linspace(hz2(np.array(a)), hz2(np.array(b)), n + 2)
    hz = np.where(mel < 15, mel * 200 / 3, 1000 * np.exp((mel - 15) * np.log(6.4) / 27))
    f = np.linspace(0, 24000, 513)[:, None]
    return np.maximum(0, np.minimum((f - hz[:-2]) / (hz[1:-1] - hz[:-2]), (hz[2:] - f) / (hz[2:] - hz[1:-1]))) * 2 / (hz[2:] - hz[:-2])
def rasgos(path, F=filtros()):
    import subprocess
    x = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", path, "-ac", "1", "-ar", "48000", "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32)[:480000]
    if os.path.basename(path).startswith("paso_"):  # una pisada suelta no se reconoce: se escucha como caminata
        x = np.pad(x, (0, max(0, 19000 - len(x))))
    x = np.tile(x, 480000 // len(x))
    x = np.pad(np.pad(x, (0, 480000 - len(x))), 512, mode="reflect")
    w = np.lib.stride_tricks.sliding_window_view(x, 1024)[::480] * np.hanning(1025)[:-1]
    return (10 * np.log10(np.maximum(1e-10, np.abs(np.fft.rfft(w)) ** 2 @ F))).astype(np.float32)[None, None]
if __name__ == "__main__":
    tk, A, B = modelo()
    n1 = lambda v: v / np.linalg.norm(v, axis=-1, keepdims=True)
    K = list(QUE)
    T = n1(np.concatenate([B.run(None, {"input_ids": np.array([tk.encode("The sound of " + QUE[k]).ids], np.int64)})[0] for k in K]))
    sin = lambda n: n if n in QUE else n.rstrip("0123456789")
    base = lambda n: IGUAL.get(sin(n), sin(n))
    if "--tomas" in sys.argv:
        import shutil, tempfile
        from concurrent.futures import ThreadPoolExecutor
        import generar as G
        nt, NN, C = int(sys.argv[2]), sys.argv[3:], tempfile.mkdtemp(dir=os.environ.get("BOMBOLIN_BASE"))
        with ThreadPoolExecutor(4) as ex:
            list(ex.map(lambda a: G.pedir(a[0], C, f"@{a[1]}"), [(n, i) for n in NN for i in range(nt)]))
        for n in NN:
            c = [f"{H}/{n}.wav"] * os.path.exists(f"{H}/{n}.wav") + [f"{C}/{n}@{i}.wav" for i in range(nt)]
            s = n1(np.concatenate([A.run(None, {"input_features": rasgos(f)})[0] for f in c])) @ T.T
            j = K.index(base(n)); q = s[:, j] - np.sort(np.delete(s, j, 1), 1)[:, -5:].mean(1)  # parecido propio menos lo que más confunde
            m = int(np.argmax(q)); print(f"{n:14s} elegida {os.path.basename(c[m])}  {q[m]:+.2f}  (antes {q[0]:+.2f})")
            if not c[m].startswith(H):
                for x in (".wav", ".mp3"): shutil.copy(c[m][:-4] + x, f"{H}/{n}{x}")
        shutil.rmtree(C); raise SystemExit
    N = sys.argv[1:] or sorted(f[:-4] for f in os.listdir(H) if f.endswith(".wav"))
    E = n1(np.concatenate([A.run(None, {"input_features": rasgos(f"{H}/{n}.wav")})[0] for n in N]))
    P = E @ T.T
    for n, s in zip(N, P):
        o = np.argsort(-s); b = base(n)
        print(f"{n:14s} puesto {1 + list(o).index(K.index(b)) if b in K else '—':>2}   se parece a: " + "; ".join(QUE[K[i]] for i in o[:3]))
