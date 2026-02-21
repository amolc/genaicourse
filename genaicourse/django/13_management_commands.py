import os
import sys
import django
from django.conf import settings

# Topic: Creating an App
# Command: python manage.py startapp myapp

# Topic: Migrations
# Command: python manage.py makemigrations
# Command: python manage.py migrate

def main():
    print("--- Django Management Commands Demo ---")
    
    # 1. Creating an App
    app_name = "demo_app"
    print(f"\n[1] Creating App: {app_name}")
    print(f"Running: python -m django startapp {app_name}")
    
    # Check if app already exists to avoid error
    if not os.path.exists(app_name):
        exit_code = os.system(f"python -m django startapp {app_name}")
        if exit_code == 0:
            print(f"Success! App '{app_name}' created.")
        else:
            print("Error creating app.")
    else:
        print(f"App '{app_name}' already exists. Skipping creation.")

    # 2. Migrations (Explanation)
    print("\n[2] Migrations")
    print("Migrations propagate changes you make to your models into your database schema.")
    print("Commands to run in a real project:")
    print("  python manage.py makemigrations  (Create new migrations)")
    print("  python manage.py migrate         (Apply migrations)")
    
    # Note: We cannot easily run migrations here without a full project structure 
    # and INSTALLED_APPS setup with models, but this covers the topic's commands.

    print("\n--- Cleanup Suggestion ---")
    print(f"You can delete the '{app_name}' folder if you don't need it.")

if __name__ == "__main__":
    main()
