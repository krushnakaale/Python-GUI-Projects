from PIL import Image, ImageOps
from pathlib import Path

def dimensions(w,h,width,height,keep=True):
    if min(w,h,width,height)<1 or max(width,height)>8000: raise ValueError('Dimensions must be 1–8000 pixels')
    if keep:
        scale=min(width/w,height/h)
        return max(1,round(w*scale)),max(1,round(h*scale))
    return width,height

def resize_image(source,target,width,height,keep=True,quality=90):
    if not 1<=quality<=100: raise ValueError('Quality must be 1–100')
    if Path(source).resolve()==Path(target).resolve(): raise ValueError('Choose a different output file')
    with Image.open(source) as raw:
        im=ImageOps.exif_transpose(raw)
        im=im.resize(dimensions(*im.size,width,height,keep),Image.Resampling.LANCZOS)
        if Path(target).suffix.lower() in ('.jpg','.jpeg'):
            rgba=im.convert('RGBA'); bg=Image.new('RGB',im.size,'white'); bg.paste(rgba,mask=rgba.getchannel('A')); im=bg
        im.save(target,quality=quality)
        return im.size
