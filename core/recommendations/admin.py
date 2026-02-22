from django.contrib import admin
from .models import Course, CareerPath, JobPosting, JobRecommendation

admin.site.register(Course)
admin.site.register(CareerPath)
admin.site.register(JobPosting)
admin.site.register(JobRecommendation)