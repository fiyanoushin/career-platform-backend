from django.db import models
from resumes.models import Resume

# Create your models here.

class CareerPath(models.Model):
    resume = models.ForeignKey(Resume, on_delete=models.CASCADE)
    recommended_paths = models.JSONField(default=list)
    approved = models.BooleanField(default=False)

class JobRecommendation(models.Model):
    resume = models.OneToOneField(Resume, on_delete=models.CASCADE)
    jobs = models.JSONField(default=list)        


class Course(models.Model):
    title = models.CharField(max_length=255)
    skill = models.CharField(max_length=255)
    provider = models.CharField(max_length=255)
    url = models.URLField()

    def __str__(self):
        return f"{self.title} ({self.skill})"    
    

class CareerPath(models.Model):
    resume = models.ForeignKey(Resume, on_delete=models.CASCADE)
    recommended_paths = models.JSONField(default=list)
    approved = models.BooleanField(default=False)


class JobPosting(models.Model):
    title = models.CharField(max_length=255)
    company = models.CharField(max_length=255)
    required_skills = models.JSONField()
    location = models.CharField(max_length=255)

    def __str__(self):
        return f"{self.title} at {self.company}"    