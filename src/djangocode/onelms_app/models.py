from django.db import models
# from django.contrib.auth.models import User
# from jwt_allauth.models import JAUser as User
from django.conf import settings
from django.contrib.auth import get_user_model

User = get_user_model()

# Create your models here.
# class User(models.Model):
#     username = models.CharField("user name", primary_key=True, unique=True, max_length=255)
#     email = models.EmailField("user email (optional)", editable=True)
#     displayName = models.CharField("display name", max_length=255)
#     password = models.CharField(max_length=255)

class LMSIntegration(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    apiUrl = models.URLField("API URL")
    apiToken = models.CharField("API key/token")
    # other values


class UserClass(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    name = models.CharField("Class Name")
    location = models.CharField("Class Location", max_length=255, blank=True)
    lms = models.ForeignKey(LMSIntegration, on_delete=models.CASCADE)
    grade = models.FloatField("Grade")



# class Assignment(models.Model):
#     user = models.ForeignKey(User, on_delete=models.CASCADE)
#     name = models.CharField("Assignment Name")
#     lms = models.ForeignKey(LMSIntegration, on_delete=models.CASCADE, blank=True)
#     lms_link = models.URLField("Assignment URL", blank=True)
#     due_date = models.DateTimeField("Due Date", blank=True)
#     points = models.PositiveIntegerField("Points", blank=True)


