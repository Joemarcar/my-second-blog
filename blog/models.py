

"""
Modelos de datos de la aplicación blog.

Cada clase de este archivo es una tabla en la base de datos y cada atributo
una columna. Django crea y actualiza las tablas a partir de aquí con:
    python manage.py makemigrations
    python manage.py migrate
"""
from django.conf import settings
from django.db import models
from django.utils import timezone


class Post(models.Model):

    """
Publicación del blog: reseña de libro, anuncio de evento o reflexión literaria.
Un post sin fecha de publicación (published_date vacía) es un borrador:
existe en la base de datos, pero no se muestra en la web.

Posibles ampliaciones futuras:
Comentarios: nuevo modelo Comment con ForeignKey a Post.
Categorías: nuevo modelo Category y un campo ForeignKey (o ManyToManyField
si un post puede tener varias categorías) en Post.
"""

# Autor del post. ForeignKey crea una relación con el modelo de usuarios de Django
# (cada post tiene un autor; un autor puede tener muchos posts).
# on_delete=CASCADE: si se borra el usuario, se borran también sus posts.
    
    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    
# Título del post: texto corto, máximo 200 caracteres.
    
    title = models.CharField(max_length=200)
    
# Contenido del post: texto sin límite de longitud.
    
    text = models.TextField()
    
# Fecha de creación: se rellena automáticamente con la fecha y hora actuales.
    
    created_date = models.DateTimeField(
            default=timezone.now)
# Fecha de publicación: opcional.
# - blank=True: se puede dejar vacía en los formularios (panel admin).
# - null=True: se puede guardar vacía en la base de datos.
# Mientras esté vacía, el post es un borrador y la vista post_list no lo muestra.
    
    published_date = models.DateTimeField(
            blank=True, null=True)

    def publish(self):
        self.published_date = timezone.now()
        self.save()

    def __str__(self):
        return self.title