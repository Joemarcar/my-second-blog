"""
Configuración del proyecto mysite (blog de la librería).

Generado con 'django-admin startproject' (Django 5.2.19).
Los cambios respecto a la configuración por defecto están marcados con [CAMBIO].

Documentación: https://docs.djangoproject.com/en/5.2/ref/settings/
"""

from pathlib import Path

# Carpeta raíz del proyecto. Se usa para construir rutas relativas (BD, estáticos...)
BASE_DIR = Path(__file__).resolve().parent.parent


# Quick-start development settings - unsuitable for production
# See https://docs.djangoproject.com/en/5.2/howto/deployment/checklist/

# SECURITY WARNING: keep the secret key used in production secret!
SECRET_KEY = 'django-insecure-ssjczq-l5zc4of(0bp3)f5d(alr^chgnza0x%@o#83^r44#1td'

# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = True
# [CAMBIO] Dominios desde los que se permite acceder a la web:
# el ordenador local (desarrollo) y PythonAnywhere (publicación).
ALLOWED_HOSTS = ['127.0.0.1', '.pythonanywhere.com']


# --- APLICACIONES ----------------------------------------------------------
# Piezas que forman el proyecto. Las 'django.contrib' vienen incluidas con Django
# (filosofía "Batteries Included"): panel admin, usuarios, sesiones, estáticos...

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'blog.apps.BlogConfig',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]
# Archivo de rutas principal: punto de entrada de todas las URLs (URLconf)
ROOT_URLCONF = 'mysite.urls'
# Motor de plantillas. APP_DIRS=True hace que Django busque las plantillas
# en la carpeta 'templates' de cada aplicación (blog/templates/blog/...)
TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'mysite.wsgi.application'


# Database
# https://docs.djangoproject.com/en/5.2/ref/settings/#databases

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}


# Reglas de seguridad para las contraseñas de los usuarios (por defecto de Django)
# https://docs.djangoproject.com/en/5.2/ref/settings/#auth-password-validators

AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]


# Internationalization
# https://docs.djangoproject.com/en/5.2/topics/i18n/

LANGUAGE_CODE = 'es-es' # [CAMBIO]cambiamos el idioma a es-es

TIME_ZONE = 'Europe/Madrid'# [CAMBIO]CAMBIAMOS ZONA HORARIA A MADRID

USE_I18N = True

USE_TZ = True


# --- ARCHIVOS ESTÁTICOS (CSS, imágenes, JS) --------------------------------
# STATIC_URL: dirección web de los estáticos (http://.../static/css/blog.css)
# STATIC_ROOT: [CAMBIO] carpeta donde se reúnen todos al publicar (collectstatic)
# https://docs.djangoproject.com/en/5.2/howto/static-files/

STATIC_URL = 'static/'
STATIC_ROOT = BASE_DIR / 'static'

# Tipo del campo 'id' automático que Django añade a cada modelo
# https://docs.djangoproject.com/en/5.2/ref/settings/#default-auto-field

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'
