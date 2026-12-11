from django.shortcuts import render, redirect
from django.urls import reverse
from django.contrib import messages
from django.contrib.messages.views import SuccessMessageMixin
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.contrib.auth.models import Group
from django.db.models import Prefetch, ProtectedError
from django.views.generic import ListView, CreateView, UpdateView, DetailView, DeleteView
from rest_framework import viewsets, status
from rest_framework.response import Response

from .models import Usuario, Alumno, Docente, PeriodoAcademico, Asignatura, Curso
from .models import Clase, Matricula, Calificacion, Asistencia, RegistroAuditoria

from .serializers import UsuarioSerializer, AlumnoSerializer, DocenteSerializer, PeriodoAcademicoSerializer
from .serializers import AsignaturaSerializer, CursoSerializer, ClaseSerializer, MatriculaSerializer
from .serializers import CalificacionSerializer, AsistenciaSerializer, RegistroAuditoriaSerializer

from . import forms as fo
from .documentacion import documentar

# Secciones que se muestran en la página de inicio: (titulo, icono, descripcion, modelo, ruta de la API)
SECCIONES = [
    ('Comunidad', [
        ('Usuarios', '👤', 'Cuentas de acceso y roles', Usuario, 'usuarios'),
        ('Alumnos', '🎒', 'Fichas de estudiantes y apoderados', Alumno, 'alumnos'),
        ('Docentes', '👩‍🏫', 'Profesores y especialidades', Docente, 'docentes'),
    ]),
    ('Organización Académica', [
        ('Periodos', '📅', 'Años y semestres académicos', PeriodoAcademico, 'periodos'),
        ('Asignaturas', '📚', 'Ramos que imparte la escuela', Asignatura, 'asignaturas'),
        ('Cursos', '🏫', 'Cursos y su docente jefe', Curso, 'cursos'),
        ('Clases', '🧑‍🏫', 'Asignatura + curso + docente', Clase, 'clases'),
    ]),
    ('Seguimiento', [
        ('Matrículas', '📝', 'Inscripción de alumnos en cursos', Matricula, 'matriculas'),
        ('Calificaciones', '💯', 'Notas de 1.0 a 7.0', Calificacion, 'calificaciones'),
        ('Asistencia', '✅', 'Presentes, ausentes y justificados', Asistencia, 'asistencias'),
    ]),
    ('Sistema', [
        ('Auditoría', '🔍', 'Registro de cambios realizados', RegistroAuditoria, 'auditoria'),
    ]),
]

@login_required
def bienvenida(request):
    grupos = []
    for titulo_grupo, items in SECCIONES:
        tarjetas = []
        for titulo, icono, descripcion, modelo, ruta_api in items:
            # Solo se muestran las secciones que el usuario tiene permiso de ver
            if not request.user.has_perm(f'escuela.view_{modelo._meta.model_name}'):
                continue
            tarjetas.append({
                'titulo': titulo,
                'icono': icono,
                'descripcion': descripcion,
                'cantidad': modelo.objects.count(),
                # las rutas del CRUD manual se llaman listado_<ruta>, ej: listado_alumnos
                'url_lista': reverse(f'listado_{ruta_api}'),
                'url_api': f'/escuela/{ruta_api}/',
            })
        if tarjetas:
            grupos.append({'titulo': titulo_grupo, 'tarjetas': tarjetas})
    return render(request, 'bienvenida.html', {'grupos': grupos})

# =========================
# VIEWSETS (API)
# =========================

class BaseViewSet(viewsets.ModelViewSet):
    """ViewSet común: si el registro tiene otros que dependen de él (on_delete=PROTECT),
    el DELETE responde 409 Conflict con un mensaje en vez de un error 500."""

    def destroy(self, request, *args, **kwargs):
        try:
            return super().destroy(request, *args, **kwargs)
        except ProtectedError:
            return Response(
                {'detail': 'No se puede eliminar este registro porque otros registros dependen de él.'},
                status=status.HTTP_409_CONFLICT,
            )

@documentar('usuarios', 'usuario', 'Cuentas de acceso con su rol (administrador, docente, alumno o apoderado).')
class UsuarioViewSet(BaseViewSet):
    queryset = Usuario.objects.all()
    serializer_class = UsuarioSerializer

@documentar('alumnos', 'alumno', 'Fichas de estudiantes: fecha de nacimiento, apoderado e información médica.')
class AlumnoViewSet(BaseViewSet):
    queryset = Alumno.objects.all()
    serializer_class = AlumnoSerializer

@documentar('docentes', 'docente', 'Profesores y su especialidad.')
class DocenteViewSet(BaseViewSet):
    queryset = Docente.objects.all()
    serializer_class = DocenteSerializer

@documentar('periodos académicos', 'periodo académico', 'Años y semestres académicos.')
class PeriodoAcademicoViewSet(BaseViewSet):
    queryset = PeriodoAcademico.objects.all()
    serializer_class = PeriodoAcademicoSerializer

@documentar('asignaturas', 'asignatura', 'Ramos que imparte la escuela.')
class AsignaturaViewSet(BaseViewSet):
    queryset = Asignatura.objects.all()
    serializer_class = AsignaturaSerializer

@documentar('cursos', 'curso', 'Cursos de cada periodo y su docente jefe.')
class CursoViewSet(BaseViewSet):
    queryset = Curso.objects.all()
    serializer_class = CursoSerializer

@documentar('clases', 'clase', 'Una asignatura dictada por un docente en un curso.')
class ClaseViewSet(BaseViewSet):
    queryset = Clase.objects.all()
    serializer_class = ClaseSerializer

@documentar('matrículas', 'matrícula', 'Inscripción de un alumno en un curso.')
class MatriculaViewSet(BaseViewSet):
    queryset = Matricula.objects.all()
    serializer_class = MatriculaSerializer

@documentar('calificaciones', 'calificación', 'Notas de 1.0 a 7.0 de cada alumno por clase.')
class CalificacionViewSet(BaseViewSet):
    queryset = Calificacion.objects.all()
    serializer_class = CalificacionSerializer

@documentar('asistencias', 'asistencia', 'Registro de presente, ausente o justificado por clase y fecha.')
class AsistenciaViewSet(BaseViewSet):
    queryset = Asistencia.objects.all()
    serializer_class = AsistenciaSerializer

@documentar('auditoría', 'registro de auditoría', 'Bitácora de los cambios realizados en el sistema.')
class RegistroAuditoriaViewSet(BaseViewSet):
    queryset = RegistroAuditoria.objects.all()
    serializer_class = RegistroAuditoriaSerializer

# =========================
# CRUD MANUAL - CLASES BASE
# Las plantillas de formulario, detalle y eliminación son compartidas por todas
# las entidades, así que estas clases les pasan el título y las rutas a usar.
# =========================

class ContextoGestion(LoginRequiredMixin, PermissionRequiredMixin):
    """Todas las vistas del CRUD exigen iniciar sesión (LoginRequiredMixin) y el permiso
    indicado en permission_required (PermissionRequiredMixin). Sin sesión se redirige al
    login; con sesión pero sin permiso se responde 403."""
    titulo = ''        # nombre de la entidad en singular, ej: 'Alumno'
    url_listado = ''   # nombre de la ruta del listado, ej: 'listado_alumnos'

    def get_context_data(self, **kwargs):
        contexto = super().get_context_data(**kwargs)
        contexto['titulo'] = self.titulo
        contexto['url_listado'] = self.url_listado

        # Para mostrar u ocultar los botones Agregar / Editar / Eliminar según los permisos.
        # Ocultar un botón no protege la URL: eso lo hace permission_required.
        modelo = self.model or self.get_queryset().model
        nombre = f'{modelo._meta.app_label}.%s_{modelo._meta.model_name}'
        usuario = self.request.user
        contexto['puede_agregar'] = usuario.has_perm(nombre % 'add')
        contexto['puede_editar'] = usuario.has_perm(nombre % 'change')
        contexto['puede_eliminar'] = usuario.has_perm(nombre % 'delete')
        return contexto

    def get_success_url(self):
        return reverse(self.url_listado)

class ListadoBase(ContextoGestion, ListView):
    pass

class CrearBase(ContextoGestion, SuccessMessageMixin, CreateView):
    template_name = 'escuela/compartido/formulario.html'

    def get_success_message(self, cleaned_data):
        return f'{self.titulo} "{self.object}" creado correctamente.'

class ActualizarBase(ContextoGestion, SuccessMessageMixin, UpdateView):
    template_name = 'escuela/compartido/formulario.html'

    def get_success_message(self, cleaned_data):
        return f'{self.titulo} "{self.object}" actualizado correctamente.'

class DetalleBase(ContextoGestion, DetailView):
    template_name = 'escuela/compartido/detalle.html'
    url_editar = ''
    url_eliminar = ''
    campos_ocultos = ['password']

    def get_context_data(self, **kwargs):
        contexto = super().get_context_data(**kwargs)
        # Lista de (etiqueta, valor) con todos los campos del registro
        campos = []
        for campo in self.object._meta.fields:
            if campo.name in self.campos_ocultos:
                continue
            if campo.choices:
                valor = getattr(self.object, f'get_{campo.name}_display')()
            else:
                valor = getattr(self.object, campo.name)
            campos.append((campo.verbose_name, valor))
        contexto['campos'] = campos
        contexto['url_editar'] = self.url_editar
        contexto['url_eliminar'] = self.url_eliminar
        return contexto

class EliminarBase(ContextoGestion, DeleteView):
    template_name = 'escuela/compartido/confirmar_eliminar.html'

    def form_valid(self, form):
        nombre = str(self.object)
        try:
            respuesta = super().form_valid(form)
        except ProtectedError:
            # Los modelos usan on_delete=PROTECT: no se borra si otros registros dependen de este
            messages.error(self.request, f'No se puede eliminar "{nombre}" porque otros registros dependen de él.')
            return redirect(self.url_listado)
        messages.success(self.request, f'{self.titulo} "{nombre}" eliminado correctamente.')
        return respuesta

# =========================
# CRUD MANUAL - USUARIOS
# =========================

class ListadoUsuarios(ListadoBase):
    permission_required = 'escuela.view_usuario'
    model = Usuario
    template_name = 'escuela/usuarios/lista_usuarios.html'

class CrearUsuario(CrearBase):
    permission_required = 'escuela.add_usuario'
    model = Usuario
    form_class = fo.FormularioCrearUsuario
    titulo = 'Usuario'
    url_listado = 'listado_usuarios'

class ActualizarUsuario(ActualizarBase):
    permission_required = 'escuela.change_usuario'
    model = Usuario
    form_class = fo.FormularioUsuario
    titulo = 'Usuario'
    url_listado = 'listado_usuarios'

class DetalleUsuario(DetalleBase):
    permission_required = 'escuela.view_usuario'
    model = Usuario
    titulo = 'Usuario'
    url_listado = 'listado_usuarios'
    url_editar = 'editar_usuario'
    url_eliminar = 'eliminar_usuario'

class EliminarUsuario(EliminarBase):
    permission_required = 'escuela.delete_usuario'
    model = Usuario
    titulo = 'Usuario'
    url_listado = 'listado_usuarios'

# =========================
# CRUD MANUAL - ALUMNOS
# =========================

class ListadoAlumnos(ListadoBase):
    permission_required = 'escuela.view_alumno'
    queryset = Alumno.objects.select_related('usuario')
    template_name = 'escuela/alumnos/lista_alumnos.html'

class CrearAlumno(CrearBase):
    permission_required = 'escuela.add_alumno'
    model = Alumno
    form_class = fo.FormularioAlumno
    titulo = 'Alumno'
    url_listado = 'listado_alumnos'

class ActualizarAlumno(ActualizarBase):
    permission_required = 'escuela.change_alumno'
    model = Alumno
    form_class = fo.FormularioAlumno
    titulo = 'Alumno'
    url_listado = 'listado_alumnos'

class DetalleAlumno(DetalleBase):
    permission_required = 'escuela.view_alumno'
    model = Alumno
    titulo = 'Alumno'
    url_listado = 'listado_alumnos'
    url_editar = 'editar_alumno'
    url_eliminar = 'eliminar_alumno'

class EliminarAlumno(EliminarBase):
    permission_required = 'escuela.delete_alumno'
    model = Alumno
    titulo = 'Alumno'
    url_listado = 'listado_alumnos'

# =========================
# CRUD MANUAL - DOCENTES
# =========================

class ListadoDocentes(ListadoBase):
    permission_required = 'escuela.view_docente'
    queryset = Docente.objects.select_related('usuario')
    template_name = 'escuela/docentes/lista_docentes.html'

class CrearDocente(CrearBase):
    permission_required = 'escuela.add_docente'
    model = Docente
    form_class = fo.FormularioDocente
    titulo = 'Docente'
    url_listado = 'listado_docentes'

class ActualizarDocente(ActualizarBase):
    permission_required = 'escuela.change_docente'
    model = Docente
    form_class = fo.FormularioDocente
    titulo = 'Docente'
    url_listado = 'listado_docentes'

class DetalleDocente(DetalleBase):
    permission_required = 'escuela.view_docente'
    model = Docente
    titulo = 'Docente'
    url_listado = 'listado_docentes'
    url_editar = 'editar_docente'
    url_eliminar = 'eliminar_docente'

class EliminarDocente(EliminarBase):
    permission_required = 'escuela.delete_docente'
    model = Docente
    titulo = 'Docente'
    url_listado = 'listado_docentes'

# =========================
# CRUD MANUAL - PERIODOS ACADÉMICOS
# =========================

class ListadoPeriodos(ListadoBase):
    permission_required = 'escuela.view_periodoacademico'
    model = PeriodoAcademico
    template_name = 'escuela/periodos/lista_periodos.html'

class CrearPeriodo(CrearBase):
    permission_required = 'escuela.add_periodoacademico'
    model = PeriodoAcademico
    form_class = fo.FormularioPeriodo
    titulo = 'Periodo'
    url_listado = 'listado_periodos'

class ActualizarPeriodo(ActualizarBase):
    permission_required = 'escuela.change_periodoacademico'
    model = PeriodoAcademico
    form_class = fo.FormularioPeriodo
    titulo = 'Periodo'
    url_listado = 'listado_periodos'

class DetallePeriodo(DetalleBase):
    permission_required = 'escuela.view_periodoacademico'
    model = PeriodoAcademico
    titulo = 'Periodo'
    url_listado = 'listado_periodos'
    url_editar = 'editar_periodo'
    url_eliminar = 'eliminar_periodo'

class EliminarPeriodo(EliminarBase):
    permission_required = 'escuela.delete_periodoacademico'
    model = PeriodoAcademico
    titulo = 'Periodo'
    url_listado = 'listado_periodos'

# =========================
# CRUD MANUAL - ASIGNATURAS
# =========================

class ListadoAsignaturas(ListadoBase):
    permission_required = 'escuela.view_asignatura'
    model = Asignatura
    template_name = 'escuela/asignaturas/lista_asignaturas.html'

class CrearAsignatura(CrearBase):
    permission_required = 'escuela.add_asignatura'
    model = Asignatura
    form_class = fo.FormularioAsignatura
    titulo = 'Asignatura'
    url_listado = 'listado_asignaturas'

class ActualizarAsignatura(ActualizarBase):
    permission_required = 'escuela.change_asignatura'
    model = Asignatura
    form_class = fo.FormularioAsignatura
    titulo = 'Asignatura'
    url_listado = 'listado_asignaturas'

class DetalleAsignatura(DetalleBase):
    permission_required = 'escuela.view_asignatura'
    model = Asignatura
    titulo = 'Asignatura'
    url_listado = 'listado_asignaturas'
    url_editar = 'editar_asignatura'
    url_eliminar = 'eliminar_asignatura'

class EliminarAsignatura(EliminarBase):
    permission_required = 'escuela.delete_asignatura'
    model = Asignatura
    titulo = 'Asignatura'
    url_listado = 'listado_asignaturas'

# =========================
# CRUD MANUAL - CURSOS
# =========================

class ListadoCursos(ListadoBase):
    permission_required = 'escuela.view_curso'
    queryset = Curso.objects.select_related('periodo', 'docente_jefe__usuario')
    template_name = 'escuela/cursos/lista_cursos.html'

class CrearCurso(CrearBase):
    permission_required = 'escuela.add_curso'
    model = Curso
    form_class = fo.FormularioCurso
    titulo = 'Curso'
    url_listado = 'listado_cursos'

class ActualizarCurso(ActualizarBase):
    permission_required = 'escuela.change_curso'
    model = Curso
    form_class = fo.FormularioCurso
    titulo = 'Curso'
    url_listado = 'listado_cursos'

class DetalleCurso(DetalleBase):
    permission_required = 'escuela.view_curso'
    model = Curso
    titulo = 'Curso'
    url_listado = 'listado_cursos'
    url_editar = 'editar_curso'
    url_eliminar = 'eliminar_curso'

class EliminarCurso(EliminarBase):
    permission_required = 'escuela.delete_curso'
    model = Curso
    titulo = 'Curso'
    url_listado = 'listado_cursos'

# =========================
# CRUD MANUAL - CLASES
# =========================

class ListadoClases(ListadoBase):
    permission_required = 'escuela.view_clase'
    queryset = Clase.objects.select_related('curso__periodo', 'asignatura', 'docente__usuario')
    template_name = 'escuela/clases/lista_clases.html'

class CrearClase(CrearBase):
    permission_required = 'escuela.add_clase'
    model = Clase
    form_class = fo.FormularioClase
    titulo = 'Clase'
    url_listado = 'listado_clases'

class ActualizarClase(ActualizarBase):
    permission_required = 'escuela.change_clase'
    model = Clase
    form_class = fo.FormularioClase
    titulo = 'Clase'
    url_listado = 'listado_clases'

class DetalleClase(DetalleBase):
    permission_required = 'escuela.view_clase'
    model = Clase
    titulo = 'Clase'
    url_listado = 'listado_clases'
    url_editar = 'editar_clase'
    url_eliminar = 'eliminar_clase'

class EliminarClase(EliminarBase):
    permission_required = 'escuela.delete_clase'
    model = Clase
    titulo = 'Clase'
    url_listado = 'listado_clases'

# =========================
# CRUD MANUAL - MATRÍCULAS
# =========================

class ListadoMatriculas(ListadoBase):
    permission_required = 'escuela.view_matricula'
    queryset = Matricula.objects.select_related('alumno__usuario', 'curso__periodo')
    template_name = 'escuela/matriculas/lista_matriculas.html'

class CrearMatricula(CrearBase):
    permission_required = 'escuela.add_matricula'
    model = Matricula
    form_class = fo.FormularioMatricula
    titulo = 'Matrícula'
    url_listado = 'listado_matriculas'

class ActualizarMatricula(ActualizarBase):
    permission_required = 'escuela.change_matricula'
    model = Matricula
    form_class = fo.FormularioMatricula
    titulo = 'Matrícula'
    url_listado = 'listado_matriculas'

class DetalleMatricula(DetalleBase):
    permission_required = 'escuela.view_matricula'
    model = Matricula
    titulo = 'Matrícula'
    url_listado = 'listado_matriculas'
    url_editar = 'editar_matricula'
    url_eliminar = 'eliminar_matricula'

class EliminarMatricula(EliminarBase):
    permission_required = 'escuela.delete_matricula'
    model = Matricula
    titulo = 'Matrícula'
    url_listado = 'listado_matriculas'

# =========================
# CRUD MANUAL - CALIFICACIONES
# =========================

class ListadoCalificaciones(ListadoBase):
    permission_required = 'escuela.view_calificacion'
    queryset = Calificacion.objects.select_related('alumno__usuario', 'clase__asignatura', 'clase__curso')
    template_name = 'escuela/calificaciones/lista_calificaciones.html'

class CrearCalificacion(CrearBase):
    permission_required = 'escuela.add_calificacion'
    model = Calificacion
    form_class = fo.FormularioCalificacion
    titulo = 'Calificación'
    url_listado = 'listado_calificaciones'

class ActualizarCalificacion(ActualizarBase):
    permission_required = 'escuela.change_calificacion'
    model = Calificacion
    form_class = fo.FormularioCalificacion
    titulo = 'Calificación'
    url_listado = 'listado_calificaciones'

class DetalleCalificacion(DetalleBase):
    permission_required = 'escuela.view_calificacion'
    model = Calificacion
    titulo = 'Calificación'
    url_listado = 'listado_calificaciones'
    url_editar = 'editar_calificacion'
    url_eliminar = 'eliminar_calificacion'

class EliminarCalificacion(EliminarBase):
    permission_required = 'escuela.delete_calificacion'
    model = Calificacion
    titulo = 'Calificación'
    url_listado = 'listado_calificaciones'

# =========================
# CRUD MANUAL - ASISTENCIAS
# =========================

class ListadoAsistencias(ListadoBase):
    permission_required = 'escuela.view_asistencia'
    queryset = Asistencia.objects.select_related('alumno__usuario', 'clase__asignatura', 'clase__curso')
    template_name = 'escuela/asistencias/lista_asistencias.html'

class CrearAsistencia(CrearBase):
    permission_required = 'escuela.add_asistencia'
    model = Asistencia
    form_class = fo.FormularioAsistencia
    titulo = 'Asistencia'
    url_listado = 'listado_asistencias'

class ActualizarAsistencia(ActualizarBase):
    permission_required = 'escuela.change_asistencia'
    model = Asistencia
    form_class = fo.FormularioAsistencia
    titulo = 'Asistencia'
    url_listado = 'listado_asistencias'

class DetalleAsistencia(DetalleBase):
    permission_required = 'escuela.view_asistencia'
    model = Asistencia
    titulo = 'Asistencia'
    url_listado = 'listado_asistencias'
    url_editar = 'editar_asistencia'
    url_eliminar = 'eliminar_asistencia'

class EliminarAsistencia(EliminarBase):
    permission_required = 'escuela.delete_asistencia'
    model = Asistencia
    titulo = 'Asistencia'
    url_listado = 'listado_asistencias'

# =========================
# AUDITORÍA (solo lectura: es la bitácora del sistema)
# =========================

class ListadoAuditoria(ListadoBase):
    permission_required = 'escuela.view_registroauditoria'
    queryset = RegistroAuditoria.objects.select_related('usuario_responsable')
    template_name = 'escuela/auditoria/lista_auditoria.html'

class DetalleAuditoria(DetalleBase):
    permission_required = 'escuela.view_registroauditoria'
    model = RegistroAuditoria
    titulo = 'Registro de Auditoría'
    url_listado = 'listado_auditoria'

# =========================
# GRUPOS Y PERMISOS
# Un grupo reúne permisos y usuarios: el usuario hereda los permisos de sus grupos.
# Group es un modelo de Django (app "auth"), por eso sus permisos son auth.*_group
# =========================

class ListadoGrupos(ListadoBase):
    permission_required = 'auth.view_group'
    queryset = Group.objects.prefetch_related('permissions', 'user_set').order_by('name')
    template_name = 'escuela/grupos/lista_grupos.html'

class CrearGrupo(CrearBase):
    permission_required = 'auth.add_group'
    model = Group
    form_class = fo.FormularioGrupo
    template_name = 'escuela/grupos/formulario_grupo.html'
    titulo = 'Grupo'
    url_listado = 'listado_grupos'

class ActualizarGrupo(ActualizarBase):
    permission_required = 'auth.change_group'
    model = Group
    form_class = fo.FormularioGrupo
    template_name = 'escuela/grupos/formulario_grupo.html'
    titulo = 'Grupo'
    url_listado = 'listado_grupos'

class DetalleGrupo(ContextoGestion, DetailView):
    permission_required = 'auth.view_group'
    model = Group
    template_name = 'escuela/grupos/detalle_grupo.html'
    titulo = 'Grupo'
    url_listado = 'listado_grupos'
    queryset = Group.objects.prefetch_related(
        'permissions__content_type',
        Prefetch('user_set', queryset=Usuario.objects.order_by('last_name', 'first_name')),
    )

class EliminarGrupo(EliminarBase):
    permission_required = 'auth.delete_group'
    model = Group
    titulo = 'Grupo'
    url_listado = 'listado_grupos'
