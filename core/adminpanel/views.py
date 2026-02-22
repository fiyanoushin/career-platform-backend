from rest_framework.decorators import api_view
from rest_framework.response import Response
from resumes.models import Resume
from analysis.models import SkillGap
from recommendations.models import JobRecommendation
from rest_framework.decorators import permission_classes
from rest_framework.permissions import IsAdminUser
from django.contrib.auth import authenticate, login
from rest_framework import status

@api_view(["POST"])
def admin_login(request):
    username = request.data.get("username")
    password = request.data.get("password")

    user = authenticate(request, username=username, password=password)

    if user is not None and user.is_staff:
        login(request, user)
        return Response({"message": "Login successful"})
    else:
        return Response(
            {"error": "Invalid credentials"},
            status=status.HTTP_401_UNAUTHORIZED
        )

@api_view(["GET"])
@permission_classes([IsAdminUser])
def system_metrics(request):

    total_resumes = Resume.objects.count()
    total_skill_gaps = SkillGap.objects.count()
    total_job_recommendations = JobRecommendation.objects.count()

    return Response({
        "total_resumes": total_resumes,
        "total_skill_gaps": total_skill_gaps,
        "total_job_recommendations": total_job_recommendations
    })

