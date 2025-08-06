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

