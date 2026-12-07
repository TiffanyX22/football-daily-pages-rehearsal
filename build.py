"""Offline synthetic football reporting workload; no delivery integrations."""
import sys, zipfile
from pathlib import Path
from html import escape
from PIL import Image, ImageDraw, ImageFont
kind, pair = sys.argv[1:]
out = Path('delta')
out.mkdir(exist_ok=True)
font = ImageFont.truetype('DejaVuSans.ttf', 60)
cards = []
for i in range(26 if kind == 'daily' else 1):
    im = Image.new('RGB',(1920,1080))
    draw = ImageDraw.Draw(im)
    for y in range(im.height):
        draw.line((0,y,1920,y),fill=(10+i,28+y//20,50+y//10))
    draw.text((95,120), 'FULL TIME', font=font)
    draw.text((95,340), f'North {i+1}   {i%4} - {(i+2)%3}   South {i+1}',font=font)
    draw.text((95,810), 'Synthetic match replay',font=font)
    name = f'{kind}-{i+1:02}.png'
    im.save(out/name,optimize=True)
    with Image.open(out/name) as check: check.verify()
    cards.append(name)
if kind == 'daily':
    for group in range(2):
        with zipfile.ZipFile(out/f'edition-{group+1}.zip','w') as archive:
            for name in cards[group*13:(group+1)*13]: archive.write(out/name,name)
    body = ''.join(f'<img src="{name}">' for name in cards)
    (out/'daily.html').write_text(f'<h1>Offline football report</h1>{escape(pair)}{body}')
else:
    (out/'madrid.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="1920" height="1080"><title>{escape(pair)}</title><image href="madrid-01.png" width="1920" height="1080"/></svg>')
