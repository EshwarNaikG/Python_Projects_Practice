import tkinter as tk
from tkcalendar import Calendar
import datetime

# Google imports
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
import os

SCOPES = ['https://www.googleapis.com/auth/calendar.readonly']


# ---------------- GOOGLE AUTH ----------------
def get_google_service():
    creds = None

    if os.path.exists('token.json'):
        creds = Credentials.from_authorized_user_file('token.json', SCOPES)

    if not creds or not creds.valid:
        flow = InstalledAppFlow.from_client_secrets_file(
            'credentials.json', SCOPES)
        creds = flow.run_local_server(port=0)

        with open('token.json', 'w') as token:
            token.write(creds.to_json())

    service = build('calendar', 'v3', credentials=creds)
    return service


# ---------------- LOAD EVENTS ----------------
def load_events():
    try:
        service = get_google_service()

        now = datetime.datetime.utcnow().isoformat() + 'Z'
        events_result = service.events().list(
            calendarId='primary',
            timeMin=now,
            maxResults=10,
            singleEvents=True,
            orderBy='startTime'
        ).execute()

        events = events_result.get('items', [])

        event_box.delete(0, tk.END)

        if not events:
            event_box.insert(tk.END, "No upcoming events found.")
            return

        for event in events:
            start = event['start'].get('dateTime', event['start'].get('date'))
            title = event.get('summary', 'No Title')
            event_box.insert(tk.END, f"{start[:10]} — {title}")

    except Exception as e:
        event_box.delete(0, tk.END)
        event_box.insert(tk.END, f"Error: {str(e)}")


# ---------------- GUI ----------------
root = tk.Tk()
# root.title("Google Calendar Sync App")
root.title("https://calendarific.com/api/v2")
root.geometry("400x500")

title = tk.Label(root, text="Calendar + Google Sync",
                 font=("Arial", 16, "bold"))
title.pack(pady=10)

cal = Calendar(root, selectmode="day", date_pattern="dd-mm-yyyy")
cal.pack(pady=10)

sync_btn = tk.Button(root, text="Load Google Events",
                     command=load_events, width=25)
sync_btn.pack(pady=10)

event_box = tk.Listbox(root, width=45, height=12)
event_box.pack(pady=10)

root.mainloop()