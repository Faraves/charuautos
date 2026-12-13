# Prompt Maestro v2.0 — Carruseles Editoriales `@charuautopics` (Estilo 3 Magazine Pro)

Usa este prompt maestro cada vez que se vaya a diseñar, redactar y renderizar un carrusel de vehículo nuevo (o renovar uno existente) para **CharuAutos / `@charuautopics`**.

---

## 1. Identidad Visual, Paleta y Tono Editorial
- **Estética Canónica:** **Dark Editorial / Acción Atmosférica Magazine (`1080×1350 px`, 4:5 Instagram)**.
- **Paleta Inmutable:**
  - Fondo oscuro cinematográfico (`#0A0B0E` / `#07090E`) con degradados atmosféricos y tarjetas *Glassmorphism*.
  - Acentos: **Cian Eléctrico (`#00F2FE`)** + **Ámbar Dorado (`#FF9E2C`)** + **Blanco Puro (`#FFFFFF`)** + **Gris Claro (`#CBD5E1`)**.
- **Cabecera Obligatoria:** **Logo oficial real de la marca + Nombre de la marca** (y distribuidor/concesionario oficial en Venezuela donde corresponda, ej. *Honda Venezuela*, *GWM Venezuela*, *BeraCars*) a la izquierda; badge dinámico `XX / NN • SECCIÓN` a la derecha.
- **Footer Editorial Único:** Ícono de tacómetro en Cian + `@charuautopics` a la izquierda; llamado a la acción corto en Cian/Ámbar a la derecha (nunca `"CHARU AUTOS"`).
- **Idioma — Español Neutro Internacional:**
  - Redacción clara, directa, profesional y cercana en **español neutro** con alcance internacional (evitar modismos locales como *"huecos"*, *"cauchos"*, *"colas"*, *"sincrónico"* → usar *"baches / irregularidades del asfalto"*, *"neumáticos"*, *"tráfico urbano"*, *"transmisión manual"*).
  - **Fidelidad de Datos al Mercado Venezolano:** Los precios referenciales, versiones, colores, garantía y concesionario oficial deben corresponder estrictamente a la ficha técnica y oferta real en Venezuela.
- **Cero Meta-Etiquetas:** Nunca colocar títulos como *"VEREDICTO DE CHARU"*, *"COMENTARIO EN EL POST"* o *"COMENTARIO FINAL"*.

---

## 2. Regla de Legibilidad Móvil (Cero Texto Diminuto)
- **Prohibido usar texto informativo menor a `20px`** en lienzo `1080×1350 px`.
- **Jerarquía obligatoria:**
  - Titular de lámina: `60px – 76px` (`Oswald Bold`, mayúsculas).
  - Cifras protagónicas (HP, Nm, Motor, Precio, Garantía, Maletero, Cotas): `42px – 72px` (`Oswald Bold / Italic`).
  - Títulos de tarjeta / comparativa: `26px – 32px` (`Oswald Bold`).
  - Etiquetas y subtítulos técnicos: `20px – 24px` (`Poppins Medium / SemiBold`).
- **Sin Límite Rígido de Slides:** No comprimir información ni reducir fuentes para caber en 6 u 8 láminas. Usar las láminas necesarias (normalmente **9 a 14 slides**, hasta el máximo de 20 en Instagram) para que **cada dato respire y se lea en 2 segundos desde un teléfono**.

---

## 3. Protagonismo del Vehículo, Paisajes Full-Bleed y Reglas de Ángulos
- **El vehículo siempre es el protagonista** y debe aparecer en **ángulos distintos** en cada lámina (prohibido repetir fotografías y **prohibido repetir el mismo ángulo de cámara en láminas consecutivas**, aunque cambie el color de la carrocería).
- **Paisajes de Venezuela Full-Bleed + Tarjetas Translúcidas:** Extender los paisajes/ciudades de Venezuela hasta el borde superior (`y=0`, sin cortes negros bruscos arriba) y aplicar **Glassmorphism translúcido** (`~45%–55%` opacidad + `backdrop-filter: blur`) en las tarjetas para que el escenario respire detrás sin perder legibilidad.
- **Enfoque en Ruedas y Suspensión (Lámina de Rodaje):** Al hablar de neumáticos, rines y suspensión, utilizar un **plano detalle (close-up)** directo a la rueda/suspensión (Opción A); si no existe foto macro limpia, usar **punteros/anillos técnicos SVG (`callouts`)** señalando directamente la rueda y suspensión sobre el vehículo (Opción B).
- **Comparativa Visual de Carrocería entre Versiones:** Siempre que un vehículo tenga versiones con diferencias evidentes en carrocería (ej. rieles de techo, faros halógenos vs. LED, parrilla, molduras o rines), incluir **un slide comparativo mostrando ambos vehículos lado a lado** sobre una carretera o escenario venezolano armonioso con señalización visual de sus diferencias. Cuando exista versión manual, incluir al menos 2 imágenes de dicha versión y 1 lámina de cabina por transmisión.
- **Portaplacas limpio:** Sustituir placas de terceros por portaplacas negro mate con el nombre del modelo.

---

## 4. Arquitectura Modular de Láminas (`render_magazine_carousel.py` v2.2 — Cockpit Telemetry)

Seleccionar y combinar estos módulos según la riqueza técnica del vehículo (con **cero barras diagonales `/`** en todo el diseño):

1. **`cover_hero` (Portada de Impacto — Escenario Venezuela):**
   - Logo oficial + separador vertical recto + nombre de marca en cabecera, vehículo en 3/4 frontal sobre escenario icónico de Venezuela full-bleed, texto 3D gigante detrás del techo, badge de garantía o diferencial clave, y 1 o 2 tarjetas translúcidas abajo con cifras grandes (`>= 44px`) y specs en 2 líneas legibles (`>= 20px`).
2. **`spec_grid` (Mega-Ficha Técnica "Cockpit Telemetry" Full-Bleed):**
   - Escenario de Venezuela extendido hasta arriba (`full_bleed: true` o `"cover"`) con el vehículo en ángulo distinto abajo.
   - Grilla 2×4 (o 2×3) con tarjetas Glassmorphism translúcidas, **borde vertical izquierdo luminoso (Cian/Ámbar), íconos SVG dentro de insignias `squircle` (`66×66 px`)** y **valores rectos gigantes (`42–48px`)** (prohibido usar separadores `/`).
3. **`dimensions_blueprint` (Dimensiones y Capacidades en Cápsulas Translúcidas sobre Paisaje Venezolano):**
   - **Fondo visible con paisaje/ciudad de Venezuela full-bleed** (nunca negro plano).
   - **Cápsulas Glassmorphism semi-transparentes separadas** con piso de luz sutil (*studio glow*) encerrando el perfil lateral + vistas frontal/trasera (o `hero_single` + cápsula inferior de Largo/Ancho) y sus **cotas técnicas en SVG** (`LARGO`, `DISTANCIA ENTRE EJES`, `ALTO`, `ANCHO`, `DESPEJE`).
   - Franja inferior translúcida con 3 o 4 capacidades grandes (`MALETERO`, `PESO`, `CAPACIDAD`, `TANQUE`).
4. **`feature_cards` (Profundidad por Categoría — Diseño, Chasis/Rodaje, Seguridad, Cabina, Tecnología):**
   - Fotografía atmosférica full-bleed del vehículo o detalle (faro LED, close-up rin/neumático o callouts SVG de rueda/suspensión, cabina manual, cabina automática) + **3 o 4 tarjetas *Glassmorphism* translúcidas grandes** (título `26–30px` + detalle corto `20–21px`).
5. **`dual_compare_big` (Comparativa Grande entre Versiones / Carrocería):**
   - Cuando existan diferencias evidentes de carrocería, usar una **imagen compuesta con ambos vehículos lado a lado sobre una carretera venezolana** + callouts visuales y 2 columnas amplias abajo (Cian vs. Ámbar, máx. 4 puntos a `21–24px`).
6. **`price_warranty_rivals` (Precio, Garantía y Rivales del Segmento):**
   - **Fondo visible con paisaje o ciudad de Venezuela** (`full_bleed: "cover"`) + tarjetas translúcidas estilo Cockpit (sin barras `/`).
   - Arriba: **`PRECIO EN VENEZUELA`** en banda recta vibrante (`54–66px`) junto a **`GARANTÍA OFICIAL`** con escudo grande (`44–48px`).
   - Centro: **Vehículo protagonista centrado en un ángulo y color diferente a todos los usados en el resto de los slides** con su etiqueta Glassmorphism debajo.
   - Abajo (debajo del protagonista): **Panel horizontal Glassmorphism de 3 columnas (`RIVALES DEL SEGMENTO`)** mostrando los 3 rivales directos del segmento en Venezuela (solo foto recortada en ángulo 3/4 coherente + marca y nombre, sin precios).
7. **`verdict_clean` (Balance Objetivo):**
   - Vehículo en escenario venezolano + 2 tarjetas limpias (`LO MÁS DESTACADO` vs. `PUNTOS A EVALUAR`) con **máximo 4 puntos cortos a `22–23px`**.
8. **`cta_closing` (Cierre de Debate):**
   - Ángulo limpio final del vehículo + titular masivo **`¿LO COMPRARÍAS?`** + pregunta abierta en español neutro + 3 íconos grandes (`COMENTA / GUARDA / COMPARTE`).
9. *(Módulo Opcional)* **`brand_dna`**: Solo cuando sea relevante explicar el origen del fabricante, alianzas industriales o plataforma compartida.

---

## 5. Entregables Obligatorios por Vehículo
1. `carousel_config.json` + láminas finales PNG (`1080×1350 px`) en `slides_png/`.
2. Inspección visual de **todas** las láminas generadas antes de entregar.
3. `imagenes_y_posts/IDEAS_CAPTIONS_INSTAGRAM.txt` (múltiples variaciones en español neutro).
4. `slides_png/CAPTION_PROPUESTO.txt` (caption corto, directo, sin repetir toda la ficha, listo para publicar).
5. Subida automática de `slides_png/` + `CAPTION_PROPUESTO.txt` a Google Drive (`CharuAutos - Carruseles (slides_png)`, `FOLDER_ID`: `1Nr2KyuZuuonz1Ke2OKsGMx3SmJHwAp1r`) en la carpeta **`<Marca Modelo> (slides_png)`**, **moviendo a la papelera cualquier carpeta antigua del mismo vehículo** al migrarlo al nuevo formato.
