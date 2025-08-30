from django.shortcuts import render, redirect
from inscription.models import Inscription
from django.urls import reverse
from inscription.models import Inscription

import json

# Create your views here.
def index(request):
    return render(request, "index.html")

def register(request):
    Inscription.objects.create(name = request.POST["name"],
                               surname = request.POST["surname"],
                               gender = request.POST["gender"],
                               mail =  request.POST["mail"],
                               job =  request.POST["job"],
                               institution = request.POST["institution"],
                               teaching_level = request.POST["teaching-level"],
                               teaching_subject = request.POST["teaching-subject"],
                               attendance = request.POST.getlist("attendance"),
                               lunches = request.POST.getlist("lunches"),
                               role = request.POST["role"],
                               accessibility = request.POST["accessibility"],
                               allergy = request.POST["allergy"]
    )
    last_inscription = Inscription.objects.last()
    other_gender = request.POST.get("other-gender")
    other_job = request.POST.get("other-job")
    if last_inscription.gender == "Autre" and other_gender is not None:
        last_inscription.gender = other_gender
    if last_inscription.job == "Autre" and other_job is not None:
        last_inscription.job = other_job
    last_inscription.save()

    return redirect(reverse("registered"))

def registered(request):
    return render(request, "success.html")
    
def program(request):
    return render(request, "programme.html")

