import math
UNITS = {
 'Length': {'Meter':1,'Kilometer':1000,'Centimeter':.01,'Millimeter':.001,'Mile':1609.344,'Foot':.3048,'Inch':.0254},
 'Weight': {'Kilogram':1,'Gram':.001,'Pound':.45359237,'Ounce':.028349523125},
 'Temperature': dict.fromkeys(['Celsius','Fahrenheit','Kelvin'],1),
 'Area': {'Square meter':1,'Square kilometer':1e6,'Hectare':10000,'Acre':4046.8564224},
 'Volume': {'Liter':1,'Milliliter':.001,'US gallon':3.785411784},
 'Speed': {'m/s':1,'km/h':1/3.6,'mph':.44704},
 'Time': {'Second':1,'Minute':60,'Hour':3600,'Day':86400},
 'Digital Storage': {'Byte':1,'KB':1000,'MB':1e6,'GB':1e9,'KiB':1024,'MiB':1024**2,'GiB':1024**3}}

def convert(value, category, source, target):
    x=float(value)
    if not math.isfinite(x): raise ValueError('Enter a finite number.')
    units=UNITS[category]
    if source not in units or target not in units: raise ValueError('Invalid unit.')
    if category=='Temperature':
        c={'Celsius':lambda:x,'Fahrenheit':lambda:(x-32)*5/9,'Kelvin':lambda:x-273.15}[source]()
        if c < -273.15-1e-9: raise ValueError('Below absolute zero.')
        result={'Celsius':c,'Fahrenheit':c*9/5+32,'Kelvin':c+273.15}[target]
    else: result=x*units[source]/units[target]
    if not math.isfinite(result): raise ValueError('Result too large.')
    return result

def format_result(value): return f'{value:.12g}'
