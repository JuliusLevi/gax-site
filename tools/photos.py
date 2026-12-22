"""Make the web photos from the originals. python tools/photos.py front.jpg sign.jpg"""
import sys
from PIL import Image, ImageFilter, ImageOps
f, s = (ImageOps.exif_transpose(Image.open(p)).convert("RGB") for p in sys.argv[1:3])
K = 4000 / 2212
def box(*v): return tuple(int(x * K) for x in v)
plate = box(560, 1140, 632, 1182)                       # hide the parked car's licence plate
s.paste(s.crop(plate).filter(ImageFilter.GaussianBlur(28)), plate[:2])
def save(im, name, w, h=None):
    im = ImageOps.fit(im, (w, h), Image.LANCZOS) if h else im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    im.save(f"img/{name}.webp", quality=74, method=6)
hero = s.crop(box(270, 0, 1870, 1330)); save(hero, "sign-1200", 1200); save(hero, "sign-700", 700)
front = f.crop(box(60, 30, 2170, 1230)); save(front, "front-1200", 1200); save(front, "front-700", 700)
ImageOps.fit(s.crop(box(270, 60, 2212, 1080)), (1200, 630), Image.LANCZOS).save("img/share.jpg", quality=82, optimize=True)
