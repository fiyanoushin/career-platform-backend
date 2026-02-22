from django.urls import path
from .views import AnalyzeResumeView,skill_gap_view

urlpatterns = [
    path("<int:resume_id>/analyze/", AnalyzeResumeView.as_view()),
    path("<int:resume_id>/skill-gap/", skill_gap_view),
]
