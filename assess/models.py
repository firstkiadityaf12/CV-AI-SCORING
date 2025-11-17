from django.db import models
import uuid

def upload_to(instance, filename):
    return f'uploads/{instance.id}/{filename}'

class Document(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    file = models.FileField(upload_to=upload_to)
    doc_type = models.CharField(max_length=50)  
    uploaded_at = models.DateTimeField(auto_now_add=True)
    text_extracted = models.TextField(null=True, blank=True)

    def __str__(self):
        return f"{self.doc_type} - {self.id}"

class Job(models.Model):
    STATUS_CHOICES = [
        ('queued', 'queued'),
        ('processing', 'processing'),
        ('completed', 'completed'),
        ('failed', 'failed'),
    ]

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    job_title = models.CharField(max_length=255)
    cv = models.ForeignKey(Document, related_name='job_cv', on_delete=models.CASCADE)
    project = models.ForeignKey(Document, related_name='job_project', on_delete=models.CASCADE)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='queued')

    result = models.JSONField(null=True, blank=True)
    error_message = models.TextField(null=True, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    started_at = models.DateTimeField(null=True, blank=True)
    finished_at = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return f"Job {self.id}"