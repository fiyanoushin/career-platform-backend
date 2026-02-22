from recommendations.models import Course
from analysis.models import SkillGap


def recommend_courses_for_skill_gap(skill_gap_id):

    skill_gap = SkillGap.objects.get(id=skill_gap_id)

    recommended = []

    for skill in skill_gap.missing_skills:
        courses = Course.objects.filter(skill__iexact=skill)
        for course in courses:
            recommended.append({
                "title": course.title,
                "skill": course.skill,
                "provider": course.provider,
                "url": course.url
            })

    return {
        "skill_gap_id": skill_gap.id,
        "dream_job": skill_gap.dream_job.name,
        "missing_skills": skill_gap.missing_skills,
        "recommended_courses": recommended
    }