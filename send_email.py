import os
import base64
import mimetypes

from email.message import EmailMessage
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

# If modifying scopes, delete token.json.
SCOPES = ['https://www.googleapis.com/auth/gmail.send']
CREDENTIALS_FILE = 'cs.json'  # downloaded from Google Cloud Console
TOKEN_FILE = 'token.json'

def get_gmail_service():
    creds = None
    if os.path.exists(TOKEN_FILE):
        creds = Credentials.from_authorized_user_file(TOKEN_FILE, SCOPES)
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request=None)  # google-auth will refresh automatically if possible
        else:
            flow = InstalledAppFlow.from_client_secrets_file(CREDENTIALS_FILE, SCOPES)
            creds = flow.run_local_server(port=0)
        # Save the credentials for the next run
        with open(TOKEN_FILE, 'w') as token:
            token.write(creds.to_json())
    service = build('gmail', 'v1', credentials=creds)
    return service

def create_message_with_attachment(sender, to, subject, body_text, file_path):
    message = EmailMessage()
    message['To'] = to
    message['From'] = sender
    message['Subject'] = subject
    message.set_content(body_text)

    if file_path:
        filename = os.path.basename(file_path)
        ctype, encoding = mimetypes.guess_type(file_path)
        if ctype is None:
            ctype = 'application/octet-stream'
        maintype, subtype = ctype.split('/', 1)

        with open(file_path, 'rb') as f:
            file_data = f.read()

        message.add_attachment(file_data,
                               maintype=maintype,
                               subtype=subtype,
                               filename=filename)

    # Gmail API expects base64url encoded message bytes in 'raw'
    raw_bytes = base64.urlsafe_b64encode(message.as_bytes())
    return {'raw': raw_bytes.decode()}

def send_message(service, user_id, message_body):
    # user_id is "me" to indicate the authenticated user
    sent = service.users().messages().send(userId=user_id, body=message_body).execute()
    return sent

if __name__ == '__main__':
    # --- User inputs ---
    SENDER = 'sender.gmail@example.com'   # can usually be "me" or your address
    TO = 'reciever.gmail@example.com'
    SUBJECT = 'This is a test email with attachment (sent via Gmail API)'
    BODY = ' Hello — this message was sent via the Gmail API with an attachment.'
    FILE_PATH = 'tester/test.txt'   # path to attachment; set to None or '' for no attachment

    if not os.path.exists(CREDENTIALS_FILE):
        raise FileNotFoundError(f'Place your OAuth2 credentials.json next to this script as "{CREDENTIALS_FILE}".')

    service = get_gmail_service()
    message = create_message_with_attachment(SENDER, TO, SUBJECT, BODY, FILE_PATH)
    result = send_message(service, 'me', message)
    print('Message Id:', result.get('id'))
