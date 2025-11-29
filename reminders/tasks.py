import logging
from datetime import datetime, timezone, timedelta

from celery import shared_task
from django.conf import settings
from django.core.mail import send_mail
from django.db import transaction

from config.data import secret
from .models import Reminder


@shared_task
def send_reminder(reminder_id: int):
    """Bitta reminderni email orqali yuboradigan backgraoun task."""

    try:
        reminder = Reminder.objects.get(id=reminder_id, sent=False)
    except Reminder.DoesNotExist:
        return "Reminder not foun or already sent"

    subject = reminder.subject
    message = reminder.message
    from_email = secret.DEFAULT_FROM_EMAIL
    recipient_list = [reminder.email]

    # Real email yuborish
    send_mail(
        subject=subject,
        message=message,
        from_email=from_email,
        recipient_list=recipient_list,
        fail_silently=False,

    )
    reminder.sent = True
    reminder.save(update_fields=['sent'])

    return f"Reminder {reminder.id} sent to {reminder.email}"


@shared_task
def check_due_reminders():
    """Celery Beat har daqiqada chaqiriladi:
    send_at <= hozir bo'lgan, sent=False bo'lgan reminderlarni topadi
    va har biri uchun send_reminder taskini ishga tushuradi."""
    now = datetime.now(timezone.utc)

    with transaction.atomic():
        due_reminders = Reminder.objects.select_for_update().filter(sent=False, send_at__lte=now)
        count = due_reminders.count()
        for reminder in due_reminders:
            send_reminder.delay(reminder.id)

    return f"{count} due reminders queued"


@shared_task
def cleanup_old_reminders(days: int = 30):
    """Har soat (yoki kun) eski reminderlarni o'chirish misoli."""
    thredshold = datetime.now(timezone.utc) - timedelta(days=days)
    deleted, _ = Reminder.objects.filter(sent=True, created_at__lt=thredshold).delete()
    return f"Deleted {deleted} old reminders"


@shared_task
def send_daily_summary():
    """Har kuni tun soat 03:00 da ishfa tushadigan misol.
    bu yerda, masalan, admin emailiga kun davomida yuborilgan
    reminderlarni sonini yuborish mumkin."""
    now = datetime.now(timezone.utc)
    # real logika: so'nnggi 24 soatdagi statistikani hissoblash
    logging.info("[DAILY SUMMARY] %s", now.isoformat())
    return "Daily summary done"


@shared_task
def every_two_days_task():
    """Kun ora bajariladigan background task misoli."""
    now = datetime.now(timezone.utc)
    logging.info("[EVERY TWO DAYS TASK] %s", now.isoformat())
    return "Every two days task done"


@shared_task
def weekly_monday_9am():
    """Haftasiga bir marta (dushanba 9:00) bajariladigan task."""
    now = datetime.now(timezone.utc)
    logging.info("[WEEKLY TASK DONE 9AM] %s", now.isoformat())
    return "Weekly task done"


@shared_task
def yearly_jan1_task():
    """Yilda bir marta (1-yanvar) bajariladigan task."""
    now = datetime.now(timezone.utc)
    logging.info("[YEALY JAN1 TASK] %s", now.isoformat())
    return "Yearly task done"
