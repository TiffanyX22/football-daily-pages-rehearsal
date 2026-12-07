"""Render fixed synthetic match data without external services."""
import sys
from pathlib import Path
from html import escape
kind, pair = sys.argv[1:]
games = [('North', 'South', '2–1'), ('East', 'West', '0–0')]
rows = ''.join(f'<li>{a} {score} {b}</li>' for a,b,score in games)
out = Path('delta')
out.mkdir(exist_ok=True)
if kind == 'daily':
    (out/'daily.html').write_text(f'<h1>Rehearsal report</h1><ul>{rows}</ul><p>{escape(pair)}</p>')
else:
    (out/'madrid.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="600" height="120"><text x="10" y="50">Synthetic full time: North 2–1 South | {escape(pair)}</text></svg>')
