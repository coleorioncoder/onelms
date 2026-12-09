from django.shortcuts import get_object_or_404, render
from django.template import loader
from django.http import HttpResponse, HttpResponseRedirect
from django.contrib.auth.decorators import *
from django.contrib.auth import authenticate, login, logout
# from django.contrib.auth.models import User
from django.conf import settings
from django.contrib.auth import get_user_model

User = get_user_model()

from onelms_app import views

# Create your views here.

# account login page view / renderer
def loginPage(request):
    print(request.user)
    if request.user.is_authenticated:
        return HttpResponseRedirect("/dashboard")
    else:
        template = loader.get_template('accounts/login.html')
        return HttpResponse(template.render(request=request))

# account sign up page view / renderer
def signupPage(request):
    template = loader.get_template('accounts/signup.html')
    return HttpResponse(template.render(request=request))


# handle a user login request
def onLogin(request):
    username = request.POST["username"]
    password = request.POST["password"]
    user = authenticate(request, username=username, password=password)
    if user is not None:
        login(request, user)
        return HttpResponseRedirect("/dashboard")
    else:
        return render(request, "accounts/login.html", {"login_failed":True})

# handle a user signup request
def onSignup(request):
    username = request.POST["username"]
    password = request.POST["password"]
    email = request.POST["email"]
    if len(User.objects.filter(username=username)) != 0:
        return render(request, "accounts/signup.html", {"signup_failed":True, "username":username})
    else:
        newUser = User.objects.create_user(username=username, password=password)
        if email is not "":
            newUser.email = email
            newUser.save()
        login(request, newUser)
        return HttpResponseRedirect("/dashboard")

# handle when a user signs out
def logoutPage(request):
    logout(request)
    return HttpResponseRedirect("/")

@login_required
def manageAccount(request):
    return HttpResponseRedirect("/auth/") # HttpResponse("Account Management Page")

@login_required
def connectAccount(request):
    return render(request, "accounts/connect_account.html", {"provider": "google"})
