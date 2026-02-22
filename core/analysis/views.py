from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from resumes.models import Resume
from .models import ResumeAnalysis
from .services import analyze_resume_with_ai
from rest_framework.decorators import api_view
from .skill_gap_service import calculate_and_store_skill_gap


class AnalyzeResumeView(APIView):
    def post(self, request, resume_id):

        try:
            resume = Resume.objects.get(id=resume_id)
        except Resume.DoesNotExist:
            return Response({"error": "Resume not found"}, status=404)

        ai_result = analyze_resume_with_ai(resume.extracted_text)

        if "error" in ai_result:
            return Response(ai_result, status=500)

        analysis, created = ResumeAnalysis.objects.update_or_create(
            resume=resume,
            defaults={
                "summary": ai_result.get("summary", ""),
                "strengths": ai_result.get("strengths", []),
                "weaknesses": ai_result.get("weaknesses", []),
                "missing_keywords": ai_result.get("missing_keywords", []),
                "ats_score": ai_result.get("ats_score", 0),
                "improvement_suggestions": ai_result.get("improvement_suggestions", [])
            }
        )

        return Response(
            {
                "message": "Analysis completed",
                "analysis_id": analysis.id
            },
            status=status.HTTP_201_CREATED
        )


@api_view(["POST"])
def skill_gap_view(request, resume_id):

    dream_job = request.data.get("dream_job")

    if not dream_job:
        return Response({"error": "dream_job required"}, status=400)

    try:
        result = calculate_and_store_skill_gap(resume_id, dream_job)
        return Response(result, status=201)
    except Exception as e:
        return Response({"error": str(e)}, status=400)