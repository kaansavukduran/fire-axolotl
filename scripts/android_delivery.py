# SPDX-License-Identifier: MPL-2.0
"""Transfer an already signed APK to a publisher without sending the full Gecko libraries.

The SDK preserves the compressed .so bytes from the original GeckoView AAR.
The signing machine stores only the other bytes in an isolated staging tree.
The publisher verifies the AAR, APK hash and signer before attaching the APK.
"""
from pathlib import Path
import argparse
import hashlib
import json
import struct
import zipfile
from android_assets import ENGINE


def digest(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def region(stream, item):
    stream.seek(item.header_offset + 26)
    filename, extra = struct.unpack('<HH', stream.read(4))
    return stream.tell() + filename + extra, item.compress_size


def stage(engine, apk, folder):
    folder.mkdir(exist_ok=True)
    entries = []
    with zipfile.ZipFile(apk) as package, zipfile.ZipFile(engine) as aar, apk.open('rb') as raw, engine.open('rb') as lib, (folder/'payload').open('wb') as payload:
        offset = 0
        for item in sorted(package.infolist(), key=lambda entry: entry.header_offset):
            if not item.filename.startswith('lib/') or not item.filename.endswith('.so'):
                continue
            start, size = region(raw, item)
            source, length = region(lib, aar.getinfo('jni/'+item.filename[4:]))
            raw.seek(start)
            lib.seek(source)
            if size != length or raw.read(size) != lib.read(size):
                raise ValueError('The compressed libraries differ')
            raw.seek(offset)
            payload.write(raw.read(start-offset))
            entries.append([start-offset,source,size])
            offset = start+size
        raw.seek(offset)
        payload.write(raw.read())
    (folder/'regions.json').write_text(json.dumps(entries))
    print(digest(apk))


def restore(engine, apk, folder, expected):
    with apk.open('wb') as out, engine.open('rb') as src, (folder/'payload').open('rb') as payload:
        for n, offset, size in json.loads((folder/'regions.json').read_text()):
            out.write(payload.read(n))
            src.seek(offset)
            out.write(src.read(size))
        out.write(payload.read())
    if digest(apk) != expected:
        raise ValueError('Signed APK did not round-trip')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('engine',type=Path)
    parser.add_argument('apk',type=Path)
    parser.add_argument('folder',type=Path)
    parser.add_argument('--restore',metavar='APK_SHA256')
    args = parser.parse_args()
    if digest(args.engine) != ENGINE:
        raise ValueError('Unrecognized GeckoView archive')
    if args.restore:
        restore(args.engine,args.apk,args.folder,args.restore)
    else:
        stage(args.engine,args.apk,args.folder)
