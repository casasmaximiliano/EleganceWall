"""Biblioteca de efectos de sonido infantiles cortos (ElevenLabs, POST /v1/sound-generation).

Uso: python3 sfx/generar.py [nombre ...]   (sin nombres: todos los que falten)
Salida: sfx/<nombre>.mp3 (crudo de la API) y sfx/<nombre>.wav (mono 44,1 kHz, recortado y normalizado).
"""
import os
import subprocess
import sys

import numpy as np
import requests

HERE = os.path.dirname(os.path.abspath(__file__))
SR = 44100

EFECTOS = {
    # materiales (2/1/2027): cada cosa suena a lo que es (episodios/materiales.py)
    "golpe_ceramica": ("Ceramic vase bonked lightly once without breaking, hollow clay pot tonk, short ring, close, kids cartoon foley, no music", 0.7),
    "golpe_metal": ("Small empty metal bucket hit once, bright tinny clang with a short funny wobble, kids cartoon foley, no music", 0.9),
    "golpe_madera": ("Wooden toy block dropped on wood, single round woody knock with one tiny bounce, close, kids cartoon foley, no music", 0.6),
    "golpe_carton": ("Cardboard box bumped once, dull hollow cardboard thud, close, clean foley, no music", 0.6),
    "golpe_tela": ("Soft cloth sack full of toys dropped on the ground, muffled fabric flump, close, foley, no music", 0.7),
    "golpe_vidrio": ("Thick glass jar tapped once, clear gentle glass clink, not breaking, close, foley, no music", 0.6),
    "golpe_plastico": ("Light hollow plastic toy dropped, two quick plastic clacks, close, kids cartoon foley, no music", 0.6),
    "golpe_piedra": ("Round stone bumping another stone, short solid rocky clack, close, foley, no music", 0.6),
    "golpe_coco": ("Coconut bonking a head, comic hollow coconut knock, single funny tok, kids cartoon foley, no music", 0.6),
    "golpe_goma": ("Rubber toy squashed and springing back, short rubbery bwop, kids cartoon foley, no music", 0.6),
    "golpe_fruta": ("Ripe fruit dropped on the grass, soft juicy thud, close, foley, no music", 0.5),
    "patada_pelota": ("Kicking a big rubber playground ball, punchy hollow rubber thump with airy ping, close, clean foley, no music", 0.7),
    "pique_pelota": ("Rubber playground ball bouncing once on the ground, light hollow rubber bounce, close, clean foley, no music", 0.5),
    "cae_arena": ("Small round body falling into soft sand, puffy sandy thump with grains scattering, comic, foley, no music", 0.9),
    "cae_pasto": ("Small round body tumbling onto soft grass, leafy soft thump, comic, foley, no music", 0.8),
    "cae_madera": ("Small round body falling on a wooden floor, comic wooden thud with a little rattle, foley, no music", 0.8),
    "cae_nieve": ("Small round body falling into fresh snow, soft powdery fwump, comic, foley, no music", 0.8),
    "roce_hojas": ("Brushing past a leafy bush, quick fresh leaves rustle, close, clean foley, no music", 0.8),
    "roce_hojas2": ("Shaking a small green bush twice, lively leaves rustling, close, clean foley, no music", 0.9),
    "arrastra_arena": ("Pushing a heavy thing slowly over sand, two gritty sliding scrapes, close, foley, no music", 1.5),
    "arrastra_piso": ("Pushing a heavy toy box over a wooden floor, two woody sliding scrapes, close, foley, no music", 1.5),
    "ruedas": ("Little wooden cart rolling, squeaky wheels and soft rattling, kids cartoon, close, foley, no music", 1.8),
    "chispas_fuego": ("Campfire popping, three crisp wood sparks crackling, close, cozy, clean foley, no music", 1.2),
    "burbuja_lava": ("One big thick gooey lava bubble swelling and popping, blorp, cartoon, not scary, foley, no music", 0.9),
    "goteo": ("Two water drops falling into a small pond, clear plip plop, close, foley, no music", 0.9),
    "amb_fuego": ("Cozy small campfire burning, steady gentle crackling, close, seamless loop, no voices, no music", 10.0),
    "amb_lava": ("Distant friendly volcano, slow thick lava bubbling and a very soft low rumble, seamless loop, not scary, no music", 10.0),
    "amb_viento": ("Gentle breeze through tree leaves, soft swells of rustling leaves, seamless loop, no birds, no voices, no music", 10.0),
    "duda2": ("Cute cartoon curious hmm sound made by a soft marimba, three quick playful notes, clean, no voice", 0.9),
    "duda3": ("Cute cartoon puzzled sound, soft pizzicato strings two notes up, kids show, clean, no voice", 0.9),
    "tada2": ("Cheerful short success jingle, glockenspiel and ukulele, kids show reveal, happy, no voice", 1.4),
    "tada3": ("Happy tiny trumpet and bells flourish, kids cartoon celebration, short, no voice", 1.3),
    # adivinanzas (tanda 4, enero)
    "estornudo": ("Huge funny cartoon sneeze of a big friendly dinosaur, achoo with a whoosh of wind after, comic, kids cartoon, clean, no music", 1.4),
    "gallina": ("Cute funny cartoon hen clucking, bawk bawk, short and comic, kids cartoon, clean, no music", 1.2),
    # shorts planificados (tanda 3)
    "burbujas": ("Funny cartoon gargling water bubbles, glug glug glug, cute small character rinsing mouth, clean, no music", 1.6),
    "splash": ("Cartoon splash, round character plopping into a small stream, funny big water splash with droplets falling after, clean, no music", 1.6),
    "plaf": ("Cartoon wet splat, ice cream dropping on a soft hat, short funny squishy splat, clean, no music", 0.8),
    # especial de Año Nuevo: suaves, para niños de 2 a 6
    "pum": ("Soft distant muffled firework pop, gentle low thump with light sparkle tail, cozy, not loud, not scary, no music", 1.8),
    "silbido": ("Small cute firework rising whistle, soft gentle slide whistle going up, kids cartoon, no explosion, no music", 0.9),
    "chispitas": ("Gentle firework crackle sparkles falling, soft twinkling crackling glitter, distant, not loud, no music", 1.8),
    "tictac": ("Small toy alarm clock ticking, cute light tick tock tick tock, close, clean, no music", 1.8),
    "riing": ("Tiny cute wind-up alarm clock bell ringing briefly, bright and funny, kids cartoon, not loud, no music", 1.3),
    "campanada": ("Big friendly grandfather clock chime, single warm deep bong, magical, clean, no music", 2.4),  # nombre: (descripción para la API, duración en s)
    "boing": ("Cartoon boing spring jump sound effect, bouncy and funny, for a kids animation, clean, no music", 0.8),
    "plop": ("Cartoon comic fall plop and soft thud, funny bonk for a preschool cartoon, clean, no music", 0.8),
    "whoosh": ("Soft gentle cartoon whoosh swish transition, airy, short, kids animation, no music", 0.7),
    "ding": ("Bright little bell ding chime, achievement reward sound, sparkling, kids game, single hit", 1.2),
    "brillito": ("Magic sparkle twinkle shimmer chimes, fairy dust glitter sound, cartoon, gentle", 1.4),
    "ronquido": ("Cute soft comic cartoon snore, a small cartoon animal snoring gently, funny, two breaths", 2.4),
    "pasos": ("Soft light cartoon footsteps tiptoe, small character walking, playful, kids animation", 1.6),
    "suspenso": ("Short soft cartoon drum roll suspense, timpani and snare, playful kids show, ends with a light hit", 1.6),
    "clic": ("Single soft light switch click, small lamp switch turned off, close, clean, no music", 0.5),
    "trueno": ("Soft gentle cartoon thunder rumble, not scary, a small grumpy cloud thundering, kids animation, short", 1.8),
    "barro": ("Cartoon mud splat splash, squishy wet funny splat, kids animation, clean, no music", 0.9),
    "crash": ("Cartoon ceramic vase falling and breaking into a few pieces, funny clinky crash, kids animation, not scary, no music", 1.2),
    "pegote": ("Cartoon sticky gooey squelch, funny stretchy glue sound, kids animation, clean, no music", 0.8),
    "tada": ("Cheerful cartoon ta-da fanfare, short brass and glockenspiel, kids show reveal, happy", 1.4),
    # día 24 (manualidades)
    "tijera": ("Small kids safety scissors cutting paper, two quick snip snip sounds, close, clean, no music", 0.9),
    "nam": ("Cartoon munching chomp chomp, a funny little monster biting cardboard, two bites, kids animation, no music", 1.0),
    # día 27 (el regalo que gruñe)
    "grunido": ("Tiny cute wind-up toy dinosaur growl, short funny grrr muffled inside a cardboard box, kids cartoon, not scary, no music", 1.2),
    "caja": ("Empty cardboard box hopping once on a wooden floor, short cute hollow cardboard thump, kids cartoon, no music", 0.6),
    "barriga": ("Funny cartoon hungry stomach growl, gurgling tummy rumble, comic, kids animation, clean, no music", 1.3),
    # día 28 (la T-Rex dormida)
    "crac": ("Single dry twig snapping, crisp short crack, close, clean, no music", 0.6),
    "hojas": ("Footsteps crunching on a pile of dry autumn leaves, playful, three crunches, clean, no music", 1.3),
    "pedito": ("Funny cartoon fart, long bouncy silly toot of a giant sleepy animal, kids comedy, clean, no music", 1.5),
    "rugido": ("Big cartoon T-Rex dinosaur roar, powerful but friendly and joyful, kids animation, no music", 2.2),
    "tambor": ("Toy drum, three cheerful hits pom pom pom, kids toy, clean, no melody", 1.2),
    # biblioteca del 30/12 (analisis/efectos_de_sonido_30-12.md): variantes, movimientos, firmas, objetos y Reyes
    "boing2": ("Cartoon spring boing, short and low, clean, no music", 0.8),
    "boing3": ("Cartoon spring boing, short and high, clean, no music", 0.6),
    "boing4": ("Cartoon spring boing, wobbly, medium, clean, no music", 0.9),
    "whoosh2": ("Very soft airy swish passing by, light paper swoosh, kids cartoon, clean, no music, no voice", 0.7),
    "whoosh3": ("Short soft swish whoosh, clean, no music", 0.6),
    "plop2": ("Soft round pillow thud, cute small character sits down heavily, kids cartoon, clean, no music, no voice", 0.7),
    "plop3": ("Soft pillow falling on the floor, cartoon thud, clean, no music", 0.6),
    "nam2": ("Cute quick munching of something soft, nom nom nom, kids cartoon, clean, no music, no voice", 1.0),
    "nam3": ("Single crunchy cookie bite with crumbs, crisp and close, kids cartoon, clean, no music, no voice", 0.8),
    "paso_suave": ("Soft light footsteps on grass, slow, clean, no music", 1.0),
    "paso_gordito": ("Soft padded slippers footsteps, slow, clean, no music", 1.0),
    "paso_madera": ("Light footsteps on a wooden floor, slow, clean, no music", 1.0),
    "paso_nieve": ("Footsteps crunching in fresh snow, slow, clean, no music", 1.0),
    "paso_arena": ("Footsteps on dry sand, slow, soft, clean, no music", 1.0),
    "paso_gigante": ("Single big soft heavy footstep of a friendly giant dinosaur, deep round thump, not scary, kids cartoon, clean, no music, no voice", 0.9),
    "saltito": ("Tiny cartoon spring hop, short boing, clean, no music", 0.5),
    "saltito2": ("Tiny cartoon spring hop, short boing, clean, no music", 0.5),
    "saltito3": ("Tiny cartoon spring hop, short boing, clean, no music", 0.5),
    "aplauso": ("Small group clapping hands, light applause, clean, no music, no voice", 1.6),
    "abrazo": ("Rustling of soft fleece fabric, cozy blanket cuddle, clean, no music, no voice", 0.9),
    "temblor": ("Small wooden toy rattling and shaking quickly, light, clean, no music, no voice", 1.2),
    "rodar": ("Wooden ball rolling across the floor, light, clean, no music", 1.5),
    "deslizar": ("Cartoon slide whistle going down smoothly, long playful swoosh, clean, no music", 1.6),
    "deslizar2": ("Cartoon slide whistle going down smoothly, long playful swoosh, clean, no music", 1.6),
    "deslizar3": ("Cartoon slide whistle going down smoothly, long playful swoosh, clean, no music", 1.6),
    "frenar": ("Short rubber sneaker squeak stop on a gym floor, clean, no music, no voice", 0.8),
    "choque": ("Soft pillow bump, gentle thud, clean, no music", 0.6),
    "trepar": ("Footsteps climbing a small wooden ladder, light quick steps, clean, no music", 1.3),
    "trepar2": ("Footsteps climbing a small wooden ladder, light quick steps, clean, no music", 1.3),
    "agacharse": ("Short soft cartoon squash down sound, small descending rubber squeak, kids cartoon, clean, no music, no voice", 0.5),
    "campanita": ("Small glockenspiel bell, two bright notes, clean, no music after", 0.9),
    "resorte": ("Loose toy spring wobble, short silly boyoyoing, kids cartoon, clean, no music, no voice", 0.9),
    "soplido": ("Short soft puff of air, gentle blow, clean, no music, no voice", 0.8),
    "zumbido": ("Cute small bee buzzing by quickly, friendly soft bzzz, kids cartoon, clean, no music, no voice", 1.0),
    "baston": ("Single wooden walking cane tap on the ground, warm and light, kids cartoon, clean, no music, no voice", 0.5),
    "servir_helado": ("Squishy cream squirting out of a nozzle, funny wet splurt, clean, no music, no voice", 1.3),
    "sorbo": ("Funny drinking through a straw, last drops slurp, kids cartoon, clean, no music, no voice", 1.1),
    "mordisco": ("Single big crisp juicy apple bite, kids cartoon, clean, no music, no voice", 0.7),
    "pop": ("Single clean cork pop, mouth pop, kids cartoon, clean, no music, no voice", 0.5),
    "globo": ("Balloon deflating and flying around, silly pfffrrr, kids cartoon, clean, no music, no voice", 1.5),
    "columpio": ("Playground swing chain creaking slowly back and forth, soft, clean, no music", 1.8),
    "puerta": ("Wooden toy house door opening with a cute short creak, kids cartoon, clean, no music, no voice", 1.0),
    "toctoc": ("Three friendly knocks on a wooden door, kids cartoon, clean, no music, no voice", 0.9),
    "agua": ("Gentle water pouring from a small jug into a cup, kids cartoon, clean, no music, no voice", 1.5),
    "cascara": ("Egg shell cracking open, crisp cracks, close, clean, no music", 1.0),
    "papel": ("Gift wrapping paper being torn open happily, kids cartoon, clean, no music, no voice", 1.0),
    "pelota": ("Basketball bouncing on a gym floor, three bounces, clean, no music", 1.4),
    "burbuja": ("Single soap bubble popping, tiny soft wet pop, kids cartoon, clean, no music, no voice", 0.5),
    "idea": ("Bright single bell ding with sparkle, clean, no music", 1.0),
    "magia": ("Magical harp glissando rising with sparkles, soft, no melody after, clean, kids cartoon", 1.4),
    "error": ("Sad trombone wah wah, short and funny, clean, no background", 1.2),
    "latido": ("Soft cartoon heartbeat, two gentle beats, kids cartoon, clean, no music, no voice", 1.0),
    "viento_golpe": ("Playful gust of wind blowing past, soft whoosh with leaves, kids cartoon, clean, no music, no voice", 1.5),
    "cascabeles": ("Small sleigh and harness bells jingling with a slow trot, kids cartoon, clean, no music, no voice", 1.6),
    "camello": ("Funny friendly camel grunt, soft comic animal sound, clean, no music, not scary", 1.2),
    "cofre": ("Old wooden chest creaking open, clean, no music", 1.4),
    # gestos y Reyes (1/1/2027)
    "llanto": ("Cute cartoon baby character crying comically, waah waah, funny exaggerated sobbing, kids cartoon, clean, not distressing, no music", 1.8),
    "snif": ("Cute small cartoon character sniffling twice, sad little sniff sniff, kids cartoon, clean, no music", 1.0),
    "beso": ("Single cartoon kiss smooch, cute mwah, kids cartoon, clean, no music", 0.6),
    "duda": ("Cute cartoon thinking sound, two soft xylophone notes going up like a question, clean, no voice, no music after", 0.9),
    "jadeo": ("Small cute cartoon puppy-like tired panting, three quick breaths, funny, clean, no music", 1.3),
    "olfateo": ("Cute cartoon sniffing, three quick curious sniffs, kids cartoon, clean, no music", 0.9),
    "soga": ("Rope stretching and creaking while being pulled, short, kids cartoon, clean, no music, no voice", 1.1),
    "atasco": ("Cartoon stuck object popping free, rubbery stretch and big cork pop, kids cartoon, clean, no music, no voice", 1.1),
    "camello2": ("Cute silly cartoon camel saying no, short grumpy nasal blurt, comic, kids cartoon, clean, no music", 1.0),
    "camello3": ("Happy silly cartoon camel grunt, rising cheerful animal sound, comic, kids cartoon, clean, no music", 1.0),
    "estrella": ("Magical shooting star passing by, shimmering glissando chimes, soft, kids cartoon, clean, no voice", 1.6),
    "amb_desierto": ("Soft warm desert breeze over sand dunes, calm, very gentle, seamless loop, no music, no voices, no sudden sounds", 14.0),
    # ambientes: se repiten sin corte, muy bajitos, según el escenario (retencion.py AMBIENTE)
    "amb_playa": ("Calm gentle sea waves on a sunny beach, distant soft seagulls, peaceful, seamless loop, no music, no voices, no sudden sounds", 14.0),
    "amb_plaza": ("Sunny park background, a few small birds chirping, light breeze in leaves, no people, seamless loop, no music, no voices, no sudden sounds", 14.0),
    "amb_valle": ("Prehistoric green valley, soft exotic birds far away, light warm breeze, peaceful, seamless loop, no music, no voices, no sudden sounds", 14.0),
    "amb_noche": ("Crickets chirping at night, calm, soft, continuous, no music, no voices", 14.0),
    "amb_nieve": ("Gentle winter wind blowing softly outdoors, calm, no music, no voices", 14.0),
    "amb_lluvia": ("Gentle rain falling on leaves, soft drops, no thunder, no music, no voices", 14.0),
    "amb_agua": ("Small calm stream of water flowing in a forest, seamless loop, no music, no voices, no sudden sounds", 14.0),
    "trompeta": ("Toy trumpet, short silly happy toot tururu, kids toy instrument, clean", 1.3),
}


def leer(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).copy()


def pedir(nom, dir_=HERE, toma=""):
    """dir_ y toma: para grabar varias tomas en otra carpeta (reconocer.py --tomas)."""
    txt, dur = EFECTOS[nom]
    mp3 = os.path.join(dir_, nom + toma + ".mp3")
    if not os.path.exists(mp3):
        r = requests.post("https://api.elevenlabs.io/v1/sound-generation?output_format=mp3_44100_128",
                          headers={"xi-api-key": "x", "Content-Type": "application/json"},
                          json=dict(text=txt, duration_seconds=max(0.5, dur), prompt_influence=0.6, **(dict(loop=True, model_id="eleven_text_to_sound_v2") if nom.startswith("amb_") else {})), timeout=300)
        if r.status_code != 200:
            raise SystemExit(f"{nom}: error {r.status_code} {r.text[:300]}")
        open(mp3, "wb").write(r.content)
    x = leer(mp3)
    e = np.abs(x)
    on = np.where(e > 0.03 * e.max())[0]
    if nom.startswith("amb_"):  # sin recortar: se repite
        on = np.array([0, len(x) - 1])
    a, b = max(0, on[0] - int(0.005 * SR)), min(len(x), on[-1] + int(0.05 * SR))
    x = x[a:b]
    if nom.startswith("paso_"):  # una sola pisada, aunque el efecto traiga varias
        h = int(0.01 * SR)
        r = np.sqrt((x[:len(x) // h * h].reshape(-1, h) ** 2).mean(1))
        i = int(np.argmax(r > 0.4 * r.max()))
        seg = r[i:i + (45 if nom == "paso_gigante" else 16)]
        x = x[max(0, i - 1) * h:(i + len(seg)) * h]
    k = min(len(x) // 4, int(0.03 * SR))
    if not nom.startswith("amb_"):
        x[-k:] *= np.linspace(1, 0, k)
    x /= max(1e-6, np.abs(x).max()) / 0.9
    import wave
    with wave.open(os.path.join(dir_, nom + toma + ".wav"), "wb") as f:
        f.setnchannels(1)
        f.setsampwidth(2)
        f.setframerate(SR)
        f.writeframes((x * 32767).astype(np.int16).tobytes())
    print(f"{nom}: {len(x) / SR:.2f} s")


if __name__ == "__main__":
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(3) as ex:
        list(ex.map(pedir, sys.argv[1:] or [n for n in EFECTOS if not os.path.exists(os.path.join(HERE, n + ".wav"))]))
