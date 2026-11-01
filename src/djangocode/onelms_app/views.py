# from django.shortcuts import render
from django.http import HttpResponse, HttpRequest
from django.template import loader
from django.contrib.auth.decorators import *
from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from django.shortcuts import get_object_or_404, render
from django.conf import settings
from google.oauth2.credentials import Credentials
from allauth.socialaccount.models import SocialToken, SocialAccount
from django.db import models
import os

from assignments.models import Assignment, UserClass

# Create your views here.
def index(request):
    template = loader.get_template('onelms_app/index.html')
    return HttpResponse(template.render())

# testUser = authenticate(username="__testuser__", password="testpassword")
@login_required
def dashboard(request):
    # currUser = authenticate(username="__testuser__", password="testpassword")
    currUser = request.user

    # google_user_token = getAllauthSocialToken(request)
    # if google_user_token is not None:
    #     # code heavily adapted (basically copied) from post on https://stackoverflow.com/questions/75302078/how-do-i-refresh-the-google-access-token-with-django-allauth
    #     api_creds = Credentials(
    #         token=google_user_token.token,
    #         refresh_token=google_user_token.token_secret,
    #         token_uri="https://oauth2.googleapis.com/token",
    #         client_id="1094650775752-i1a3aofqfos7p6f25j9q0gltfk7rbbi0.apps.googleusercontent.com",
    #         client_secret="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"
    #     )




    
    # currUser = testUser
    assignments = Assignment.objects.filter(user=currUser)
    courses = UserClass.objects.filter(user=currUser)
    
    print(currUser)
    # template = loader.get_template("onelms_app/dashboard.html")
    context = {"user_assignments": assignments, "username": currUser.get_username(), "user_classes": courses}
    return render(request, "onelms_app/dashboard.html", context)


#adapted from code on https://stackoverflow.com/questions/79419279/how-to-use-django-allauth-for-google-api and https://stackoverflow.com/questions/75302078/how-do-i-refresh-the-google-access-token-with-django-allauth
@login_required
def getAllauthSocialToken(request: HttpRequest, provider_str: str = 'google'):
    user_token = None
    if SocialToken.objects.filter(account__provider=provider_str, account__user_id=request.user.pk).exists():
        user_token = SocialToken.objects.filter(account__provider=provider_str, account__user_id=request.user.pk).last()
    # user_token = SocialToken.objects.get(account__provider=provider_str, account__user=request.user)
    return user_token

# def loadAssignments(user):

