#code adapted (copied heavily, and slightly modified) from https://docs.djangoproject.com/en/6.1/intro/tutorial01/
from django.urls import path

from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("dashboard/", views.dashboard, name="dashboard")
]