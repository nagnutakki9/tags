
import os
AWS_REGION=os.getenv("AWS_REGION","us-west-2")
DDB_TABLE=os.getenv("DDB_TABLE","account_owner_validation")
TAG_KEY_OWNER=os.getenv("TAG_KEY_OWNER","PL:Owner")
TAG_KEY_TECH=os.getenv("TAG_KEY_TECH","PL:TechOwner")
SMTP_SERVER=os.getenv("SMTP_SERVER","smtp.pacificlife.net")
SMTP_PORT=int(os.getenv("SMTP_PORT","587"))
SMTP_USER=os.getenv("SMTP_USER","svc_css_smtp_p@pacificlife.com")
SMTP_SECRET_NAME=os.getenv("SMTP_SECRET_NAME","css_smtp_p_secret")
SMTP_FROM_EMAIL=os.getenv("SMTP_FROM_EMAIL","cloudsharedservices@pacificlife.com")
PILOT_EMAIL=os.getenv("PILOT_EMAIL","")
