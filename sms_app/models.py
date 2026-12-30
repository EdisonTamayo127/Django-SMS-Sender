from django.db import models


class SMSAttempt(models.Model):
    class Status(models.TextChoices):
        SUBMITTED = "submitted", "Submitted"
        FAILED = "failed", "Failed"

    recipient = models.CharField(max_length=20)
    message = models.CharField(max_length=160)
    status = models.CharField(max_length=20, choices=Status.choices)
    provider_sid = models.CharField(max_length=80, blank=True)
    error = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.recipient} - {self.status}"

# Create your models here.
