# Portal Escolar: Backend de Gestión Escolar

Sistema de gestión escolar hecho con **Django 6.1** y **Django REST Framework** sobre **MySQL**. Permite administrar usuarios, alumnos, docentes, periodos, asignaturas, cursos, clases, matrículas, calificaciones y asistencia. Funciona de dos formas:

- **API REST** (ViewSets de DRF): `GET`, `POST`, `PUT`, `PATCH` y `DELETE` sobre cada entidad.
- **CRUD con páginas HTML** (vistas basadas en clases: ListView, CreateView, UpdateView, DetailView y DeleteView), con Bootstrap y DataTables.

## Requisitos

- Python 3.12 o superior
- MySQL (por ejemplo, WampServer)

## Instalación

1. **Base de datos.** Ejecuta como `root`, en este orden, los scripts de la carpeta `sql/`:

   | Script | Qué hace |
   |---|---|
   | `sql/01_crear_base_datos.sql` | Crea la base de datos `caso_escolar` (utf8mb4) |
   | `sql/02_crear_usuario.sql` | Crea el usuario de la aplicación |
   | `sql/03_asignar_permisos.sql` | Le da permisos sobre `caso_escolar` |

   En `02_crear_usuario.sql`, reemplaza `CAMBIAR_POR_DB_PASSWORD` por la contraseña que vas a poner en `DB_PASSWORD`.

2. **Archivo `.env`** en la raíz del proyecto (junto a `manage.py`). Copia `.env.example` como `.env` y completa los valores. Las credenciales se leen desde aquí con `python-decouple`; no están escritas en `settings.py`. El `.env` **no se sube al repositorio** (está en `.gitignore`) y se entrega aparte.

   | Variable | Descripción |
   |---|---|
   | `DB_NAME` | Nombre de la base de datos |
   | `DB_USER` | Usuario de la aplicación (el del script 02) |
   | `DB_PASSWORD` | Contraseña de ese usuario |
   | `DB_HOST` | Servidor de MySQL (`localhost`) |
   | `DB_PORT` | Puerto de MySQL (`3306`) |
   | `SECRET_KEY` | Clave secreta de Django |
   | `DEBUG` | `True` o `False` |

3. **Entorno virtual y dependencias:**

   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ```

4. **Tablas y datos de prueba:**

   ```powershell
   python manage.py migrate
   python manage.py loaddata 01_usuarios 02_docentes 03_alumnos 04_periodos 05_asignaturas 06_cursos 07_clases 08_matriculas 09_calificaciones 10_asistencias 11_auditoria
   python manage.py createsuperuser
   ```

5. **Ejecutar.** Con `DEBUG=False`, `--insecure` hace que Django sirva los archivos estáticos:

   ```powershell
   python manage.py runserver --insecure
   ```

   Abre http://127.0.0.1:8000/

## Endpoints de la API REST

Raíz de la API: http://127.0.0.1:8000/escuela/

| Recurso | Listar y crear (`GET`, `POST`) | Ver, editar y borrar (`GET`, `PUT`, `PATCH`, `DELETE`) |
|---|---|---|
| Usuarios | `/escuela/usuarios/` | `/escuela/usuarios/<id>/` |
| Alumnos | `/escuela/alumnos/` | `/escuela/alumnos/<id>/` |
| Docentes | `/escuela/docentes/` | `/escuela/docentes/<id>/` |
| Periodos | `/escuela/periodos/` | `/escuela/periodos/<id>/` |
| Asignaturas | `/escuela/asignaturas/` | `/escuela/asignaturas/<id>/` |
| Cursos | `/escuela/cursos/` | `/escuela/cursos/<id>/` |
| Clases | `/escuela/clases/` | `/escuela/clases/<id>/` |
| Matrículas | `/escuela/matriculas/` | `/escuela/matriculas/<id>/` |
| Calificaciones | `/escuela/calificaciones/` | `/escuela/calificaciones/<id>/` |
| Asistencias | `/escuela/asistencias/` | `/escuela/asistencias/<id>/` |
| Auditoría | `/escuela/auditoria/` | `/escuela/auditoria/<id>/` |

Respuestas: `GET` → 200, `POST` → 201, `PUT`/`PATCH` → 200, `DELETE` → 204. Si un registro tiene otros que dependen de él (por ejemplo, un curso con clases), el `DELETE` responde **409** y no lo borra.

## CRUD con páginas HTML

Desde la portada, botón **Gestionar** de cada tarjeta, o por ejemplo:

- Listado: `/escuela/alumnos/listado_alumnos`
- Crear: `/escuela/alumnos/crear_alumno`
- Editar, detalle y eliminar: `/escuela/alumnos/<id>/editar_alumno`, `/detalle_alumno` y `/eliminar_alumno`

Panel de administración: `/admin/`. Las cuentas de prueba están en `CUENTAS_DEMO.md`.
