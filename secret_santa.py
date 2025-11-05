import numpy as np

from typing import List 

import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

import _private

NAMES = _private.NAMES
EMAILS = _private.EMAILS

EMAIL_TEXT = (
	"Hola {}! \n\n"
	"Te toco {} para el Secret Santa de la fam Montealegre!\n\n"
	"It's beginning to feel a lot like christmas... >:-)"
	"\n\n---\n"
	"Atte: ILEMAUZAR. 93. HAIL THE FALLEN ANGELS"
)

def ss_raffle(names: List[str] = NAMES):
	n = len(names)
	rng = np.random.default_rng()
	permutation = rng.permutation(n)
	while (
		any([
			permutation[i] == i 
			for i in range(n)
		]) # 1 cycles
		or
		any([
			permutation[permutation[i]]==i 
			for i in range(n)
		]) # 2 cycles
	):
		# resample to avoid 1- or 2-cycles
		permutation = rng.permutation(n)

	permuted_names = [
		names[permutation[i]] for i in range(n)
	]
	#
	return {
		name: permuted_names[idx]
		for idx, name in enumerate(names)
	}

def send_email(sender, email_address, app_password, text):
	message = MIMEMultipart()
	message["From"] = sender
	message["To"] = email_address
	message["Subject"] = "Montealegre Secret Santa!"
	#
	message.attach(MIMEText(text, "plain"))
	#
	try:
		with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
		    server.login(sender, app_password)
		    server.sendmail(sender, email_address, message.as_string())
		print("Email sent successfully!")
	except Exception as e:
	    print(f"Error sending email: {e}")

def run(
	names=NAMES, 
	emails=EMAILS, 
):
	sender = input("Sender email: ")
	app_password = input(f"password for {sender}: ")
	raffle = ss_raffle(names=names)
	for gifter, gifted in raffle.items():
		text = EMAIL_TEXT.format(gifter, gifted)
		email = emails[gifter]
		send_email(sender, email, app_password, text)

if __name__ == "__main__":
	assert all(
		np.array(list(EMAILS.keys())) == np.array(NAMES)
	), "Names list doesn't match the names associated to emails"
	run()
	# import json
	# for _ in range(10):
	# 	print(json.dumps(ss_raffle()))
	# 	print(" ")


