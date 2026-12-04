from datetime import date
from calendar import monthrange

def shift(d, months):
    y,m=divmod(d.year*12+d.month-1+months,12)
    return date(y,m+1,min(d.day,monthrange(y,m+1)[1]))

def calculate(birth, reference):
    if birth>reference: raise ValueError('Birth date must not follow reference date.')
    months=(reference.year-birth.year)*12+reference.month-birth.month
    if shift(birth,months)>reference: months-=1
    days=(reference-birth).days
    birthday=shift(birth,(reference.year-birth.year)*12)
    if birthday<reference: birthday=shift(birth,(reference.year-birth.year+1)*12)
    return dict(years=months//12,months=months%12,days=(reference-shift(birth,months)).days,total_days=days,weeks=days//7,hours=days*24,birthday=birthday.isoformat(),countdown=(birthday-reference).days,weekday=birth.strftime('%A'))

def report(r):
    return f"{r['years']} years  |  {r['months']} months  |  {r['days']} days\n\n{r['total_days']:,} total days  |  {r['weeks']:,} full weeks\n{r['hours']:,} nominal hours\nBorn on {r['weekday']}\nNext birthday: {r['birthday']} ({r['countdown']} days)"
