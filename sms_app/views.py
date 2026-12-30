import logging

from django.conf import settings
from django.contrib import messages
from django.shortcuts import redirect, render

from .forms import SMSForm
from .models import SMSAttempt

logger = logging.getLogger(__name__)


def sms_compose(request):
    form = SMSForm(request.POST or None)
    attempts = SMSAttempt.objects.all()[:10]

    if request.method == "POST" and form.is_valid():
        recipient = form.cleaned_data["recipient"]
        message_text = form.cleaned_data["message"]

        try:
            account_sid = settings.TWILIO_ACCOUNT_SID
            auth_token = settings.TWILIO_AUTH_TOKEN
            from_number = settings.TWILIO_FROM_NUMBER
            if not all((account_sid, auth_token, from_number)):
                raise RuntimeError("SMS provider configuration is incomplete.")

            from twilio.rest import Client

            client = Client(account_sid, auth_token)
            sent_message = client.messages.create(
                body=message_text,
                from_=from_number,
                to=recipient,
            )
            SMSAttempt.objects.create(
                recipient=recipient,
                message=message_text,
                status=SMSAttempt.Status.SUBMITTED,
                provider_sid=sent_message.sid,
            )
            messages.success(
                request,
                "SMS request submitted successfully. Delivery is not yet confirmed.",
            )
            return redirect("sms_app:compose")
        except Exception as exc:
            logger.exception("SMS provider request failed")
            SMSAttempt.objects.create(
                recipient=recipient,
                message=message_text,
                status=SMSAttempt.Status.FAILED,
                error="SMS provider request failed.",
            )
            messages.error(
                request,
                "The SMS could not be submitted. Check the recipient, provider "
                "configuration, network connection, and try again.",
            )

    return render(
        request,
        "sms_app/compose.html",
        {"form": form, "attempts": attempts},
    )

# Create your views here.
