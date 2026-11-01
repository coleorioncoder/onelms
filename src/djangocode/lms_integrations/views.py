from django.shortcuts import render, redirect
from django.http import HttpResponse
# lots of code adapted from https://www.geeksforgeeks.org/python/python-django-google-authentication-and-fetching-mails-from-scratch/
import os
import json
from google_auth_oauthlib.flow import Flow, InstalledAppFlow
from googleapiclient.discovery import build
from google.oauth2.credentials import Credentials
from onelms_app.views import getAllauthSocialToken
from django.conf import settings


CLIENT_SECRETS_FILE = settings.BASE_DIR / "client_secret_1094650775752-i1a3aofqfos7p6f25j9q0gltfk7rbbi0.apps.googleusercontent.com.json"
SCOPES = [
    'https://www.googleapis.com/auth/classroom.courses.readonly',
    'https://www.googleapis.com/auth/classroom.coursework.me.readonly',
    'https://www.googleapis.com/auth/calendar.events.readonly',
]

REDIRECT_URI = "http://localhost:8000/lms/google/callback"

# Create your views here.
def nonAllauthGoogleLogin(request):
    flow = Flow.from_client_secrets_file(
        CLIENT_SECRETS_FILE,
        scopes=SCOPES,
        redirect_uri=REDIRECT_URI
    )

    authorization_url, state = flow.authorization_url(access_type="offline", prompt="consent select_account")

    request.session['state'] = state
    return redirect(authorization_url)



def googleCallback(request):
    flow = Flow.from_client_secrets_file(
        CLIENT_SECRETS_FILE,
        scopes=SCOPES,
        redirect_uri=REDIRECT_URI,
        state=request.session.get('state')
    )

    flow.fetch_token(authorization_response=request.build_absolute_uri())
    credentials = flow.credentials
    # credentials = getAllauthSocialToken(request)

    with open('token.json', 'w') as token:
        token.write(credentials.to_json())

    classroom_service = build("classroom", "v1", credentials=credentials)

    classroom_results = classroom_service.courses().list(pageSize=10).execute()
    courses = classroom_results.get("courses", [])

    print(courses)

    return render(request, "onelms_app/dashboard.html", {"username": request.user.get_username()})
    # pass



def syncGoogleData(request):
    token = getAllauthSocialToken(request)
    t_uri = ""
    c_id = None
    c_secret = None
    with open(CLIENT_SECRETS_FILE) as credsFile:
        webJson = json.load(credsFile)["web"]
        t_uri = str(webJson["token_uri"])
        c_id = webJson["client_id"]
        c_secret = webJson["client_secret"]

    

    creds = Credentials(
        token=token.token,
        refresh_token=token.token_secret,
        token_uri=t_uri,
        client_id=c_id,
        client_secret=c_secret,
    )

    classroom_service = build("classroom", "v1", credentials=creds)
    classroom_results = classroom_service.courses().list().execute()
    courses = classroom_results.get("courses", [])

    print(courses)

    return HttpResponse(courses)

def defaultGoogleLoginRedirect(request):
    return redirect(request, "/dashboard/")
