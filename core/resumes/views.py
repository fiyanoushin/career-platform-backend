from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Resume
from .serializers import ResumeUploadSerializer
from .services import extract_text

class ResumeUploadView(APIView):
    def post(self, request):
        serializer = ResumeUploadSerializer(data=request.data)

        if serializer.is_valid():
            resume = serializer.save()
            file_path = resume.file.path

            try:
                text = extract_text(file_path)
                resume.extracted_text = text
                resume.save()

                return Response(
                    {"resume_id": resume.id},
                    status=status.HTTP_201_CREATED
                )

            except Exception as e:
                resume.delete()
                return Response({"error": str(e)}, status=400)

        return Response(serializer.errors, status=400)