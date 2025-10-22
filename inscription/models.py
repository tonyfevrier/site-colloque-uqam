from django.db import models

# Create your models here.
class Inscription(models.Model):
    name = models.TextField(default='')  
    surname = models.TextField(default='')
    gender = models.TextField(default='')
    mail = models.TextField(default='') 
    job = models.TextField(default='') 
    institution = models.TextField(default='')
    teaching_level = models.TextField(default='')
    teaching_subject = models.TextField(default='')
    attendance = models.JSONField(default=[])
    lunches = models.JSONField(default=[])
    role = models.TextField(default='')
    accessibility = models.TextField(default='')
    allergy = models.TextField(default='')


class Session(models.Model):
    id = models.IntegerField(primary_key=True)
    title = models.CharField(max_length=100, default='')
    date = models.CharField(max_length=100, default='')
    time_interval = models.CharField(max_length=50, default='')
    descriptif = models.TextField(default="", blank=True)

"""
class Speaker(models.Model):
    session = models.ForeignKey(Session, on_delete=models.CASCADE)
    name = models.CharField(max_length=50, default='')
    affiliation = models.CharField(max_length=100, default='')
    title = models.CharField(max_length=100, default='')
    summary = models.TextField(default="", blank=True)
"""

class Speaker(models.Model):
    id = models.IntegerField(primary_key=True)
    name = models.TextField(default='')  
    surname = models.TextField(default='')
    affiliation = models.CharField(max_length=100, default='')
    mail = models.TextField(max_length=50, default='') 

class Summary(models.Model):
    id = models.IntegerField(primary_key=True)
    session = models.ForeignKey(Session, on_delete=models.CASCADE)
    speakers = models.ManyToManyField(Speaker, related_name='summaries')
    title = models.CharField(max_length=100, default='')
    content = models.TextField(default="", blank=True)



