# SPDX-License-Identifier: MPL-2.0
"""Validate the final Android archive, including files normally skipped by aapt."""
import io
import json
from pathlib import Path
import sys
import zipfile
from android_assets import ADDONS, EXCLUDE, GLOBAL, fetch, verify_xpi


def check(apk):
    with zipfile.ZipFile(apk) as archive:
        names=set(archive.namelist())
        assert len(names)==len(archive.namelist())
        assert not archive.testzip()
        assert 'classes.dex' in names
        abis={name.split('/')[1] for name in names if name.endswith('/libxul.so')}
        assert abis in ({'x86_64'},{'arm64-v8a','armeabi-v7a'})
        assert not any('onnxruntime' in name or 'mozinference' in name for name in names)
        with zipfile.ZipFile(io.BytesIO(archive.read('assets/omni.ja'))) as omni:
            assert not EXCLUDE.intersection(omni.namelist())
            assert not any(name.startswith(GLOBAL+'ml/backends/') for name in omni.namelist())
            assert omni.read(GLOBAL+'ml/EngineProcess.sys.mjs').count(b'Local inference is not included')==2
        for slug in ('ublock-origin','search_by_image'):
            src=fetch(slug+'.xpi',ADDONS[slug])
            verify_xpi(src,ADDONS[slug])
            with zipfile.ZipFile(src) as xpi:
                for name in xpi.namelist():
                    if not name.endswith('/') and not name.startswith('META-INF/'):
                        assert xpi.read(name)==archive.read('assets/'+slug+'/'+name), name
        print('PASS Android engine, application bytecode and both extension file trees', sorted(abis))


if __name__=='__main__':
    check(Path(sys.argv[1]))
