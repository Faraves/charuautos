---
name: generador_contenido_1
description: Flujo canónico v2.4 Ultra-HD 2x (2160x2700 px, deviceScaleFactor=2) para crear carruseles editoriales 4:5 de Instagram (@charuautopics) con fidelidad estricta al vehículo real, outpainting vertical sobre paisajes de Venezuela (El Ávila al atardecer, Mérida o costa), macro 4K de rueda sin líneas en Slide 05, recortes RGBA limpios en Slides 03/10, Caption SEO + Alt Text SEO y subida automática a Google Drive.
---
# Skill `generador_contenido_1` — Generador de Contenido Editorial Ultra-HD 2x (`@charuautopics`)

Este flujo consolida el estándar **Cockpit Telemetry / Magazine Pro 2x (`2160×2700 px`)** validado en el experimento **GWM ORA 5 LUXURY 1.5T** (`marketing/social_media/Vehiculos/GWM/ORA_5_Exp2x/`).

Motor reutilizable:
- `.agents/skills/charu-social-carousel-magazine/scripts/render_magazine_carousel.py` (ejecutar **siempre** con `--strict --scale 2`).

---

## 🎯 1. Reglas de Selección, Fidelidad y Calidad de Imagen (4:5 Ultra-HD)
1. **Fuentes oficiales obligatorias:** Descargar y auditar todas las URLs oficiales suministradas por el usuario. Elegir siempre la mayor resolución nativa (`og:image`, `srcset` máximo o galería HD).
2. **Umbral mínimo:** Rechazar miniaturas o imágenes con ancho nativo `< 1200 px` (salvo recortes mínimos inevitables).
3. **Cero zoom CSS agresivo:** Prohibido aplicar `scale`/`transform` o recortes `> 15–20%` sobre fotos pequeñas.
4. **Adaptación horizontal → vertical 4:5 (`2160×2700 px`):**
   - **Prioridad A (Outpainting / Integración 4:5):** Integrar el vehículo exacto (preservando 100% carrocería, color, rines, faros, parrilla y proporciones; placa limpia con el nombre del modelo) sobre un paisaje o carretera de Venezuela (por defecto **El Ávila, Caracas al atardecer**, o Mérida / costa según indique el usuario) con **sombra de contacto natural bajo los neumáticos**.
   - **Prioridad B:** Ubicar el vehículo completo (nunca cortar ruedas, parachoques, techo ni alerón) en el **55–60% inferior** (Portada `01`) o **45–50% inferior** (Datos Clave `02`), dejando el **35–55% superior** como espacio negativo limpio para titular y tarjetas Glassmorphism.
5. **Cero imágenes repetidas y Cero láminas redundantes:** Cada slide del carrusel debe usar una fotografía/ángulo distinto (`--strict` bloquea `image_path` duplicados) y cubrir un **tema único** (prohibido repetir el mismo bloque informativo en dos slides distintos, ej. ruedas/frenos/chasis en Slide 05 y otra vez en Slide 07). Si una lámina repite información ya cubierta, **eliminarla** y renumerar el mazo.

---

## 🛞 2. Estándares Obligatorios por Lámina Clave
- **Slide 01 (`cover_hero`):** Vehículo completo visible (4 ruedas y sombra de contacto sobre el dock inferior), paisaje venezolano en la parte superior, `overlap_text` gigante detrás del techo y `floating_pill` de garantía oficial.
- **Slide 02 (`spec_grid`):** Vehículo completo en la zona inferior sobre paisaje/carretera venezolana + exactamente **8 tarjetas Glassmorphism (4×2)** arriba (Motor, Potencia, Transmisión, Torque, Consumo/Tanque, Maletero, Suspensión/Rines, Seguridad/Frenos).
- **Slide 03 (`dimensions_blueprint`):** Paisaje nocturno de Caracas (`caracas_night.jpg`) + recorte **PNG RGBA 100% transparente** (`rembg` o RGBA oficial; prohibido caja rectangular opaca) + cotas SVG + 4 capacidades reales.
- **Slide 05 (`feature_cards` — Chasis y Rodaje 4K SIN LÍNEAS):**
  - Foto macro close-up real de neumático, rin y freno **restaurada/reescalada a 4K de estudio** manteniendo exactamente la composición (suavizando curvas metálicas, eliminando bordes dentados y ruido, reconstruyendo radios y dibujo del neumático, sin añadir texto ni gráficos extra).
  - **Dos tarjetas flotantes Glassmorphism SIN líneas ni círculos (`"no_line": true`):**
    - Arriba derecha (`label_x: 545, label_y: 235`, `accent: "amber"`): información de **neumáticos, rines y despeje**.
    - Centro izquierda (`label_x: 65, label_y: 485`, `accent: "cyan"`): información de **frenos y suspensión**.
- **Slide 10 (`price_warranty_rivals`):** Atardecer de Caracas (`avila_sunset_clean.jpg`) + protagonista recortado en PNG RGBA transparente en un **color y ángulo distinto a todos los demás slides** + **3 rivales** en fila horizontal debajo (solo foto 3/4 + marca + nombre).
- **Slide 11 (`verdict_clean`):** *LO MÁS DESTACADO* (4 ítems) vs. *PUNTOS A EVALUAR* (4 ítems), cero meta-etiquetas.
- **Slide 12 (`cta_closing`):** Pregunta de debate directa para la comunidad venezolana.

---

## ⚙️ 3. Renderizado 2x (`2160×2700 px`) y Verificación Visual
```bash
python3 ".agents/skills/charu-social-carousel-magazine/scripts/render_magazine_carousel.py" "<ruta>/carousel_config.json" --strict --scale 2
```
- Renderiza HTML/CSS a `deviceScaleFactor: 2` en PNG sin recompresión múltiple (`2160×2700 px`).
- Inspeccionar siempre con `view_file` al menos Slides `01`, `02`, `03`, `05` y `10` para validar curvas sin dientes de sierra, cero recortes de ruedas, recortes RGBA limpios y texto legible.

---

## 📝 4. Estándar Canónico de Caption SEO + Alt Text SEO (`@charuautopics`)
Generar obligatoriamente dentro de `slides_png/`:
1. **`CAPTION_PROPUESTO.txt`** (`800–1.400` caracteres):
   - **Tono:** dinámico, juvenil, cercano, con autoridad técnica y expresiones venezolanas moderadas (*"ese pana"*, *"al detalle"*, *"sin ruido"*, *"brutal"*). **PROHIBIDO captar leads** (cero DM, WhatsApp ni formularios).
   - **Gancho:** primera línea fuerte antes del *"ver más"* con `marca + modelo + versión + "Venezuela"` + 1–2 emojis.
   - **Cuerpo:** máx. 3 párrafos cortos + lista escaneable de **4 a 6 datos interpretados** en valor real (ciudad, carretera, seguridad, espacio, mantenimiento, rendimiento).
   - **Precio y descargo:** incluir descargo `*Precio de referencia sujeto a disponibilidad, tasa y condiciones vigentes. Consulta directo con @[cuenta_concesionario] y @[cuenta_marca].`
   - **CTA (sin leads):** guardar para comparar, compartir con alguien buscando carro y seguir a `@charuautopics`.
   - **Hashtags:** solo **4 a 6** (1–2 marca/modelo, 1–2 locales `#CarrosEnVenezuela`/`#Venezuela`, 1 nicho y `#CharuaAutopics`).
2. **`ALT_TEXT_SEO.txt`:** máx. **125–150 caracteres**, descriptivo, sin hashtags ni emojis (vehículo, versión, ángulo y datos clave).
3. Entregar en la respuesta final: **1. 📝 CAPTION LISTO PARA COPIAR**, **2. 🔎 TEXTO ALTERNATIVO (ALT TEXT SEO)** y **3. 💡 NOTA BREVE DE PUBLICACIÓN**.

---

## ☁️ 5. Subida a Google Drive y Política GitHub
- Subir todos los PNGs (`2160×2700 px`) + `CAPTION_PROPUESTO.txt` + `ALT_TEXT_SEO.txt` a `<Marca Modelo> (slides_png)` dentro de `FOLDER_ID = 1Nr2KyuZuuonz1Ke2OKsGMx3SmJHwAp1r`.
- **NUNCA** ejecutar `git commit` ni `git push` sin orden expresa del usuario.
