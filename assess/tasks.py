from celery import shared_task
from django.utils import timezone
from .models import Job, Document
from .utils import extract_text_from_pdf
from .llm_client import call_llm

MAX_PROMPT_CHARS = 20000 

@shared_task(bind=True)
def evaluate_job_task(self, job_id):
    job = Job.objects.get(id=job_id)

    job.status = "processing"
    job.started_at = timezone.now()
    job.save()

    try:
        for doc in (job.cv, job.project):
            if not doc.text_extracted:
                text = extract_text_from_pdf(doc.file.path)
                doc.text_extracted = text
                doc.save()

        cv_text = job.cv.text_extracted[:MAX_PROMPT_CHARS]
        project_text = job.project.text_extracted[:MAX_PROMPT_CHARS]
        
        if len(job.cv.text_extracted) > MAX_PROMPT_CHARS:
             cv_text += "\n[...Teks CV dipotong karena terlalu panjang...]"
        
        if len(job.project.text_extracted) > MAX_PROMPT_CHARS:
             project_text += "\n[...Teks Proyek dipotong karena terlalu panjang...]"
        
        prompt = f"""
Evaluate CV and Project for job title: {job.job_title}

CV:
{cv_text}

Project:
{project_text}

Return JSON:
{{
  "cv_match_rate": 0-1,
  "cv_feedback": "string",
  "project_score": 1-5,
  "project_feedback": "string",
  "overall_summary": "3-5 sentences"
}}
"""

        llm_result = call_llm(prompt)

        job.result = llm_result
        job.status = "completed"
        job.finished_at = timezone.now()
        job.save()

    except Exception as e:
        job.status = "failed"
        job.error_message = str(e)
        job.finished_at = timezone.now()
        job.save()

        raise