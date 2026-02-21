import sys
from django.conf import settings
from django.core.management import execute_from_command_line
from django.http import HttpResponse
from django.urls import path

# --- BOILERPLATE SETUP (Required to run single file) ---
if not settings.configured:
    settings.configure(
        DEBUG=True,
        SECRET_KEY='secret',
        ROOT_URLCONF=__name__,
        ALLOWED_HOSTS=['*'],
    )

# --- THE CODE (Focus here) ---

# Topic: Views (Function-Based Views)
def hello_world(request):
    return HttpResponse("Hello, Django!")

# Topic: URLs (Routing)
urlpatterns = [
    path('hello/', hello_world, name='hello'),
]

# --- RUN SERVER ---
if __name__ == "__main__":
    print("Run this in your browser: http://127.0.0.1:8000/hello/")
    if len(sys.argv) == 1:
        sys.argv.append('runserver')
    execute_from_command_line(sys.argv)
