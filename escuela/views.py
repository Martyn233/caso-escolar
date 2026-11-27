from django.shortcuts import render, redirect
from django.urls import reverse
from django.contrib import messages
from django.contrib.messages.views import SuccessMessageMixin
from django.db.models import ProtectedError
from django.views.generic import ListView, CreateView, UpdateView, DetailView, DeleteView
from rest_framework import viewsets, status
from rest_framework.response import Response

from .models import Usuario, Alumno, Docente, PeriodoAcademico, Asignatura, Curso
from .models import Clase, Matricula, Calificacion, Asistencia, RegistroAuditoria

from .serializer import UsuarioSerializer, AlumnoSerializer, DocenteSerializer, PeriodoAcademicoSerializer
from .serializer import AsignaturaSerializer, CursoSerializer, ClaseSerializer, MatriculaSerializer
from .serializer import CalificacionSerializer, AsistenciaSerializer, RegistroAuditoriaSerializer

from . import forms as fo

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

def bienvenida(request):
    grupos = []
    for titulo_grupo, items in SECCIONES:
        tarjetas = []
        for titulo, icono, descripcion, modelo, ruta_api in items:
            tarjetas.append({
                'titulo': titulo,
                'icono': icono,
                'descripcion': descripcion,
                'cantidad': modelo.objects.count(),
                # las rutas del CRUD manual se llaman listado_<ruta>, ej: listado_alumnos
                'url_lista': reverse(f'listado_{ruta_api}'),
                'url_api': f'/escuela/{ruta_api}/',
            })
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

class UsuarioViewSet(BaseViewSet):
    queryset = Usuario.objects.all()
    serializer_class = UsuarioSerializer

class AlumnoViewSet(BaseViewSet):
    queryset = Alumno.objects.all()
    serializer_class = AlumnoSerializer

class DocenteViewSet(BaseViewSet):
    queryset = Docente.objects.all()
    serializer_class = DocenteSerializer

class PeriodoAcademicoViewSet(BaseViewSet):
    queryset = PeriodoAcademico.objects.all()
    serializer_class = PeriodoAcademicoSerializer

class AsignaturaViewSet(BaseViewSet):
    queryset = Asignatura.objects.all()
    serializer_class = AsignaturaSerializer

class CursoViewSet(BaseViewSet):
    queryset = Curso.objects.all()
    serializer_class = CursoSerializer

class ClaseViewSet(BaseViewSet):
    queryset = Clase.objects.all()
    serializer_class = ClaseSerializer

class MatriculaViewSet(BaseViewSet):
    queryset = Matricula.objects.all()
    serializer_class = MatriculaSerializer

class CalificacionViewSet(BaseViewSet):
    queryset = Calificacion.objects.all()
    serializer_class = CalificacionSerializer

class AsistenciaViewSet(BaseViewSet):
    queryset = Asistencia.objects.all()
    serializer_class = AsistenciaSerializer

class RegistroAuditoriaViewSet(BaseViewSet):
    queryset = RegistroAuditoria.objects.all()
    serializer_class = RegistroAuditoriaSerializer

# =========================
# CRUD MANUAL - CLASES BASE
# Las plantillas de formulario, detalle y eliminación son compartidas por todas
# las entidades, así que estas clases les pasan el título y las rutas a usar.
# =========================

class ContextoGestion:
    titulo = ''        # nombre de la entidad en singular, ej: 'Alumno'
    url_listado = ''   # nombre de la ruta del listado, ej: 'listado_alumnos'

    def get_context_data(self, **kwargs):
        contexto = super().get_context_data(**kwargs)
        contexto['titulo'] = self.titulo
        contexto['url_listado'] = self.url_listado
        return contexto

    def get_success_url(self):
        return reverse(self.url_listado)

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

class ListadoUsuarios(ListView):
    model = Usuario
    template_name = 'escuela/usuarios/lista_usuarios.html'

class CrearUsuario(CrearBase):
    model = Usuario
    form_class = fo.FormularioCrearUsuario
    titulo = 'Usuario'
    url_listado = 'listado_usuarios'

class ActualizarUsuario(ActualizarBase):
    model = Usuario
    form_class = fo.FormularioUsuario
    titulo = 'Usuario'
    url_listado = 'listado_usuarios'

class DetalleUsuario(DetalleBase):
    model = Usuario
    titulo = 'Usuario'
    url_listado = 'listado_usuarios'
    url_editar = 'editar_usuario'
    url_eliminar = 'eliminar_usuario'

class EliminarUsuario(EliminarBase):
    model = Usuario
    titulo = 'Usuario'
    url_listado = 'listado_usuarios'

# =========================
# CRUD MANUAL - ALUMNOS
# =========================

class ListadoAlumnos(ListView):
    queryset = Alumno.objects.select_related('usuario')
    template_name = 'escuela/alumnos/lista_alumnos.html'

class CrearAlumno(CrearBase):
    model = Alumno
    form_class = fo.FormularioAlumno
    titulo = 'Alumno'
    url_listado = 'listado_alumnos'

class ActualizarAlumno(ActualizarBase):
    model = Alumno
    form_class = fo.FormularioAlumno
    titulo = 'Alumno'
    url_listado = 'listado_alumnos'

class DetalleAlumno(DetalleBase):
    model = Alumno
    titulo = 'Alumno'
    url_listado = 'listado_alumnos'
    url_editar = 'editar_alumno'
    url_eliminar = 'eliminar_alumno'

class EliminarAlumno(EliminarBase):
    model = Alumno
    titulo = 'Alumno'
    url_listado = 'listado_alumnos'

# =========================
# CRUD MANUAL - DOCENTES
# =========================

class ListadoDocentes(ListView):
    queryset = Docente.objects.select_related('usuario')
    template_name = 'escuela/docentes/lista_docentes.html'

class CrearDocente(CrearBase):
    model = Docente
    form_class = fo.FormularioDocente
    titulo = 'Docente'
    url_listado = 'listado_docentes'

class ActualizarDocente(ActualizarBase):
    model = Docente
    form_class = fo.FormularioDocente
    titulo = 'Docente'
    url_listado = 'listado_docentes'

class DetalleDocente(DetalleBase):
    model = Docente
    titulo = 'Docente'
    url_listado = 'listado_docentes'
    url_editar = 'editar_docente'
    url_eliminar = 'eliminar_docente'

class EliminarDocente(EliminarBase):
    model = Docente
    titulo = 'Docente'
    url_listado = 'listado_docentes'

# =========================
# CRUD MANUAL - PERIODOS ACADÉMICOS
# =========================

class ListadoPeriodos(ListView):
    model = PeriodoAcademico
    template_name = 'escuela/periodos/lista_periodos.html'

class CrearPeriodo(CrearBase):
    model = PeriodoAcademico
    form_class = fo.FormularioPeriodo
    titulo = 'Periodo'
    url_listado = 'listado_periodos'

class ActualizarPeriodo(ActualizarBase):
    model = PeriodoAcademico
    form_class = fo.FormularioPeriodo
    titulo = 'Periodo'
    url_listado = 'listado_periodos'

class DetallePeriodo(DetalleBase):
    model = PeriodoAcademico
    titulo = 'Periodo'
    url_listado = 'listado_periodos'
    url_editar = 'editar_periodo'
    url_eliminar = 'eliminar_periodo'

class EliminarPeriodo(EliminarBase):
    model = PeriodoAcademico
    titulo = 'Periodo'
    url_listado = 'listado_periodos'

# =========================
# CRUD MANUAL - ASIGNATURAS
# =========================

class ListadoAsignaturas(ListView):
    model = Asignatura
    template_name = 'escuela/asignaturas/lista_asignaturas.html'

class CrearAsignatura(CrearBase):
    model = Asignatura
    form_class = fo.FormularioAsignatura
    titulo = 'Asignatura'
    url_listado = 'listado_asignaturas'

class ActualizarAsignatura(ActualizarBase):
    model = Asignatura
    form_class = fo.FormularioAsignatura
    titulo = 'Asignatura'
    url_listado = 'listado_asignaturas'

class DetalleAsignatura(DetalleBase):
    model = Asignatura
    titulo = 'Asignatura'
    url_listado = 'listado_asignaturas'
    url_editar = 'editar_asignatura'
    url_eliminar = 'eliminar_asignatura'

class EliminarAsignatura(EliminarBase):
    model = Asignatura
    titulo = 'Asignatura'
    url_listado = 'listado_asignaturas'

# =========================
# CRUD MANUAL - CURSOS
# =========================

class ListadoCursos(ListView):
    queryset = Curso.objects.select_related('periodo', 'docente_jefe__usuario')
    template_name = 'escuela/cursos/lista_cursos.html'

class CrearCurso(CrearBase):
    model = Curso
    form_class = fo.FormularioCurso
    titulo = 'Curso'
    url_listado = 'listado_cursos'

class ActualizarCurso(ActualizarBase):
    model = Curso
    form_class = fo.FormularioCurso
    titulo = 'Curso'
    url_listado = 'listado_cursos'

class DetalleCurso(DetalleBase):
    model = Curso
    titulo = 'Curso'
    url_listado = 'listado_cursos'
    url_editar = 'editar_curso'
    url_eliminar = 'eliminar_curso'

class EliminarCurso(EliminarBase):
    model = Curso
    titulo = 'Curso'
    url_listado = 'listado_cursos'

# =========================
# CRUD MANUAL - CLASES
# =========================

class ListadoClases(ListView):
    queryset = Clase.objects.select_related('curso__periodo', 'asignatura', 'docente__usuario')
    template_name = 'escuela/clases/lista_clases.html'

class CrearClase(CrearBase):
    model = Clase
    form_class = fo.FormularioClase
    titulo = 'Clase'
    url_listado = 'listado_clases'

class ActualizarClase(ActualizarBase):
    model = Clase
    form_class = fo.FormularioClase
    titulo = 'Clase'
    url_listado = 'listado_clases'

class DetalleClase(DetalleBase):
    model = Clase
    titulo = 'Clase'
    url_listado = 'listado_clases'
    url_editar = 'editar_clase'
    url_eliminar = 'eliminar_clase'

class EliminarClase(EliminarBase):
    model = Clase
    titulo = 'Clase'
    url_listado = 'listado_clases'

# =========================
# CRUD MANUAL - MATRÍCULAS
# =========================

class ListadoMatriculas(ListView):
    queryset = Matricula.objects.select_related('alumno__usuario', 'curso__periodo')
    template_name = 'escuela/matriculas/lista_matriculas.html'

class CrearMatricula(CrearBase):
    model = Matricula
    form_class = fo.FormularioMatricula
    titulo = 'Matrícula'
    url_listado = 'listado_matriculas'

class ActualizarMatricula(ActualizarBase):
    model = Matricula
    form_class = fo.FormularioMatricula
    titulo = 'Matrícula'
    url_listado = 'listado_matriculas'

class DetalleMatricula(DetalleBase):
    model = Matricula
    titulo = 'Matrícula'
    url_listado = 'listado_matriculas'
    url_editar = 'editar_matricula'
    url_eliminar = 'eliminar_matricula'

class EliminarMatricula(EliminarBase):
    model = Matricula
    titulo = 'Matrícula'
    url_listado = 'listado_matriculas'

# =========================
# CRUD MANUAL - CALIFICACIONES
# =========================

class ListadoCalificaciones(ListView):
    queryset = Calificacion.objects.select_related('alumno__usuario', 'clase__asignatura', 'clase__curso')
    template_name = 'escuela/calificaciones/lista_calificaciones.html'

class CrearCalificacion(CrearBase):
    model = Calificacion
    form_class = fo.FormularioCalificacion
    titulo = 'Calificación'
    url_listado = 'listado_calificaciones'

class ActualizarCalificacion(ActualizarBase):
    model = Calificacion
    form_class = fo.FormularioCalificacion
    titulo = 'Calificación'
    url_listado = 'listado_calificaciones'

class DetalleCalificacion(DetalleBase):
    model = Calificacion
    titulo = 'Calificación'
    url_listado = 'listado_calificaciones'
    url_editar = 'editar_calificacion'
    url_eliminar = 'eliminar_calificacion'

class EliminarCalificacion(EliminarBase):
    model = Calificacion
    titulo = 'Calificación'
    url_listado = 'listado_calificaciones'

# =========================
# CRUD MANUAL - ASISTENCIAS
# =========================

class ListadoAsistencias(ListView):
    queryset = Asistencia.objects.select_related('alumno__usuario', 'clase__asignatura', 'clase__curso')
    template_name = 'escuela/asistencias/lista_asistencias.html'

class CrearAsistencia(CrearBase):
    model = Asistencia
    form_class = fo.FormularioAsistencia
    titulo = 'Asistencia'
    url_listado = 'listado_asistencias'

class ActualizarAsistencia(ActualizarBase):
    model = Asistencia
    form_class = fo.FormularioAsistencia
    titulo = 'Asistencia'
    url_listado = 'listado_asistencias'

class DetalleAsistencia(DetalleBase):
    model = Asistencia
    titulo = 'Asistencia'
    url_listado = 'listado_asistencias'
    url_editar = 'editar_asistencia'
    url_eliminar = 'eliminar_asistencia'

class EliminarAsistencia(EliminarBase):
    model = Asistencia
    titulo = 'Asistencia'
    url_listado = 'listado_asistencias'

# =========================
# AUDITORÍA (solo lectura: es la bitácora del sistema)
# =========================

class ListadoAuditoria(ListView):
    queryset = RegistroAuditoria.objects.select_related('usuario_responsable')
    template_name = 'escuela/auditoria/lista_auditoria.html'

class DetalleAuditoria(DetalleBase):
    model = RegistroAuditoria
    titulo = 'Registro de Auditoría'
    url_listado = 'listado_auditoria'
