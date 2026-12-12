"""
Configuración del panel de administración (/admin) para la aplicación blog.

Registrar un modelo aquí hace que aparezca en el panel, donde el cliente puede
crear, editar, publicar y borrar posts desde el navegador, sin tocar código.
El formulario se genera automáticamente a partir de los campos de models.py.
"""

from django.contrib import admin
from .models import Post # el punto significa "esta misma aplicación" (blog)

# Registro del modelo Post en el panel de administración

admin.site.register(Post)