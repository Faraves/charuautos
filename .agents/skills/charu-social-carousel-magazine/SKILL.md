---
name: charu-social-carousel-magazine
description: Motor canónico v2.3 "Cockpit Telemetry" y flujo paso a paso de bajo consumo de tokens (apto para modelos rápidos/ligeros) para diseñar, renderizar y subir a Google Drive los carruseles de Instagram (1080x1350 px) de @charuautopics. Incluye cero barras "/", paisajes de Venezuela full-bleed con Glassmorphism translúcido, cápsulas semi-transparentes para dimensiones, callouts SVG en ruedas/carrocería, protagonista centrado en color/ángulo único sobre rivales horizontales y limpieza automática de carpetas antiguas en Drive. Úsalo siempre que el usuario pida crear o actualizar el post/carrusel de un vehículo.
---
# Skill Canónica v2.3: Carruseles Editoriales `@charuautopics` ("Cockpit Telemetry / Magazine Pro")

Esta skill encapsula todo el sistema visual en el motor Python **`scripts/render_magazine_carousel.py`** y la caché de fuentes **`resources/fonts_cache.css`**. Así, cualquier modelo (incluso rápido/ligero como Neon Slow, Hydrogen o Flash) **solo tiene que preparar las imágenes limpias y escribir un `carousel_config.json` ligero** siguiendo la plantilla exacta de abajo — **sin escribir HTML ni CSS a mano**.

Referencia completa: `marketing/diseno_y_prompts/PROMPT_MAESTRO_CARRUSELES_V2.md`.
Ejemplos reales de referencia listos para copiar estructura:
- `marketing/social_media/Vehiculos/Honda/City/imagenes_y_posts/carousel_config.json` (11 slides, sedán con vistas ortográficas)
- `marketing/social_media/Vehiculos/GWM/Haval_Jolion/imagenes_y_posts/carousel_config.json` (13 slides, SUV con comparativa de carrocería y transmisión manual 6MT)

---

## 🎯 1. Reglas Visuales, Técnicas y Editoriales Innegociables v2.3

1. **Español Neutro Internacional (Datos 100% Fieles a Venezuela):**
   - Prohibido usar modismos locales (*"huecos"*, *"cauchos"*, *"colas"*, *"sincrónico"*, *"bateas"*). Usar siempre: *"baches / irregularidades del asfalto"*, *"neumáticos"*, *"tráfico urbano"*, *"transmisión manual"*.
   - Mantener **100% fidelidad al mercado venezolano** en versiones, colores, frentes/parrillas, precios referenciales, garantía y concesionario oficial.
2. **Identidad Propia "Cockpit Telemetry" (Cero `/` en todo el diseño):**
   - El motor `render_magazine_carousel.py` ya aplica automáticamente: separador vertical limpio en cabecera, borde izquierdo luminoso + insignia `squircle` en `spec_grid`, cifras rectas gigantes (`42–72px`) y texto informativo **`>= 20px`** en móvil.
   - **Sin límite rígido de slides:** usar **9 a 14 slides** (hasta 20 máx.) para que cada dato respire.
3. **Full-Bleed Landscape + Glassmorphism Translúcido + Ángulos Únicos:**
   - Usar `"full_bleed": true` (para fotos horizontales 4:3 / 16:9 donde se debe preservar el ancho completo del vehículo extendiendo cielo/asfalto hasta `y=0`) o `"full_bleed": "cover"` (para paisajes puros o escenas verticales 1080×1350).
   - **Prohibido repetir fotografías** o usar el **mismo ángulo de cámara en dos láminas consecutivas** (aunque cambie el color).
4. **Ruedas y Suspensión (`feature_cards` + `callouts`):**
   - Usar un close-up/macro real de rines y neumáticos (Opción A), y si no existe macro limpio, usar **callouts SVG (`callouts`)** apuntando directamente a rueda y suspensión (Opción B).
5. **Comparativa Visual de Carrocería y Balance de Versiones (Regla Obligatoria):**
   - Si el vehículo tiene versiones con diferencias evidentes de carrocería (ej. rieles de techo, halógenos vs. LED, parrillas o defensas), incluir **un slide `dual_compare_big` mostrando ambos vehículos juntos lado a lado** sobre una carretera/escenario venezolano con `callouts` SVG señalando las diferencias.
   - Si existe versión **transmisión manual** (ej. `5MT`/`6MT`), incluir **al menos 2 imágenes de la versión manual** y **1 lámina de cabina por cada transmisión**.
6. **Dimensiones y Capacidades (`dimensions_blueprint`):**
   - **Nunca usar fondo negro plano.** Configurar siempre un paisaje/ciudad venezolana (`"image_path": "assets/caracas_night.jpg"`, `"full_bleed": "cover"`, `"bg_opacity": 0.94`). El motor encierra automáticamente las vistas y cotas SVG en **cápsulas Glassmorphism semi-transparentes separadas** con piso de luz sutil + barra inferior de 4 capacidades.
7. **Precio, Garantía y Rivales (`price_warranty_rivals`):**
   - Fondo visible con paisaje/ciudad de Venezuela (`"image_path": "assets/avila_sunset_clean.jpg"`, `"full_bleed": "cover"`, `"bg_opacity": 0.90`).
   - **Vehículo protagonista SIEMPRE centrado** (el motor lo coloca automáticamente en el centro) usando una imagen recortada en un **ángulo Y color diferente a todos los usados en el resto de los slides**.
   - **3 rivales debajo del protagonista** en fila horizontal (`rivals`), recortados sin fondo en ángulo 3/4 coherente, mostrando **solo foto + marca + nombre** (nunca precios).
   - Banco de cutouts 3/4 reutilizables disponibles en: `marketing/social_media/assets_rivales/` (`toyota_yaris_sedan.jpg`, `chery_arrizo_5_pro_34.png`, `changan_alsvin_plus_34.png`, `chery_tiggo_4_pro_max_34.png`, `changan_cs35_plus_34.png`, `changan_cs35_max_34.png`).
8. **Sello Editorial `@charuautopics` y Política GitHub:**
   - Cero meta-etiquetas (*"VEREDICTO DE CHARU"*, *"COMENTARIO EN EL POST"*).
   - **NUNCA** hacer `git commit` ni `git push` sin orden expresa del usuario.

---

## 🛠️ 2. Flujo Paso a Paso Determinista (Apto para Modelos Ligeros)

Sigue exactamente estos 7 pasos en orden:

1. **Recopilar ficha oficial de Venezuela:** Verificar versiones, precios referenciales, garantía, motor, transmisión, dimensiones, neumáticos y colores oficiales (PDF oficial, web venezolana de la marca o carpeta previa del vehículo).
2. **Preparar carpeta y activos en `marketing/social_media/Vehiculos/<Marca>/<Modelo>/imagenes_y_posts/`:**
   - Guardar fotos/cutouts en `assets/` (verificando resolución `>= 800×500 px`, portaplacas limpio del modelo y fidelidad de parrilla/color de Venezuela).
   - Copiar si hace falta los paisajes base venezolanos (`avila_sunset_clean.jpg` y `caracas_night.jpg` desde `marketing/social_media/Vehiculos/GWM/Haval_Jolion/imagenes_y_posts/assets/`).
   - Preparar un cutout del protagonista para `price_warranty_rivals` en un **color y ángulo distinto** a todos los otros slides (si se voltea horizontalmente, restaurar las letras de placa/emblema para que no queden al revés).
3. **Escribir `carousel_config.json`** siguiendo el esquema de la Sección 3.
4. **Renderizar PNGs (`1080×1350 px`):**
   ```bash
   # Renderizado completo
   python3 ".agents/skills/charu-social-carousel-magazine/scripts/render_magazine_carousel.py" "<ruta>/carousel_config.json"

   # Renderizado selectivo de slides puntuales tras ajustes
   python3 ".agents/skills/charu-social-carousel-magazine/scripts/render_magazine_carousel.py" "<ruta>/carousel_config.json" --only 2,3,9
   ```
5. **Auditar visualmente TODOS los PNGs** en `slides_png/` usando `view_file` (verificar cero recortes de texto, cero solapes, callouts alineados, emblemas al derecho y fondo visible). Corregir con `--only` si algo falla.
6. **Crear los 2 archivos de texto obligatorios (español neutro):**
   - `imagenes_y_posts/IDEAS_CAPTIONS_INSTAGRAM.txt` (múltiples variaciones: gancho de curiosidad, comparativo, bolsillo/mantenimiento y pregunta de debate).
   - `imagenes_y_posts/slides_png/CAPTION_PROPUESTO.txt` (caption corto, directo, sin repetir toda la ficha, listo para publicar).
7. **Sincronizar con Google Drive y limpiar carpeta antigua (si existe):**
   - Carpeta raíz de carruseles en Drive: `FOLDER_ID = 1Nr2KyuZuuonz1Ke2OKsGMx3SmJHwAp1r`.
   - Listar carpetas existentes: `gdrive readonly ls 1Nr2KyuZuuonz1Ke2OKsGMx3SmJHwAp1r`.
   - Si existe una carpeta antigua del mismo vehículo en formato anterior, **moverla a la papelera**: `gdrive mutate trash <OLD_FOLDER_ID>`.
   - Crear la carpeta definitiva **`<Marca Modelo> (slides_png)`**: `gdrive --json mutate mkdir "<Marca Modelo> (slides_png)" --parent 1Nr2KyuZuuonz1Ke2OKsGMx3SmJHwAp1r`.
   - Subir todos los PNGs de `slides_png/` + `slides_png/CAPTION_PROPUESTO.txt` con `gdrive mutate upload <archivo> --parent <NEW_FOLDER_ID>` (o `gdrive mutate update <FILE_ID> <archivo>` si ya existen).
   - Entregar en la respuesta final el enlace de la carpeta de Drive y el caption corto listo para copiar.

---

## 📋 3. Referencia Rápida de `carousel_config.json`

### Campos raíz obligatorios
```json
{
  "title": "MARCA MODELO — MAGAZINE PRO v2.3",
  "file_prefix": "Marca_Modelo_v2_Slide",
  "output_subdir": "slides_png",
  "brand_logo_key": "honda",
  "brand_logo_path": "assets/logo_marca.png",
  "invert_logo": false,
  "brand_name": "MARCA",
  "brand_sub": "VENEZUELA",
  "brand_accent": "amber",
  "slides": [ ... ]
}
```
- `brand_logo_key` integrados: `"honda"`, `"gwm"`, `"haval"`, `"gwm_haval"`. Para cualquier otra marca, pasar `"brand_logo_path"` con PNG limpio del logo (y `"invert_logo": true` si el logo es oscuro).
- Íconos SVG integrados (`icon`): `"engine"`, `"power"`, `"transmission"`, `"torque"`, `"fuel"`, `"trunk"`, `"wheel"`, `"airbag"`, `"shield"`, `"brakes"`, `"suspension"`, `"led"`, `"key"`, `"star"`, `"check"`, `"alert"`, `"camera"`, `"screen"`, `"seat"`, `"ac"`, `"audio"`, `"steering"`, `"weight"`, `"passengers"`, `"consumption"`, `"comment"`, `"save"`, `"share"`, `"tacho"`.

### Layouts soportados (`dock_type`)
1. `cover_hero`: `image_path`, `full_bleed: true`, `overlap_text`, `floating_pill`, `card_left`, `card_right` (opcional), `strip_left`, `strip_right`.
2. `spec_grid`: `image_path`, `full_bleed: true|"cover"`, `grid_top: 248`, `specs: [{icon, accent, label, value, val_color, sub}]` (6 u 8 ítems).
3. `dimensions_blueprint`: `image_path: "assets/caracas_night.jpg"`, `full_bleed: "cover"`, `bg_opacity: 0.94`, `dimensions` (modo 3 vistas: `side_image`, `front_image`, `rear_image`, `auto_cutout`; o modo 1 vista: `layout_mode: "hero_single"`, `hero_image`, `auto_cutout: "none"` + `length`, `width`, `height`, `wheelbase`, `clearance`), `capacities: [{icon, label, value, accent}]`.
4. `feature_cards`: `image_path`, `full_bleed: true|"cover"`, `callouts` (opcional: `[{target_x, target_y, ring_r, label_x, label_y, anchor_x, anchor_y, accent, title, sub}]`), `cards: [{icon, accent, title, desc_html}]` (3 o 4 tarjetas).
5. `dual_compare_big` / `verdict_clean`: `image_path`, `full_bleed: true|"cover"`, `callouts` (opcional), `col_left_data: {title, sub, items: [...]}`, `col_right_data: {title, sub, items: [...]}` (máx. 4 ítems por columna).
6. `price_warranty_rivals`: `image_path: "assets/avila_sunset_clean.jpg"`, `full_bleed: "cover"`, `bg_opacity: 0.90`, `price_box: {tag, price, note_html}`, `warranty_box: {tag, line1, line2, sub_html}`, `hero_cutout` (color y ángulo único), `hero_label`, `auto_cutout`, `rivals: [{brand, name, image, auto_cutout}]` (3 rivales).
7. `cta_closing`: `image_path`, `full_bleed: true`, `mega_question_html`, `prompt_html`.
