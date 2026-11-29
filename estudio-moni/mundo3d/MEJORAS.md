# Bitácora de mejoras del mundo 3D

Una mejora visible por día, revisada con imágenes antes de usarla en un video. Cada video publicado se analiza (cuadros + estadísticas) y lo aprendido entra acá.

## Estilo v2 (desde el 29/11/2026, en prueba)
Se activa con `?style=v2` en `page.html` o `window.M3_STYLE = 'v2'`. El estilo v1 (toon con contorno) sigue siendo el de siempre.

### Día 1 · 29/11
- Materiales físicos en vez de toon: oro y cobre con brillo y barniz, plástico del robot, ojos con barniz.
- Sin contorno negro; tono fílmico (ACES) y un entorno de estudio cálido para los reflejos.
- Ojos con iris de color (Moni verde, el resto marrón).
- Guantes blancos con puño y brazos más gruesos.
- Moni con moño azul marino (toque formal).
- Costo: ~600 ms por cuadro contra ~350 del v1 (un largo de 9 min pasa de ~70 a ~110 min de render).

### Próximos (propuesta)
1. Moni y Centavito rediseñados: moneda más gruesa con canto estriado y relieve, párpados, boca con dientes, cejas con más expresión.
2. Paleta de marca en los lugares: azul marino, dorado y blanco; oficina moderna de "Moni Finanzas" con pantallas de gráficos.
3. Animación: caminar por el lugar, gestos más amplios, mirar a cámara en el gancho.
4. Personajes de fondo mejor modelados (mismo estilo v2).
5. Iluminación por escena: luz principal cálida + contraluz frío para separar a los personajes del fondo.

### Día 1 (cont.) · 29/11
- Robot humanoide nuevo (`robot` en `personajes.js`): blanco brillante, visor negro con ojos y boca de luz (`ledFace`, misma interfaz que `M3.face`), núcleo de luz en el pecho. Diseño propio, inspirado en los humanoides modernos sin copiar ninguno. Reemplaza a Chip; Lumi queda como alternativa.
- Reglas de YouTube a cuidar (julio de 2026): no presentar a ningún personaje como asesor o experto financiero (las "personas de IA" que dan consejos de finanzas pierden la monetización) y no repetir plantilla: cada Short con lugar, estructura y música distintos al anterior.
