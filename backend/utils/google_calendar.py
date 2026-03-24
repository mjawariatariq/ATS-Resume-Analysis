# Integrates with Google Calendar API to:

# Schedule interviews

# Send invites

# backend/utils/google_calendar.py

from google.oauth2 import service_account
from googleapiclient.discovery import build
from datetime import datetime, timedelta
import pytz

SCOPES = ['https://www.googleapis.com/auth/calendar']
SERVICE_ACCOUNT_FILE = 'google_credentials.json'
CALENDAR_ID = 'mjawariatariq@gmail.com'  # Replace with actual calendar ID

credentials = service_account.Credentials.from_service_account_file(
    SERVICE_ACCOUNT_FILE, scopes=SCOPES
)

def schedule_interview(candidate_email, interviewer_email, date_time, duration_minutes=30):
    service = build('calendar', 'v3', credentials=credentials)

    start = datetime.fromisoformat(date_time)
    end = start + timedelta(minutes=duration_minutes)

    timezone = 'Asia/Karachi'
    event = {
        'summary': 'Job Interview',
        'description': 'Interview scheduled via Resume Analysis System',
        'start': {
            'dateTime': start.isoformat(),
            'timeZone': timezone,
        },
        'end': {
            'dateTime': end.isoformat(),
            'timeZone': timezone,
        },
        'attendees': [
            {'email': candidate_email},
            {'email': interviewer_email},
        ],
        'reminders': {
            'useDefault': True,
        },
    }

    event_result = service.events().insert(calendarId=CALENDAR_ID, body=event).execute()
    return event_result.get('htmlLink')
