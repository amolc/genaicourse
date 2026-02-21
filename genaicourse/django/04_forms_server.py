import sys
import django
from django.conf import settings
from django.core.management import execute_from_command_line
from django.http import HttpResponse
from django.urls import path
from django import forms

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

# Topic: Forms in Django
class ContactForm(forms.Form):
    subject = forms.CharField(max_length=100)
    message = forms.CharField(widget=forms.Textarea)

def contact_view(request):
    form = ContactForm()
    
    # If it's a POST request (user submitted form)
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            return HttpResponse("Thank you! Form is valid.")

    # Render form (Simple HTML string for demo)
    html = f"""
    <html>
    <body>
        <h1>Contact Us</h1>
        <form method="post">
            {form.as_p()}
            <button type="submit">Send</button>
        </form>
    </body>
    </html>
    """
    # Note: CSRF token omitted for simple single-file demo
    return HttpResponse(html)

urlpatterns = [
    path('contact/', contact_view),
]

# --- RUN SERVER ---
if __name__ == "__main__":
    print("Run this in your browser: http://127.0.0.1:8000/contact/")
    # Disable CSRF for this simple demo
    from django.views.decorators.csrf import csrf_exempt
    contact_view = csrf_exempt(contact_view)
    
    if len(sys.argv) == 1:
        sys.argv.append('runserver')
    execute_from_command_line(sys.argv)
