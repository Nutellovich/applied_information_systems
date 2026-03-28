from pathlib import Path

# путь к корневой папке проекта.
BASE_DIR = Path(__file__).resolve().parent.parent

# секретный ключ проекта (используется для обеспечения безопасности). В реальных проектах его следует хранить в безопасном месте и не публиковать.
SECRET_KEY = 'django-insecure-5vh-bx66p#eojma#u*v=y+)d6wkr+8ju+x1$yq!9o6ury@0%yt'

# режим отладки, True значит включён
DEBUG = True

# список разрешённых хостов, которые могут обращаться к вашему приложению.
# в режиме отладки обычно оставляют пустым, но в продакшене нужно указать домены, с которых будет работать приложение.
ALLOWED_HOSTS = []

# список подключённых приложений    
# в данном случае, стандартные приложения Django для админки, аутентификации, сессий и т.д.
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
]

# промежуточные обработчики запросов 
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

# главный файл маршрутов URL
ROOT_URLCONF = 'admin_learning.urls'

# настройки HTML-шаблонов (где искать шаблоны, какие контекстные процессоры использовать и т.д.)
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

# точка входа для запуска проекта через WSGI 
# (Web Server Gateway Interface) - это стандарт для взаимодействия между веб-серверами и веб-приложениями на Python
WSGI_APPLICATION = 'admin_learning.wsgi.application'

# настройки базы данных
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': 'db_admin_learning',
    }
}

# проверки надёжности пароля при регистрации новых пользователей или изменении пароля.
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


# настройки локализации (язык, часовой пояс, использование международных стандартов, использовать часовые пояса)
LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'UTC'
USE_I18N = True
USE_TZ = True


# путь к статическим файлам
STATIC_URL = 'static/'
