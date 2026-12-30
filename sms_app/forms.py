import re

from django import forms


class SMSForm(forms.Form):
    recipient = forms.CharField(
        label="Recipient phone number",
        max_length=20,
        widget=forms.TextInput(
            attrs={"placeholder": "+639171234567", "autocomplete": "tel"}
        ),
    )
    message = forms.CharField(
        label="Message",
        max_length=160,
        widget=forms.Textarea(
            attrs={"placeholder": "Type your SMS message...", "rows": 5}
        ),
    )

    def clean_recipient(self):
        recipient = self.cleaned_data["recipient"].strip()
        if not re.fullmatch(r"\+[1-9]\d{7,14}", recipient):
            raise forms.ValidationError(
                "Enter a valid international phone number starting with + and country code."
            )
        return recipient

    def clean_message(self):
        message = self.cleaned_data["message"].strip()
        if not message:
            raise forms.ValidationError("Message cannot be empty.")
        return message
