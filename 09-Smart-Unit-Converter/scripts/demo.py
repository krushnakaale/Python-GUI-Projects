from converter_logic import convert, format_result
for value,category,source,target in [(1,'Length','Meter','Centimeter'),(32,'Temperature','Fahrenheit','Celsius'),(36,'Speed','km/h','m/s'),(1,'Digital Storage','KiB','Byte')]:
    print(f'{value} {source} = {format_result(convert(value,category,source,target))} {target}')
