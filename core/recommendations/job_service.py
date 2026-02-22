from resumes.models import Resume
from recommendations.models import JobPosting, JobRecommendation
from .market_weights import MARKET_SKILL_WEIGHTS


def recommend_jobs(resume_id, min_match=50):

    resume = Resume.objects.get(id=resume_id)
    resume_text = resume.extracted_text.lower()

    jobs = JobPosting.objects.all()
    matched_jobs = []

    for job in jobs:

        required_skills = job.required_skills
        if not required_skills:
            continue

        total_weight = 0
        earned_weight = 0
        matched_skills = []

        for skill in required_skills:
            weight = MARKET_SKILL_WEIGHTS.get(skill, 1)
            total_weight += weight

            if skill.lower() in resume_text:
                earned_weight += weight
                matched_skills.append(skill)

        match_percentage = int((earned_weight / total_weight) * 100)

        if match_percentage >= min_match:
            matched_jobs.append({
                "title": job.title,
                "company": job.company,
                "location": job.location,
                "match_percentage": match_percentage,
                "matched_skills": matched_skills
            })

    matched_jobs = sorted(
        matched_jobs,
        key=lambda x: x["match_percentage"],
        reverse=True
    )

    recommendation, created = JobRecommendation.objects.update_or_create(
        resume=resume,
        defaults={"jobs": matched_jobs}
    )

    return {
        "resume_id": resume.id,
        "recommended_jobs": matched_jobs,
        "recommendation_id": recommendation.id
    }