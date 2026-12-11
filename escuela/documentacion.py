"""Textos y respuestas extra para la documentación OpenAPI (Swagger / ReDoc) que genera drf-yasg."""

from drf_yasg import openapi
from drf_yasg.inspectors import SwaggerAutoSchema


def documentar(plural, singular, descripcion):
    """Decorador para los ViewSets: arma la descripción de cada operación.

    drf-yasg lee el docstring del ViewSet, y las secciones "list:", "create:", etc.
    se usan como descripción de cada operación en Swagger y ReDoc.
    Ejemplo: @documentar('alumnos', 'alumno', 'Fichas de estudiantes.')
    """
    def decorador(clase):
        clase.__doc__ = f"""
        list:
        Lista todos los registros de {plural}. {descripcion}
        Requiere el permiso de ver {plural}.

        create:
        Crea un registro de {singular}. Responde 201 con el registro creado,
        o 400 si algún dato no es válido. Requiere el permiso de agregar.

        retrieve:
        Muestra un registro de {singular} según su id. Responde 404 si no existe.

        update:
        Reemplaza todos los datos de un registro de {singular} (PUT).
        Requiere el permiso de modificar.

        partial_update:
        Modifica solo los campos enviados de un registro de {singular} (PATCH).
        Requiere el permiso de modificar.

        destroy:
        Elimina un registro de {singular}. Responde 204 si se eliminó, o 409 si otros
        registros dependen de él. Requiere el permiso de eliminar.
        """
        return clase
    return decorador


class EsquemaEscuela(SwaggerAutoSchema):
    """Agrega a todas las operaciones las respuestas de seguridad y, al DELETE, el 409."""

    def get_response_serializers(self):
        respuestas = super().get_response_serializers()
        respuestas.setdefault('403', openapi.Response(
            'Sin sesión iniciada o sin el permiso necesario para esta operación.'))
        if self.method == 'DELETE':
            respuestas.setdefault('409', openapi.Response(
                'No se puede eliminar porque otros registros dependen de este.'))
        if self.method in ('POST', 'PUT', 'PATCH'):
            respuestas.setdefault('400', openapi.Response('Algún dato enviado no es válido.'))
        if '{id}' in self.path:
            respuestas.setdefault('404', openapi.Response('No existe un registro con ese id.'))
        return respuestas
