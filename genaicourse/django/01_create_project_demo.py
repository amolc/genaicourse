import os

# Topic: Creating a Django Project
# Command: django-admin startproject myproject

def main():
    project_name = "myproject"
    
    print(f"--- Creating Django Project: {project_name} ---")
    
    # 1. Run the command
    # We use python -m django to ensure it runs with the current python interpreter
    exit_code = os.system(f"python -m django startproject {project_name}")
    
    if exit_code == 0:
        print(f"\nSuccess! Created folder '{project_name}'.")
        print(f"Next steps:")
        print(f"  cd {project_name}")
        print(f"  python manage.py runserver")
    else:
        print("\nError: Could not create project. It might already exist.")

if __name__ == "__main__":
    main()
