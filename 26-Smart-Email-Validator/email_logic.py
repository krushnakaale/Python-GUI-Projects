import re
import csv

def validate(email):
    email = email.strip()
    if len(email)>254 or email.count('@')!=1: return False
    local, domain = email.rsplit('@',1)
    if not local or len(local)>64 or local.startswith('.') or local.endswith('.') or '..' in local: return False
    if not re.fullmatch(r"[A-Za-z0-9.!#$%&'*+/=?^_`{|}~-]+",local): return False
    labels=domain.split('.')
    return len(labels)>1 and len(labels[-1])>=2 and all(re.fullmatch(r'[A-Za-z0-9](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?',x) for x in labels) and labels[-1].isalpha() and labels[-1].isascii()

def check_mx(email):
    if not validate(email): return 'Invalid format'
    try:
        import dns.resolver
        records=dns.resolver.resolve(email.strip().rsplit('@',1)[1], 'MX', lifetime=5)
        return 'MX found' if any(str(r.exchange)!='.' for r in records) else 'Null MX: no mail service'
    except Exception as exc:
        return 'MX not confirmed: '+type(exc).__name__

def bulk(text):
    seen=set(); rows=[]
    for line in text.splitlines():
        e=line.strip()
        if not e: continue
        key=e.rsplit('@',1)[0]+'@'+e.rsplit('@',1)[-1].lower() if '@' in e else e
        rows.append((e,'Valid format' if validate(e) else 'Invalid format', 'Duplicate' if key in seen else 'Unique'))
        seen.add(key)
    return rows

def export(rows,path):
    with open(path,'w',newline='',encoding='utf-8') as f:
        w=csv.writer(f); w.writerow(['Email','Format','Duplicate status'])
        for e,s,d in rows: w.writerow(["'"+e if e.startswith(('=','+','-','@','\t','\r')) else e,s,d])
