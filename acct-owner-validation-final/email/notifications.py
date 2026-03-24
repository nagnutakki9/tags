
import smtplib, ssl, json, boto3
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from config.settings import *
def pwd():
 sm=boto3.client("secretsmanager",region_name=AWS_REGION)
 s=sm.get_secret_value(SecretId=SMTP_SECRET_NAME)["SecretString"]
 try: return json.loads(s)["password"]
 except: return s
def send(to,subj,html):
 msg=MIMEMultipart(); msg["From"]=SMTP_FROM_EMAIL; msg["To"]=to; msg["Subject"]=subj
 msg.attach(MIMEText(html,"html"))
 with smtplib.SMTP(SMTP_SERVER,SMTP_PORT) as s:
  s.starttls(context=ssl.create_default_context())
  s.login(SMTP_USER,pwd())
  s.sendmail(SMTP_FROM_EMAIL,[to],msg.as_string())
