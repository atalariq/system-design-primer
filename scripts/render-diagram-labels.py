#!/usr/bin/env python3
"""Render id/diagram-labels.md from resources/flash_cards/id/diagram-captions.json.

The JSON is the single source of truth for Indonesian diagram captions. This
script only formats it; run with --check to verify the committed page is current.
"""
from pathlib import Path
import json
import sys

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'resources/flash_cards/id/diagram-captions.json'
OUT = ROOT / 'id/diagram-labels.md'

DOC_TITLES = {
    'README-id.md': 'README',
    'solutions/system_design/mint/README-id.md': 'Rancang Mint.com',
    'solutions/system_design/pastebin/README-id.md': 'Rancang Pastebin.com',
    'solutions/system_design/query_cache/README-id.md': 'Rancang key-value cache',
    'solutions/system_design/sales_rank/README-id.md': 'Rancang fitur sales rank Amazon',
    'solutions/system_design/scaling_aws/README-id.md': 'Scaling ke jutaan pengguna di AWS',
    'solutions/system_design/social_graph/README-id.md': 'Rancang struktur data jejaring sosial',
    'solutions/system_design/twitter/README-id.md': 'Rancang timeline dan pencarian Twitter',
    'solutions/system_design/web_crawler/README-id.md': 'Rancang web crawler',
}


def rel(path: str) -> str:
    return '../../' + path


def render() -> str:
    data = json.loads(DATA.read_text())
    diagrams = data['diagrams']
    counts = data['counts']
    out = []
    add = out.append

    add('---')
    add('layout: reader')
    add('lang: id')
    add('title: "Keterangan diagram — System Design Primer Indonesia"')
    add('permalink: /id/diagram-labels/')
    add('---')
    add('')
    add('# Keterangan diagram')
    add('')
    add(f"Halaman ini menemani {counts['images']} gambar berbeda yang dipakai "
        f"{counts['references']} kali di {len(DOC_TITLES)} dokumen terjemahan "
        f"({counts['urls']} URL unik, {counts['media']} di antaranya tertanam di kartu Anki). "
        'Gambar sumber tidak diubah, tidak diganti, dan tidak diringkas; keterangan di bawah '
        'menjelaskan isinya dalam bahasa Indonesia.')
    add('')
    add('Label teknis seperti nama komponen, protokol, pola, dan produk dipertahankan dalam '
        'bahasa Inggris. Teks penjelas yang terbaca di dalam gambar diterjemahkan pada tabel '
        '"Teks asli" dan "Terjemahan". Keterangan ini disusun dengan bantuan AI dan telah '
        'diperiksa agent terpisah; belum ada review manusia.')
    add('')
    add('Keterangan yang sama juga muncul tepat di bawah gambar pada dokumen terkait dan pada '
        'kartu Anki yang memuat gambar tersebut. Halaman ini adalah indeks lengkapnya, termasuk '
        'gambar yang hanya muncul di kartu.')
    add('')

    # index grouped by first document
    add('## Daftar isi')
    add('')
    current = None
    for d in diagrams:
        doc = d['occurrences'][0]['translation'] if d['occurrences'] else None
        if doc != current:
            current = doc
            label = DOC_TITLES.get(doc, 'Kartu Anki saja') if doc else 'Kartu Anki saja'
            add(f'* **{label}**')
        add(f'    * [{d["title"]}](#{d["anchor"]})')
    add('')

    current = None
    for d in diagrams:
        doc = d['occurrences'][0]['translation'] if d['occurrences'] else None
        if doc != current:
            current = doc
            label = DOC_TITLES.get(doc, 'Kartu Anki saja') if doc else 'Kartu Anki saja'
            add(f'## {label}')
            add('')
        add(f'### {d["title"]}')
        add('')
        add(f'<a id="{d["anchor"]}"></a>')
        add('')
        add(f'![{d["title"]}]({rel(d["image"]["path"])})')
        add('')
        add(f'Keterangan: {d["caption"]}')
        add('')
        meta = [f'Berkas gambar: {d["image"]["path"]}',
                f'SHA-256: {d["image"]["sha256"]}']
        if d['image'].get('width'):
            meta.append(f'Ukuran: {d["image"]["width"]} x {d["image"]["height"]} piksel')
        if d.get('original_source_url'):
            meta.append(f'Sumber asli: {d["original_source_url"]}')
        meta.append('Rujukan berkas: ' + ', '.join(d['source_urls']))
        if d['media_name']:
            meta.append(f'Media Anki: {d["media_name"]}')
        else:
            meta.append('Media Anki: tidak ada; gambar ini tidak muncul di kartu')
        if d.get('availability_note'):
            meta.append(f'Catatan ketersediaan: {d["availability_note"]}')
        for m in meta:
            add(f'* {m}')
        if d['occurrences']:
            places = []
            for o in d['occurrences']:
                target = rel(o['translation'].replace('.md', '.html'))
                if o['section_anchor']:
                    target += '#' + o['section_anchor']
                label = o['section_title'] or o['translation']
                places.append(f'[{label}]({target})')
            add('* Muncul di: ' + '; '.join(places))
        else:
            add('* Muncul di: hanya kartu Anki, tidak di dokumen Markdown')
        add('')
        if d['labels']['retained']:
            add('**Label teknis yang dipertahankan:** ' + ', '.join(d['labels']['retained']))
            add('')
        if d['labels']['translated']:
            add('| Teks asli | Terjemahan |')
            add('| --- | --- |')
            for pair in d['labels']['translated']:
                add(f'| {pair["en"]} | {pair["id"]} |')
            add('')

    add('## Sumber dan lisensi')
    add('')
    add('Gambar berasal dari repository System Design Primer pada commit '
        f'`{data["source_commit"]}` dan dari sumber yang ditautkan pada tiap butir di atas. '
        'Materi dan terjemahan memakai CC BY 4.0; kode sumber mengikuti ketentuan pada '
        'LICENSE repository asal. Terjemahan komunitas ini tidak menyiratkan dukungan resmi '
        'penulis asli.')
    add('')
    return '\n'.join(out)


def main() -> None:
    text = render()
    if '--check' in sys.argv:
        assert OUT.is_file(), f'{OUT} belum ada'
        assert OUT.read_text() == text, 'id/diagram-labels.md tidak sinkron dengan diagram-captions.json'
        print('OK: id/diagram-labels.md sinkron dengan diagram-captions.json')
        return
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(text)
    print(f'wrote {OUT.relative_to(ROOT)} ({len(text.splitlines())} lines)')


if __name__ == '__main__':
    main()
