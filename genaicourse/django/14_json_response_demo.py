import sys
import django
from django.conf import settings
from django.http import JsonResponse
from django.urls import path

# --- BOILERPLATE SETUP ---
if not settings.configured:
    settings.configure(
        DEBUG=True,
        SECRET_KEY='secret',
        ROOT_URLCONF=__name__,
        INSTALLED_APPS=['django.contrib.contenttypes'],
    )
    django.setup()

# --- THE CODE (Focus here) ---

# Topic: JSON Response
# Useful for building APIs manually or simple AJAX backends.

def json_api_view(request):
    # Data to return
    data = {
        "status": "success",
        "message": "This is a JSON response",
        "count": 42,
        "items": ["apple", "banana", "cherry"]
    }
    
    # Return JsonResponse
    # safe=False is needed if 'data' is not a dict (e.g. a list)
    return JsonResponse(data)

urlpatterns = [
    path('json-demo/', json_api_view),
]

# --- RUN SERVER ---
if __name__ == "__main__":
    print("Run this in your browser: http://127.0.0.1:8000/json-demo/")
    
    if len(sys.argv) == 1:
        sys.argv.append('runserver')
    from django.core.management import execute_from_command_line
    execute_from_command_line(sys.argv)
