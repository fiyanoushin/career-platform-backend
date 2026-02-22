import requests
from django.conf import settings

def analyze_resume_with_ai(resume_text):

    response = requests.post(
        f"{settings.AI_SERVICE_URL}/analyze",
        json={"resume_text": resume_text},
        timeout=60
    )

    response.raise_for_status()
    return response.json()