import os.path

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from pathlib import Path

SCOPES = ["https://www.googleapis.com/auth/gmail.readonly"]

FILE_PATH = os.path.dirname(os.path.realpath(__file__))
TOKEN_PATH = str(Path(FILE_PATH, "token.json"))
CREDENTIALS_PATH = str(Path(FILE_PATH, "credentials.json"))


def authenticate():
	creds = None

	if os.path.exists("token.json"):
		creds = Credentials.from_authorized_user_file("token.json", SCOPES)

	if not creds or not creds.valid:
		if creds and creds.expired and creds.refresh_token:
			creds.refresh(Request())
		else:
			flow = InstalledAppFlow.from_client_secrets_file(
				"./credentials.json", SCOPES
			)
			creds = flow.run_local_server(port=0)

		with open("token.json", "w") as token:
			token.write(creds.to_json())
	
	return creds