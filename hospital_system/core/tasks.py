from celery import shared_task
import time

@shared_task
def send_email_task(email):
    time.sleep(5)
    return "Email Sent Successfully"