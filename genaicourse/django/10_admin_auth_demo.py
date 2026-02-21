import sys
import django
from django.conf import settings
from django.core.management import execute_from_command_line
from django.urls import path, include
from django.http import HttpResponse

# --- BOILERPLATE SETUP ---
if not settings.configured:
    settings.configure(
        DEBUG=True,
        SECRET_KEY='secret',
        ROOT_URLCONF=__name__,
        # Topic: Admin Panel & Authentication
        INSTALLED_APPS=[
            'django.contrib.admin',
            'django.contrib.auth',
            'django.contrib.contenttypes',
            'django.contrib.sessions',
            'django.contrib.messages',
            'django.contrib.staticfiles',
        ],
        MIDDLEWARE=[
            'django.contrib.sessions.middleware.SessionMiddleware',
            'django.contrib.auth.middleware.AuthenticationMiddleware',
            'django.contrib.messages.middleware.MessageMiddleware',
        ],
        DATABASES={'default': {'ENGINE': 'django.db.backends.sqlite3', 'NAME': 'db.sqlite3'}}, # File db needed for admin
        TEMPLATES=[{'BACKEND': 'django.template.backends.django.DjangoTemplates', 'APP_DIRS': True}],
    )
    django.setup()

# --- THE CODE (Focus here) ---

# Topic: Admin Panel
# Run 'python manage.py createsuperuser' to access this.
from django.contrib import admin
# admin.site.register(MyModel) # How you would register a model

# Topic: Basic Authentication (Login & Logout)
# We use built-in views from django.contrib.auth.urls

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('django.contrib.auth.urls')), # Provides login/, logout/, etc.
    path('', lambda request: HttpResponse(f"Logged in as: {request.user} <br> <a href='/admin/'>Admin</a> <br> <a href='/accounts/login/'>Login</a>")),
]

if __name__ == "__main__":
    # Create tables for admin/auth
    from django.core.management import call_command
    try:
        call_command('migrate')
    except: pass
    
    print("1. Create superuser: python 10_admin_auth_demo.py createsuperuser")
    print("2. Run server:       python 10_admin_auth_demo.py runserver")
    print("Access: http://127.0.0.1:8000/admin/")
    
    if len(sys.argv) == 1:
        sys.argv.append('runserver')
    execute_from_command_line(sys.argv)
