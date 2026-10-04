"""
WSGI config for Employee_managment_project.
"""

import os
import traceback

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'Employee_managment_project.settings')

application = get_wsgi_application()

# Vercel looks for a variable named "app"
app = application

# Vercel lo tables create cheyadam + (optional) HR admin user create cheyadam
if os.environ.get("VERCEL"):
    try:
        from django.core.management import call_command
        call_command("migrate", interactive=False, verbosity=0)

        username = os.environ.get("DJANGO_SUPERUSER_USERNAME")
        password = os.environ.get("DJANGO_SUPERUSER_PASSWORD")
        if username and password:
            from django.contrib.auth import get_user_model
            User = get_user_model()
            if not User.objects.filter(username=username).exists():
                User.objects.create_superuser(
                    username,
                    os.environ.get("DJANGO_SUPERUSER_EMAIL", ""),
                    password,
                )
    except Exception:
        traceback.print_exc()
