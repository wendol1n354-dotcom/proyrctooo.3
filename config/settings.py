import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

# 1. Seguridad: Asegúrate de usar una variable de entorno en producción
SECRET_KEY = os.environ.get('SECRET_KEY', default='tu-clave-secreta-local')

# 2. DEBUG: Cámbialo a False en producción (se activa solo si no estás en Render)
DEBUG = 'RENDER' not in os.environ

# 3. ALLOWED_HOSTS: Permite el dominio de Render y la variable automática
ALLOWED_HOSTS = ['.onrender.com']

RENDER_EXTERNAL_HOSTNAME = os.environ.get('RENDER_EXTERNAL_HOSTNAME')
if RENDER_EXTERNAL_HOSTNAME:
    ALLOWED_HOSTS.append(RENDER_EXTERNAL_HOSTNAME)

# 4. MIDDLEWARE: Añade WhiteNoise justo después de SecurityMiddleware
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'whitenoise.middleware.WhiteNoiseMiddleware',  # <--- Añadido aquí
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

# 5. Archivos estáticos (STATIC_ROOT y Storage para Django 4.2 / 5.x)
STATIC_URL = '/static/'

if not DEBUG:
    # Ruta donde Render recolectará los archivos estáticos
    STATIC_ROOT = os.path.join(BASE_DIR, 'staticfiles')
    
    # Almacenamiento comprimido y con caché de WhiteNoise
    STORAGES = {
        "default": {
            "BACKEND": "django.core.files.storage.FileSystemStorage",
        },
        "staticfiles": {
            "BACKEND": "whitenoise.storage.CompressedManifestStaticFilesStorage",
        },
    }
