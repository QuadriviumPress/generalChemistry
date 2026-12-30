#!/usr/bin/env python3
"""Figure 11.18 must remain a paired figure after a source re-import.

`myst-tools rendered` runs this after its own checks of the built site.
"""
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class IodineFigure(HTMLParser):
    def __init__(self):
        super().__init__()
        self.depth = 0
        self.photos = []
        self.pairs = []

    def handle_starttag(self, tag, attrs):
        if tag == 'figure':
            if self.depth == 0:
                self.photos = []
            self.depth += 1
        if self.depth and tag == 'img':
            src = dict(attrs).get('src', '')
            if '/iodine-' in src and src.endswith('.avif'):
                self.photos.append(src.split('/')[-1])

    def handle_endtag(self, tag):
        if tag == 'figure' and self.depth:
            self.depth -= 1
            if self.depth == 0 and self.photos:
                self.pairs.append(self.photos)


html = ROOT / '_build/html'
figure = IodineFigure()
figure.feed((html / 'ch-11-liquids/index.html').read_text())
if len(figure.pairs) != 1 or [name.split('-')[1] for name in figure.pairs[0]] != ['sublimation', 'deposition']:
    raise SystemExit('Figure 11.18 must contain both iodine photographs in order')
asset_dir = html / ('_public' if (html / '_public').is_dir() else 'build')
size = sum((asset_dir / name).stat().st_size for name in figure.pairs[0])
if size > 250_000:
    raise SystemExit(f'Figure 11.18 exceeds its 250 kB web budget ({size} bytes)')
print(f'Figure 11.18 verified ({size} bytes)')
