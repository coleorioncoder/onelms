from django.shortcuts import render, redirect
from django.http import HttpResponse, HttpRequest, HttpResponseRedirect
# lots of code adapted from https://www.geeksforgeeks.org/python/python-django-google-authentication-and-fetching-mails-from-scratch/
import os
import json
from google_auth_oauthlib.flow import Flow, InstalledAppFlow
from googleapiclient.discovery import build
from google.oauth2.credentials import Credentials
from rest_framework.response import Response
from onelms_app.utils import getAllauthSocialToken
from onelms_app.models import UserClass, LMSIntegration
from assignments.models import Assignment
from datetime import datetime, timezone, UTC
from django.utils.timezone import make_aware, tzinfo
from zoneinfo import ZoneInfo
import tzlocal
from django.conf import settings


# CLIENT_SECRETS_FILE = settings.BASE_DIR / "client_secret_1094650775752-i1a3aofqfos7p6f25j9q0gltfk7rbbi0.apps.googleusercontent.com.json"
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



def syncGoogleData(request: HttpRequest):
    token = getAllauthSocialToken(request)
    # if token == None:
    #     return HttpResponseRedirect("/dashboard/")
    t_uri = ""
    c_id = os.getenv("ONELMS_OAUTH2_CLIENT_ID")
    c_secret = os.getenv("ONELMS_OAUTH2_CLIENT_SECRET")
    # with open(CLIENT_SECRETS_FILE) as credsFile:
    #     webJson = json.load(credsFile)["web"]
    #     t_uri = str(webJson["token_uri"])
    #     c_id = webJson["client_id"]
    #     c_secret = webJson["client_secret"]

    lms_integration = None
    if LMSIntegration.objects.filter(user=request.user, providerStr="google").exists():
        lms_integration = LMSIntegration.objects.get(user=request.user, providerStr="google")
        if token != None:
            if lms_integration.apiToken != token.token:
                lms_integration.apiToken = token.token
            if lms_integration.apiUrl != t_uri:
                lms_integration.apiUrl = t_uri
            if lms_integration.providerDisplayName != "Google":
                lms_integration.providerDisplayName = "Google"
            if lms_integration.apiRefreshToken != token.token_secret:
                lms_integration.apiRefreshToken = token.token_secret
            lms_integration.save()
        else:
            lms_integration.delete()
    elif token != None:
        lms_integration = LMSIntegration(
            user=request.user, 
            providerStr="google", 
            providerDisplayName="Google", 
            apiUrl=t_uri, 
            apiToken=token.token, 
            apiRefreshToken=token.token_secret)
        lms_integration.save()

    if token == None:
        return HttpResponseRedirect("/dashboard/")


    
    creds = Credentials(
        token=token.token,
        refresh_token=token.token_secret,
        token_uri=t_uri,
        client_id=c_id,
        client_secret=c_secret,
    )
    

    classroom_service = build("classroom", "v1", credentials=creds)
    classroom_courses = None
    try:
        classroom_courses = classroom_service.courses().list().execute()
    except:
        lms_integration.delete()
        pass

    if classroom_courses == None:
        return HttpResponseRedirect("/dashboard/")
    # classroom_coursework = classroom_service.courses().courseWork().list().execute()
    courses = classroom_courses.get("courses", [])

    print("===================================")
    print("Google classroom courses:", courses)

    curr_class_ids = []
    curr_assignment_ids = [""]
    for gclassroom_course in courses:
        curr_class_ids.append(gclassroom_course['id'])
        user_course = None
        # user_course = UserClass.objects.get_or_create(user=request.user, class_id=gclassroom_course['id'])
        # user_course[0].name = gclassroom_course['name']
        # user_course[0].location = gclassroom_course['room'] if gclassroom_course['room'] is not None else ""
        # user_course[0].grade = 100.0
        # user_course[0].save()
        if UserClass.objects.filter(class_id=gclassroom_course['id'], lms=lms_integration, user=request.user).exists():
            user_course = UserClass.objects.get(class_id=gclassroom_course['id'], user=request.user)
            if user_course.name != gclassroom_course['name']:
                user_course.name = gclassroom_course['name']
            user_course.location = gclassroom_course['room'] if 'room' in gclassroom_course else ""
            user_course.grade = 100.0
            user_course.url = gclassroom_course['alternateLink']
            # user_course.lms = lms_integration
        else:
            user_course = UserClass(
                user=request.user, 
                name=gclassroom_course['name'], 
                class_id=gclassroom_course['id'], 
                lms=lms_integration, 
                grade=100.0, 
                url=gclassroom_course['alternateLink'], 
                location=gclassroom_course['room'] if 'room' in gclassroom_course else ""
            )
        user_course.save()

        classroom_coursework = classroom_service.courses().courseWork().list(courseId=gclassroom_course['id']).execute()
        course_assignments = classroom_coursework.get("courseWork", [])

        print()
        print("Course assignments for google classroom course", gclassroom_course['name']+":", course_assignments)

        # curr_assignment_ids = []
        for gcassignment in course_assignments:
            curr_assignment_ids.append(gcassignment['id'])
            classroom_assignment = None

            assignment_id = gcassignment['id']
            assignment_name = gcassignment['title']
            assignment_link = gcassignment['alternateLink']
            assignment_points = gcassignment['maxPoints'] if 'maxPoints' in gcassignment else None
            assignment_due_date = datetime(
                gcassignment['dueDate']['year'], 
                gcassignment['dueDate']['month'], 
                gcassignment['dueDate']['day'], 
                gcassignment['dueTime']['hours'], 
                gcassignment['dueTime']['minutes']).replace(tzinfo=timezone.utc) if 'dueDate' in gcassignment and 'dueTime' in gcassignment else None

            if Assignment.objects.filter(user=request.user, user_class=user_course, assignment_id=assignment_id).exists():
                classroom_assignment = Assignment.objects.get(user=request.user, user_class=user_course, assignment_id=assignment_id)
                classroom_assignment.name = assignment_name
                classroom_assignment.lms = lms_integration
                classroom_assignment.lms_link = assignment_link
                classroom_assignment.points = assignment_points
                classroom_assignment.due_date = assignment_due_date if assignment_due_date != None else None
            else:
                classroom_assignment = Assignment(
                    user=request.user, 
                    name=assignment_name, 
                    assignment_id=assignment_id, 
                    lms=lms_integration, 
                    lms_link=assignment_link, 
                    due_date=assignment_due_date if assignment_due_date != None else None,
                    points=assignment_points,
                    user_class=user_course
                )
            classroom_assignment.save()

    # check if there are any leftover assignments from the current lms integration in the database that are no longer there in the source lms, and if there are, remove them from the database
    for assignment in Assignment.objects.filter(user=request.user, lms=lms_integration):
        if assignment.assignment_id not in curr_assignment_ids:
            assignment.delete()


    # check if there are any leftover courses from the current lms integration registered in the database that aren't in the source lms anymore, and if there are, remove them from the database
    for user_course in UserClass.objects.filter(user=request.user, lms=lms_integration):
        if user_course.class_id not in curr_class_ids:
            print("Deleting UserClass", user_course)
            user_course.delete()



        
    # redirect the user to the dashboard if this view was visited from a url
    return HttpResponseRedirect("/dashboard/")

def defaultGoogleLoginRedirect(request):
    return redirect(request, "/dashboard/")
