
from config.settings import *
from common.aws_org import get_accounts
from common.ddb import ensure_table, scan_responded, upsert_rows
from email.notifications import send
from email.templates import build

def main():
 ensure_table(DDB_TABLE,AWS_REGION)
 accts=get_accounts(AWS_REGION,TAG_KEY_OWNER,TAG_KEY_TECH)
 resp=scan_responded(AWS_REGION,DDB_TABLE)
 buckets={}
 for a in accts:
  for role,email in [("OWNER",a["owner_email"]),("TECH",a.get("tech_email"))]:
   if not email: continue
   if (a["account_id"],role) in resp: continue
   buckets.setdefault(email,[]).append({"account_id":a["account_id"],"account_name":a["account_name"],"role":role})
  upsert_rows(AWS_REGION,DDB_TABLE,a)
 for r,rows in buckets.items():
  to=PILOT_EMAIL or r
  subj,html=build(r,rows)
  print("Sending to:",to)
  send(to,subj,html)

if __name__=="__main__":
 main()
