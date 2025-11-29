from django.contrib import admin

from reminders.models import Reminder


@admin.register(Reminder)
class ReminderAdmin(admin.ModelAdmin):
    list_display = ("id", "email", "subject", "send_at", "sent", "created_at")
    list_filter = ("sent", "send_at", "created_at")
    search_fields = ("email", "subject", "message")
