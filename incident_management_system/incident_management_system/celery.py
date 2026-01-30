import os
from celery import Celery

# Default Django settings
os.environ.setdefault(
    "DJANGO_SETTINGS_MODULE",
    "incident_management_system.settings"
)

app = Celery("incident_management_system")

# Load settings from Django settings, CELERY_ namespace
app.config_from_object("django.conf:settings", namespace="CELERY")

# Auto-discover tasks from installed apps
app.autodiscover_tasks()


@app.task(bind=True, ignore_result=True)
def debug_task(self):
    print(f"Request: {self.request!r}")
