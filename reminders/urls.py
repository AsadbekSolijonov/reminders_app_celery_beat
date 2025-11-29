from django.urls import path
from reminders.views import ReminderListCreateView, ReminderRetrieveUpdateView

urlpatterns = [
    path('reminders', ReminderListCreateView.as_view(), name='reminder-list-create'),
    path('reminders/<int:pk>', ReminderRetrieveUpdateView.as_view(), name='reminder-retrieve-update'),
]
