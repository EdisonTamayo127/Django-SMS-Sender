# Django SMS Sender

A Django application that sends SMS messages through Twilio. It provides
recipient and message validation, CSRF-protected form handling, provider error
handling, success/failure feedback, and a short SMS attempt history.

## Requirements

- Python 3.10 or later
- Django
- Twilio Python package
- python-dotenv

## Setup

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
python manage.py migrate
python manage.py runserver
```

Open http://127.0.0.1:8000/.

## Twilio configuration

Create a Twilio account, verify or authorize a test recipient where required,
and configure an approved sender or messaging service. Put the real values in
`.env`; never commit `.env` or paste credentials into source code, screenshots,
or the demonstration video.

The application reports that a request was **submitted**, not that final
delivery was confirmed.

## Testing

```powershell
python manage.py test
```

Tests cover required/empty inputs, invalid phone formats, and a mocked Twilio
success response. A real SMS test should use an authorized recipient.

## Known limitations

- Delivery status is not retrieved from Twilio.
- The attempt history is stored locally in SQLite and is not paginated.
