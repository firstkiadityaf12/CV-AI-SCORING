from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Document, Job
from .serializers import UploadSerializer, DocumentSerializer, EvaluateSerializer, JobSerializer
from django.shortcuts import get_object_or_404
from .tasks import evaluate_job_task

class UploadView(APIView):
    def post(self, request):
        s = UploadSerializer(data=request.data)
        s.is_valid(raise_exception=True)

        cv_doc = Document.objects.create(
            file=s.validated_data['cv'],
            doc_type="cv"
        )
        proj_doc = Document.objects.create(
            file=s.validated_data['project'],
            doc_type="project"
        )

        return Response({
            "cv_id": cv_doc.id,
            "project_id": proj_doc.id
        }, status=status.HTTP_201_CREATED)


class EvaluateView(APIView):
    def post(self, request):
        s = EvaluateSerializer(data=request.data)
        s.is_valid(raise_exception=True)

        job = Job.objects.create(
            job_title=s.validated_data['job_title'],
            cv=get_object_or_404(Document, id=s.validated_data['cv_id']),
            project=get_object_or_404(Document, id=s.validated_data['project_id'])
        )

        evaluate_job_task.delay(str(job.id))

        return Response({
            "job_id": str(job.id),
            "status": job.status
        }, status=status.HTTP_202_ACCEPTED)


class ResultView(APIView):
    def get(self, request, id):
        job = get_object_or_404(Job, id=id)
        return Response(JobSerializer(job).data)