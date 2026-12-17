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

Desde el 17/12: **2 Reels por día** (lunes a viernes 12:30 y 18:00; sábado y domingo 10:00 y 18:00).
Ids de Metricool de los 4 extra (TikTok / Instagram / Facebook): d20 472169836 / 472169990 / 472170158;
d19 b 472170285 / 472170428 / 472170497; d17 b 472170611 / 472170659 / 472170759; d21 472170819 / 472170867 / 472170921.

Cada clip sale el mismo día en TikTok, Instagram Reels y Facebook Reels (ids de Metricool en `tanda1.md` y en CLAUDE.md).

## Programas SIN clip todavía

- Día 10 · Ramito, el reno perdido (patina en el hielo, «Respira como un globito») — le faltan voces guardadas
- Día 11 · ¡Bombolín NO tiene sueño! («¡A dormir, a dormir!», la estrella) — le faltan voces guardadas
  (para estos dos habría que regenerar algunas frases con ElevenLabs: pedir permiso antes)
- Día 22 · ¡La galleta se escapó! (cuando esté hecho: Jengibrito cobra vida y se escapa)

## Segundo clip (otro momento) de programas que ya tienen uno

Cada programa de 10–14 min tiene 2 o 3 momentos más que sirven solos (acción fuerte y sonido en el primer
segundo, el problema claro y un pedacito de la canción). Se eligen leyendo el guion (`episodios/eps_NN_nuevo.py`)
antes de cada tanda y se anotan acá: días 12, 13, 14, 15, 16, 20 y 21 (los días 17 y 19 ya tienen 2).

## Videos largos en Facebook (prueba)

| Programa | Sale | Estado |
|---|---|---|
| Día 19 · ¡El muñeco de nieve se movió! (11 min) | mié 16/12 21:00 | publicado (id Metricool 467683135) |

Se evalúa el 23/12: si pasa de ~300 vistas de 1 minuto o suma seguidores, se sube un episodio largo por semana
(y las recopilaciones); si no, en Facebook solo Reels.
