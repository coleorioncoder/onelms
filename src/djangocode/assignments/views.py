from django.shortcuts import render
from django.http import HttpResponse, HttpResponseRedirect

from .models import Assignment

# Create your views here.
def addAssignment(request):
    return HttpResponseRedirect("/dashboard")

