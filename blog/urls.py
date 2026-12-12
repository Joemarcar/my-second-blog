"""
Rutas de la aplicación blog.

mysite/urls.py delega aquí todas las URLs del blog mediante include().
Cada ruta conecta una dirección con la vista (función de views.py) que la atiende.
""" 
from django.urls import path
from . import views # el punto significa "esta misma aplicación" (blog)
#Añadimos la primera de las URL
urlpatterns = [
    # Página principal del blog: lista de publicaciones, de la más reciente a la más antigua.
    # - ''              -> ruta vacía: la raíz (http://127.0.0.1:8000/)
    # - views.post_list -> vista que obtiene los posts con el ORM y genera la página
    # - name            -> nombre interno de la ruta. Permite enlazarla desde las plantillas
    #                      con {% url 'post_list' %} sin escribir la dirección a mano,
    #                      así un cambio de URL no rompe los enlaces.
    path('', views.post_list, name='post_list'),
    
    # Ampliación prevista: página de detalle de cada post, por ejemplo
    # path('post/<int:pk>/', views.post_detail, name='post_detail'),
    
]