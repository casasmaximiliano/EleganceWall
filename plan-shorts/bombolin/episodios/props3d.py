"""Reemplazo de emojis por modelos 3D. Regla del canal: NADA de emojis en pantalla (emoji = baja calidad).

EMOJI3D[emoji] = ("prop", nombre) para objetos de BOMBOLIN_OBJ3D, o ("guest", nombre) para animales de BOMBOLIN_GUESTS3D.
Las ideas que no son objetos (tristeza, turnarse...) van como ("none", "") y no se dibujan (ni modelo ni emoji).
La auditoría (auditoria.py) lista los emojis que todavía no tienen modelo para un día dado.
"""
EMOJI3D = {
    # objetos ya modelados
    "🛁": ("prop", "bathtub"), "🛏": ("prop", "bed"), "🛏️": ("prop", "bed"), "🧽": ("prop", "sponge"),
    "🧼": ("prop", "soap"), "🦆": ("prop", "duck"), "🧦": ("prop", "sock"), "🍝": ("prop", "spaghetti"),
    "🪰": ("prop", "fly"), "🫧": ("prop", "bubble"), "🧴": ("prop", "lotion"), "🪮": ("prop", "comb"),
    "🟤": ("prop", "mudball"), "🪁": ("prop", "kite"), "☂️": ("prop", "umbrella"), "☂": ("prop", "umbrella"),
    "🌧️": ("prop", "raincloud"), "🌧": ("prop", "raincloud"), "🔦": ("prop", "flashlight"), "🧸": ("prop", "teddy"),
    "📖": ("prop", "book"), "🎴": ("prop", "figurita"), "🩺": ("prop", "steto26"), "🏺": ("prop", "vase_fixed"), "📚": ("prop", "book"), "🌈": ("prop", "rainbow"),
    # carrera y otros (objetos3.py)
    "🏁": ("prop", "flag"), "🥇": ("prop", "medal"), "🏅": ("prop", "medal"), "🏆": ("prop", "trophy"),
    "👟": ("prop", "sneakers"), "🍌": ("prop", "banana"), "🌸": ("prop", "flower_big"), "🌼": ("prop", "flower_big"),
    "🌷": ("prop", "flower_big"), "🎉": ("prop", "confetti"), "🎊": ("prop", "confetti"),
    # animales (invitados.py)
    "🐆": ("guest", "Guepardo"), "🦘": ("guest", "Canguro"), "🐇": ("guest", "Conejo"), "🐞": ("guest", "Mariquita"),
    "🐦": ("guest", "Pájaro"), "🐔": ("guest", "Gallina"), "🐓": ("guest", "Gallina"), "🐷": ("guest", "Cerdito"),
    "🐘": ("guest", "Elefante"), "🐧": ("guest", "Pingüino"), "🐶": ("guest", "Perrito"), "🐕": ("guest", "Perrito"),
    "🐱": ("guest", "Gato"), "🐈": ("guest", "Gato"), "🐄": ("guest", "Vaca"), "🐮": ("guest", "Vaca"),
    "🐑": ("guest", "Oveja"), "🐸": ("guest", "Rana"), "🐒": ("guest", "Mono"), "🐵": ("guest", "Mono"),
    "🦁": ("guest", "León"), "🦒": ("guest", "Jirafa"), "🐙": ("guest", "Pulpo"), "🐳": ("guest", "Ballena"),
    "🐋": ("guest", "Ballena"), "🦉": ("guest", "Búho"), "🐿️": ("guest", "Ardilla"), "🐿": ("guest", "Ardilla"),
    "🐰": ("guest", "Conejo"), "🦜": ("guest", "Pájaro"), "🐤": ("guest", "Pájaro"), "🐥": ("guest", "Pájaro"),
    "🐣": ("guest", "Pájaro"), "🐊": ("guest", "Cocodrilo"), "🦩": ("guest", "Flamenco"), "🐜": ("guest", "Hormiga"), "🐴": ("prop", "seahorse"),  # solo se usa para «caballito de mar»
    "🦥": ("guest", "Perezoso"), "🦕": ("guest", "Braquiosaurio"), "🦖": ("guest", "Tricerátops"),
    "🐢": ("guest", "Tortuga"), "🐌": ("guest", "Caracol"), "🦇": ("guest", "Murciélago"), "🐟": ("guest", "Pez"),
    "🐠": ("guest", "Pez"), "🐨": ("guest", "Koala"), "🦫": ("guest", "Castor"), "🦎": ("guest", "Camaleón"), "🐲": ("guest", "Rugi"),
    "🐝": ("guest", "Abeja"), "🦋": ("guest", "Mariposa"),
    # objetos4.py (todo lo demás que salía como emoji)
    "🐾": ("prop", "paws"), "💨": ("prop", "wind"), "🎈": ("prop", "balloon"), "🪶": ("prop", "feather"),
    "🍓": ("prop", "strawberry"), "🐬": ("prop", "dolphin"), "🕷": ("prop", "spider"), "🕷️": ("prop", "spider"),
    "💧": ("prop", "drop"), "🎸": ("prop", "guitar"), "🎲": ("prop", "dice"), "🏠": ("prop", "house"),
    "🏡": ("prop", "house"), "📏": ("prop", "ruler"), "☀": ("prop", "sun"), "☀️": ("prop", "sun"),
    "🌞": ("prop", "sun"), "🧠": ("prop", "brain"), "🚗": ("prop", "car"), "🚙": ("prop", "car"),
    "🍃": ("prop", "leaves"), "🌿": ("prop", "leaf"), "🍂": ("prop", "leaf"), "👅": ("prop", "tongue"),
    "🦐": ("prop", "shrimp"), "🦅": ("prop", "eagle"), "🌳": ("prop", "tree"), "🌲": ("prop", "tree"),
    "🦴": ("prop", "bone"), "⏰": ("prop", "clock"), "⭐": ("prop", "star"), "🌟": ("prop", "star"),
    "✨": ("prop", "star"), "⚡": ("prop", "lightning"), "💦": ("prop", "splash"), "🦷": ("prop", "tooth"),
    "🪥": ("prop", "toothbrush"), "🎤": ("prop", "microphone"), "🙌": ("prop", "hands_up"), "👏": ("prop", "hands_up"),
    "🥚": ("prop", "egg"), "💡": ("prop", "lightbulb"), "🌙": ("prop", "moon"), "🌛": ("prop", "moon"),
    "❤️": ("prop", "heart"), "❤": ("prop", "heart"), "💛": ("prop", "heart"), "🥕": ("prop", "carrot"),
    "🍎": ("prop", "apple"), "🍪": ("prop", "cookie"), "🌊": ("prop", "sea_wave"), "🌴": ("prop", "palm"),
    "🍄": ("prop", "mushroom"), "❄": ("prop", "snowflake"), "❄️": ("prop", "snowflake"),
    # día 5: animales (invitados.py) y objetos (objetos5.py)
    "🦦": ("guest", "Nutria"), "🦓": ("guest", "Cebra"), "🦛": ("guest", "Hipopótamo"), "🦈": ("guest", "Tiburón"),
    "🪟": ("prop", "window"), "👣": ("prop", "footprints"), "⏳": ("prop", "hourglass"), "⌛": ("prop", "hourglass"),
    "🔍": ("prop", "magnifier"), "🔎": ("prop", "magnifier"), "👒": ("prop", "sunhat"),
    # día 6: invierno y ciudad (objetos6.py)
    "⛄": ("prop", "snowman"), "☃️": ("prop", "snowman"), "☃": ("prop", "snowman"), "🛷": ("prop", "sled"),
    "☕": ("prop", "mug"), "🧣": ("prop", "scarf"), "🍯": ("prop", "honey"), "🌍": ("prop", "globe"),
    "🌎": ("prop", "globe"), "🌏": ("prop", "globe"), "🏢": ("prop", "building"), "🏬": ("prop", "building"),
    "🚌": ("prop", "bus"), "🚍": ("prop", "bus"),
    # día 7: cumpleaños de Abu Tortu (objetos7.py); 🎊 sigue como confeti (la guirnalda es «garland»)
    "🎂": ("prop", "cake"), "📝": ("prop", "list"), "🎹": ("prop", "keyboard"), "🎵": ("prop", "music_notes"),
    "🎶": ("prop", "music_notes"), "🪨": ("prop", "painted_rock"), "🎨": ("prop", "paints"), "🚀": ("prop", "rocket"),
    "☁": ("prop", "cloud"), "☁️": ("prop", "cloud"), "🎁": ("prop", "gift"), "🍇": ("prop", "grapes"),
    "💙": ("prop", "balloon_blue"), "🔵": ("prop", "balloon_blue"),  # «decoro con cosas azules»
    # ideas, no objetos: no se dibujan
    "🤫": ("none", ""), "👀": ("none", ""), "😢": ("none", ""), "😭": ("none", ""), "🔄": ("none", ""), "🔁": ("none", ""),
    "💎": ("prop", "crystal"), "🥄": ("prop", "spoon"), "〰": ("none", ""), "〰️": ("none", ""),  # día 8
    "🎄": ("prop", "xmas_tree"), "🌻": ("prop", "flower_magic"), "🖼": ("prop", "easel_rainbow"), "🖼️": ("prop", "easel_rainbow"), "⚽": ("prop", "ball"), "🔴": ("prop", "ornament"), "🍦": ("prop", "ice_cream"), "✂": ("prop", "scissors"), "✂️": ("prop", "scissors"), "🛝": ("prop", "slide"), "🤔": ("none", ""),  # día 9
    "🦌": ("guest", "Reno"), "🎅": ("guest", "Papá Noel"), "🔔": ("prop", "bell25"), "🍽": ("prop", "plate"), "🍽️": ("prop", "plate"), "🥛": ("prop", "milk"),  # día 10
}
