from django.urls import path

from . import views
# from onelms_app import views

# define assignment app url patterns
urlpatterns = [
    path("add_assignment/", views.addAssignment, name="add_assignment"),
]

