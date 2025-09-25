import re 
import base64
from bs4 import BeautifulSoup
from auth import authenticate
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
from tqdm import tqdm

class GmailApi:
	def __init__(self):
		# alternatively, we could pass credentials to constructor
		# to decouple the code.
		creds = authenticate()
		self.service = build("gmail", "v1", credentials=creds)

	def find_emails(self):
		request = (
			self.service.users()
			.messages()
			.list(userId="me", maxResults=500)
		)

		result = self._execute_request(request)
		try:
			messages = result["messages"]
			# print(f"Retrieved messages matching the '{sender}' query: {messages}")
		except KeyError:
			print(f"No messages found")
			messages = []

		return messages

	def get_email(self, email_id: str):

		request = self.service.users().messages().get(userId="me", id=email_id)
		result = self._execute_request(request)

		# tqdm.write(str(result['payload']['mimeType']))


		if result['payload']['mimeType'] in ['text/plain', 'text/html']:
			content = result['payload']['body']['data']
		elif re.match('^multipart/.*', result['payload']['mimeType']) != None:
			# tqdm.write(str(result['payload']['parts'][0]['body']['data'])+'\n')
			for part in result['payload']['parts']:
				if part['mimeType'] in ['text/plain','text/html']:
					content = part['body']['data']
					content = content.replace("-", "+").replace("_", "/")
					decoded = base64.b64decode(content).decode("utf-8")
					return decoded
				else:
					# todo: need loop to go through parts to find the first text/plain or text/html of email if inner mimeType is still multipart

		# print(result['payload']['mimeType'])

		# tqdm.write(str(result['payload']['mimeType']))
		# if result['payload']['mimeType'] == 'multipart/related':
		# 	tqdm.write(str(result['payload']['parts'][0]))

		# if result['payload']['mimeType'] == 'multipart/alternative':
		# 	content = result["payload"]["parts"][0]["body"]["data"]
		# elif result['payload']['mimeType'] == 'multipart/related':
		# 	content = result['payload']['parts'][0]['body']['data']
		# elif result['payload']['mimeType'] == 'multipart/mixed':			
		# 	# tqdm.write(str(len(result['payload']['parts'][0])))
		# 	content = result['payload']['parts'][0]['parts'][0]['body']['data']
		# elif result['payload']['mimeType'] in ['text/plain', 'text/html']:
		# 	content = result['payload']['body']['data']
		# else:
		# 	tqdm.write(str(result['payload']['mimeType']))

		content = content.replace("-", "+").replace("_", "/")
		decoded = base64.b64decode(content).decode("utf-8")

		return decoded


	@staticmethod
	def _execute_request(request):
		try:
			return request.execute()
		except HttpError as e:
			print(f"An error occurred: {e}")
			raise RuntimeError(e)
		