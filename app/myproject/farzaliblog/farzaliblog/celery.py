import os
from celery import Celery

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'farzaliblog.settings')

app = Celery('farzaliblog', broker='redis://localhost:6379/0')  # имя должно совпадать с проектом


# Загружаем настройки из Django
app.config_from_object('django.conf:settings', namespace='CELERY')

# Автоматическое обнаружение задач во всех приложениях
app.autodiscover_tasks()