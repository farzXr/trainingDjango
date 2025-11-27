from django.urls import path
from .views import example, example2

urlpatterns = [
    path('celery/example/<slug:name>', example),
    path('celery/example2/<slug:name>', example2),
]