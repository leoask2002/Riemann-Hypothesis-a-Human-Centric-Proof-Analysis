"""Combine the immutable version-two payload with this historical-audit edition."""
import hashlib
import json
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED


HERE = Path(__file__).resolve().parent
BASE = HERE.parent / 'reconstruction-v2/rh-historical-reconstruction-v2.zip'
PIN = '40e56bab026552e089d7afcfeff08d2defb9c005'


def sha(b):
    return hashlib.sha256(b).hexdigest()


def main():
    with ZipFile(BASE) as original:
        files = {p:original.read(p) for p in original.namelist() if not p.endswith('/')}
    frozen = json.loads(files['MANIFEST.json'])
    for item in frozen['files']:
        assert sha(files[item['path']]) == item['sha256']
    files['FROZEN-MANIFEST.json'] = files.pop('MANIFEST.json')
    files['FROZEN-README.md'] = files.pop('README.md')
    files['README.md'] = (HERE / 'BUNDLE-README.md').read_bytes()
    for p in sorted(HERE.iterdir()):
        if p.is_file() and p.suffix in ('.md','.py','.csv','.json','.txt') and p.name not in ('upload-receipt.json','attachment-readback.json'):
            files['reconstruction-v3/' + p.name] = p.read_bytes()
    cone = 'reconstruction-v3/cone-replay/cone-receipt.json'
    files[cone] = (HERE.parent / cone).read_bytes()
    manifest = {'release':PIN, 'edition':3, 'v2_archive_sha256':sha(BASE.read_bytes()),
                'files':[{'path':p,'bytes':len(b),'sha256':sha(b)} for p,b in sorted(files.items())]}
    files['MANIFEST.json'] = (json.dumps(manifest, indent=2) + '\n').encode()
    target = HERE / 'rh-historical-reconstruction-v3.zip'
    with ZipFile(target,'w') as archive:
        for name, content in sorted(files.items()):
            info = ZipInfo(name, (2026, 11, 29, 12, 0, 0))
            info.compress_type = ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            archive.writestr(info,content,compresslevel=9)
    with ZipFile(target) as archive:
        assert archive.testzip() is None
        assert all(sha(archive.read(r['path'])) == r['sha256'] for r in manifest['files'])
    print(json.dumps({'payload_files':len(manifest['files']), 'bytes':target.stat().st_size,'sha256':sha(target.read_bytes())}))


if __name__ == '__main__':
    main()
