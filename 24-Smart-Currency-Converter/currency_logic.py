from decimal import Decimal, InvalidOperation
import json
from urllib.request import urlopen
from pathlib import Path
SAMPLE={'USD':'1','INR':'83','EUR':'0.92','GBP':'0.79','JPY':'150','AED':'3.6725','CAD':'1.35','AUD':'1.52','CHF':'0.88','CNY':'7.2'}
def convert(amount, source, target, rates):
    try:
        a=Decimal(str(amount)); s=Decimal(str(rates[source])); t=Decimal(str(rates[target]))
        if not all(x.is_finite() for x in (a,s,t)) or not 0<=a<=Decimal('1e12') or min(s,t)<=0: raise ValueError()
        return (a*t/s).quantize(Decimal('.01'))
    except (InvalidOperation, KeyError, ValueError):
        raise ValueError('Enter a valid nonnegative amount and supported currencies.') from None

def fetch_rates():
    with urlopen('https://open.er-api.com/v6/latest/USD',timeout=12) as response:
        data=json.load(response)
    if data.get('result')!='success': raise ValueError('Rate service unavailable')
    rates={k:str(data['rates'][k]) for k in SAMPLE}
    for k in rates: convert(1,'USD',k,rates)
    return {'rates':rates,'label':'ExchangeRate-API | '+data['time_last_update_utc']}

def load_cache(path):
    try:
        data=json.loads(Path(path).read_text()); assert isinstance(data['label'],str)
        for k in SAMPLE: convert(1,'USD',k,data['rates'])
        return data
    except (OSError,ValueError,KeyError,TypeError,AssertionError):
        return {'rates':SAMPLE.copy(),'label':'Illustrative sample rates — not live'}

def save_json(path,data):
    p=Path(path); tmp=p.with_suffix('.tmp'); tmp.write_text(json.dumps(data),encoding='utf-8'); tmp.replace(p)
