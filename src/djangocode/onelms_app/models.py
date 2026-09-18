from django.db import models

# Create your models here.
class User(models.Model):
    username = models.CharField("user name", primary_key=True, unique=True, max_length=255)
    email = models.EmailField("user email (optional)", editable=True)
    displayName = models.CharField("display name", max_length=255)
    password = models.CharField(max_length=255)

class LMSIntegration(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    apiUrl = models.URLField("API URL")
    # other values

class Assignment(models.Model):
    name = models.CharField("Assignment Name")
    lms = models.ForeignKey(LMSIntegration, on_delete=models.CASCADE)
    due_date = models.DateTimeField("Due Date")
    points = models.PositiveIntegerField("Points")


