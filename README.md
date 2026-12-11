# Portal Escolar: Backend de Gestión Escolar

Sistema de gestión escolar hecho con **Django 6.1** y **Django REST Framework** sobre **MySQL**. Permite administrar usuarios, alumnos, docentes, periodos, asignaturas, cursos, clases, matrículas, calificaciones y asistencia. Funciona de dos formas:

- **API REST** (ViewSets de DRF): `GET`, `POST`, `PUT`, `PATCH` y `DELETE` sobre cada entidad.
- **CRUD con páginas HTML** (vistas basadas en clases: ListView, CreateView, UpdateView, DetailView y DeleteView), con Bootstrap y DataTables.

Todo exige **iniciar sesión**, y cada acción (ver, agregar, modificar, eliminar) depende de los **permisos del grupo** del usuario. La API está documentada con **Swagger** y **ReDoc**.

## Requisitos

- Python 3.12 o superior
- MySQL (por ejemplo, WampServer)

## Instalación

1. **Base de datos.** Ejecuta como `root`, en este orden, los scripts de la carpeta `scripts_sql/`:

   | Script | Qué hace |
   |---|---|
   | `scripts_sql/01_crear_base_datos.sql` | Crea la base de datos `caso_escolar` (utf8mb4) |
   | `scripts_sql/02_crear_usuario.sql` | Crea el usuario de la aplicación |
   | `scripts_sql/03_asignar_permisos.sql` | Le da permisos sobre `caso_escolar` |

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
   python manage.py crear_grupos
   python manage.py createsuperuser
   ```

   `crear_grupos` crea un grupo por rol, le asigna sus permisos y agrega a cada usuario al grupo de su rol. Se puede volver a ejecutar sin problema (por ejemplo, después de crear usuarios nuevos).

5. **Ejecutar.** Con `DEBUG=False`, `--insecure` hace que Django sirva los archivos estáticos:

   ```powershell
   python manage.py runserver --insecure
   ```

   Abre http://127.0.0.1:8000/ (te pedirá iniciar sesión).

## Inicio de sesión, grupos y permisos

- Login: `/login/` · Cerrar sesión: botón **Cerrar sesión** de la barra (se envía por `POST`).
- Sin sesión, cualquier página redirige al login. Con sesión pero sin el permiso necesario, se muestra la página **403**.
- Las vistas usan `LoginRequiredMixin` y `PermissionRequiredMixin` con el permiso de cada acción, por ejemplo `escuela.view_alumno`, `escuela.add_calificacion`. Los botones Agregar, Editar y Eliminar solo aparecen si el usuario tiene ese permiso.
- La sesión dura 1 hora y expira al cerrar el navegador.

| Grupo | Puede |
|---|---|
| Administradores | Ver, agregar, modificar y eliminar todo, y administrar los grupos |
| Docentes | Ver alumnos, docentes, matrículas, periodos, asignaturas, cursos y clases; gestionar calificaciones y asistencia |
| Alumnos | Ver periodos, asignaturas, cursos, clases, calificaciones y asistencia |
| Apoderados | Lo mismo que Alumnos |

Los grupos se administran en **Sistema → Grupos y permisos** (`/escuela/grupos/listado_grupos`): nombre, permisos y usuarios de cada grupo. Un superusuario tiene todos los permisos sin estar en un grupo.

## Endpoints de la API REST

Raíz de la API: http://127.0.0.1:8000/escuela/

Documentación: http://127.0.0.1:8000/swagger/ (permite probar los endpoints) y http://127.0.0.1:8000/redoc/ (solo lectura).

La API exige iniciar sesión (sesión del navegador o usuario y contraseña con *Basic Auth*) y aplica los mismos permisos que las páginas: `GET` necesita `view`, `POST` necesita `add`, `PUT`/`PATCH` necesitan `change` y `DELETE` necesita `delete`. Sin sesión o sin permiso responde **403**.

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

Grupos: `/escuela/grupos/listado_grupos`.

Panel de administración: `/admin/` (solo cuentas con `is_staff`). Las cuentas de prueba están en `CUENTAS_DEMO.md`.

## Estructura del proyecto

```
caso-escolar/
├── drf/                      # Configuración de Django (settings.py, urls.py)
├── escuela/                  # Aplicación
│   ├── fixtures/             # Datos de prueba, un archivo por entidad
│   ├── management/commands/  # Comando crear_grupos
│   ├── migrations/
│   ├── templates/            # Plantillas HTML (login en registration/, 403 y 404)
│   ├── documentacion.py      # Textos y respuestas de Swagger / ReDoc
│   ├── forms.py
│   ├── models.py
│   ├── permisos.py           # Permisos de la API según el grupo del usuario
│   ├── serializers.py
│   ├── urls.py
│   └── views.py              # ViewSets de la API y vistas del CRUD
├── scripts_sql/              # Creación de la base, del usuario y de sus permisos
├── static/                   # Bootstrap, DataTables y jQuery
├── .env.example              # Variables de entorno de ejemplo (el .env real no se sube)
├── requirements.txt
└── README.md
```
