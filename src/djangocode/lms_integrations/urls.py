from django.urls import path

from . import views

urlpatterns = [
    # path("add_assignment/", views.addAssignment, name="add_assignment"),
    path("google/connect/", views.nonAllauthGoogleLogin, name="connect_google"),
    path("google/callback/", views.googleCallbackView, name="google_callback"),
]