#!/usr/bin/env python3
"""Verify diagram captions stay consistent across JSON, docs, page and packages."""
from pathlib import Path
import hashlib
import html
import json
import re
import sqlite3
import subprocess
import sys
import tempfile
import zipfile

ROOT = Path(__file__).resolve().parents[1]
DATA = json.loads((ROOT / 'resources/flash_cards/id/diagram-captions.json').read_text())
MEDIA = json.loads((ROOT / 'resources/flash_cards/id/media-source.json').read_text())['images']
REF = re.compile(r'!\[([^\]]*)\]\(([^)]+)\)|<img([^>]*)src="([^"]+)"([^>]*)>')
CAP = re.compile(r'<span class="diagram-caption" data-diagram="([^"]+)">Keterangan: (.*?)</span>')
by_id = {d['id']: d for d in DATA['diagrams']}
by_sha = {d['image']['sha256']: d for d in DATA['diagrams']}
media_names = {m['media_name'] for m in MEDIA}

assert len(by_id) == len(DATA['diagrams']), 'id diagram duplikat'
assert DATA['counts']['images'] == len(DATA['diagrams']), DATA['counts']
assert DATA['counts']['urls'] == 57, DATA['counts']
assert DATA['counts']['media'] == len(media_names), DATA['counts']
assert sum(1 for d in DATA['diagrams'] if d['media_name']) == len(media_names)
assert len(media_names) == sum(1 for d in DATA['diagrams'] if d['media_name'])

for d in DATA['diagrams']:
    assert d['title'] and d['caption'], d['id']
    img = ROOT / d['image']['path']
    assert img.is_file(), img
    assert hashlib.sha256(img.read_bytes()).hexdigest() == d['image']['sha256'], d['id']
    assert not set('<>`') & set(d['caption']), d['id']
    for occ in d['occurrences']:
        doc = ROOT / occ['translation']
        assert doc.is_file(), doc
    if d['media_name']:
        assert d['media_name'] in media_names, d['id']
        assert d['media_name'].startswith('_sdp_id_') and d['media_name'].endswith(('.png', '.jpg'))
    else:
        assert not d['anki_only'], 'gambar khusus kartu harus punya media'

# documents: every reference carries exactly one caption with the JSON text
docs = sorted({o['translation'] for d in DATA['diagrams'] for o in d['occurrences']})
refs = 0
for doc in docs:
    text = (ROOT / doc).read_text()
    found = CAP.findall(text)
    for ident, caption in found:
        assert ident in by_id, (doc, ident)
        assert by_id[ident]['caption'] == caption, (doc, ident, 'teks caption berbeda')
    for m in REF.finditer(text):
        url = m.group(2) or m.group(4)
        img = (ROOT / doc).parent / url
        d = by_sha[hashlib.sha256(img.resolve().read_bytes()).hexdigest()]
        assert d['id'] in {i for i, _ in found}, (doc, url, d['id'], 'tanpa caption')
        refs += 1
assert refs == DATA['counts']['references'], (refs, DATA['counts'])

# the rendered page must be current
subprocess.run([sys.executable, str(ROOT / 'scripts/render-diagram-labels.py'), '--check'], check=True)
page = (ROOT / 'id/diagram-labels.md').read_text()
for d in DATA['diagrams']:
    for needle in (f'<a id="{d["anchor"]}"></a>', d['caption'], d['image']['sha256']):
        assert needle in page, (d['id'], 'tidak ada di halaman')

# packages: every embedded diagram image carries its caption in the note field
qa = json.loads((ROOT / 'resources/flash_cards/id/TRANSLATION_QA.json').read_text())
for row in qa['packages']:
    pkg = ROOT / row['translation']
    assert hashlib.sha256(pkg.read_bytes()).hexdigest() == row['translation_sha256'], pkg
    with zipfile.ZipFile(pkg) as z:
        db_bytes = z.read('collection.anki2')
    with tempfile.TemporaryDirectory() as tmp:
        db_path = Path(tmp) / 'c.anki2'
        db_path.write_bytes(db_bytes)
        conn = sqlite3.connect(db_path)
        fields = [f for (f,) in conn.execute('select flds from notes')]
        conn.close()
    joined = '\x1f'.join(fields)
    for d in DATA['diagrams']:
        if not d['media_name'] or d['media_name'] not in joined:
            continue
        assert d['caption'] in joined or html.escape(d['caption']) in joined, (row['translation'], d['id'])
    expected = sum(1 for d in DATA['diagrams'] if d['media_name'] and d['media_name'] in joined)
    assert row['diagram_captions'] == expected, (row['translation'], row['diagram_captions'], expected)

print(f'OK: {DATA["counts"]["references"]} referensi, {len(DATA["diagrams"])} gambar, '
      f'{len(media_names)} media Anki, {len(docs)} dokumen, halaman sinkron, paket cocok')
