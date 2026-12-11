from rest_framework.permissions import DjangoModelPermissions


class PermisosDelModelo(DjangoModelPermissions):
    """Permisos de la API según los grupos del usuario.

    DjangoModelPermissions ya exige iniciar sesión y revisa los permisos
    add_, change_ y delete_ para POST, PUT/PATCH y DELETE.
    Aquí además se exige el permiso view_ para consultar (GET), así un alumno
    o apoderado no puede leer datos que no le corresponden.
    """

    perms_map = {
        **DjangoModelPermissions.perms_map,
        'GET': ['%(app_label)s.view_%(model_name)s'],
        'HEAD': ['%(app_label)s.view_%(model_name)s'],
    }
