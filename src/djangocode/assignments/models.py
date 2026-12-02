from django.db import models
# from django.contrib.auth.models import User
from onelms_app.models import LMSIntegration, UserClass
from django.conf import settings
from django.contrib.auth import get_user_model

User = get_user_model()

# Create your models here.
class Assignment(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    name = models.CharField("Assignment Name")
    assignment_id = models.CharField("Assignment Id", blank=True, null=True)
    lms = models.ForeignKey(LMSIntegration, on_delete=models.CASCADE, blank=True, null=True)
    lms_link = models.URLField("Assignment URL", blank=True, null=True)
    due_date = models.DateTimeField("Due Date", blank=True, null=True)
    points = models.PositiveIntegerField("Points", blank=True, null=True)
    user_class = models.ForeignKey(UserClass, on_delete=models.CASCADE, blank=True, null=True)
