from django.urls import path

from . import views

# define lms_integrations app url patterns
urlpatterns = [
    # path("add_assignment/", views.addAssignment, name="add_assignment"),
    path("google/connect/", views.nonAllauthGoogleLogin, name="connect_google"),
    path("google/callback/", views.googleCallback, name="google_callback"),
]