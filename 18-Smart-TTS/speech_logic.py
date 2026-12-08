def prepare(text, speed, pitch):
    text = text.strip()
    if not text or len(text)>10000:
        raise ValueError('Enter 1–10000 characters.')
    if not 80 <= speed <= 300 or not 0.5 <= pitch <= 2:
        raise ValueError('Invalid speech settings.')
    return text, int(speed), float(pitch)

def counts(text):
    return len(text.split()), len(text)
