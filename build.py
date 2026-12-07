"""Offline synthetic football reporting workload; no delivery integrations."""
import sys, zipfile
from pathlib import Path
from html import escape
from PIL import Image, ImageDraw, ImageFont
kind, pair = sys.argv[1:]
out = Path('delta')
out.mkdir(exist_ok=True)

cards = []
for i in range(26 if kind == 'daily' else 1):
    from poster import draw_poster
    name = f'{kind}-{i+1:02}.png'
    match = dict(home=f'北方联队 {i+1}', away=f'南方联队 {i+1}', league='模拟联赛',
                 score=f'{i%4} - {(i+2)%3}', kickoff='2026-12-06T14:00',
                 photos=[], timeline=[], impact='主队与客队积分已按本轮模拟结果更新。',
                 standings=['北方联队  十二场  二十一分', '南方联队  十二场  十八分'])
    draw_poster(match, '2026-12-06', out/name, None, '')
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
