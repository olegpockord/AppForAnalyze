import os

from celery import Celery
from celery.signals import worker_init



os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'AppForAnalyze.settings')

app = Celery('AppForAnalyze')

app.config_from_object('django.conf:settings', namespace='CELERY')
app.autodiscover_tasks()

@worker_init.connect
def ml_model(**kwargs):
    from common.ml.sentence_transformer_model import get_model
    get_model()