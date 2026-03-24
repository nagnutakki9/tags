
def build(recipient,rows):
 body="<h3>AWS Account Tag Validation</h3><ul>"
 for r in rows:
  body+=f"<li>{r['account_id']} - {r['account_name']} ({r['role']})</li>"
 body+="</ul>"
 return f"AWS Tag Validation ({len(rows)})", body
