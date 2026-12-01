import json, csv, uuid, re
from pathlib import Path
class ContactBook:
    def __init__(self,path):
        self.path=Path(path)
        self.contacts=json.loads(self.path.read_text(encoding='utf-8')) if self.path.exists() else []
    def save(self):
        self.path.parent.mkdir(parents=True,exist_ok=True)
        temp=self.path.with_suffix('.tmp'); temp.write_text(json.dumps(self.contacts,indent=2),encoding='utf-8'); temp.replace(self.path)
    def put(self,name,phone,email='',category='Personal',id=None):
        name,phone,email=name.strip(),phone.strip(),email.strip()
        if not name or not re.fullmatch(r'\+?[0-9 ()-]{5,25}',phone) or len(re.sub(r'\D','',phone))<5: raise ValueError('Enter a name and valid phone number.')
        if email and not re.fullmatch(r'[^\s@]+@[^\s@]+\.[^\s@]+',email): raise ValueError('Invalid email.')
        if category not in ('Personal','Work','Other'): raise ValueError('Invalid category.')
        old=next((c for c in self.contacts if c['id']==id),None)
        if id and old is None: raise ValueError('Contact not found.')
        c=dict(id=id or uuid.uuid4().hex,name=name,phone=phone,email=email,category=category,favorite=old['favorite'] if old else False)
        if old: self.contacts[self.contacts.index(old)]=c
        else: self.contacts.append(c)
        self.save(); return c
    def delete(self,id):
        self.contacts=[c for c in self.contacts if c['id']!=id]; self.save()
    def favorite(self,id):
        c=next(c for c in self.contacts if c['id']==id); c['favorite']=not c['favorite']; self.save()
    def search(self,query='',category='All'):
        return sorted([c for c in self.contacts if (category=='All' or category==c['category'] or category=='Favorites' and c['favorite']) and query.casefold() in ' '.join(c[k] for k in ('name','phone','email')).casefold()],key=lambda c:c['name'].casefold())
    def export(self,path):
        with open(path,'w',newline='',encoding='utf-8-sig') as f:
            w=csv.writer(f); keys=['name','phone','email','category','favorite']; w.writerow(keys)
            for c in self.search():
                w.writerow([("'"+v if isinstance(v,str) and v.startswith(('=','+','-','@','\t','\r')) else v) for v in (c[k] for k in keys)])
