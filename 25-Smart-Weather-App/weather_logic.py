import json
from urllib.request import urlopen
from urllib.parse import urlencode
from pathlib import Path

def request(url, params):
    with urlopen(url+'?'+urlencode(params), timeout=12) as r:
        return json.load(r)

def search(city):
    if not city.strip(): raise ValueError('Enter a city')
    return request('https://geocoding-api.open-meteo.com/v1/search', {'name':city.strip(),'count':5,'language':'en'}).get('results',[])

def fetch(place):
    data=request('https://api.open-meteo.com/v1/forecast', {'latitude':place['latitude'],'longitude':place['longitude'],'current':'temperature_2m,relative_humidity_2m,apparent_temperature,weather_code,wind_speed_10m','daily':'weather_code,temperature_2m_max,temperature_2m_min','timezone':'auto','forecast_days':7})
    return {'place':', '.join(filter(None,[place['name'],place.get('admin1'),place.get('country')])), 'data':data}

def temperature(c, fahrenheit=False):
    return f'{c*9/5+32:.1f} °F' if fahrenheit else f'{c:.1f} °C'

def condition(code):
    if code==0:return 'Clear'
    if code in (1,2,3):return 'Partly cloudy' if code<3 else 'Overcast'
    if code in (45,48):return 'Fog'
    if 51<=code<=57:return 'Drizzle'
    if 61<=code<=67 or 80<=code<=82:return 'Rain'
    if 71<=code<=77 or code in (85,86):return 'Snow'
    if code in (95,96,99):return 'Thunderstorm'
    return 'Unknown'

def save(path, data):
    p=Path(path); p.parent.mkdir(parents=True,exist_ok=True); tmp=p.with_suffix('.tmp'); tmp.write_text(json.dumps(data),encoding='utf-8'); tmp.replace(p)

def load(path):
    return json.loads(Path(path).read_text(encoding='utf-8'))

def summary(record, f=False):
    d=record['data']; c=d['current']; daily=d['daily']
    lines=[record['place'],f"Observed: {c['time']} (local)",temperature(c['temperature_2m'],f)+' | '+condition(c['weather_code']), 'Feels like '+temperature(c['apparent_temperature'],f),f"Humidity {c['relative_humidity_2m']}% | Wind {c['wind_speed_10m']} km/h",'', '7-DAY FORECAST']
    for day,lo,hi,code in zip(daily['time'],daily['temperature_2m_min'],daily['temperature_2m_max'],daily['weather_code']):
        lines.append(f'{day} | {condition(code)} | {temperature(lo,f)} / {temperature(hi,f)}')
    return '\n'.join(lines)
