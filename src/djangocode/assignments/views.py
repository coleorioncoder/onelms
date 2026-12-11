from django.shortcuts import render
from django.http import HttpResponse, HttpResponseRedirect, HttpRequest
from datetime import datetime, date, timezone
from zoneinfo import ZoneInfo

from .models import Assignment
from onelms_app.models import UserClass

# Create your views here.

# handle a user request to add an assignment from somewhere other than a linked LMS
def addAssignment(request : HttpRequest):
    # newAssignmentName = ""
    if request.method == "POST":
        print(request.POST)
        newAssignmentName = request.POST["name"]
        newAssignmentDueDate = datetime.fromisoformat(request.POST["due_date"]).replace(tzinfo=ZoneInfo(request.POST["usertz"])) if request.POST["due_date"] != "" else None
        newAssignmentPoints = int(request.POST["points"]) if request.POST["points"] != "" else None
        # print(newAssignmentName, newAssignmentDueDate.astimezone(timezone.utc), newAssignmentPoints)
        # newAssignmentDueDate = 
        newAssignment = Assignment(user=request.user, name=newAssignmentName, due_date=newAssignmentDueDate, points=newAssignmentPoints)
        # if request.POST["course"] != "":
        #     newAssignment.user_class = UserClass.objects.get(class_id=request.POST["course"])
        newAssignment.save()
        



    return HttpResponseRedirect("/dashboard")

