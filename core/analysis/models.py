from django.db import models
from resumes.models import Resume

# Create your models here.

class ResumeAnalysis(models.Model):
    resume = models.OneToOneField(Resume, on_delete=models.CASCADE)
    summary = models.TextField()
    strengths = models.JSONField(default=list)
    weaknesses = models.JSONField(default=list)
    missing_keywords = models.JSONField(default=list)
    ats_score = models.IntegerField()
    improvement_suggestions = models.JSONField(default=list)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Analysis for Resume {self.resume.id}"
    
class JobRole(models.Model):
    name = models.CharField(max_length=255, unique=True)
    required_skills = models.JSONField()

    def __str__(self):
        return self.name    
    

class SkillGap(models.Model):
    resume = models.ForeignKey(Resume, on_delete=models.CASCADE)
    dream_job = models.ForeignKey(JobRole, on_delete=models.CASCADE)
    missing_skills = models.JSONField(default=list)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.resume.id} - {self.dream_job.name}"    