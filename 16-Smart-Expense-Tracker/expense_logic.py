import json,csv,uuid
from pathlib import Path
from decimal import Decimal, InvalidOperation
from datetime import date
CATEGORIES=('Food','Travel','Shopping','Education','Bills','Other')
class Ledger:
    def __init__(self,path):
        self.path=Path(path)
        self.rows=json.loads(self.path.read_text()) if self.path.exists() else []
    def save(self):
        self.path.parent.mkdir(parents=True,exist_ok=True)
        tmp=self.path.with_suffix('.tmp'); tmp.write_text(json.dumps(self.rows,indent=2)); tmp.replace(self.path)
    def put(self,title,amount,kind,category,day,ident=None):
        try:
            n=Decimal(str(amount)); assert n.is_finite() and 0<n<=Decimal('1000000000') and n==n.quantize(Decimal('.01'))
        except (InvalidOperation,AssertionError,ValueError): raise ValueError('Enter a positive amount with up to two decimals')
        if not title.strip() or kind not in ('Income','Expense') or category not in CATEGORIES: raise ValueError('Invalid transaction details')
        day=date.fromisoformat(day).isoformat()
        row=dict(id=ident or uuid.uuid4().hex,title=title.strip(),amount=str(n),kind=kind,category=category,date=day)
        self.rows=[r for r in self.rows if r['id']!=row['id']]+[row]; self.save(); return row
    def delete(self,ident):
        self.rows=[r for r in self.rows if r['id']!=ident]; self.save()
    def filtered(self,month=''):
        return sorted([r for r in self.rows if r['date'].startswith(month)],key=lambda r:r['date'],reverse=True)
    def summary(self,month=''):
        rows=self.filtered(month); income=sum((Decimal(r['amount']) for r in rows if r['kind']=='Income'),Decimal(0)); expense=sum((Decimal(r['amount']) for r in rows if r['kind']=='Expense'),Decimal(0)); return income,expense,income-expense
    def categories(self,month=''):
        return {c:sum((Decimal(r['amount']) for r in self.filtered(month) if r['kind']=='Expense' and r['category']==c),Decimal(0)) for c in CATEGORIES}
    def export(self,path,month=''):
        with open(path,'w',newline='',encoding='utf-8') as f:
            w=csv.DictWriter(f,fieldnames=['id','title','amount','kind','category','date']); w.writeheader()
            for r in self.filtered(month):
                row=r.copy(); row['title']="'"+row['title'] if row['title'].startswith(('=','+','-','@','\t','\r')) else row['title']; w.writerow(row)
