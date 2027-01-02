# Videos completos de la competencia (2/1/2027)

**Qué se miró.** Siete videos enteros y el comienzo de un octavo (76 minutos, en 29 partes de hasta 3 minutos), con Gemini: JoJo (curita y el lobo, este solo 3 min), DinoLala, Huevo robado, TimoBoy, Masha y el Yeti, Bluey y VaniMani. **Falta** (se agotó el cupo diario gratuito de Gemini): el resto del lobo, otro de Masha, Sheriff Labrador y, sobre todo, **los dos nuestros** para comparar con la misma vara. Se retoma con el mismo comando: `analisis/mirar_completo.py diario/estudio_02-01 …`. Tabla: `analisis/resumir_completo.py diario/estudio_02-01 [ID]`.

**Cuidado al leerlo:** las notas las pone una IA y solo anota los momentos más claros de cada parte (los «por minuto» son un mínimo). Sirven para comparar entre videos, no como verdad.

## Lo que se repite
- Notas medias (0 a 10): escenario 6,0 · movimiento 5,2 · expresiones 6,3 · integración con el fondo 4,8 · sonido 6,3 · cámara 5,5 · guion 5,5. Masha y Bluey, las mejores (escenario 7).
- **La competencia también falla:** de 87 defectos, unos 19 son pies que patinan, 21 cosas que se atraviesan y 22 sombras o personajes que flotan. Ahí podemos ganar.
- 12 a 16 cortes por minuto (Bluey 9,5). Un tercio de planos de cerca y un quinto de planos generales. Casi nunca más de 2 a 4 s sin nada nuevo.
- **El lugar contesta:** hojas que se agitan, polvo al caer, botella que se aplasta, cojines que se hunden, cajas que caen de un estante, cortina que se abre.
- **Usan el lugar:** se apoyan en la pared, se asoman por el marco, se sientan en un tronco, se meten debajo de algo. No están parados en fila.
- **Cada cosa suena a su material:** plástico, metal, tela, barro, cáscara.
- Reacción sin palabras del que escucha: sorpresa, duda, resignación, risa.
- El susto o el golpe se exagera: el cuerpo se estira, queda un instante en el aire y cae.

## Nosotros: defectos encontrados mirando cuadros a tamaño real
| Defecto | Estado |
|---|---|
| La sombra de los pies se cortaba en línea recta | corregido en el motor |
| Las tres mariposas eran iguales y aleteaban aplastándose | corregido |
| El 80 % de los planos usaba la misma cámara de frente | corregido: 106 de los 246 primeros planos del lunes y martes van de costado |
| Al caer de un salto el piso no respondía | corregido: polvo y granitos de arena, pasto o nieve |
| Dos reyes quedaban cortados por el borde al contar los regalos | corregido |
| Fondo borroso detrás de personajes nítidos | motor listo; faltan hacer los fondos en alta |
| Sombras con grano en la casa | sale con los fondos nuevos |
| Matas de pasto con la base cortada; piso vacío abajo en los verticales | pendiente |
| Reyes y camello que se deslizan | pendiente: modelos con piernas y brazos después del render del domingo |
