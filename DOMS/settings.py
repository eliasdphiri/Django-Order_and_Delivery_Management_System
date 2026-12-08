"""
Django settings for DOMS project.

Every secret and environment-specific value is read from environment
variables. With no variables set the project runs in development mode on a
single local SQLite database. See README.md and .env.example for the full
list of variables.

For more information on this file, see
https://docs.djangoproject.com/en/5.2/topics/settings/

For the full list of settings and their values, see
https://docs.djangoproject.com/en/5.2/ref/settings/
"""

from pathlib import Path
import os

from django.core.exceptions import ImproperlyConfigured


# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent


def load_env_file(path):
    """
    Load KEY=VALUE pairs from an optional .env file into os.environ.
    Variables that are already set in the real environment win.
    """
    if not path.is_file():
        return
    for line in path.read_text(encoding='utf-8').splitlines():
        line = line.strip()
        if not line or line.startswith('#') or '=' not in line:
            continue
        key, value = line.split('=', 1)
        value = value.strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in ('"', "'"):
            value = value[1:-1]
        os.environ.setdefault(key.strip(), value)


def env_bool(name, default=False):
    value = os.environ.get(name)
    if value is None or value.strip() == '':
        return default
    return value.strip().lower() in ('1', 'true', 'yes', 'on')


def env_list(name, default=''):
    value = os.environ.get(name, default)
    return [item.strip() for item in value.split(',') if item.strip()]


load_env_file(BASE_DIR / '.env')


# Quick-start development settings - unsuitable for production
# See https://docs.djangoproject.com/en/5.2/howto/deployment/checklist/

# Placeholder used when DJANGO_SECRET_KEY is not set. It is not a real key
# and is only accepted while DEBUG is on.
DEV_SECRET_KEY = 'django-insecure-development-only-not-a-real-secret-key'

# SECURITY WARNING: keep the secret key used in production secret!
SECRET_KEY = os.environ.get('DJANGO_SECRET_KEY') or DEV_SECRET_KEY

# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = env_bool('DJANGO_DEBUG', default=True)

if not DEBUG and (SECRET_KEY == DEV_SECRET_KEY or SECRET_KEY.startswith('change-me')):
    raise ImproperlyConfigured(
        'Set DJANGO_SECRET_KEY to a real secret value when DJANGO_DEBUG is off.'
    )

# Comma separated list, for example: odms.example.com,localhost
# While DEBUG is on, Django also accepts localhost and 127.0.0.1.
ALLOWED_HOSTS = env_list('DJANGO_ALLOWED_HOSTS')


# Application definition

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'odms',
    'user',
    'crispy_forms',
    'crispy_bootstrap4',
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

ROOT_URLCONF = 'DOMS.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'DOMS.wsgi.application'


# Database
# https://docs.djangoproject.com/en/5.2/ref/settings/#databases
#
# 'default' is a local SQLite database. It holds users, sessions, the admin
# log, profiles and the orders and products captured in ODMS.
#
# 'sageodms' is optional. It is only defined when the SAGEODMS_DB_* variables
# are provided and points at the external SQL Server (ERP) database. The
# unmanaged ERP models of the odms app are then read from it (see
# routers/db_routers.py). It needs the optional mssql-django package.

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': os.environ.get('DJANGO_SQLITE_PATH') or str(BASE_DIR / 'db.sqlite3'),
    },
}

SAGEODMS_DB_NAME = os.environ.get('SAGEODMS_DB_NAME', '').strip()
SAGEODMS_DB_HOST = os.environ.get('SAGEODMS_DB_HOST', '').strip()

# True when the external SQL Server database is configured.
SAGEODMS_ENABLED = bool(SAGEODMS_DB_NAME and SAGEODMS_DB_HOST)

if SAGEODMS_ENABLED:
    sageodms_options = {
        'driver': os.environ.get('SAGEODMS_DB_DRIVER') or 'ODBC Driver 17 for SQL Server',
    }
    # Optional ODBC keywords, for example: Encrypt=yes;TrustServerCertificate=no
    if os.environ.get('SAGEODMS_DB_EXTRA_PARAMS'):
        sageodms_options['extra_params'] = os.environ['SAGEODMS_DB_EXTRA_PARAMS']

    DATABASES['sageodms'] = {
        'ENGINE': 'mssql',
        'NAME': SAGEODMS_DB_NAME,
        'USER': os.environ.get('SAGEODMS_DB_USER', ''),
        'PASSWORD': os.environ.get('SAGEODMS_DB_PASSWORD', ''),
        'HOST': SAGEODMS_DB_HOST,
        'PORT': os.environ.get('SAGEODMS_DB_PORT', ''),
        'OPTIONS': sageodms_options,
    }


# Password validation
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

# Django-Crispy-Forms Template Pack
CRISPY_ALLOWED_TEMPLATE_PACKS = 'bootstrap4'

CRISPY_TEMPLATE_PACK = 'bootstrap4'

# Internationalization
# https://docs.djangoproject.com/en/5.2/topics/i18n/

LANGUAGE_CODE = 'en-us'

TIME_ZONE = 'UTC'

USE_I18N = True

USE_TZ = True


# Static files (CSS, JavaScript, Images)
# https://docs.djangoproject.com/en/5.2/howto/static-files/

STATIC_URL = '/static/'

# Source static files kept in the repository.
STATICFILES_DIRS = [
    BASE_DIR / 'static',
]

# Output folder of `python manage.py collectstatic`. Not committed.
STATIC_ROOT = BASE_DIR / 'staticfiles'

MEDIA_ROOT = BASE_DIR / 'media'

MEDIA_URL = '/media/'

LOGIN_REDIRECT_URL = 'index'

LOGIN_URL = 'user-login'

# Default primary key field type
# https://docs.djangoproject.com/en/5.2/ref/settings/#default-auto-field

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# Database Routers

DATABASE_ROUTERS = [
    'routers.db_routers.AuthRouter',
    'routers.db_routers.sageodmsRouter',
]
