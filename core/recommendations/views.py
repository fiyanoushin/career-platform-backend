from rest_framework.decorators import api_view
from rest_framework.response import Response
from .course_service import recommend_courses_for_skill_gap
from .career_service import predict_career_paths
from .job_service import recommend_jobs

@api_view(["GET"])
def course_recommendation_view(request, skill_gap_id):

    try:
        result = recommend_courses_for_skill_gap(skill_gap_id)
        return Response(result)
    except Exception as e:
        return Response({"error": str(e)}, status=400)
    


@api_view(["POST"])
def career_pivot_view(request, resume_id):

    try:
        result = predict_career_paths(resume_id)
        return Response(result, status=201)
    except Exception as e:
        return Response({"error": str(e)}, status=400)    
    

@api_view(["POST"])
def job_recommendation_view(request, resume_id):

    try:
        min_match = request.data.get("min_match", 50)
        result = recommend_jobs(resume_id, min_match=min_match)
        return Response(result, status=201)
    except Exception as e:
        return Response({"error": str(e)}, status=400)
