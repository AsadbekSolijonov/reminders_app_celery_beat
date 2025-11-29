from django.db import models


class Reminder(models.Model):
    email = models.EmailField()
    subject = models.CharField(max_length=255, default='Reminder')
    message = models.TextField()
    send_at = models.DateTimeField()  # qachon yuborish kerak
    sent = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"Reminder to {self.email} at {self.send_at} "
