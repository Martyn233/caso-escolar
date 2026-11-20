---
name: Portal Escolar
description: El libro de clases digital de un colegio chileno; portada en pizarra oscura con tinta violeta, pantallas de trabajo sobrias sobre Bootstrap.
colors:
  slate-night: "#0f172a"
  slate-dusk: "#1e293b"
  indigo-ink: "#6366f1"
  indigo-ink-deep: "#4f46e5"
  indigo-ink-hover: "#4338ca"
  violet-ink: "#8b5cf6"
  violet-ink-deep: "#7c3aed"
  chalk-blue: "#3b82f6"
  chalk-pink: "#ec4899"
  snow: "#f8fafc"
  silver: "#cbd5e1"
  mist: "#94a3b8"
  fog: "#64748b"
  paper: "#ffffff"
  ink: "#212529"
  state-danger: "#dc3545"
  state-success: "#198754"
  state-warning: "#ffc107"
  state-info: "#0dcaf0"
  bootstrap-blue: "#0d6efd"
typography:
  display:
    fontFamily: "Inter, -apple-system, BlinkMacSystemFont, Segoe UI, Roboto, sans-serif"
    fontSize: "2.8rem"
    fontWeight: 800
    lineHeight: 1.2
  headline:
    fontFamily: "Inter, system-ui, -apple-system, Segoe UI, Roboto, sans-serif"
    fontSize: "1.75rem"
    fontWeight: 500
    lineHeight: 1.2
  title:
    fontFamily: "Inter, -apple-system, BlinkMacSystemFont, Segoe UI, Roboto, sans-serif"
    fontSize: "1.15rem"
    fontWeight: 700
  body:
    fontFamily: "Inter, system-ui, -apple-system, Segoe UI, Roboto, sans-serif"
    fontSize: "1rem"
    fontWeight: 400
    lineHeight: 1.5
  eyebrow:
    fontFamily: "Inter, -apple-system, BlinkMacSystemFont, Segoe UI, Roboto, sans-serif"
    fontSize: "0.85rem"
    fontWeight: 700
    letterSpacing: "0.12em"
  label:
    fontFamily: "Inter, system-ui, -apple-system, Segoe UI, Roboto, sans-serif"
    fontSize: "0.875rem"
    fontWeight: 600
rounded:
  control: "6px"
  link: "10px"
  tile: "14px"
  card: "18px"
  pill: "50px"
spacing:
  xs: "4px"
  sm: "8px"
  md: "16px"
  lg: "24px"
  xl: "40px"
components:
  button-primary:
    backgroundColor: "{colors.indigo-ink}"
    textColor: "{colors.snow}"
    rounded: "{rounded.pill}"
    padding: "10px 22px"
  button-primary-hover:
    backgroundColor: "{colors.indigo-ink-deep}"
  button-primary-work:
    backgroundColor: "{colors.indigo-ink-deep}"
    textColor: "{colors.paper}"
    rounded: "{rounded.control}"
    padding: "6px 12px"
  button-primary-work-hover:
    backgroundColor: "{colors.indigo-ink-hover}"
  button-secondary:
    backgroundColor: "transparent"
    textColor: "{colors.silver}"
    rounded: "{rounded.pill}"
    padding: "10px 22px"
  card-section:
    backgroundColor: "{colors.slate-dusk}"
    textColor: "{colors.snow}"
    rounded: "{rounded.card}"
    padding: "1.4rem"
  navbar:
    backgroundColor: "{colors.slate-night}"
    textColor: "{colors.snow}"
  table-header:
    backgroundColor: "{colors.slate-night}"
    textColor: "{colors.paper}"
  input-field:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.ink}"
    rounded: "{rounded.control}"
    padding: "6px 12px"
  action-button:
    rounded: "{rounded.control}"
    size: "31px"
---

# Design System: Portal Escolar

## Overview

**Creative North Star: "El Libro de Clases Digital"**

Portal Escolar es el registro oficial del colegio: dónde está cada alumno, qué nota tiene y si vino a clases. Como un libro de clases, es confiable, tabular y legible, y cada dato tiene su casillero. La identidad vive en la portada: una pizarra azul pizarra oscura (`slate-night` → `slate-dusk`) escrita con tinta índigo-violeta. Las pantallas de trabajo (listados, formularios, detalles) son sobrias y precisas: Bootstrap 5.3, como exige el curso, con la tinta violeta como único acento de marca. El color se usa para mostrar el estado de un dato y no para decorar.

La densidad depende de la tarea. La portada respira (tarjetas amplias, `4rem` de aire arriba) porque sirve para orientarse. Las tablas son densas y escaneables porque un docente revisa 180 notas y 120 asistencias de una vez. El sistema rechaza que el adorno compita con el dato: el degradado y las animaciones son la firma de la portada y no entran a las pantallas de trabajo.

**Cómo se conectan:** las pantallas del CRUD llevan la pizarra de la portada en la barra de navegación y en los encabezados de tabla, y la tinta índigo en todo lo que se puede accionar (botones primarios, enlaces, foco, casillas marcadas, paginación y la sección activa del menú). El azul de fábrica de Bootstrap ya no aparece: `base_gestion.html` remapea las variables `--bs-primary`, `--bs-link-color` y las de botones, paginación y menús.

**Key Characteristics:**
- Portada oscura en pizarra (`#0f172a` → `#1e293b`, 135°) con la tinta índigo-violeta como único acento.
- Pantallas de trabajo claras sobre Bootstrap 5.3, con la barra y los encabezados de tabla en pizarra.
- El color comunica estado: nota roja bajo 4.0, presente, ausente o justificado, y alertas de éxito o error.
- Tipografía Inter en todo el sitio. Peso 800 solo en la portada; en las pantallas de trabajo la jerarquía la dan el tamaño y el espacio.
- Paleta tomada de las escalas *slate*, *indigo* y *violet* de Tailwind, aunque el proyecto no usa Tailwind.

## Colors

Una pizarra fría y oscura con una sola tinta de marca (índigo que se funde en violeta), más los colores de estado de Bootstrap para los datos.

### Primary
- **Tinta Índigo** (`indigo-ink`): el color de la acción principal. Va al inicio del degradado de los botones primarios de la portada, en el botón "Gestionar" de cada tarjeta y en las sombras de los botones (`rgba(99,102,241,0.3)`). Al pasar el cursor se oscurece a **Índigo Profundo** (`indigo-ink-deep`).
- **Índigo Profundo** (`indigo-ink-deep`): la acción principal en las pantallas de trabajo (botón primario, enlaces, notas aprobadas, foco, casillas, paginación y elemento activo del menú). Se usa en vez de `indigo-ink` porque con texto blanco da 6.3:1, mientras que `indigo-ink` solo llega a 4.47:1. Al pasar el cursor pasa a **Índigo Hover** (`indigo-ink-hover`).

### Secondary
- **Tinta Violeta** (`violet-ink`): el acento de identidad. Se usa en el birrete del logo, en los títulos de sección en mayúsculas ("COMUNIDAD", "SEGUIMIENTO"), en el borde de foco y hover de las tarjetas y botones secundarios, y en el fondo translúcido de los íconos (`rgba(139,92,246,0.12)`). Su versión al pasar el cursor es **Violeta Profundo** (`violet-ink-deep`).

### Tertiary
- **Tiza Azul** (`chalk-blue`) y **Tiza Rosa** (`chalk-pink`): solo existen como extremos del degradado de firma (`chalk-blue → violet-ink → chalk-pink`), que pinta la palabra "Escolar" de la portada y el "404".

### Neutral
- **Pizarra Noche** (`slate-night`): el fondo de la portada y de la 404 (inicio del degradado), y la barra superior translúcida (`rgba(15,23,42,0.8)` con desenfoque de 12px).
- **Pizarra Crepúsculo** (`slate-dusk`): el final del degradado de fondo y la base de las tarjetas, al 50% de opacidad.
- **Nieve** (`snow`): títulos y cifras sobre la pizarra.
- **Plata** (`silver`): el texto de los botones y enlaces secundarios sobre fondo oscuro.
- **Neblina** (`mist`): textos de apoyo sobre la pizarra (descripciones, saludo de sesión).
- **Niebla** (`fog`): lo terciario (el "registros" bajo cada cifra y el pie de página).
- **Papel** (`paper`) y **Tinta** (`ink`): el fondo y el texto de las pantallas de trabajo. La barra de navegación y los encabezados de tabla (`table-dark`) usan Pizarra Noche, con bordes en Pizarra Crepúsculo.

### State (pantallas de trabajo)
- **Rojo de Alerta** (`state-danger`): las notas bajo 4.0, el estado "Ausente", el botón Eliminar y los mensajes de error, como "No se puede eliminar…".
- **Verde Presente** (`state-success`): el estado "Presente" y los mensajes de éxito.
- **Amarillo Justificado** (`state-warning`): el estado "Justificado" y el botón Editar.
- **Celeste Consulta** (`state-info`): el botón Ver detalle.

### Named Rules
**The One Ink Rule.** La única tinta de marca es el par índigo-violeta. El azul de fábrica de Bootstrap (`bootstrap-blue`) está reemplazado en `base_gestion.html` y no debe volver: ningún componente nuevo lo usa como color.

**The Readable Ink Rule.** Sobre papel blanco o con texto blanco encima, la tinta es `indigo-ink-deep` (6.3:1). `indigo-ink` se usa solo en la portada, sobre la pizarra o en degradado.

**The Color Is State Rule.** En las pantallas de trabajo el color significa algo: rojo es nota roja o ausente, verde es presente, amarillo es justificado. Si un color no responde a un estado o a la acción principal, sobra.

**The Signature Gradient Rule.** El degradado azul → violeta → rosa es la firma de la portada y aparece en una sola palabra por pantalla. Nunca se usa en datos, tablas ni formularios.

## Typography

**Display Font:** Inter (Google Fonts, pesos 400–900), con `-apple-system, BlinkMacSystemFont, Segoe UI, Roboto, sans-serif` de respaldo
**Body Font:** Inter, aplicada a Bootstrap mediante `--bs-body-font-family` en `base.html`

**Character:** una sola familia, Inter: neutra y legible, como la letra de imprenta de un formulario oficial. En la portada el peso 800 le da presencia. En el trabajo diario manda la legibilidad de los números.

### Hierarchy
- **Display** (800, 2.8rem, interlineado 1.2): el título de la portada ("Gestión Escolar"). Baja a 2rem en pantallas de 600px o menos.
- **Headline** (500, 1.75rem, `h3` de Bootstrap): el título de cada pantalla de trabajo ("Listado de Calificaciones", "Editar Alumno").
- **Title** (700, 1.15rem): el nombre de cada tarjeta de la portada. Las cifras de las tarjetas usan 800 a 1.6rem.
- **Body** (400, 1rem, interlineado 1.5): las celdas de tabla, los formularios y los detalles. En la portada, la bajada usa 1.1rem con interlineado 1.6 y un ancho máximo de 620px.
- **Eyebrow** (700, 0.85rem, espaciado 0.12em, MAYÚSCULAS, en `violet-ink`): los títulos de grupo de la portada.
- **Label** (600, 0.85–0.95rem): botones y enlaces de acción. En los formularios, las etiquetas usan `form-label` de Bootstrap.

### Named Rules
**The Heavy Weight Rule.** El peso 800 se usa solo en la portada (título, marca y cifras). En las pantallas de trabajo los títulos van con el `h3` de Bootstrap (500): ahí la jerarquía la marcan el tamaño y el espacio, no el grosor.

## Layout

- **Portada:** contenido centrado con un máximo de 1150px y 1.5rem de margen lateral. Las tarjetas van en una grilla `auto-fill` de columnas de al menos 240px, con 1rem de separación. Los grupos se separan con 2.5rem. La barra superior es fija (*sticky*) y se ajusta en varias líneas en pantallas angostas. En pantallas de 600px o menos los botones de la portada se apilan a ancho completo.
- **Pantallas de trabajo:** `container` de Bootstrap con `py-4` y altura mínima de pantalla completa, bajo una barra de navegación que se colapsa en un menú en pantallas `lg` o más chicas. Los formularios van en dos columnas (`col-md-6`) y pasan a una sola columna en celular. Las acciones (Cancelar y Guardar) van alineadas a la derecha. Las tablas usan DataTables con 10 filas por página, búsqueda y orden.
- **Ritmo:** se trabaja con múltiplos de 4px (`xs` 4, `sm` 8, `md` 16, `lg` 24, `xl` 40). Las tarjetas tienen 1.4rem de relleno interior.

## Elevation & Depth

Las dos superficies resuelven la profundidad de forma distinta. **La portada usa capas tonales y translucidez**: tarjetas de pizarra al 50% sobre el degradado de fondo, bordes blancos casi invisibles (`rgba(255,255,255,0.06)`) y una barra superior con desenfoque. La sombra aparece **solo como respuesta** al cursor, en forma de un brillo violeta difuso. **Las pantallas de trabajo son planas**: la profundidad la dan el contraste del encabezado en pizarra de las tablas y el rayado de filas (`table-striped` y `table-hover`), sin sombras.

### Shadow Vocabulary
- **Brillo de Tinta en reposo** (`box-shadow: 0 4px 15px rgba(99,102,241,0.3)`): el botón primario de la portada.
- **Brillo de Tinta activo** (`box-shadow: 0 8px 25px rgba(99,102,241,0.5)`): el botón primario al pasar el cursor, junto con `translateY(-2px)`.
- **Halo de Tarjeta** (`box-shadow: 0 15px 35px -10px rgba(139,92,246,0.35)`): la tarjeta de la portada al pasar el cursor, junto con `translateY(-4px)` y un borde violeta al 40%.

### Named Rules
**The Flat Workbench Rule.** Las pantallas de trabajo no llevan sombras ni elevación al pasar el cursor. Un libro de clases no flota: la jerarquía la dan el encabezado oscuro y las filas.

## Shapes

El redondeo crece con el tamaño y el carácter del elemento. Los **controles** de trabajo (inputs, selects, botones de acción y alertas) usan las esquinas suaves de Bootstrap (`control`, 6px). En la portada, los enlaces de tarjeta usan `link` (10px), el recuadro de cada ícono usa `tile` (14px), las tarjetas usan `card` (18px) y los botones de llamado son píldoras completas (`pill`). Los bordes son siempre de 1–2px y de baja opacidad. No hay recortes ni formas decorativas.

## Components

### Buttons
Sobrios en el trabajo y con presencia en la portada.
- **Shape:** píldora completa en la portada (`pill`) y esquinas suaves de Bootstrap en el CRUD (`control`).
- **Primary (portada):** degradado `indigo-ink → violet-ink` con texto blanco, padding de 10px 22px, peso 600 a 0.95rem y Brillo de Tinta en reposo.
- **Primary (trabajo):** `btn btn-primary` de Bootstrap para "Agregar…" y "Guardar", remapeado a Índigo Profundo (`indigo-ink-deep`), con Índigo Hover al pasar el cursor y `#3730a3` al presionar.
- **Hover / Focus:** en la portada sube 2px y el brillo se intensifica, con transición de 0.3s. En el CRUD se usa el oscurecimiento estándar de Bootstrap, sin desplazamiento.
- **Secondary:** en la portada es transparente con borde de 2px `rgba(148,163,184,0.3)` y texto Plata. Al pasar el cursor el borde se vuelve violeta con fondo violeta al 10%. En el CRUD es `btn-secondary` ("Cancelar" y "Volver al listado").

### Action Buttons (columna "Acciones")
- Tres botones pequeños (`btn-sm`) con un solo ícono de Bootstrap Icons y su `title` para el lector de pantalla: Editar (amarillo, `bi-pencil`), Eliminar (rojo, `bi-trash3`) y Ver detalle (celeste, `bi-eye`), en ese orden. Se definen una sola vez en `escuela/compartido/acciones.html`.

### Cards / Containers (portada)
- **Corner Style:** `card` (18px).
- **Background:** Pizarra Crepúsculo al 50% (`rgba(30,41,59,0.5)`) con borde `rgba(255,255,255,0.06)`.
- **Shadow Strategy:** plana en reposo y con Halo de Tarjeta al pasar el cursor (ver Elevation & Depth).
- **Internal Padding:** 1.4rem.
- **Anatomía:** ícono en un recuadro violeta de 48px (`tile`) arriba a la izquierda, cifra en 800 arriba a la derecha con "registros" en Niebla, título, descripción en Neblina y dos enlaces a lo ancho ("Gestionar" relleno en índigo y "API" con borde).

### Inputs / Fields
- **Style:** `form-control` y `form-select` de Bootstrap, aplicados automáticamente por `FormularioBase`. Fondo Papel, borde gris de 1px y esquinas `control`.
- **Fechas:** `input type="date"` nativo, con el valor en formato `AAAA-MM-DD`.
- **Error:** texto rojo pequeño (`text-danger small`) bajo el campo. Los errores generales del formulario van en una `alert-danger` arriba.
- **Checkbox:** `form-check-input` con su etiqueta a la derecha, alineado con los demás campos.

### Tables (signature)
El libro de clases mismo. Usan `table table-hover` con la clase `tabla-datos`, que activa DataTables con textos en español. Encabezado `table-dark` en Pizarra Noche, primera columna Id, última columna Acciones. Las notas van en negrita: roja bajo 4.0 y en Índigo Profundo desde 4.0. Los números usan cifras tabulares para alinearse en columna. La asistencia se muestra con *badges* (verde Presente, amarillo Justificado, rojo Ausente).

### Navigation
- **Portada:** barra fija y translúcida con la marca (birrete violeta y "Portal Escolar" en 800) y la sesión a la derecha ("Hola, nombre" y el botón de cerrar o iniciar sesión).
- **Pantallas de trabajo:** `navbar` de Bootstrap en Pizarra Noche, con la misma marca que la portada (birrete SVG en violeta claro `#a78bfa` y "Portal Escolar" en 700) y cuatro menús desplegables que siguen los grupos de la portada: Comunidad, Académico, Seguimiento y Sistema. La sección donde está el usuario queda en blanco y subrayada en violeta claro; dentro del menú, la página actual se rellena en Índigo Profundo con `aria-current="page"`. Los menús abiertos usan Pizarra Crepúsculo. En pantallas `lg` o más chicas se colapsa en un menú.

### Alerts
`alert-success` y `alert-danger` que se pueden cerrar, arriba del contenido, para confirmar lo que se guardó o eliminó y para explicar los bloqueos de `PROTECT` ("No se puede eliminar… porque otros registros dependen de él").

## Do's and Don'ts

### Do:
- **Do** usar el índigo-violeta (`indigo-ink`, `violet-ink`) como el único acento de marca en toda pantalla nueva, incluido el color primario de Bootstrap en el CRUD.
- **Do** reservar el rojo, el verde y el amarillo para el estado de los datos (nota roja, ausente, presente, justificado) y para los mensajes de éxito o error.
- **Do** construir las pantallas de trabajo con los componentes de Bootstrap y las plantillas compartidas (`base_gestion.html`, `formulario.html`, `detalle.html`, `acciones.html`), como en el repo del profesor.
- **Do** mantener las tablas planas y escaneables: encabezado en pizarra, Id primero, Acciones al final y nombres completos en vez de IDs.
- **Do** usar Inter en todo el sitio. Se carga una sola vez en `base.html` (Google Fonts, pesos 400–900) y Bootstrap la toma desde `--bs-body-font-family`; no agregues otra familia.

### Don't:
- **Don't** volver a usar `bootstrap-blue` (`#0d6efd`). Para cualquier componente de Bootstrap que se agregue, hay que remapear sus variables de azul a la tinta en `base_gestion.html`.
- **Don't** llevar el degradado de firma, el peso 800, las sombras con brillo ni las animaciones de entrada a listados, formularios o detalles.
- **Don't** usar color para decorar en las pantallas de trabajo. Si no comunica un estado ni la acción principal, va en Tinta o en gris.
- **Don't** agregar el desplazamiento al pasar el cursor (`translateY`) a filas, botones de acción o campos de formulario. Es solo para la portada.
