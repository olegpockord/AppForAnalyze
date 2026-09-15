"""
WSGI config for AppForAnalyze project.

It exposes the WSGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/5.2/howto/deployment/wsgi/
"""

import os

from django.core.wsgi import get_wsgi_application
from common.ml.sentence_transformer_model import get_model

get_model()

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'AppForAnalyze.settings')

application = get_wsgi_application()
