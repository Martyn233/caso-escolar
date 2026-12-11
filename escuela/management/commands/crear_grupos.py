from django.contrib.auth.models import Group, Permission
from django.core.management.base import BaseCommand

from escuela.models import Usuario

# Tablas del sistema escolar (nombre del modelo en minúsculas)
TODAS = ['usuario', 'alumno', 'docente', 'periodoacademico', 'asignatura', 'curso',
         'clase', 'matricula', 'calificacion', 'asistencia', 'registroauditoria']
ACADEMICO = ['periodoacademico', 'asignatura', 'curso', 'clase']


def ver(*modelos):
    return [f'view_{m}' for m in modelos]


def gestionar(*modelos):
    return [f'{accion}_{m}' for m in modelos for accion in ('view', 'add', 'change', 'delete')]


# Grupo -> (rol de Usuario cuyos usuarios entran al grupo, permisos de la app escuela)
GRUPOS = {
    'Administradores': ('ADMIN', gestionar(*TODAS)),
    'Docentes': ('DOCENTE', ver('alumno', 'docente', 'matricula', *ACADEMICO)
                 + gestionar('calificacion', 'asistencia')),
    'Alumnos': ('ALUMNO', ver(*ACADEMICO, 'calificacion', 'asistencia')),
    'Apoderados': ('APODERADO', ver(*ACADEMICO, 'calificacion', 'asistencia')),
}

# Los administradores además pueden administrar los grupos desde el sistema
PERMISOS_GRUPOS = ['view_group', 'add_group', 'change_group', 'delete_group']


class Command(BaseCommand):
    help = 'Crea los grupos por rol (Administradores, Docentes, Alumnos, Apoderados), ' \
           'les asigna sus permisos y agrega a cada usuario al grupo de su rol.'

    def handle(self, *args, **options):
        for nombre, (rol, codigos) in GRUPOS.items():
            grupo, creado = Group.objects.get_or_create(name=nombre)

            permisos = list(Permission.objects.filter(
                content_type__app_label='escuela', codename__in=codigos))
            if rol == 'ADMIN':
                permisos += Permission.objects.filter(
                    content_type__app_label='auth', codename__in=PERMISOS_GRUPOS)
            grupo.permissions.set(permisos)

            usuarios = Usuario.objects.filter(rol=rol)
            for usuario in usuarios:
                usuario.groups.add(grupo)

            estado = 'creado' if creado else 'actualizado'
            self.stdout.write(self.style.SUCCESS(
                f'Grupo "{nombre}" {estado}: {len(permisos)} permisos, {usuarios.count()} usuarios.'))
