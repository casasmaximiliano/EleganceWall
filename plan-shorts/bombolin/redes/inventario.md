# Inventario de clips verticales (Reels de TikTok, Instagram y Facebook)

Qué programa ya tiene clip, cuándo salió y qué falta. Se actualiza cada vez que se programa una tanda.
Solo se sacan clips de los programas con la calidad nueva (día 10 en adelante); los días 1 a 9 no.

## Clips ya publicados o programados

| Programa | Clip (momento) | Archivo | Sale |
|---|---|---|---|
| Día 19 · ¡El muñeco de nieve se movió! | gancho + «¡SE MOVIÓ!» + estribillo | Clip_Dia19_v2 | lun 14/12 18:00 |
| Día 17 · ¡Toto rompió el jarrón! | «¡CRASH!» + estribillo | Clip_Dia17_v2 | mar 15/12 18:00 |
| Día 14 · ¡La pelota es MÍA! | pelea por la pelota + «te toca a ti» | Clip_Dia14_v2 | mié 16/12 18:00 |
| Día 12 · ¡Toto no quiere ordenar! | lío del cuarto + «¡A guardar!» | Clip_Dia12_v2 | jue 17/12 18:00 |
| Día 13 · ¡Zumbi no puede esperar! | «¡Espera, espera!» | Clip_Dia13_v2 | vie 18/12 18:00 |
| Día 15 · ¡Lula está MUY enojada! | enojo + técnica de la tortuga | Clip_Dia15_v2 | sáb 19/12 10:00 |
| Día 16 · ¡La figurita se voló! | la figurita vuela + «¡Otra vez!» | Clip_Dia16_v2 | dom 20/12 10:00 |
| Día 20 · ¡Toto quiere TODOS los regalos! | «¡Los quiero TODOS!» + «¡A COMPARTIR!» + cumbia | Clip_Dia20 | jue 17/12 12:30 |
| Día 19 · ¡El muñeco de nieve se movió! (2.º) | la bola rueda sola + Toto patina + el pingüino | Clip_Dia19_b | vie 18/12 12:30 |
| Día 17 · ¡Toto rompió el jarrón! (2.º) | pega el jarrón con miel + se disfraza de jarrón | Clip_Dia17_b | sáb 19/12 18:00 |
| Día 21 · ¡Se apagaron las luces del árbol! | apagón + «¡Cinco, cuatro, tres… luz!» | Clip_Dia21 | dom 20/12 18:00 |
| Día 22 · ¡La galleta se escapó! | Jengibrito cobra vida y se escapa | Clip_Dia22_a | lun 21/12 12:30 |
| Día 14 (2.º) | turnos: Zumbi con la nariz, Toto se tira de panza, Abu | Clip_Dia14_b | lun 21/12 18:00 |
| Día 21 (2.º) | sombra gigante = conejito con la linterna | Clip_Dia21_b | mar 22/12 12:30 |
| Día 12 (2.º) | Lula sopla la ropa, pijama en la cabeza de Toto | Clip_Dia12_b2 (sin el estribillo repetido; ids 475291486 / 475291652 / 475291768) | mar 22/12 18:00 |
| Día 22 (2.º) | la harina «¡fuuu!» y el huevo al piso + estribillo | Clip_Dia22_b | mié 23/12 12:30 |
| Día 13 (2.º) | sombrero que vuela + Toto ronca | Clip_Dia13_b | mié 23/12 18:00 |
| Día 20 (2.º) | cinco regalos en la cabeza, lluvia de regalos | Clip_Dia20_b | jue 24/12 12:30 |
| Día 19 (3.º) | Copito habla + bolas de nieve | Clip_Dia19_c | jue 24/12 18:00 |
| Día 22 (3.º) | «¡corre como Jengibrito!» + decorar galletas | Clip_Dia22_c | vie 25/12 12:30 |
| Día 21 (3.º) | linterna apagada, Lula brilla | Clip_Dia21_c | vie 25/12 18:00 |
| Día 15 (2.º) | colita pisada + técnica de la tortuga | Clip_Dia15_b | sáb 26/12 10:00 |
| Día 20 (3.º) | el viento se lleva la carta + estribillo | Clip_Dia20_c2 (sin el estribillo repetido; ids 475291875 / 475291978 / 475292054) | sáb 26/12 18:00 |
| Día 16 (2.º) | la figurita en el globo, Toto en el arbusto | Clip_Dia16_b | dom 27/12 10:00 |
| Día 17 (3.º) | Toto trompo + el pedacito en el baúl | Clip_Dia17_c | dom 27/12 18:00 |

Desde el 17/12: **2 Reels por día** (lunes a viernes 12:30 y 18:00; sábado y domingo 10:00 y 18:00).
Ids de Metricool de los 4 extra (TikTok / Instagram / Facebook): d20 472169836 / 472169990 / 472170158;
d19 b 472170285 / 472170428 / 472170497; d17 b 472170611 / 472170659 / 472170759; d21 472170819 / 472170867 / 472170921.

Cada clip sale el mismo día en TikTok, Instagram Reels y Facebook Reels (ids de Metricool en `tanda1.md` y en CLAUDE.md).

## Programas SIN clip todavía

- Día 10 · Ramito, el reno perdido (patina en el hielo, «Respira como un globito») — le faltan voces guardadas
- Día 11 · ¡Bombolín NO tiene sueño! («¡A dormir, a dormir!», la estrella) — le faltan voces guardadas
  (para estos dos habría que regenerar algunas frases con ElevenLabs: pedir permiso antes)

## Segundo clip (otro momento) de programas que ya tienen uno

Cada programa de 10–14 min tiene 2 o 3 momentos más que sirven solos (acción fuerte y sonido en el primer
segundo, el problema claro y un pedacito de la canción). Se eligen leyendo el guion (`episodios/eps_NN_nuevo.py`)
antes de cada tanda y se anotan acá. Tanda 2 (21–27/12, ids en `tanda2.md`): los días 12 a 16 ya tienen 2 clips; 17, 19, 20, 21 y 22 tienen 3. Lo que queda: tercer clip de 12 a 16, días 10 y 11 (faltan voces).

## Reels de baile (tercer Reel del día, 20:30)

Hechos desde cero con `baile.py` (personajes bailando el estribillo de nuestras canciones, cámara quieta, cuerpo
entero, sin diálogo). Textos en `bailes_tanda.py`. Ids TikTok / Instagram / Facebook:

| Sale | Baile | Archivo | Ids |
|---|---|---|---|
| sáb 19/12 | Bombolín y Abu, villancico «¡Navidad, Navidad!» | Baile_navidad_grupo | 475313623 / 475313663 / 475313696 |
| dom 20/12 | Toto y Zumbi, «¡Galletita, galletita!» (cocina) | Baile_galletas_grupo | 475324123 / 475324257 / 475324414 |
| lun 21/12 | Toto, «¡Uno para ti, uno para mí!» | Baile_regalos_toto | 475301799 / 475301875 / 475301961 |
| mar 22/12 | Bombolín, «¡Bola, bola, bolita!» | Baile_muneco_pipo | 475302081 / 475302161 / 475302204 |
| mié 23/12 | Zumbi, «¡Galletita, galletita!» | Baile_galletas_zumbi | 475302261 / 475302393 / 475302423 |
| jue 24/12 | Bombolín y Toto (Nochebuena) | Baile_regalos_grupo | 475302460 / 475302551 / 475302583 |
| vie 25/12 | Bombolín y Lula (Navidad) | Baile_muneco_grupo | 475302622 / 475302701 / 475302759 |
| sáb 26/12 | Lula, «¡Cinco, cuatro, tres… luz!» | Baile_luces_lula | 475302815 / 475302878 / 475302939 |
| dom 27/12 | Lula y Toto | Baile_luces_grupo | 475302997 / 475303857 / 475303901 |

Quedan por hacer con baile: `tortuga`, `otravez`, `turno`, `guardar`, `esperar`, `verdad`, `pedacito`.

## Videos largos en Facebook (prueba)

| Programa | Sale | Estado |
|---|---|---|
| Día 19 · ¡El muñeco de nieve se movió! (11 min) | mié 16/12 21:00 | publicado (id Metricool 467683135) |

Se evalúa el 23/12: si pasa de ~300 vistas de 1 minuto o suma seguidores, se sube un episodio largo por semana
(y las recopilaciones); si no, en Facebook solo Reels.
