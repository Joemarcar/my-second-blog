# Blog de la librería independiente

Prototipo de blog desarrollado con Django para una librería independiente.
Permite publicar reseñas de libros, anunciar eventos y compartir reflexiones
literarias. Las publicaciones se muestran en orden cronológico inverso
(primero las más recientes).

Basado en el tutorial de Django Girls y adaptado a los requisitos del cliente.

## Tecnologías

- Python 3.13
- Django 5.2
- SQLite (base de datos)
- Bootstrap 3 y Google Fonts (estilos)

## Instalación y puesta en marcha

```
git clone https://github.com/Joemarcar/my-second-blog.git
cd my-second-blog
python -m venv myvenv
myvenv\Scripts\activate          (en Windows)
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

- Blog: http://127.0.0.1:8000/
- Panel de administración: http://127.0.0.1:8000/admin/

## Estructura del proyecto (arquitectura MTV)

| Archivo | Función |
|---|---|
| `mysite/settings.py` | Configuración general (apps, base de datos, idioma) |
| `mysite/urls.py` | Rutas principales. Delega las del blog en `blog/urls.py` |
| `blog/models.py` | **Modelo**: estructura de los datos (`Post`) |
| `blog/views.py` | **Vista**: obtiene los posts y prepara la respuesta |
| `blog/urls.py` | Conecta cada URL con su vista |
| `blog/templates/blog/post_list.html` | **Plantilla**: presentación en HTML |
| `blog/static/css/blog.css` | Estilos visuales |
| `blog/admin.py` | Registro del modelo en el panel de administración |

Recorrido de una petición:
`URL → mysite/urls.py → blog/urls.py → views.post_list → (ORM) → post_list.html → navegador`

## Modelo de datos

`Post` tiene: autor, título, texto, fecha de creación y fecha de publicación.

Un post **sin fecha de publicación es un borrador**: existe en la base de datos,
pero no se muestra en la web. Así el cliente puede preparar contenidos y
publicarlos cuando quiera desde el panel de administración.

## Uso del ORM

La vista obtiene los posts con una consulta en Python, sin escribir SQL:

```python
posts = Post.objects.filter(published_date__lte=timezone.now()).order_by('-published_date')
```

- `filter(published_date__lte=...)`: solo posts ya publicados (excluye borradores).
- `order_by('-published_date')`: el `-` ordena de forma descendente (más recientes primero).

Ventajas: código más legible, protección frente a inyección SQL y posibilidad
de cambiar de base de datos (por ejemplo, a PostgreSQL) sin modificar las consultas.

## Gestión de contenidos (para el cliente)

1. Entrar en `/admin` con el usuario administrador.
2. **Posts → Add post**: escribir título y texto.
3. Rellenar **Published date** para publicarlo (vacía = borrador).
4. Guardar. El post aparece automáticamente en la página principal.

## Posibles ampliaciones

- **Comentarios**: nuevo modelo `Comment` relacionado con `Post` mediante `ForeignKey`.
- **Categorías**: nuevo modelo `Category` y un campo en `Post`
  (`ForeignKey`, o `ManyToManyField` si un post puede tener varias categorías).
- **Página de detalle** de cada post: nueva ruta `post/<int:pk>/` y su vista.
- **Plantilla base** (`base.html`) para reutilizar la cabecera en todas las páginas.

Cada ampliación sigue el mismo patrón: modelo → migración → vista → URL → plantilla.

## Notas de seguridad

Configuración para desarrollo. Antes de publicar en producción:
- poner `DEBUG = False`;
- mover `SECRET_KEY` a una variable de entorno.