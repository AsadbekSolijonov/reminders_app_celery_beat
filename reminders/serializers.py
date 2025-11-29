from rest_framework import serializers

from reminders.models import Reminder


class ReminderSerializer(serializers.ModelSerializer):
    class Meta:
        model = Reminder
        fields = ('id', 'email', 'subject', 'message', 'send_at', 'sent', 'created_at')
        read_only_fields = ('id', 'sent', 'created_at')
