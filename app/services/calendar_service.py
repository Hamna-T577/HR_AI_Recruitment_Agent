from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
import os

from google.oauth2.credentials import Credentials
from google.auth.transport.requests import Request


SCOPES = [
    "https://www.googleapis.com/auth/calendar"
]


class CalendarService:

    def get_service(self):

        creds = None

        if os.path.exists("token.json"):

            creds = Credentials.from_authorized_user_file(
                "token.json",
                SCOPES
            )

        if not creds or not creds.valid:

            if (
                creds
                and creds.expired
                and creds.refresh_token
            ):

                creds.refresh(
                    Request()
                )

            else:

                flow = InstalledAppFlow.from_client_secrets_file(
                    "credentials.json",
                    SCOPES
                )

                creds = flow.run_local_server(
                    port=0
                )

            with open(
                "token.json",
                "w"
            ) as token:

                token.write(
                    creds.to_json()
                )

        service = build(
            "calendar",
            "v3",
            credentials=creds
        )

        return service

    def create_event(
        self,
        candidate_email
    ):

        service = self.get_service()

        event = {

            "summary":
            "HR Interview",

            "start": {
                "dateTime":
                "2026-06-20T10:00:00",
                "timeZone":
                "Asia/Kolkata"
            },

            "end": {
                "dateTime":
                "2026-06-20T10:30:00",
                "timeZone":
                "Asia/Kolkata"
            },

            "attendees": [
                {
                    "email":
                    candidate_email
                }
            ]
        }

        event = service.events().insert(
            calendarId="primary",
            body=event,
            sendUpdates="all"
        ).execute()

        return event