from datetime import datetime, timedelta
import os.path
import dateparser

from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request
from googleapiclient.discovery import build

SCOPES = ['https://www.googleapis.com/auth/calendar']


def get_calendar_service():
    creds = None

    if os.path.exists('token.json'):
        creds = Credentials.from_authorized_user_file('token.json', SCOPES)

    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                'credentials.json', SCOPES)
            creds = flow.run_local_server(port=0)

        with open('token.json', 'w') as token:
            token.write(creds.to_json())

    service = build('calendar', 'v3', credentials=creds)
    return service


def create_event(summary, date_text):

    service = get_calendar_service()

    parsed_date = dateparser.parse(date_text)

    if not parsed_date:
        return "Could not understand the date"

    start_time = parsed_date.isoformat()
    end_time = (parsed_date + timedelta(hours=1)).isoformat()

    event = {
        'summary': summary,
        'start': {'dateTime': start_time, 'timeZone': 'Asia/Karachi'},
        'end': {'dateTime': end_time, 'timeZone': 'Asia/Karachi'},
    }

    event = service.events().insert(calendarId='primary', body=event).execute()

    return f"Event created: {event.get('htmlLink')}"