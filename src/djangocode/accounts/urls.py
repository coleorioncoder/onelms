#code adapted (copied heavily, and slightly modified) from https://docs.djangoproject.com/en/6.1/intro/tutorial01/
from django.urls import path

from . import views

# define account url paths
urlpatterns = [
    path("login/", views.loginPage, name="login_page"),
    path("signup/", views.signupPage, name="signup_page"),
    path("login_user/", views.onLogin, name="login"),
    path("signup_user/", views.onSignup, name="signup"),
    path("logout/", views.logoutPage, name="logout"),
    path("manage/", views.manageAccount, name="manage"),
    path("connect/", views.connectAccount, name="socialaccount_connect")
]