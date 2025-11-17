from __future__ import absolute_import
import os
from celery import Celery

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'CV_AI_EVALUATOR_FIRST.settings')

app = Celery('CV_AI_EVALUATOR_FIRST')
app.config_from_object('django.conf:settings', namespace='CELERY')
app.autodiscover_tasks()