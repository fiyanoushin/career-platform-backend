from .models import JobRole, ResumeAnalysis ,SkillGap
from resumes.models import Resume


def calculate_and_store_skill_gap(resume_id, dream_job_name):

    resume = Resume.objects.get(id=resume_id)
    job = JobRole.objects.get(name=dream_job_name)

    resume_text = resume.extracted_text.lower()

    required_skills = job.required_skills

    current_skills = []
    missing_skills = []

    for skill in required_skills:
        if skill.lower() in resume_text:
            current_skills.append(skill)
        else:
            missing_skills.append(skill)

    skill_gap = SkillGap.objects.create(
        resume=resume,
        dream_job=job,
        missing_skills=missing_skills
    )

    return {
        "resume_id": resume.id,
        "dream_job": job.name,
        "current_skills": current_skills,
        "required_skills": required_skills,
        "missing_skills": missing_skills,
        "skill_gap_id": skill_gap.id
    }