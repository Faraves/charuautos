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
3. **Full-Bleed Landscape + Glassmorphism Translúcido + Cero Imágenes Repetidas:**
   - Usar `"full_bleed": true` (para fotos horizontales 4:3 / 16:9 donde se debe preservar el ancho completo del vehículo extendiendo cielo/asfalto hasta `y=0`) o `"full_bleed": "cover"` (para paisajes puros o escenas verticales 1080×1350).
   - **PROHIBIDO repetir `image_path`** entre láminas del mismo vehículo (el modo `--strict` bloquea cualquier archivo duplicado salvo paisajes con `"allow_shared_bg": true`). Buscar fotos HD reales adicionales del modelo exacto comercializado en Venezuela o generar ángulos/colores nuevos en Full HD; **nunca usar fotos inclinadas/torcidas ni reflejadas con emblemas al revés**.
4. **Ruedas, Frenos y Suspensión (Slide 05 `feature_cards` + `callouts` — ESTÁNDAR 4K SIN LÍNEAS):**
   - **OBLIGATORIO usar una foto macro / close-up real del neumático, rin y disco de freno del vehículo exacto** (`wheel_macro_hd.jpg`, `>= 800×500 px`), **nunca una foto lejana del auto completo**.
   - **Restauración / Reescalado 4K de Estudio (OBLIGATORIO):** Pasar siempre el recorte macro por mejora/reescalado 4K de estudio (imagen-a-imagen manteniendo exactamente la composición, corrigiendo bordes dentados en la carrocería, suavizando curvas metálicas, reconstruyendo con nitidez los radios del rin y el dibujo del neumático, eliminando ruido/artefactos de compresión y mejorando la iluminación de estudio, sin añadir texto ni elementos gráficos extra).
   - **Tarjetas flotantes limpias SIN líneas ni círculos (`"no_line": true`):** Colocar **dos tarjetas Glassmorphism flotantes** sobre el macro 4K:
     - **Arriba derecha (`label_x: 545, label_y: 235`, `accent: "amber"`):** Información de **neumáticos, rines y despeje**.
     - **Centro izquierda (`label_x: 65, label_y: 485`, `accent: "cyan"`):** Información de **frenos y suspensión**.
5. **Comparativa Visual de Carrocería y Balance de Versiones (Regla Obligatoria):**
   - Si el vehículo tiene versiones con diferencias evidentes de carrocería (ej. rieles de techo, halógenos vs. LED, parrillas o defensas), incluir **un slide `dual_compare_big` mostrando ambos vehículos juntos lado a lado** sobre una carretera/escenario venezolano con `callouts` SVG señalando las diferencias.
   - Si existe versión **transmisión manual** (ej. `5MT`/`6MT`), incluir **al menos 2 imágenes de la versión manual** y **1 lámina de cabina por cada transmisión**.
6. **Dimensiones y Capacidades (`dimensions_blueprint`) — Recorte Transparente Obligatorio:**
   - **Nunca usar fondo negro plano ni fotos rectangulares opacas pegadas encima.** Configurar siempre un paisaje/ciudad venezolana (`"image_path": "assets/caracas_night.jpg"`, `"full_bleed": "cover"`, `"bg_opacity": 0.94`).
   - El vehículo dentro de `dimensions` **DEBE ser un PNG RGBA con fondo 100% transparente** generado con `rembg` (U2-Net) o recorte limpio (`auto_cutout: "none"` solo si el PNG ya es RGBA transparente; `--strict` **falla en duro** si detecta una imagen opaca/rectangular con `< 25%` de transparencia en los bordes).
7. **Precio, Garantía y Rivales (`price_warranty_rivals`) — Protagonista Recortado + Rivales Alineados:**
   - Fondo visible con paisaje/ciudad de Venezuela (`"image_path": "assets/avila_sunset_clean.jpg"`, `"full_bleed": "cover"`, `"bg_opacity": 0.90`).
   - **Vehículo protagonista SIEMPRE centrado** usando un **PNG RGBA recortado con `rembg` sin fondo ni caja rectangular**, en un **ángulo Y color diferente a todos los usados en el resto de los slides**.
   - **3 rivales debajo del protagonista** en fila horizontal (`rivals`), recortados sin fondo en ángulo 3/4 coherente, mostrando **solo foto + marca + nombre** (nunca precios).
   - Banco de cutouts 3/4 reutilizables disponibles en: `marketing/social_media/assets_rivales/` (`toyota_yaris_sedan.jpg`, `toyota_yaris_cross_34.png`, `vw_virtus_34.png`, `jetour_dashing_34.png`, `chery_arrizo_5_pro_34.png`, `changan_alsvin_plus_34.png`, `chery_tiggo_4_pro_max_34.png`, `changan_cs35_plus_34.png`, `changan_cs35_max_34.png`).
8. **Sello Editorial `@charuautopics` y Política GitHub:**
   - Cero meta-etiquetas (*"VEREDICTO DE CHARU"*, *"COMENTARIO EN EL POST"*).
   - **NUNCA** hacer `git commit` ni `git push` sin orden expresa del usuario.

---

## 🛠️ 2. Flujo Paso a Paso Determinista (Apto para Modelos Ligeros)

Sigue exactamente estos 7 pasos en orden:

1. **Recopilar ficha oficial de Venezuela:** Verificar versiones, precios referenciales, garantía, motor, transmisión, dimensiones, neumáticos y colores oficiales (PDF oficial, web venezolana de la marca o carpeta previa del vehículo).
2. **Preparar carpeta y activos en `marketing/social_media/Vehiculos/<Marca>/<Modelo>/imagenes_y_posts/`:**
   - Guardar fotos únicas HD en `assets/` (verificando resolución `>= 800×500 px`, horizonte nivelado, portaplacas limpio del modelo y fidelidad de parrilla/color de Venezuela).
   - **Generar recortes PNG RGBA transparentes con `rembg`** para Slide 03 (`*_dim_rembg.png`) y Slide 10 (`*_hero_rembg.png`):
     ```python
     from rembg import remove
     from PIL import Image
     img = Image.open("foto_origen.jpg").convert("RGBA")
     cut = remove(img)
     cut.crop(cut.getbbox()).save("assets/modelo_hero_rembg.png")
     ```
   - **Preparar `assets/wheel_macro_hd.jpg`** (`1080×810 px`): foto close-up macro real del neumático, rin y freno del modelo exacto para Slide 05.
   - Copiar si hace falta los paisajes base venezolanos (`avila_sunset_clean.jpg` y `caracas_night.jpg` desde `marketing/social_media/Vehiculos/GWM/Haval_Jolion/imagenes_y_posts/assets/`).
3. **Escribir `carousel_config.json`** siguiendo el esquema de la Sección 3.
4. **Renderizar PNGs (`1080×1350 px`) SIEMPRE con `--strict`:**
   ```bash
   # Renderizado completo con validación estricta
   python3 ".agents/skills/charu-social-carousel-magazine/scripts/render_magazine_carousel.py" "<ruta>/carousel_config.json" --strict

   # Renderizado selectivo de slides puntuales tras ajustes
   python3 ".agents/skills/charu-social-carousel-magazine/scripts/render_magazine_carousel.py" "<ruta>/carousel_config.json" --strict --only 3,5,10
   ```
5. **Auditar visualmente TODOS los PNGs críticos** en `slides_png/` usando `view_file` (`01` portada nivelada, `03` recorte sin caja, `05` macro de rueda con puntos de callout exactos sobre neumático y disco, `10` protagonista recortado + 3 rivales, y `11` balance). Corregir con `--only` si algo falla.
6. **Crear los archivos de texto SEO obligatorios (Estándar Canónico `@charuautopics`):**
   - `imagenes_y_posts/IDEAS_CAPTIONS_INSTAGRAM.txt` (variaciones de apoyo).
   - `imagenes_y_posts/slides_png/CAPTION_PROPUESTO.txt` (**Estándar SEO Instagram obligatorio**):
     - **Tono:** dinámico, juvenil, cercano, con autoridad técnica (expresiones venezolanas moderadas como *"ese pana"*, *"al detalle"*, *"sin ruido"*, *"brutal"*). **PROHIBIDO captar leads** (cero DM, WhatsApp, formularios o datos de contacto).
     - **Gancho:** primera línea fuerte antes del *"ver más"* con pregunta o contraste + `marca + modelo + versión + "Venezuela"` + 1–2 emojis.
     - **Cuerpo:** máx. 3 párrafos cortos + lista escaneable con emojis de **4 a 6 datos interpretados** en valor real (ciudad, carretera, seguridad, espacio, mantenimiento, rendimiento).
     - **Precio y descargo:** si aplica, indicar precio y añadir siempre: `*Precio de referencia sujeto a disponibilidad, tasa y condiciones vigentes. Consulta directo con @[cuenta_concesionario] y @[cuenta_marca].`
     - **CTA (sin leads):** pedir guardar para comparar, compartir con alguien buscando carro y seguir a `@charuautopics`.
     - **SEO y longitud:** ~800–1.400 caracteres; **solo 4 a 6 hashtags** (1–2 marca/modelo, 1–2 locales `#CarrosEnVenezuela`/`#Venezuela`, 1 nicho y `#CharuaAutopics`).
   - `imagenes_y_posts/slides_png/ALT_TEXT_SEO.txt` (**Alt Text SEO obligatorio**): máx. **125–150 caracteres**, descriptivo, sin hashtags ni emojis (vehículo, versión, ángulo y datos clave como precio/ficha).
   - En la respuesta final entregar siempre en este orden: **1. 📝 CAPTION LISTO PARA COPIAR**, **2. 🔎 TEXTO ALTERNATIVO (ALT TEXT SEO)** y **3. 💡 NOTA BREVE DE PUBLICACIÓN** (placeholders o datos a validar).
7. **Sincronizar con Google Drive y limpiar carpeta antigua (si existe):**
   - Subir todos los PNGs de `slides_png/` + `CAPTION_PROPUESTO.txt` + `ALT_TEXT_SEO.txt` a `<Marca Modelo> (slides_png)` dentro de `FOLDER_ID = 1Nr2KyuZuuonz1Ke2OKsGMx3SmJHwAp1r`.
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
- `brand_logo_key` integrados: `"honda"`, `"gwm"`, `"haval"`, `"gwm_haval"`, `"toyota"`, `"hyundai"`, `"chery"`, `"jetour"`, `"volkswagen"`, `"mg"`. Para cualquier otra marca, pasar `"brand_logo_path"` con PNG limpio del logo (y `"invert_logo": true` si el logo es oscuro).
- Íconos SVG integrados (`icon`): `"engine"`, `"power"`, `"transmission"`, `"torque"`, `"fuel"`, `"trunk"`, `"wheel"`, `"airbag"`, `"shield"`, `"brakes"`, `"suspension"`, `"led"`, `"key"`, `"star"`, `"check"`, `"alert"`, `"camera"`, `"screen"`, `"seat"`, `"ac"`, `"audio"`, `"steering"`, `"weight"`, `"passengers"`, `"consumption"`, `"comment"`, `"save"`, `"share"`, `"tacho"`.

### Layouts soportados (`dock_type`) — Estándar Obligatorio Honda City / Haval Jolion
1. `cover_hero`: `image_path` (escena venezolana única y nivelada, placa rotulada con el nombre del modelo), `full_bleed: true`, **`overlap_text` OBLIGATORIO** (nombre del modelo en tipografía gigante translúcida detrás del auto), `floating_pill` (garantía oficial), `card_left`, `card_right` (opcional), `strip_left`, `strip_right`. Nunca partir los centavos del precio entre `price` y `price_sub`.
2. `spec_grid`: `image_path` (foto completa del vehículo en entorno real o estudio, **nunca macro cerrado**), `full_bleed: true` con `paste_y: 660, paste_h: 620` (o `full_bleed: "cover"`), `grid_top: 248`, `title_accent_bar: true`, **`specs` OBLIGATORIO con exactamente 8 ítems (4×2)**: Motor, Potencia, Transmisión, Torque, Tanque, Maletero, Tracción/Rines y Seguridad.
3. `dimensions_blueprint` (siempre Slide 03): `image_path: "assets/caracas_night.jpg"`, `full_bleed: "cover"`, `bg_opacity: 0.94`, `dimensions` (recorte RGBA transparente vía `rembg`, sin caja rectangular ni motion blur; `layout_mode: "hero_single"` o 3 vistas) y **`capacities` con 4 capacidades reales** (Maletero, Peso o Carga, Capacidad 5 Plazas y Tanque).
4. `feature_cards`: `image_path`, `full_bleed: true|"cover"`, `callouts` (obligatorio en Slide 05 de Chasis/Rodaje sobre **`assets/wheel_macro_hd.jpg`** apuntando exactamente al flanco del neumático y al disco/rin), **`cards` OBLIGATORIO con exactamente 4 tarjetas (cuadrícula 2×2)** de 2 líneas concisas cada una (prohibido usar 3 columnas estrechas).
5. `dual_compare_big` / **`verdict_clean` (OBLIGATORIO antes del cierre)**: `image_path`, `full_bleed: true|"cover"`, `col_left_data: {title: "LO MÁS DESTACADO", items: [4 ítems]}` y `col_right_data: {title: "PUNTOS A EVALUAR", items: [4 ítems]}`.
6. `price_warranty_rivals` (penúltimo antes de `verdict_clean`): `image_path: "assets/avila_sunset_clean.jpg"`, `full_bleed: "cover"`, `bg_opacity: 0.90`, `price_box`, `warranty_box`, `hero_cutout` (**PNG RGBA recortado con `rembg`, sin caja rectangular ni ocupantes**, color/ángulo distinto a los demás slides), `hero_label` (solo nombre limpio del modelo, **sin prefijo `"PROTAGONISTA:"`**), `rivals` (exactamente 3 rivales en fila horizontal **todos orientados al mismo ángulo 3/4 frontal izquierdo**).
7. `cta_closing`: `image_path`, `full_bleed: true`, `mega_question_html` (máx. 2 líneas), `prompt_html`.

---

## 🛡️ 4. Modo Estricto (`--strict`) para Modelos Rápidos / Hydrogen
Al ejecutar el renderizador, **SIEMPRE** incluir `--strict`:
```bash
python3 .agents/skills/charu-social-carousel-magazine/scripts/render_magazine_carousel.py <ruta>/carousel_config.json --strict
```
El modo `--strict` **bloquea el renderizado** si detecta cualquiera de estos errores:
- **Recorte opaco/rectangular** en Slide 03 (`dimensions_blueprint`) o Slide 10 (`price_warranty_rivals`) cuando `auto_cutout: "none"` y la transparencia en bordes es `< 25%` (obliga a recortar con `rembg`).
- **Imágenes repetidas (`image_path` duplicado)** entre cualquier par de slides del mismo vehículo (salvo paisajes con `allow_shared_bg: true`).
- Falta `overlap_text` (marca de agua gigante) en portada.
- `spec_grid` con menos de 8 tarjetas.
- `feature_cards` con 3 columnas en vez de 4 tarjetas (2×2).
- Falta `verdict_clean` (*LO MÁS DESTACADO* vs. *PUNTOS A EVALUAR*).
- Modismos locales (`huecos`, `bateas`, `cauchos`, `colas`, `sincrónico`, `policías acostados`, `veredicto`).

**Regla fotográfica obligatoria para Hydrogen:** tras el renderizado con `--strict`, inspeccionar con `view_file` al menos los slides `01` (portada nivelada + placa + watermark), `03` (recorte transparente sin caja), `05` (macro cercano de rueda/rin/freno con callouts exactamente sobre neumático y disco), `10` (protagonista recortado limpio + 3 rivales alineados) y `11` (`verdict_clean`).

