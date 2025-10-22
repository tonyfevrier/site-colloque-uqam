from django.shortcuts import render, redirect
from inscription.models import Inscription
from django.urls import reverse
from django.http import JsonResponse
from inscription.models import Inscription, Session, Summary, Speaker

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

def program_factorized(request):
    friday_sessions = Session.objects.filter(date="Vendredi 14 novembre")
    saturday_sessions = Session.objects.filter(date="Samedi 15 novembre")
    context = {"friday_sessions": friday_sessions,
               "saturday_sessions": saturday_sessions}
    return render(request, "programme_factorized.html", context=context)

def summary(request): 
    data = json.loads(request.body)
    session = Session.objects.get(id=data["id"])
    summaries = get_summaries_of_(session)
 
    session_data = {
        "session": {
            "id": session.id,
            "title": session.title,
            "date": session.date,
            "time_interval": session.time_interval,
            "descriptif": session.descriptif
        },
        "summaries": summaries
    }

    return JsonResponse(session_data)

def get_summaries_of_(session):
    summaries = Summary.objects.filter(session=session)

    summaries_data = {}
    for summary in summaries:
        speakers = get_speakers_of_(summary)

        summaries_data[summary.id]= {
            "title": summary.title,
            "content": summary.content,
            "speakers_data": speakers
        }
    return summaries_data

def get_speakers_of_(summary):
    speakers_object = summary.speakers_object

    speakers = [
        {
            "name": speaker.name,
            "surname": speaker.surname,
            "affiliation": speaker.affiliation,
            "mail": speaker.mail
        } 
        for speaker in speakers_object
    ]
    return speakers