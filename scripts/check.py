# SPDX-License-Identifier: MPL-2.0
"""Dependency-free repository checks used locally and in Actions."""
from pathlib import Path
import json
import re
import subprocess
import hashlib

ROOT = Path(__file__).resolve().parents[1]
from desktop_addons import validate
validate()
assert not (ROOT / 'browser/extension/manifest.json').exists()
native = ROOT / 'browser/native'
translations = {lang: json.loads((native / f'aion-{lang}.json').read_text()) for lang in ['tr', 'en']}
keys = translations['en'].keys()
assert translations['tr'].keys() == keys
assert all(v['message'].strip() for messages in translations.values() for v in messages.values())
exporter = ROOT / 'tools/session-export'
export_manifest = json.loads((exporter / 'manifest.json').read_text())
assert export_manifest['permissions'] == ['tabs','bookmarks'] and not export_manifest.get('host_permissions')
assert export_manifest['incognito'] == 'not_allowed'
for file in [*native.glob('*.js'), exporter / 'export.js']:
    subprocess.run(['node', '--check', str(file)], check=True)
for file in (ROOT / 'browser/native/aion-runner').glob('*.mjs'):
    subprocess.run(['node', '--check', str(file)], check=True)
wallpaper = ROOT / 'browser/native/aion-runner/aion-wallpaper.png'
wallpaper_receipt = json.loads(wallpaper.with_name('WALLPAPER-PROVENANCE.json').read_text())
assert hashlib.sha256(wallpaper.read_bytes()).hexdigest() == wallpaper_receipt['sha256'], 'Wallpaper provenance mismatch'
runner = ROOT / 'browser/native/aion-runner'
assert hashlib.sha256((runner / 'aion-runner.png').read_bytes()).hexdigest() == json.loads((runner / 'PROVENANCE.json').read_text())['sha256'], 'Runner artwork provenance mismatch'
native_keys = set(re.findall(r'data-aion-l10n="([^"]+)"', (ROOT / 'browser/native/aion-layout.inc.xhtml').read_text()))
assert native_keys <= translations['en'].keys(), 'Missing native tab-layout translations'
assert json.loads((ROOT / 'upstream.json').read_text())['version'] in json.loads((ROOT / 'tests/gecko-runtime.json').read_text())['firefox']['url'], 'Test runtime must match the source pin'
for name, record in json.loads((native / 'fonts/SOURCES.json').read_text()).items():
    assert hashlib.sha256((native / 'fonts' / name).read_bytes()).hexdigest() == record['sha256'], f'Font provenance mismatch: {name}'
print(f'Checked JavaScript, add-on configuration and {len(keys)} UI translation keys in both languages')
