"""
URL configuration for drf project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from drf_yasg import openapi
from drf_yasg.views import get_schema_view
from rest_framework import permissions

from django.contrib import admin
from django.contrib.auth import views as auth_views
from django.urls import path, include
from escuela import views

# Documentación de la API: Swagger permite probar los endpoints, ReDoc es solo de lectura
vista_esquema = get_schema_view(
    openapi.Info(
        title='Documentación API Portal Escolar',
        default_version='v1.0.0',
        description='Endpoints para gestionar usuarios, alumnos, docentes, cursos, clases, '
                    'matrículas, calificaciones, asistencia y auditoría del sistema escolar.',
    ),
    public=True,
    # La documentación se puede leer sin sesión; probar los endpoints igual exige iniciar sesión
    permission_classes=[permissions.AllowAny],
)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.bienvenida, name='bienvenida'),
    path('escuela/', include('escuela.urls')),
    path('api-auth/', include('rest_framework.urls')),

    # Autenticación (las plantillas están en escuela/templates/registration/)
    path('accounts/', include('django.contrib.auth.urls')),
    path('login/', auth_views.LoginView.as_view(), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),

    path('swagger/', vista_esquema.with_ui('swagger'), name='swagger'),
    path('redoc/', vista_esquema.with_ui('redoc'), name='redoc'),
]
