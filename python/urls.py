from django.urls import path
from . import views

# app_name = "python"

urlpatterns = [
    path("home/", views.home, name="python-home")
]