from django.urls import path
from .views import course_recommendation_view,career_pivot_view,job_recommendation_view

urlpatterns = [
    path("courses/<int:skill_gap_id>/", course_recommendation_view),
    path("career/<int:resume_id>/", career_pivot_view),
    path("jobs/<int:resume_id>/", job_recommendation_view),
]