from rest_framework import generics

from reminders.models import Reminder
from reminders.serializers import ReminderSerializer


class ReminderListCreateView(generics.ListCreateAPIView):
    queryset = Reminder.objects.all()
    serializer_class = ReminderSerializer


class ReminderRetrieveUpdateView(generics.RetrieveUpdateAPIView):
    queryset = Reminder.objects.all()
    serializer_class = ReminderSerializer
