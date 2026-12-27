# SPDX-License-Identifier: MPL-2.0
"""Stage original signed XPIs for Firefox's distribution installer."""
import hashlib
import json
from pathlib import Path
import shutil
import urllib.request
import zipfile

ROOT = Path(__file__).resolve().parents[1]
CACHE = ROOT / 'work/amo'
CATALOG = json.loads((ROOT / 'addons.json').read_text())
ADDONS = CATALOG['addons']


def validate():
    policies = json.loads((ROOT / 'browser/policies.json').read_text())['policies']
    speed = ADDONS['global-speed']
    assert policies['ExtensionSettings'] == {speed['id']: {
        'installation_mode': 'normal_installed', 'install_url': speed['url']}}
    ubo = json.loads((ROOT / 'components.json').read_text())['ublock-origin']
    assert all(ADDONS['ublock-origin'][k] == ubo[k] for k in ['id', 'version', 'sha256'])
    assert len({item['id'] for item in ADDONS.values()}) == 5
    assert {k for k,v in ADDONS.items() if v['install'] == 'distribution'} == {
        'temporary-containers', 'multi-account-containers', 'search_by_image'}


def fetch(filename, item):
    CACHE.mkdir(parents=True, exist_ok=True)
    path = CACHE / filename
    if not path.exists():
        origin = 'https://addons.mozilla.org/firefox/downloads/file/' if filename.endswith('.xpi') else 'https://codeload.github.com/'
        if not item['url'].startswith(origin):
            raise ValueError('Unreviewed download location')
        with urllib.request.urlopen(item['url'], timeout=60) as response:
            data = response.read(10_000_001)
        if len(data) > 10_000_000 or hashlib.sha256(data).hexdigest() != item['sha256']:
            raise ValueError('Unverified download: ' + filename)
        path.write_bytes(data)
    if hashlib.sha256(path.read_bytes()).hexdigest() != item['sha256']:
        raise ValueError('Cached component does not match pin: ' + filename)
    return path


def verify_xpi(path, item):
    with zipfile.ZipFile(path) as archive:
        manifest = json.loads(archive.read('manifest.json'))
        gecko = manifest.get('browser_specific_settings', manifest.get('applications'))['gecko']
        if gecko['id'] != item['id'] or manifest['version'] != item['version']:
            raise ValueError('Unexpected add-on ID or version')
        if not {'META-INF/mozilla.rsa', 'META-INF/cose.sig'} <= set(archive.namelist()) or archive.testzip():
            raise ValueError('Missing signature files or corrupt XPI')
        if not ('action' in manifest or 'browser_action' in manifest):
            raise ValueError('Expected a toolbar action')


def stage(distribution, *, fixture=False):
    validate()
    target = distribution / 'extensions'
    target.mkdir(parents=True, exist_ok=True)
    files = []
    for slug, item in ADDONS.items():
        # The browser includes uBO via its existing built-in system. Stock
        # Firefox uses the byte-identical signed AMO package in the test.
        if item['install'] != 'distribution' and not (fixture and item['install'] == 'builtin'):
            continue
        path = fetch(slug + '.xpi', item)
        verify_xpi(path, item)
        filename = item['id'] + '.xpi'
        shutil.copyfile(path, target / filename)
        files.append('extensions/' + filename)
    if fixture:
        return
    sources = distribution / 'sources'
    sources.mkdir(exist_ok=True)
    for slug, item in CATALOG['sources'].items():
        name = slug + '.tar.gz'
        shutil.copyfile(fetch(name, item), sources / name)
    shutil.copyfile(ROOT / 'addons.json', sources / 'addons.json')
    shutil.copyfile(ROOT / 'docs/ADDONS.md', sources / 'ADDONS.md')
    build = distribution / 'moz.build'
    marker = '# Fire Axolotl signed distribution extensions'
    text = build.read_text()
    rule = marker + '\nFINAL_TARGET_FILES.distribution.extensions += [\n'
    rule += ''.join(f'    "{name}",\n' for name in sorted(files)) + ']\n'
    if marker in text:
        start = text.index(marker)
        text = text[:start] + text[text.index(']\n', start) + 2:]
    build.write_text(text.rstrip() + '\n\n' + rule)


if __name__ == '__main__':
    validate()
    for slug, item in ADDONS.items():
        verify_xpi(fetch(slug + '.xpi', item), item)
        print(slug, item['version'], item['install'])
