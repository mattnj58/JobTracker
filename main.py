import os
from dotenv import load_dotenv
from tqdm import tqdm
import os.path
import requests
import email 
import base64
from client import *
from bs4 import BeautifulSoup
from google import genai

load_dotenv()

GEMINI_API_KEY = os.getenv('GEMINI_KEY')


def main():
	global GEMINI_API_KEY

	gclient = genai.Client(api_key=GEMINI_API_KEY)

	rejection_phrases = ['we’ve decided to pursue other candidates', 'regret', 'not been selected']
	interview_phrases = ['']
	offer_phrases = ['Offer']

	status = -1

	# response = gclient.models.generate_content(
	# 	model="gemini-2.5-flash", contents="Give me a list of keywords for a job offer, rejection, or indication for the next steps in the interview process"
	# )

	# print(response.text)

	try:
		client = GmailApi()
		
		emails = client.find_emails()
		email_ids = [email['id'] for email in emails]
		content = [client.get_email(email_id) for email_id in tqdm(email_ids)]

		for email in content:
			for words in email:
				if words in rejection_phrases:
					status = 0
				elif words in interview_phrases:
					status = 1
				elif words in offer_phrases:
					status = 2

			match status:
				case 0:
					print('Reject')
				case 1:
					print('Interview')
				case 2:
					print('Offer')
				# case _:
				# 	print('Other')


			# response = gclient.models.generate_content(
    		# 	# model="gemini-2.5-flash", contents=f"In one word tell me if it's a rejection email, a new job that I applied to, the next step in an interview, or an offer \n{email}"
    		# 	model="gemini-2.5-flash", contents=f"In one word, is this an reject email, job offer, or indication for the next steps in teh interview process {email}"
			# )
			# print(response.text)

	except KeyboardInterrupt:
		print('\nExiting')
		exit()


if __name__ == "__main__":
	main()