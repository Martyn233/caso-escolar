from django import forms
from django.contrib.auth.models import Group, Permission
from django.db.models import Q
from . import models as mo

str_opcion = '-- Selecciona una opción --'

def campo_fecha():
    # El input type="date" del navegador necesita la fecha en formato año-mes-día
    return forms.DateInput(format='%Y-%m-%d', attrs={'type': 'date'})

def campo_texto_largo(placeholder):
    return forms.Textarea(attrs={'rows': 3, 'placeholder': placeholder})

class FormularioBase(forms.ModelForm):
    """Agrega las clases de Bootstrap a todos los campos, así no hay que repetirlas en cada widget."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for campo in self.fields.values():
            widget = campo.widget
            if isinstance(widget, forms.CheckboxInput):
                widget.attrs['class'] = 'form-check-input'
            elif isinstance(widget, forms.Select):
                widget.attrs['class'] = 'form-select'
            else:
                widget.attrs['class'] = 'form-control'

            # Las listas de llaves foráneas muestran este texto en vez de "---------"
            if getattr(campo, 'empty_label', None) is not None:
                campo.empty_label = str_opcion

class FormularioUsuario(FormularioBase):
    class Meta:
        model = mo.Usuario
        fields = [
            'username',
            'first_name',
            'last_name',
            'email',
            'rut',
            'telefono',
            'rol',
            'is_active'
        ]
        labels = {
            'username': 'Nombre de usuario',
            'first_name': 'Nombres',
            'last_name': 'Apellidos',
            'email': 'Correo electrónico',
            'is_active': 'Usuario activo'
        }

class FormularioCrearUsuario(FormularioUsuario):
    """Al crear un usuario también se pide la contraseña, que se guarda encriptada."""
    password = forms.CharField(label='Contraseña', widget=forms.PasswordInput)

    def save(self, commit=True):
        usuario = super().save(commit=False)
        usuario.set_password(self.cleaned_data['password'])
        if commit:
            usuario.save()
        return usuario

class FormularioAlumno(FormularioBase):
    class Meta:
        model = mo.Alumno
        fields = [
            'usuario',
            'fecha_nacimiento',
            'apoderado',
            'info_medica'
        ]
        widgets = {
            'fecha_nacimiento': campo_fecha(),
            'info_medica': campo_texto_largo('Alergias, enfermedades, medicamentos...')
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Solo se pueden asociar usuarios con rol de alumno
        self.fields['usuario'].queryset = mo.Usuario.objects.filter(rol='ALUMNO')

class FormularioDocente(FormularioBase):
    class Meta:
        model = mo.Docente
        fields = [
            'usuario',
            'especialidad',
            'fecha_contratacion'
        ]
        widgets = {
            'fecha_contratacion': campo_fecha()
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Solo se pueden asociar usuarios con rol de docente
        self.fields['usuario'].queryset = mo.Usuario.objects.filter(rol='DOCENTE')

class FormularioPeriodo(FormularioBase):
    class Meta:
        model = mo.PeriodoAcademico
        fields = [
            'anio',
            'semestre',
            'activo'
        ]

    def clean_semestre(self):
        semestre = self.cleaned_data['semestre']
        if semestre not in (1, 2):
            raise forms.ValidationError('El semestre debe ser 1 o 2.')
        return semestre

class FormularioAsignatura(FormularioBase):
    class Meta:
        model = mo.Asignatura
        fields = [
            'codigo',
            'nombre',
            'descripcion'
        ]
        widgets = {
            'descripcion': campo_texto_largo('Descripción de la asignatura...')
        }

class FormularioCurso(FormularioBase):
    class Meta:
        model = mo.Curso
        fields = [
            'nombre',
            'periodo',
            'docente_jefe'
        ]
        labels = {
            'periodo': 'Periodo académico',
            'docente_jefe': 'Docente jefe'
        }

class FormularioClase(FormularioBase):
    class Meta:
        model = mo.Clase
        fields = [
            'curso',
            'asignatura',
            'docente'
        ]

class FormularioMatricula(FormularioBase):
    class Meta:
        model = mo.Matricula
        fields = [
            'alumno',
            'curso',
            'estado',
            'fecha_inscripcion'
        ]
        widgets = {
            'fecha_inscripcion': campo_fecha()
        }

class FormularioCalificacion(FormularioBase):
    class Meta:
        model = mo.Calificacion
        fields = [
            'alumno',
            'clase',
            'nota',
            'ponderacion',
            'observacion'
        ]
        widgets = {
            'nota': forms.NumberInput(attrs={'step': '0.1', 'min': '1', 'max': '7'}),
            'observacion': campo_texto_largo('Observación...')
        }

    def clean_nota(self):
        nota = self.cleaned_data['nota']
        if not 1 <= nota <= 7:
            raise forms.ValidationError('La nota debe estar entre 1.0 y 7.0.')
        return nota

class FormularioAsistencia(FormularioBase):
    class Meta:
        model = mo.Asistencia
        fields = [
            'alumno',
            'clase',
            'fecha',
            'presente',
            'justificado'
        ]
        widgets = {
            'fecha': campo_fecha()
        }


ACCIONES_PERMISO = {'view': 'Ver', 'add': 'Agregar', 'change': 'Modificar', 'delete': 'Eliminar'}

def nombre_permiso(permiso):
    """Django guarda los permisos en inglés ("Can add alumno"); aquí se muestran como "Alumno · Agregar"."""
    accion = permiso.codename.split('_')[0]
    modelo = permiso.content_type.model_class()
    tabla = modelo._meta.verbose_name if modelo else permiso.content_type.model
    return f'{str(tabla).capitalize()} · {ACCIONES_PERMISO.get(accion, permiso.name)}'


class FormularioGrupo(forms.ModelForm):
    """Grupo con sus permisos y sus usuarios.
    "usuarios" no es un campo de Group (la relación es inversa: user_set),
    por eso se declara aparte y se guarda en save()."""

    permissions = forms.ModelMultipleChoiceField(
        label='Permisos',
        queryset=Permission.objects.none(),
        widget=forms.CheckboxSelectMultiple,
        required=False,
    )
    usuarios = forms.ModelMultipleChoiceField(
        label='Usuarios',
        queryset=mo.Usuario.objects.order_by('rol', 'last_name', 'first_name'),
        widget=forms.CheckboxSelectMultiple,
        required=False,
    )

    class Meta:
        model = Group
        fields = ['name', 'permissions']
        labels = {'name': 'Nombre del grupo'}
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ej: Docentes'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Solo los permisos del sistema escolar y de los grupos (no los internos de Django)
        self.fields['permissions'].queryset = Permission.objects.filter(
            Q(content_type__app_label='escuela') | Q(content_type__model='group')
        ).select_related('content_type').order_by('content_type__model', 'codename')
        self.fields['permissions'].label_from_instance = nombre_permiso
        if self.instance.pk:
            self.fields['usuarios'].initial = self.instance.user_set.all()

    def save(self, commit=True):
        grupo = super().save(commit=commit)
        if commit:
            grupo.user_set.set(self.cleaned_data['usuarios'])
        return grupo
