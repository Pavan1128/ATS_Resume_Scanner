from django.db import models

class Resume(models.Model):
    name = models.CharField(max_length=100)
    resume = models.FileField(upload_to='resumes/')
    resume_text = models.TextField(blank=True, null=True)
    ats_score = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True, null=True)

class Student(models.Model):
    username = models.CharField(max_length=100)
    password = models.CharField(max_length=100)

    def __str__(self):
        return self.username
class Employee(models.Model):
    username = models.CharField(max_length=100)
    password = models.CharField(max_length=100)

    def __str__(self):
        return self.username

