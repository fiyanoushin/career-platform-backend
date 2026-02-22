from resumes.models import Resume
from recommendations.models import CareerPath


def predict_career_paths(resume_id):

    resume = Resume.objects.get(id=resume_id)
    resume_text = resume.extracted_text.lower()

    recommendations = []

    if "django" in resume_text or "fastapi" in resume_text:
        recommendations.append("Full Stack Developer")
        recommendations.append("Software Engineer")

    if "docker" in resume_text or "aws" in resume_text:
        recommendations.append("DevOps Engineer")
        recommendations.append("Cloud Engineer")

    if "machine learning" in resume_text or "vector" in resume_text:
        recommendations.append("AI Engineer")

   
    recommendations = list(set(recommendations))

    career_path = CareerPath.objects.create(
        resume=resume,
        recommended_paths=recommendations
    )

    return {
        "resume_id": resume.id,
        "recommended_paths": recommendations,
        "career_path_id": career_path.id
    }