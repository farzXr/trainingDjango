from django.urls import path
from .views import test_1, test_2

urlpatterns = [
    path('test/1', test_1),
    path('test/2', test_2),
]