# Tanda 2 de Reels (21 al 27/12/2026): 2 por día en TikTok, Instagram y Facebook.
# Uso: python3 tanda2.py  → escribe tanda2.md y tanda2.json (y revisa largos).
import json, os

YT = "https://www.youtube.com/channel/UCw5O90fmJjZODpO6QsbT2ZQ"
BIO = "📺 Episodio completo en YouTube: Bombolín y sus amigos (enlace en la bio)."

C = [
 dict(f="2026-12-21T12:30", clip="Clip_Dia22_a", ep="¡La galleta se escapó!",
  tt_t="¡La galleta cobró vida! 🍪",
  tt="🍪 ¡La galleta de jengibre cobró vida… y se escapó corriendo! 😱 ¿La atrapamos? #navidad #galletadejengibre #niños #mamás #parati",
  ig="🍪 ¡La galleta de jengibre cobró vida… y se escapó por toda la cocina! 😱\n\nJengibrito sale corriendo porque tiene miedo de que se lo coman. Y en plena persecución, los amigos le avisan del horno: ¡QUEMA, QUEMA!\n\n💡 Para casa: cuando cocinen juntos, jueguen a gritar «¡quema, quema!» cada vez que alguien se acerque al horno. Así aprenden la regla jugando.\n\n" + BIO + "\n\n💬 ¿Ya hicieron galletas de Navidad en casa? 🎄\n\n#galletasdenavidad #galletadejengibre #navidad #cocinarconniños #dibujosanimados #dibujosparaniños #niños #mamás #crianza #bombolinysusamigos",
  fb="🍪 ¡La galleta de jengibre cobró vida y se escapó por toda la cocina! 😱 Jengibrito tiene miedo de que se lo coman… y casi se esconde en el horno: ¡QUEMA, QUEMA!\n\n📺 Episodio completo: " + YT + "\n\n#Navidad #GalletasDeNavidad #DibujosAnimados #BombolinYSusAmigos"),
 dict(f="2026-12-21T18:00", clip="Clip_Dia14_b", ep="¡La pelota es MÍA!",
  tt_t="¡Te toca a ti! ⚽",
  tt="⚽ ¡Uno, dos, tres, te toca a ti! Turnos con la pelota… y Toto se tira de panza 😂 #compartir #turnos #niños #mamás #parati",
  ig="⚽ ¡Uno, dos, tres, te toca a ti!\n\nBombolín aprendió a prestar la pelota y ahora juegan por turnos. Zumbi la empuja con la nariz, Toto se tira de panza para atajarla… ¡y hasta Abu Tortu hace su pase despacito!\n\n💡 Para casa: cuando haya peleas por un juguete, prueben la frase «¡uno, dos, tres, te toca a ti!». Le pone ritmo al turno y el que espera sabe que le va a tocar.\n\n" + BIO + "\n\n💬 ¿En casa también se pelean por la pelota? 😅\n\n#compartir #respetarturnos #crianzarespetuosa #dibujosanimados #dibujosparaniños #niños #mamás #crianza #juegos #bombolinysusamigos",
  fb="⚽ ¡Uno, dos, tres, te toca a ti! Bombolín aprendió a prestar la pelota y ahora juegan por turnos… ¡y Toto se tira de panza para atajarla! Prueben la frase en casa cuando haya peleas por un juguete.\n\n📺 Episodio completo: " + YT + "\n\n#Compartir #Turnos #DibujosAnimados #BombolinYSusAmigos"),
 dict(f="2026-12-22T12:30", clip="Clip_Dia21_b", ep="¡Se apagaron las luces del árbol!",
  tt_t="¡Una sombra gigante! 🐰",
  tt="😱 ¡Una sombra gigante con orejas larguísimas! … ¿o es un conejito? 🐰 Hazlo con tu mano #miedoalaoscuridad #sombraschinescas #niños #mamás #parati",
  ig="😱 ¡Una sombra gigante en la pared! ¿Con orejas larguísimas?\n\n…¡Era la mano de Bombolín haciendo un conejito con la linterna! 🐰 En lo oscuro, la imaginación agranda todo. Abu Tortu le enseña a Lula a respirar y a hacer «la pose de valiente».\n\n💡 Para casa: esta noche, con una linterna, hagan sombras de conejo en la pared. Jugar con la oscuridad le saca el miedo.\n\n" + BIO + "\n\n💬 ¿Tu peque le tiene miedo a la oscuridad? 🔦\n\n#miedoalaoscuridad #sombraschinescas #emociones #crianzarespetuosa #dibujosanimados #dibujosparaniños #niños #mamás #crianza #bombolinysusamigos",
  fb="😱 ¡Una sombra gigante con orejas larguísimas! …¡Era la mano de Bombolín haciendo un conejito con la linterna! 🐰 Esta noche, prueben hacer sombras en la pared con su peque: jugar con la oscuridad le saca el miedo.\n\n📺 Episodio completo: " + YT + "\n\n#MiedoALaOscuridad #Navidad #DibujosAnimados #BombolinYSusAmigos"),
 dict(f="2026-12-22T18:00", clip="Clip_Dia12_b", ep="¡Toto no quiere ordenar!",
  tt_t="¡El pijama en la cabeza! 🧦",
  tt="🧦 Lula sopla la ropa… ¡y el pijama aterriza en la cabeza de Toto! 😂 ¡A guardar, a guardar! #ordenar #rutinas #niños #mamás #parati",
  ig="🧦 ¡Ropa por todos lados! Lula quiere ayudar y sopla… ¡y el pijama aterriza en la cabeza de Toto! 😂\n\nDespués doblan el pijama, enrollan la bufanda como un caracol, juntan los calcetines… y todo al ropero. Ordenar es más fácil de a una cosa a la vez.\n\n💡 Para casa: pongan la canción «¡A guardar, a guardar!» y den una sola consigna por vez: primero la ropa, después los juguetes.\n\n" + BIO + "\n\n💬 ¿Cuánto tarda tu peque en ordenar su cuarto? ⏱️\n\n#ordenar #rutinas #autonomia #crianzarespetuosa #dibujosanimados #dibujosparaniños #niños #mamás #crianza #bombolinysusamigos",
  fb="🧦 ¡Ropa por todos lados! Lula sopla para ayudar… ¡y el pijama aterriza en la cabeza de Toto! 😂 Ordenar es más fácil de a una cosa a la vez y con una canción: «¡A guardar, a guardar!».\n\n📺 Episodio completo: " + YT + "\n\n#Ordenar #Rutinas #DibujosAnimados #BombolinYSusAmigos"),
 dict(f="2026-12-23T12:30", clip="Clip_Dia22_b", ep="¡La galleta se escapó!",
  tt_t="¡Toto sopló la harina! 🍪",
  tt="🍪 Toto sopló la harina… ¡fuuu! ¡Achú! ¡Todos blancos! 😂 Y Zumbi rompe el huevo #galletasdenavidad #cocinarconniños #niños #mamás #parati",
  ig="🍪 ¡Toto sopló la harina! ¡Fuuu! ¡Achú! Ahora están todos blancos como muñecos de nieve 😂\n\nY Zumbi rompe el huevo… ¡crac, al piso! Pero no pasa nada: lo prueba otra vez, despacito en el borde del bol.\n\n💡 Para casa: cocinar con los chiquitos es un caos lindo. Denles una tarea fácil (echar la harina, mezclar) y celebren cuando algo sale mal y lo vuelven a intentar.\n\n" + BIO + "\n\n💬 ¿Quién es el «Toto» de la cocina en tu casa? 😅\n\n#galletasdenavidad #cocinarconniños #navidad #recetasparaniños #dibujosanimados #dibujosparaniños #niños #mamás #crianza #bombolinysusamigos",
  fb="🍪 ¡Toto sopló la harina! ¡Fuuu! ¡Achú! Todos blancos como muñecos de nieve 😂 Y Zumbi rompe el huevo… ¡al piso! No pasa nada: lo intenta otra vez, despacito. Cocinar con los chiquitos es un caos lindo.\n\n📺 Episodio completo: " + YT + "\n\n#GalletasDeNavidad #CocinarConNiños #DibujosAnimados #BombolinYSusAmigos"),
 dict(f="2026-12-23T18:00", clip="Clip_Dia13_b", ep="¡Zumbi no puede esperar!",
  tt_t="¡Toto ronca! 😴",
  tt="😴 Zumbi quiere dormirse para que el tiempo pase rápido… ¡pero Toto ronca como un tren! 😂 #paciencia #esperar #niños #mamás #parati",
  ig="😴 Zumbi no puede esperar a que crezca su flor. ¿Su idea? ¡Dormirse para que el tiempo pase rápido!\n\nPero antes se le vuela el sombrero a Toto… y después Toto ronca más fuerte que un tren 😂\n\n💡 Para casa: esperar cuesta muchísimo a esta edad. Jueguen al «veo, veo» o a las estatuas mientras esperan: jugando, el tiempo pasa volando.\n\n" + BIO + "\n\n💬 ¿Qué es lo que más le cuesta esperar a tu peque? ⏳\n\n#paciencia #aprenderaesperar #emociones #crianzarespetuosa #dibujosanimados #dibujosparaniños #niños #mamás #crianza #bombolinysusamigos",
  fb="😴 Zumbi quiere dormirse para que su flor crezca más rápido… ¡pero Toto ronca como un tren! 😂 Esperar cuesta mucho a esta edad: jueguen al «veo, veo» o a las estatuas, y el tiempo pasa volando.\n\n📺 Episodio completo: " + YT + "\n\n#Paciencia #AprenderAEsperar #DibujosAnimados #BombolinYSusAmigos"),
 dict(f="2026-12-24T12:30", clip="Clip_Dia20_b", ep="¡Toto quiere TODOS los regalos!",
  tt_t="¡Una lluvia de regalos! 🎁",
  tt="🎁 Toto quiere TODOS los regalos… ¡y se le caen encima! 😂 ¡A COMPARTIR! #navidad #regalos #compartir #niños #parati",
  ig="🎁 ¡Uno, dos, tres, cuatro, cinco regalos en la cabeza de Toto! ¿Qué podría salir mal? 😂\n\n¡Pum! Una lluvia de regalos. Y Abu le explica el intercambio: cada uno trae uno y cada uno se lleva uno. «¿Solo uno? ¡Pero yo quiero todos!» … ¡A COMPARTIR!\n\n💡 Para esta Nochebuena: cuando su peque diga «¡todo para mí!», griten juntos «¡A COMPARTIR!». Lo convierte en juego.\n\n" + BIO + "\n\n🎄 ¡Feliz Nochebuena de parte de Bombolín y sus amigos!\n\n#navidad #nochebuena #regalos #compartir #dibujosanimados #dibujosparaniños #niños #mamás #crianza #bombolinysusamigos",
  fb="🎁 ¡Cinco regalos en la cabeza de Toto! ¿Qué podría salir mal? 😂 ¡Pum, una lluvia de regalos! Esta Nochebuena, cuando su peque diga «¡todo para mí!», griten juntos: ¡A COMPARTIR! 🎄 ¡Feliz Nochebuena!\n\n📺 Episodio completo: " + YT + "\n\n#Navidad #Nochebuena #DibujosAnimados #BombolinYSusAmigos"),
 dict(f="2026-12-24T18:00", clip="Clip_Dia19_c", ep="¡El muñeco de nieve se movió!",
  tt_t="¡El muñeco de nieve habla! ⛄",
  tt="⛄ «¿Muñeco… estás vivo?» ¡SÍ! ¡Se llama Copito! 😱 Y empieza la guerra de bolas de nieve #navidad #muñecodenieve #niños #mamás #parati",
  ig="⛄ Se esconden, espían… crunch, crunch… «¿Muñeco? ¿Tú… estás vivo?»\n\n¡SÍ! ¡Se llama Copito! 😱 Fue él quien rodaba la bola por la loma porque quería jugar. Y gracias a la bufanda que le regaló Toto, ya no tiene frío. ¿Y ahora? ¡Guerra de bolas de nieve!\n\n💡 Copito cobra vida porque lo hicieron con cariño. Una idea linda para contarles hoy antes de dormir.\n\n" + BIO + "\n\n🎄 ¡Feliz Navidad!\n\n#navidad #muñecodenieve #nochebuena #magiadenavidad #dibujosanimados #dibujosparaniños #niños #mamás #crianza #bombolinysusamigos",
  fb="⛄ «¿Muñeco… estás vivo?» ¡SÍ! ¡Se llama Copito! 😱 Cobró vida porque lo hicieron con cariño… y empieza la guerra de bolas de nieve. ¡Feliz Navidad de parte de Bombolín y sus amigos! 🎄\n\n📺 Episodio completo: " + YT + "\n\n#Navidad #MuñecoDeNieve #DibujosAnimados #BombolinYSusAmigos"),
 dict(f="2026-12-25T12:30", clip="Clip_Dia22_c", ep="¡La galleta se escapó!",
  tt_t="¡Corre como Jengibrito! 🍪",
  tt="🍪 ¡Corre en tu lugar como Jengibrito! Tap, tap, tap… ¡y quietos como galletas! 😂 #navidad #juegosparaniños #niños #mamás #parati",
  ig="🍪 ¡Corre en tu lugar como Jengibrito! Tap, tap, tap… más rápido… ¡y QUIETOS como galletas!\n\nToto se quedó en una pata 😂 Después decoran las galletas: la estrella amarilla, chispitas de colores… ¡y Toto termina con bigotes rojos!\n\n💡 Para hoy: ideal para descargar energía después del almuerzo de Navidad. Pónganlo en la tele y corran todos juntos en el lugar.\n\n" + BIO + "\n\n🎄 ¡Feliz Navidad!\n\n#navidad #juegosparaniños #galletasdenavidad #movimiento #dibujosanimados #dibujosparaniños #niños #mamás #crianza #bombolinysusamigos",
  fb="🍪 ¡Corre en tu lugar como Jengibrito! Tap, tap, tap… ¡y QUIETOS como galletas! 😂 Ideal para descargar energía después del almuerzo de Navidad: pónganlo en la tele y corran todos juntos. 🎄 ¡Feliz Navidad!\n\n📺 Episodio completo: " + YT + "\n\n#Navidad #JuegosParaNiños #DibujosAnimados #BombolinYSusAmigos"),
 dict(f="2026-12-25T18:00", clip="Clip_Dia21_c", ep="¡Se apagaron las luces del árbol!",
  tt_t="¡Lula brilla en la oscuridad! ✨",
  tt="✨ Se apagó la linterna… todo negro… ¡y Lula empezó a BRILLAR! Su valentía es una luz 💛 #miedoalaoscuridad #navidad #niños #mamás #parati",
  ig="✨ ¡La linterna se apagó y quedó todo negro! Toto se enreda en el cable, Zumbi no ve ni sus alitas…\n\n…y de pronto, una lucecita amarilla: ¡es Lula! Cuando se siente valiente, brilla. «Tu valentía es una luz, Lula» 💛\n\n💡 Para casa: cuando tu peque se anime a algo que le da miedo, díselo así: «¡Mira cómo brillas!». Nombrar la valentía la hace crecer.\n\n" + BIO + "\n\n💬 ¿A qué se animó tu peque este año? 🌟\n\n#miedoalaoscuridad #valentia #emociones #crianzarespetuosa #dibujosanimados #dibujosparaniños #niños #mamás #crianza #bombolinysusamigos",
  fb="✨ Se apagó la linterna y quedó todo negro… ¡y Lula empezó a BRILLAR! Cuando se siente valiente, brilla 💛 Cuando tu peque se anime a algo que le da miedo, díselo así: «¡Mira cómo brillas!».\n\n📺 Episodio completo: " + YT + "\n\n#MiedoALaOscuridad #Emociones #DibujosAnimados #BombolinYSusAmigos"),
 dict(f="2026-12-26T10:00", clip="Clip_Dia15_b", ep="¡Lula está MUY enojada!",
  tt_t="¡Como la tortuga! 🐢",
  tt="🐢 Toto le pisó la colita a Bombolín… ¡GRRR! ¿Qué hacemos? ¡Como la tortuga! #enojo #emociones #niños #mamás #parati",
  ig="🐢 Toto le pisó la colita a Bombolín sin querer… ¡GRRR! Ahora el enojado es él.\n\nPero ya saben qué hacer: ¡como la tortuga! Se hace chiquito, cuenta uno, dos, tres, respira… y dice con palabras qué le pasó. Un abrazo de oso, ¡y se pasó! (Aunque Toto vuelve a resbalar en el barro 😂)\n\n💡 Para casa: la técnica de la tortuga funciona de verdad. Practíquenla en un momento tranquilo para usarla cuando llegue el enojo.\n\n" + BIO + "\n\n💬 ¿Qué hace tu peque cuando se enoja? 😤\n\n#enojo #tecnicadelatortuga #emociones #crianzarespetuosa #dibujosanimados #dibujosparaniños #niños #mamás #crianza #bombolinysusamigos",
  fb="🐢 Toto le pisó la colita a Bombolín… ¡GRRR! ¿Qué hacemos con el enojo? ¡Como la tortuga! Me escondo, cuento hasta tres, respiro y digo qué me pasa. Practíquenla en un momento tranquilo: funciona de verdad.\n\n📺 Episodio completo: " + YT + "\n\n#Enojo #Emociones #DibujosAnimados #BombolinYSusAmigos"),
 dict(f="2026-12-26T18:00", clip="Clip_Dia20_c", ep="¡Toto quiere TODOS los regalos!",
  tt_t="¡El viento se llevó la carta! 💨",
  tt="💨 ¡El viento se llevó la carta de Toto para Papá Noel! ¡Corre con nosotros! 🎅 #navidad #cartaapapanoel #niños #mamás #parati",
  ig="💨 La carta de Toto para Papá Noel es TAN larga que no entra en el buzón… ¡y encima se la lleva el viento!\n\nCorren tras ella por el pueblo de la Navidad: se engancha en un bastón de caramelo, Toto salta, no llega… ¡pum, de cola en la nieve! 😂\n\n💡 Para casa: si su peque pidió «todo», pregúntenle qué le regalaría a cada amigo. Así la carta se hace chiquita por fuera y grande por dentro.\n\n" + BIO + "\n\n💬 ¿Qué le pidió tu peque a Papá Noel? 🎅\n\n#navidad #cartaapapanoel #papanoel #compartir #dibujosanimados #dibujosparaniños #niños #mamás #crianza #bombolinysusamigos",
  fb="💨 La carta de Toto para Papá Noel no entra en el buzón… ¡y se la lleva el viento! Corren por todo el pueblo de la Navidad, Toto salta… ¡y pum, de cola en la nieve! 😂 ¿Qué le pidió tu peque a Papá Noel?\n\n📺 Episodio completo: " + YT + "\n\n#Navidad #PapaNoel #DibujosAnimados #BombolinYSusAmigos"),
 dict(f="2026-12-27T10:00", clip="Clip_Dia16_b", ep="¡La figurita se voló!",
  tt_t="¡La figurita se fue volando! 🎈",
  tt="🎈 ¡La figurita se pegó a un globo y se fue volando! Toto corre… ¡y termina lleno de hojas! 😂 #frustracion #emociones #niños #mamás #parati",
  ig="🎈 ¡La última figurita del álbum se pegó a un globo azul y se va volando!\n\nBombolín salta, no llega. Toto corre sin mirar… ¡pum, de cabeza en el arbusto! Ahora parece un arbolito naranja 😂 Y Bombolín, frustrado: «¡Me rindo!»… ¿Se rendirá de verdad?\n\n💡 Para casa: cuando algo sale mal, tres pasos: respiro, pido ayuda y lo intento otra vez.\n\n" + BIO + "\n\n💬 ¿Tu peque se frustra fácil cuando algo no le sale? 💪\n\n#frustracion #tolerancia #emociones #crianzarespetuosa #dibujosanimados #dibujosparaniños #niños #mamás #crianza #bombolinysusamigos",
  fb="🎈 ¡La última figurita se pegó a un globo y se va volando! Bombolín salta y no llega, Toto termina lleno de hojas 😂 Cuando algo sale mal: respiro, pido ayuda y lo intento otra vez.\n\n📺 Episodio completo: " + YT + "\n\n#Frustracion #Emociones #DibujosAnimados #BombolinYSusAmigos"),
 dict(f="2026-12-27T18:00", clip="Clip_Dia17_c", ep="¡Toto rompió el jarrón!",
  tt_t="¡Toto, eres un trompo! 🌀",
  tt="🌀 El último pedacito del jarrón… ¡está pegado en la espalda de Toto! Y él da vueltas y vueltas 😂 #decirlaverdad #niños #mamás #parati #dibujosanimados",
  ig="🌀 «¡Algo morado brilla! ¿Tú lo ves?» … ¡en la espalda de Toto!\n\nToto se da vuelta para mirar… y da vueltas y vueltas como un trompo 😂 Después Zumbi busca otro pedacito en el baúl: lo estaba cuidando el osito. ¡Pedacito a pedacito, lo vamos a arreglar!\n\n💡 Para casa: cuando algo se rompe, en vez de retar, propongan arreglarlo juntos. Así decir la verdad no da miedo.\n\n" + BIO + "\n\n💬 ¿Qué se rompió en tu casa este año? 😅\n\n#decirlaverdad #valores #emociones #crianzarespetuosa #dibujosanimados #dibujosparaniños #niños #mamás #crianza #bombolinysusamigos",
  fb="🌀 El último pedacito del jarrón… ¡está pegado en la espalda de Toto! Y da vueltas y vueltas como un trompo 😂 Cuando algo se rompe, propongan arreglarlo juntos: así decir la verdad no da miedo.\n\n📺 Episodio completo: " + YT + "\n\n#DecirLaVerdad #Valores #DibujosAnimados #BombolinYSusAmigos"),
]

if __name__ == "__main__":
    aqui = os.path.dirname(os.path.abspath(__file__))
    mal = 0
    for c in C:
        assert c["tt"].count("#") == 5, c["clip"]
        if len(c["fb"]) > 400: print("FB LARGO", c["clip"], len(c["fb"])); mal += 1
        if len(c["ig"]) > 2200: print("IG LARGO", c["clip"]); mal += 1
    json.dump(C, open(os.path.join(aqui, "tanda2.json"), "w"), ensure_ascii=False, indent=1)
    with open(os.path.join(aqui, "tanda2.md"), "w") as f:
        f.write("# Tanda 2 de Reels (21 al 27/12/2026)\n\n2 por día en TikTok, Instagram y Facebook. Textos completos en `tanda2.py`.\n\n")
        f.write("| Sale | Clip | Episodio | TikTok |\n|---|---|---|---|\n")
        for c in C:
            f.write(f"| {c['f'].replace('T', ' ')} | {c['clip']} | {c['ep']} | {c['tt']} |\n")
    print("errores:", mal, "| fb máx:", max(len(c["fb"]) for c in C))
