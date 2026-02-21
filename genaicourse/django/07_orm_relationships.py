import sys
import django
from django.conf import settings
from django.db import models

# --- BOILERPLATE SETUP ---
if not settings.configured:
    settings.configure(
        DATABASES={'default': {'ENGINE': 'django.db.backends.sqlite3', 'NAME': ':memory:'}},
        INSTALLED_APPS=['__main__'],
    )
    django.setup()

# --- THE CODE (Focus here) ---

# Topic: Relationships (ForeignKey)
class Category(models.Model):
    name = models.CharField(max_length=50)
    
    def __repr__(self): return self.name

class Product(models.Model):
    name = models.CharField(max_length=100)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    
    def __repr__(self): return f"{self.name} ({self.category})"

# Create Tables
from django.db import connection
with connection.schema_editor() as schema_editor:
    schema_editor.create_model(Category)
    schema_editor.create_model(Product)

def run_demo():
    print("--- ForeignKey Demo ---")
    # Create Category
    elec = Category.objects.create(name="Electronics")
    
    # Create Products linked to Category
    Product.objects.create(name="Laptop", category=elec)
    Product.objects.create(name="Mouse", category=elec)
    
    print(f"Category: {elec}")
    # Access products from category (Reverse relationship)
    print(f"Products in Electronics: {list(elec.product_set.all())}")

if __name__ == "__main__":
    run_demo()
