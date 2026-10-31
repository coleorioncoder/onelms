# from django.shortcuts import render
from django.http import HttpResponse
from django.template import loader
from django.contrib.auth.decorators import *
from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from django.shortcuts import get_object_or_404, render
from django.conf import settings
from allauth.socialaccount.models import SocialToken, SocialAccount
from django.db import models
import os

from assignments.models import Assignment

# Create your views here.
def index(request):
    template = loader.get_template('onelms_app/index.html')
    return HttpResponse(template.render())

# testUser = authenticate(username="__testuser__", password="testpassword")
@login_required
def dashboard(request):
    # currUser = authenticate(username="__testuser__", password="testpassword")
    currUser = request.user

    


    
    # currUser = testUser
    assignments = Assignment.objects.filter(user=currUser)
    
    print(currUser)
    # template = loader.get_template("onelms_app/dashboard.html")
    context = {"user_assignments": assignments, "username": currUser.get_username()}
    return render(request, "onelms_app/dashboard.html", context)

