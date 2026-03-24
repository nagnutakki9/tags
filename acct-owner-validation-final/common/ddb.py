
import boto3, time
from datetime import datetime, timezone

def utc(): return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

def ensure_table(name,region):
 d=boto3.client("dynamodb",region_name=region)
 try: d.describe_table(TableName=name); return
 except: pass
 d.create_table(
  TableName=name,
  BillingMode="PAY_PER_REQUEST",
  AttributeDefinitions=[{"AttributeName":"account_id","AttributeType":"S"},{"AttributeName":"owner_type","AttributeType":"S"}],
  KeySchema=[{"AttributeName":"account_id","KeyType":"HASH"},{"AttributeName":"owner_type","KeyType":"RANGE"}])
 d.get_waiter("table_exists").wait(TableName=name)

def scan_responded(region,table):
 t=boto3.resource("dynamodb",region_name=region).Table(table)
 resp=t.scan()
 return {(i["account_id"],i["owner_type"]) for i in resp.get("Items",[]) if i.get("status") in ("CONFIRMED","NEEDS_UPDATE")}

def upsert_rows(region,table,a):
 t=boto3.resource("dynamodb",region_name=region).Table(table)
 now=utc()
 t.put_item(Item={"account_id":a["account_id"],"owner_type":"OWNER","current_tag_email":a["owner_email"] or "","status":"PENDING","updated_at":now})
 if a.get("tech_email"):
  t.put_item(Item={"account_id":a["account_id"],"owner_type":"TECH","current_tag_email":a["tech_email"],"status":"PENDING","updated_at":now})
