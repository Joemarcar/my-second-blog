"""
Rutas principales del proyecto mysite (URLconf raíz).

Es el punto de entrada de todas las peticiones: Django revisa la lista
urlpatterns de arriba abajo y envía cada URL a la primera ruta que coincide.

Este archivo solo reparte las peticiones entre aplicaciones. Las rutas
concretas de cada una se definen en su propio urls.py (por ejemplo, blog/urls.py).

Documentación: https://docs.djangoproject.com/en/5.2/topics/http/urls/
"""
from django.contrib import admin
from django.urls import path, include

urlpatterns = [

# Panel de administración de Django: http://127.0.0.1:8000/admin/
# Desde aquí el cliente crea, edita y publica los posts sin tocar código. 

    path('admin/', admin.site.urls),

# Dejamos en blog/urls.py todas las rutas del blog que puedan ir surgiendo, para que cada app
# Página principal del blog: http://127.0.0.1:8000/
# include() delega en blog/urls.py todas las rutas del blog, para que cada
# gestione sus propias páginas y el proyecto sea fácil de ampliar.

    path('', include('blog.urls')),
]
