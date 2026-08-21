from django.db import models

class Job(models.Model):
    job_title = models.CharField(max_length=100)
    required_skills = models.TextField()
    description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.job_title