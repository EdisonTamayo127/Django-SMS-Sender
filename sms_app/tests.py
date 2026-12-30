from unittest.mock import patch

from django.test import TestCase
from django.urls import reverse

from .models import SMSAttempt


class SMSComposeTests(TestCase):
    def test_empty_inputs_are_rejected(self):
        response = self.client.post(
            reverse("sms_app:compose"), {"recipient": "", "message": ""}
        )
        self.assertContains(response, "This field is required.")
        self.assertEqual(SMSAttempt.objects.count(), 0)

    def test_invalid_phone_number_is_rejected(self):
        response = self.client.post(
            reverse("sms_app:compose"),
            {"recipient": "09171234567", "message": "Test"},
        )
        self.assertContains(response, "Enter a valid international phone number")
        self.assertEqual(SMSAttempt.objects.count(), 0)

    @patch("twilio.rest.Client")
    def test_successful_provider_request_is_recorded(self, client_class):
        client_class.return_value.messages.create.return_value.sid = "SM123"
        with self.settings(
            TWILIO_ACCOUNT_SID="AC123",
            TWILIO_AUTH_TOKEN="token",
            TWILIO_FROM_NUMBER="+15005550006",
        ):
            response = self.client.post(
                reverse("sms_app:compose"),
                {"recipient": "+639171234567", "message": "Test message"},
            )
        self.assertRedirects(response, reverse("sms_app:compose"))
        attempt = SMSAttempt.objects.get()
        self.assertEqual(attempt.status, SMSAttempt.Status.SUBMITTED)
        self.assertEqual(attempt.provider_sid, "SM123")

# Create your tests here.
