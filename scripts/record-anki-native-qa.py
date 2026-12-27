#!/usr/bin/env python3
"""Stamp native Anki QA results into the generated Indonesian package manifest.

Refuses to record anything unless every package SHA in the QA summary matches
the package currently on disk.
"""
from pathlib import Path
import hashlib
import json
import sys

ROOT = Path(__file__).resolve().parents[1]
QA = ROOT / 'resources/flash_cards/id/TRANSLATION_QA.json'

if len(sys.argv) != 2:
    sys.exit('usage: record-anki-native-qa.py <summary.json>')
summary_path = Path(sys.argv[1]).resolve()
summary = json.loads(summary_path.read_text())
data = json.loads(QA.read_text())

recorded = {}
for row in summary['packages']:
    recorded[Path(row['path']).name] = row['sha256']

for row in data['packages']:
    name = Path(row['translation']).name
    assert name in recorded, f'{name} tidak ada di ringkasan QA'
    digest = hashlib.sha256((ROOT / row['translation']).read_bytes()).hexdigest()
    assert digest == row['translation_sha256'], f'{name} berubah setelah build'
    assert recorded[name] == digest, f'SHA di ringkasan QA tidak cocok untuk {name}'

data['native_import_validation'] = {
    'status': summary['status'],
    'engine': summary['native_engine'],
    'reviewer': summary['reviewer'],
    'human_review': False,
    'evidence': str(summary_path.relative_to(ROOT)),
    'checks': {
        'original_notes': summary['original_notes'],
        'localized_notes': summary['localized_notes'],
        'total_notes': summary['total_notes'],
        'reimport_idempotent': summary['reimport_idempotent'],
        'all_notes_rendered': summary['all56_native_question_answer_rendered'],
        'offline_images_decode': summary['all_images_decode'],
        'original_fields_guids_models_unchanged': summary['original_fields_GUIDs_and_models_unchanged'],
        'protected_code_html_identical': summary['all_protected_code_HTML_bytes_identical'],
        'models_templates_css_unchanged': summary['models_field_names_templates_CSS_unchanged'],
        'markup_exact_except_captions_and_img_src': summary['markup_exact_except_caption_and_img_src']
    }
}
QA.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n')
print('recorded native QA for', len(recorded), 'packages')
