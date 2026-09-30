from django.urls import path

from . import views
# from onelms_app import views

urlpatterns = [
    path("add_assignment/", views.addAssignment, name="add_assignment"),
]

