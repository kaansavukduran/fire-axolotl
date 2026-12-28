# SPDX-License-Identifier: MPL-2.0
"""Create the application-level GeckoView asset overlay and two offline extensions."""
import hashlib
import io
from pathlib import Path
import shutil
import sys
import zipfile
from desktop_addons import ADDONS, fetch, verify_xpi

ENGINE = 'bff8e5bab1b3715a1adf1daeb32821398580d239e8f1be2a79839d1ebb587a62'
GLOBAL = 'chrome/toolkit/content/global/'
EXCLUDE = {
    'moz-src/toolkit/components/ml/actors/MLEngineChild.sys.mjs',
    'actors/TranslationsEngineChild.sys.mjs',
    *(GLOBAL + 'ml/' + name for name in ['MLEngine.worker.mjs', 'transformers.js',
       'ort-wasm-simd-threaded.jsep.mjs', 'ort.webgpu.mjs', 'openai.mjs']),
    *(GLOBAL + 'translations/' + name for name in ['bergamot-translator.js',
       'translations-engine.worker.js', 'translations-engine.sys.mjs'])
}


def prepare(aar, out):
    with aar.open('rb') as stream:
        if hashlib.file_digest(stream,'sha256').hexdigest() != ENGINE:
            raise ValueError('Unexpected GeckoView binary')
    out.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(aar) as bundle:
        raw = bundle.read('assets/omni.ja')
    with zipfile.ZipFile(io.BytesIO(raw)) as src, zipfile.ZipFile(out/'omni.ja','w') as dest:
        if EXCLUDE - set(src.namelist()):
            raise ValueError('Recheck the engine layout before upgrading')
        for entry in src.infolist():
            if entry.filename in EXCLUDE or entry.filename.startswith(GLOBAL+'ml/backends/'):
                continue
            data = src.read(entry)
            if entry.filename == GLOBAL+'ml/EngineProcess.sys.mjs':
                for actor in ['MLEngine','TranslationsEngine']:
                    old = ('return EngineProcess.#getEngineActor({ actorName: "' + actor + '" });').encode()
                    if data.count(old) != 1:
                        raise ValueError('Unexpected engine bootstrap')
                    data = data.replace(old,b'throw new Error("Local inference is not included in Fire Axolotl");')
            dest.writestr(entry, data)
    for slug in ['ublock-origin','search_by_image']:
        pin = ADDONS[slug]
        path = fetch(slug+'.xpi',pin)
        verify_xpi(path,pin)
        target = out/slug
        if target.is_dir():
            shutil.rmtree(target)
        with zipfile.ZipFile(path) as archive:
            for name in archive.namelist():
                if not name.startswith('META-INF/'):
                    archive.extract(name, target)


if __name__ == '__main__':
    prepare(Path(sys.argv[1]),Path(sys.argv[2]))
