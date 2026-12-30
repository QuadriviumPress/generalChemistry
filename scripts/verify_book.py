#!/usr/bin/env python3
"""Check complete source coverage, provenance, and figures."""
import hashlib
import json
import re
from pathlib import Path
from source_archive import original_pages
from web_images import displayed_sources, web_image_errors

from figure_replacements import NOTICE_SHA256, image_paths, validate_ledger

ROOT = Path(__file__).resolve().parents[1]
originals = original_pages(ROOT)
manifest = json.loads((ROOT / 'source/manifest.json').read_text())
errors = []
ledger, replacement_errors = validate_ledger(ROOT, manifest)
errors.extend(replacement_errors)
errors.extend(web_image_errors(ROOT, manifest['web_assets']))
replacements = {(e['markdown_file'], e['original_asset']): e['replacement']
                for e in ledger['entries'] if e['status'] == 'installed'}
unresolved_notices = set()
pages = manifest['pages']
chapters = [p for p in pages if p['file'].startswith('chapters/')]
appendices = [p for p in pages if p['title'].startswith('Appendix ')]
if len(pages) != 36 or len(chapters) != 24 or len(appendices) != 9:
    errors.append('Expected 36 source pages: 24 chapters, 9 appendices, preface, license, and credits')
if {int(re.match(r'Chapter (\d+):', p['title'])[1]) for p in chapters} != set(range(1, 25)):
    errors.append('Chapter numbering is incomplete')

for page in pages:
    original = originals / page['source']
    if not original.is_file() or hashlib.sha256(original.read_bytes()).hexdigest() != page['source_sha256']:
        errors.append(f'Original source missing or modified: {original}')
    path = ROOT / page['file']
    if not path.is_file():
        errors.append(f'Missing converted page: {path}')
        continue
    text = path.read_text()
    if not re.search(r'^# ', text, re.M):
        errors.append(f'Missing page title: {path}')
    if 'CHEMISTRYTOKEN' in text or 'CHEMISTRYFOOTNOTE' in text:
        errors.append(f'Unexpanded conversion marker: {path}')
    # A single source figure can appear again when a spanning table cell is
    # expanded. Every original image or its declared replacement must appear.
    source_images = [image for image in re.findall(r'<img\b[^>]*src="([^"]+)"', original.read_text())
                     if not image.startswith('shared/')]
    for image in source_images:
        replacement = replacements.get((page['file'], 'images/' + image))
        active_images = displayed_sources(image_paths(text), manifest['web_assets'])
        if replacement:
            if not all('/' + asset['path'] in active_images for asset in replacement['assets']):
                errors.append(f'Lost replacement for {image} in {path.name}')
        elif '/images/' + image not in active_images:
            errors.append(f'Lost figure {image} in {path.name}')
    for image in displayed_sources(image_paths(text), manifest['web_assets']):
        target = ROOT / image.lstrip('/')
        if target.is_file() and hashlib.sha256(target.read_bytes()).hexdigest() == NOTICE_SHA256:
            unresolved_notices.add((page['file'], image))
for asset, checksum in manifest['assets'].items():
    path = ROOT / asset
    if not path.is_file() or hashlib.sha256(path.read_bytes()).hexdigest() != checksum:
        errors.append(f'Missing or modified source asset: {asset}')

toc = (ROOT / 'myst.yml').read_text()
for name in [*(page['file'] for page in pages), 'index.md', 'SOURCES.md']:
    if name not in toc:
        errors.append(f'Page missing from table of contents: {name}')

if errors:
    raise SystemExit('\n'.join(errors))
print(f'Verified {len(chapters)} chapters, {len(appendices)} appendices, all {len(pages)} source pages, '
      f'{len(manifest["assets"])} local assets.')
print(f'Figure replacements: {len(replacements)} installed; '
      f'{len(ledger["entries"]) - len(replacements)} ledger entries pending; '
      f'{len(unresolved_notices)} unavailable-image notices remain in the book.')
