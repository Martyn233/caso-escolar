from django.urls import path,include
from rest_framework import routers
from escuela import views

enrutador = routers.DefaultRouter()

enrutador.register(r'usuarios', views.UsuarioViewSet)
enrutador.register(r'alumnos', views.AlumnoViewSet)
enrutador.register(r'docentes', views.DocenteViewSet)
enrutador.register(r'periodos', views.PeriodoAcademicoViewSet)
enrutador.register(r'asignaturas', views.AsignaturaViewSet)
enrutador.register(r'cursos', views.CursoViewSet)
enrutador.register(r'clases', views.ClaseViewSet)
enrutador.register(r'matriculas', views.MatriculaViewSet)
enrutador.register(r'calificaciones', views.CalificacionViewSet)
enrutador.register(r'asistencias', views.AsistenciaViewSet)
enrutador.register(r'auditoria', views.RegistroAuditoriaViewSet)

# Rutas del CRUD manual (páginas HTML). Van antes del enrutador para que no se
# confundan con las rutas de la API, que comparten el mismo prefijo.
urlpatterns = [
    path('usuarios/listado_usuarios', views.ListadoUsuarios.as_view(), name='listado_usuarios'),
    path('usuarios/crear_usuario', views.CrearUsuario.as_view(), name='crear_usuario'),
    path('usuarios/<int:pk>/editar_usuario', views.ActualizarUsuario.as_view(), name='editar_usuario'),
    path('usuarios/<int:pk>/detalle_usuario', views.DetalleUsuario.as_view(), name='detalle_usuario'),
    path('usuarios/<int:pk>/eliminar_usuario', views.EliminarUsuario.as_view(), name='eliminar_usuario'),

    path('alumnos/listado_alumnos', views.ListadoAlumnos.as_view(), name='listado_alumnos'),
    path('alumnos/crear_alumno', views.CrearAlumno.as_view(), name='crear_alumno'),
    path('alumnos/<int:pk>/editar_alumno', views.ActualizarAlumno.as_view(), name='editar_alumno'),
    path('alumnos/<int:pk>/detalle_alumno', views.DetalleAlumno.as_view(), name='detalle_alumno'),
    path('alumnos/<int:pk>/eliminar_alumno', views.EliminarAlumno.as_view(), name='eliminar_alumno'),

    path('docentes/listado_docentes', views.ListadoDocentes.as_view(), name='listado_docentes'),
    path('docentes/crear_docente', views.CrearDocente.as_view(), name='crear_docente'),
    path('docentes/<int:pk>/editar_docente', views.ActualizarDocente.as_view(), name='editar_docente'),
    path('docentes/<int:pk>/detalle_docente', views.DetalleDocente.as_view(), name='detalle_docente'),
    path('docentes/<int:pk>/eliminar_docente', views.EliminarDocente.as_view(), name='eliminar_docente'),

    path('periodos/listado_periodos', views.ListadoPeriodos.as_view(), name='listado_periodos'),
    path('periodos/crear_periodo', views.CrearPeriodo.as_view(), name='crear_periodo'),
    path('periodos/<int:pk>/editar_periodo', views.ActualizarPeriodo.as_view(), name='editar_periodo'),
    path('periodos/<int:pk>/detalle_periodo', views.DetallePeriodo.as_view(), name='detalle_periodo'),
    path('periodos/<int:pk>/eliminar_periodo', views.EliminarPeriodo.as_view(), name='eliminar_periodo'),

    path('asignaturas/listado_asignaturas', views.ListadoAsignaturas.as_view(), name='listado_asignaturas'),
    path('asignaturas/crear_asignatura', views.CrearAsignatura.as_view(), name='crear_asignatura'),
    path('asignaturas/<int:pk>/editar_asignatura', views.ActualizarAsignatura.as_view(), name='editar_asignatura'),
    path('asignaturas/<int:pk>/detalle_asignatura', views.DetalleAsignatura.as_view(), name='detalle_asignatura'),
    path('asignaturas/<int:pk>/eliminar_asignatura', views.EliminarAsignatura.as_view(), name='eliminar_asignatura'),

    path('cursos/listado_cursos', views.ListadoCursos.as_view(), name='listado_cursos'),
    path('cursos/crear_curso', views.CrearCurso.as_view(), name='crear_curso'),
    path('cursos/<int:pk>/editar_curso', views.ActualizarCurso.as_view(), name='editar_curso'),
    path('cursos/<int:pk>/detalle_curso', views.DetalleCurso.as_view(), name='detalle_curso'),
    path('cursos/<int:pk>/eliminar_curso', views.EliminarCurso.as_view(), name='eliminar_curso'),

    path('clases/listado_clases', views.ListadoClases.as_view(), name='listado_clases'),
    path('clases/crear_clase', views.CrearClase.as_view(), name='crear_clase'),
    path('clases/<int:pk>/editar_clase', views.ActualizarClase.as_view(), name='editar_clase'),
    path('clases/<int:pk>/detalle_clase', views.DetalleClase.as_view(), name='detalle_clase'),
    path('clases/<int:pk>/eliminar_clase', views.EliminarClase.as_view(), name='eliminar_clase'),

    path('matriculas/listado_matriculas', views.ListadoMatriculas.as_view(), name='listado_matriculas'),
    path('matriculas/crear_matricula', views.CrearMatricula.as_view(), name='crear_matricula'),
    path('matriculas/<int:pk>/editar_matricula', views.ActualizarMatricula.as_view(), name='editar_matricula'),
    path('matriculas/<int:pk>/detalle_matricula', views.DetalleMatricula.as_view(), name='detalle_matricula'),
    path('matriculas/<int:pk>/eliminar_matricula', views.EliminarMatricula.as_view(), name='eliminar_matricula'),

    path('calificaciones/listado_calificaciones', views.ListadoCalificaciones.as_view(), name='listado_calificaciones'),
    path('calificaciones/crear_calificacion', views.CrearCalificacion.as_view(), name='crear_calificacion'),
    path('calificaciones/<int:pk>/editar_calificacion', views.ActualizarCalificacion.as_view(), name='editar_calificacion'),
    path('calificaciones/<int:pk>/detalle_calificacion', views.DetalleCalificacion.as_view(), name='detalle_calificacion'),
    path('calificaciones/<int:pk>/eliminar_calificacion', views.EliminarCalificacion.as_view(), name='eliminar_calificacion'),

    path('asistencias/listado_asistencias', views.ListadoAsistencias.as_view(), name='listado_asistencias'),
    path('asistencias/crear_asistencia', views.CrearAsistencia.as_view(), name='crear_asistencia'),
    path('asistencias/<int:pk>/editar_asistencia', views.ActualizarAsistencia.as_view(), name='editar_asistencia'),
    path('asistencias/<int:pk>/detalle_asistencia', views.DetalleAsistencia.as_view(), name='detalle_asistencia'),
    path('asistencias/<int:pk>/eliminar_asistencia', views.EliminarAsistencia.as_view(), name='eliminar_asistencia'),

    path('auditoria/listado_auditoria', views.ListadoAuditoria.as_view(), name='listado_auditoria'),
    path('auditoria/<int:pk>/detalle_auditoria', views.DetalleAuditoria.as_view(), name='detalle_auditoria'),

    path('grupos/listado_grupos', views.ListadoGrupos.as_view(), name='listado_grupos'),
    path('grupos/crear_grupo', views.CrearGrupo.as_view(), name='crear_grupo'),
    path('grupos/<int:pk>/editar_grupo', views.ActualizarGrupo.as_view(), name='editar_grupo'),
    path('grupos/<int:pk>/detalle_grupo', views.DetalleGrupo.as_view(), name='detalle_grupo'),
    path('grupos/<int:pk>/eliminar_grupo', views.EliminarGrupo.as_view(), name='eliminar_grupo'),

    path('', include(enrutador.urls)),
]
