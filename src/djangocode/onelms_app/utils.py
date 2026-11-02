from django.contrib.auth.decorators import login_required
from django.http import HttpRequest
from allauth.socialaccount.models import SocialToken, SocialAccount


#adapted from code on https://stackoverflow.com/questions/79419279/how-to-use-django-allauth-for-google-api and https://stackoverflow.com/questions/75302078/how-do-i-refresh-the-google-access-token-with-django-allauth
@login_required
def getAllauthSocialToken(request: HttpRequest, provider_str: str = 'google'):
    user_token = None
    if SocialToken.objects.filter(account__provider=provider_str, account__user_id=request.user.pk).exists():
        user_token = SocialToken.objects.filter(account__provider=provider_str, account__user_id=request.user.pk).last()
    # user_token = SocialToken.objects.get(account__provider=provider_str, account__user=request.user)
    return user_token

# @login_required
# def syncLMSData(request: HttpRequest):
#     token = getAllauthSocialToken(request)
#     t_uri = ""
#     c_id = None
#     c_secret = None
#     with open(CLIENT_SECRETS_FILE) as credsFile:
#         webJson = json.load(credsFile)["web"]
#         t_uri = str(webJson["token_uri"])
#         c_id = webJson["client_id"]
#         c_secret = webJson["client_secret"]

#     lms_integration = None
#     if LMSIntegration.objects.filter(user=request.user, providerStr="google").exists():
#         lms_integration = LMSIntegration.objects.get(user=request.user, providerStr="google")
#         lms_integration.apiToken = token.token
#         lms_integration.apiUrl = t_uri
#         lms_integration.apiRefreshToken = token.token_secret
#     else:
#         lms_integration = LMSIntegration(user=request.user, providerStr="google", apiUrl=t_uri, apiToken=token.token, apiRefreshToken=token.token_secret)
#     lms_integration.save()    


#     creds = Credentials(
#         token=token.token,
#         refresh_token=token.token_secret,
#         token_uri=t_uri,
#         client_id=c_id,
#         client_secret=c_secret,
#     )

#     classroom_service = build("classroom", "v1", credentials=creds)
#     classroom_courses = classroom_service.courses().list().execute()
#     courses = classroom_courses.get("courses", [])

#     print(courses)

#     for gclassroom_course in courses:
#         user_course = None
#         # user_course = UserClass.objects.get_or_create(user=request.user, class_id=gclassroom_course['id'])
#         # user_course[0].name = gclassroom_course['name']
#         # user_course[0].location = gclassroom_course['room'] if gclassroom_course['room'] is not None else ""
#         # user_course[0].grade = 100.0
#         # user_course[0].save()
#         if UserClass.objects.filter(class_id=gclassroom_course['id'], user=request.user).exists():
#             user_course = UserClass.objects.get(class_id=gclassroom_course['id'], user=request.user)
#             user_course.name = gclassroom_course['name']
#             user_course.location = gclassroom_course['room'] if 'room' in gclassroom_course else ""
#             user_course.grade = 100.0
#             user_course.url = gclassroom_course['alternateLink']
#             user_course.lms = lms_integration
#         else:
#             user_course = UserClass(
#                 user=request.user, 
#                 name=gclassroom_course['name'], 
#                 class_id=gclassroom_course['id'], 
#                 lms=lms_integration, 
#                 grade=100.0, 
#                 url=gclassroom_course['alternateLink'], 
#                 location=gclassroom_course['room'] if 'room' in gclassroom_course else ""
#             )
#         user_course.save()

            
    