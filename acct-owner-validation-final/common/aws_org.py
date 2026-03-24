
import boto3
def get_accounts(region,owner_key,tech_key):
 org=boto3.client("organizations",region_name=region)
 out=[]
 for p in org.get_paginator("list_accounts").paginate():
  for a in p["Accounts"]:
   if a["Status"]!="ACTIVE": continue
   owner=None; tech=None
   tags=org.list_tags_for_resource(ResourceId=a["Id"]).get("Tags",[])
   for t in tags:
    if t["Key"]==owner_key: owner=t["Value"]
    if t["Key"]==tech_key: tech=t["Value"]
   out.append({"account_id":a["Id"],"account_name":a.get("Name"),"owner_email":owner or a.get("Email"),"tech_email":tech})
 return out
