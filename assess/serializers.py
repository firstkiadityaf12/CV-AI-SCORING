from rest_framework import serializers
from .models import Document, Job

class UploadSerializer(serializers.Serializer):
    cv = serializers.FileField()
    project = serializers.FileField()

class DocumentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Document
        fields = '__all__'

class EvaluateSerializer(serializers.ModelSerializer):
    job_title = serializers.CharField(max_length=255) 
    cv_id = serializers.UUIDField() 
    project_id = serializers.UUIDField() 

    class Meta:
        model = Job 
        fields = ['job_title', 'cv_id', 'project_id']

class JobSerializer(serializers.ModelSerializer):
    class Meta:
        model = Job
        fields = '__all__'