"""Reels de baile (tercer Reel del día, 21 al 27/12 a las 20:30): textos por red.
TikTok: corto con gancho y 5 hashtags. Instagram: pregunta a los papás (para comentarios) y 10 hashtags.
Facebook: ≤ 400 caracteres con el enlace directo al canal.
python3 bailes_tanda.py → bailes_tanda.json (y avisa si un texto de Facebook pasa de 400)."""
import json
import os

YT = "https://www.youtube.com/channel/UCw5O90fmJjZODpO6QsbT2ZQ"
B = [
    dict(f="2026-12-21T20:30:00", clip="Baile_regalos_toto",
         tt_t="¡Toto baila la cumbia navideña! 🎁",
         tt="🎁 ¡Toto baila la cumbia de Navidad! ¿Tu peque se anima a bailar con él? 💃 #navidad #cancionesinfantiles #bailar #niños #parati",
         ig="🎁 ¡Toto ya está en modo Navidad! 💃\n\n«¡Uno para ti, uno para mí, compartir es lindo, ¡sí, sí, sí!»\n\nPónganlo en la tele y bailen juntos: brazos arriba, una vueltita, palmas… ¡y a saltar!\n\n💬 ¿Cuál es la canción de Navidad que más baila tu peque? 👇\n\n#navidad #cancionesinfantiles #cancionesdenavidad #bailar #musicaparaniños #dibujosanimados #niños #mamás #crianza #bombolinysusamigos",
         fb="🎁 ¡Toto ya está en modo Navidad! «¡Uno para ti, uno para mí!» Pónganlo en la tele y bailen juntos: brazos arriba, una vueltita, palmas… ¡y a saltar! 💃 ¿Cuál es la canción de Navidad que más baila tu peque?\n\n📺 Más canciones: " + YT + "\n\n#Navidad #CancionesInfantiles #Bailar #BombolinYSusAmigos"),
    dict(f="2026-12-22T20:30:00", clip="Baile_muneco_pipo",
         tt_t="¡Bola, bola, bolita! ⛄",
         tt="⛄ ¡Bola, bola, bolita! Bombolín baila el merengue de la nieve. ¡Baila con él! #navidad #muñecodenieve #cancionesinfantiles #niños #parati",
         ig="⛄ ¡Bola, bola, bolita, ruedo la nieve blanquita!\n\nBombolín baila el merengue del muñeco de nieve. Ideal para moverse un rato en casa cuando hace frío (o calor 😅).\n\n💬 ¿Su peque ya vio la nieve alguna vez? ❄️\n\n#navidad #muñecodenieve #merengue #cancionesinfantiles #bailar #dibujosanimados #niños #mamás #crianza #bombolinysusamigos",
         fb="⛄ ¡Bola, bola, bolita, ruedo la nieve blanquita! Bombolín baila el merengue del muñeco de nieve. ¿Su peque ya vio la nieve alguna vez? ❄️\n\n📺 Más canciones: " + YT + "\n\n#Navidad #MuñecoDeNieve #CancionesInfantiles #BombolinYSusAmigos"),
    dict(f="2026-12-23T20:30:00", clip="Baile_galletas_zumbi",
         tt_t="¡Galletita, galletita! 🍪",
         tt="🍪 ¡Galletita, galletita, redondita y calentita! Zumbi baila en la cocina 🐝 #galletasdenavidad #cancionesinfantiles #navidad #niños #parati",
         ig="🍪 ¡Galletita, galletita, redondita y calentita!\n\nZumbi baila en la cocina mientras las galletas de Navidad están en el horno. Mezclo, amaso: ¡plas, plas, plas!\n\n💬 ¿Ustedes hacen galletas en Navidad? ¿De qué forma? ⭐🎄\n\n#galletasdenavidad #navidad #cancionesinfantiles #cocinarconniños #bailar #dibujosanimados #niños #mamás #crianza #bombolinysusamigos",
         fb="🍪 ¡Galletita, galletita, redondita y calentita! Zumbi baila en la cocina mientras las galletas están en el horno: ¡plas, plas, plas! ¿Ustedes hacen galletas en Navidad? 🎄\n\n📺 Más canciones: " + YT + "\n\n#GalletasDeNavidad #CancionesInfantiles #Navidad #BombolinYSusAmigos"),
    dict(f="2026-12-24T20:30:00", clip="Baile_regalos_grupo",
         tt_t="¡Bailamos en Nochebuena! 🎄",
         tt="🎄 ¡Bombolín y Toto bailan en Nochebuena! ¿Bailan con ellos? 💃 ¡Feliz Nochebuena! #nochebuena #navidad #cancionesinfantiles #niños #parati",
         ig="🎄 ¡Feliz Nochebuena! Bombolín y Toto bailan la cumbia navideña en la plaza del pueblo 💃\n\nUna canción para mover el esqueleto antes de la cena: «¡Uno para ti, uno para mí!».\n\n💬 ¿Quién baila más en su casa esta noche: los chicos o los grandes? 😄\n\n#nochebuena #navidad #cancionesinfantiles #cancionesdenavidad #bailar #dibujosanimados #niños #mamás #familia #bombolinysusamigos",
         fb="🎄 ¡Feliz Nochebuena! Bombolín y Toto bailan la cumbia navideña: «¡Uno para ti, uno para mí!». ¿Quién baila más en su casa esta noche: los chicos o los grandes? 😄\n\n📺 Más canciones: " + YT + "\n\n#Nochebuena #Navidad #CancionesInfantiles #BombolinYSusAmigos"),
    dict(f="2026-12-25T20:30:00", clip="Baile_muneco_grupo",
         tt_t="¡Feliz Navidad! ⛄",
         tt="⛄ ¡Feliz Navidad! Bombolín y Lula bailan en la nieve. ¡Bola, bola, bolita! #navidad #feliznavidad #cancionesinfantiles #niños #parati",
         ig="⛄ ¡Feliz Navidad de parte de Bombolín y sus amigos! 💛\n\nBombolín y Lula bailan en la nieve: «¡Bola, bola, bolita!». Gracias por acompañarnos este año.\n\n💬 ¿Qué le trajo Papá Noel a tu peque? 🎁\n\n#feliznavidad #navidad #cancionesinfantiles #muñecodenieve #bailar #dibujosanimados #niños #mamás #familia #bombolinysusamigos",
         fb="⛄ ¡Feliz Navidad de parte de Bombolín y sus amigos! Bombolín y Lula bailan en la nieve: «¡Bola, bola, bolita!». ¿Qué le trajo Papá Noel a tu peque? 🎁\n\n📺 Más canciones: " + YT + "\n\n#FelizNavidad #CancionesInfantiles #Navidad #BombolinYSusAmigos"),
    dict(f="2026-12-26T20:30:00", clip="Baile_luces_lula",
         tt_t="¡Cinco, cuatro, tres… luz! ✨",
         tt="✨ ¡Cinco, cuatro, tres, dos, uno, no hay miedo ninguno! Lula baila junto al árbol 🎄 #miedoalaoscuridad #cancionesinfantiles #navidad #niños #parati",
         ig="✨ ¡Cinco, cuatro, tres, dos, uno, no hay miedo ninguno!\n\nLula baila junto al árbol la canción para cuando se apaga la luz. Cuenten juntos antes de dormir: ¡la cuenta regresiva ayuda a perderle el miedo a la oscuridad!\n\n💬 ¿Su peque duerme con lucecita prendida? 🌙\n\n#miedoalaoscuridad #cancionesinfantiles #rutinadesueño #navidad #bailar #dibujosanimados #niños #mamás #crianza #bombolinysusamigos",
         fb="✨ ¡Cinco, cuatro, tres, dos, uno, no hay miedo ninguno! Lula baila la canción para cuando se apaga la luz. Cuenten juntos antes de dormir: ayuda a perderle el miedo a la oscuridad. 🌙\n\n📺 Más canciones: " + YT + "\n\n#MiedoALaOscuridad #CancionesInfantiles #BombolinYSusAmigos"),
    dict(f="2026-12-27T20:30:00", clip="Baile_luces_grupo",
         tt_t="¡Lula y Toto bailan! ✨",
         tt="✨ Lula y Toto bailan «¡Cinco, cuatro, tres… luz!». ¡Cuenta con ellos! #cancionesinfantiles #bailar #navidad #niños #parati",
         ig="✨ ¡Lula y Toto bailan juntos «¡Cinco, cuatro, tres… luz!»!\n\nUna cuenta regresiva para bailar y para perderle el miedo a la oscuridad. ¡Bajito, bajito… y FUERTE!\n\n💬 Etiqueta a alguien que baile como Toto 😂\n\n#cancionesinfantiles #bailar #musicaparaniños #navidad #emociones #dibujosanimados #niños #mamás #crianza #bombolinysusamigos",
         fb="✨ ¡Lula y Toto bailan juntos «¡Cinco, cuatro, tres… luz!»! Una cuenta regresiva para bailar y para perderle el miedo a la oscuridad. ¡Bajito, bajito… y FUERTE! 😂\n\n📺 Más canciones: " + YT + "\n\n#CancionesInfantiles #Bailar #BombolinYSusAmigos"),
]

if __name__ == "__main__":
    for b in B:
        assert len(b["fb"]) <= 400, (b["clip"], len(b["fb"]))
        print(b["clip"], len(b["tt"]), len(b["ig"]), len(b["fb"]))
    json.dump(B, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "bailes_tanda.json"), "w"),
              ensure_ascii=False, indent=1)
