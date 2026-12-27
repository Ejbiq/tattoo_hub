import requests
from celery import shared_task

from .models import Advice
from .services import recommend


@shared_task
def generate_advice(advice_id):
    advice = Advice.objects.select_related("user").get(pk=advice_id)
    try:
        advice.results = recommend(advice.query, advice.budget, advice.user.role)
        advice.status = Advice.Status.DONE
    except (requests.RequestException, ValueError, KeyError):
        advice.status = Advice.Status.FAILED
    advice.save(update_fields=["results", "status"])