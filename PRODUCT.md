# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Users

Todos los roles de un colegio entran al mismo sistema y cada uno trabaja con lo suyo:

- **Administrador** (secretaría / inspectoría): registra usuarios, alumnos, docentes, periodos, cursos, clases y matrículas; mantiene el sistema al día.
- **Docente**: registra calificaciones y asistencia de las clases que imparte.
- **Alumno** y **Apoderado**: consultan notas y asistencia.

El profesor del curso (IEI) también evalúa el proyecto, así que el código debe poder leerse y explicarse siguiendo lo visto en clases.

## Product Purpose

Gestionar la vida académica de un colegio chileno desde un solo lugar: comunidad (usuarios, alumnos, docentes), organización académica (periodos, asignaturas, cursos, clases) y seguimiento (matrículas, calificaciones, asistencia), con una bitácora de auditoría. Funciona tanto como páginas web (CRUD manual) como por API REST.

Hoy es un trabajo de evaluación del curso, pero el objetivo es que quede usable como producto real. El éxito es que cada rol pueda completar sus tareas sin ayuda y que el proyecto cumpla la pauta del curso.

## Operating Context

- Contexto chileno: RUT como identificador, notas en escala de 1.0 a 7.0 (rojo bajo 4.0), periodos por año y semestre, cursos tipo "7° Básico A". Idioma y formatos `es-CL`, zona horaria `America/Santiago`.
- Se usa en computadores del colegio (el trabajo administrativo y docente es de escritorio). Los alumnos y apoderados probablemente consulten desde el celular.
- Durante el desarrollo corre en local con WampServer (MySQL) y `python manage.py runserver --insecure`.

## Capabilities and Constraints

- Stack: Django 6.1 + Django REST Framework, MySQL, plantillas de Django, Bootstrap 5.3 (`static/css/bootstrap.css`), DataTables, jQuery y Bootstrap Icons.
- **Se sigue la estructura y el estilo del repo del profesor (`baileytorch/IEI_N4_C3`)**: vistas basadas en clases (ListView, CreateView, UpdateView, DetailView, DeleteView), ModelForms en `forms.py`, rutas `entidad/listado_entidades`, `entidad/<pk>/editar_entidad`, Bootstrap + DataTables. Esto es obligatorio para la evaluación.
- Los modelos usan `on_delete=PROTECT`: no se puede borrar un registro del que dependen otros.
- La auditoría es de solo lectura.
- Decisiones abiertas: todavía no hay inicio de sesión por rol ni permisos (`DEFAULT_PERMISSION_CLASSES` no está configurado), así que hoy cualquiera puede ver y editar todo. La vista propia de alumnos y apoderados (consultar solo sus notas y asistencia) aún no existe.

## Brand Commitments

- Nombre: **Portal Escolar**, con el ícono de birrete 🎓.
- Textos de la interfaz en español de Chile.

## Evidence on Hand

- Datos de prueba en `escuela/fixtures/01_usuarios.json` … `11_auditoria.json` (370 registros). Los nombres son de broma (memes), así que sirven para la demo pero no como datos de un colegio real.
- No hay logos, testimonios, colegios clientes ni cifras reales. No se deben inventar.

## Product Principles

1. **Cada rol, su tarea**: la interfaz debe llevar a cada persona directo a lo que vino a hacer (matricular, poner notas, pasar asistencia, consultar).
2. **Fiel a lo visto en clases**: cualquier cambio debe poder explicarse con los patrones del curso. La claridad del código vale más que lo ingenioso.
3. **Datos académicos confiables**: validar en el formulario (notas de 1.0 a 7.0, semestre 1 o 2, registros únicos) y nunca perder registros en silencio. Por eso existe PROTECT y la auditoría.
4. **Hecho para Chile**: RUT, escala de notas, formatos de fecha y vocabulario escolar local.
