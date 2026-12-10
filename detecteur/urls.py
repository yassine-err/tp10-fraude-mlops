from django.urls import path
from . import views

urlpatterns = [
    path('', views.verifier_fraude, name='verifier_fraude'),
]
