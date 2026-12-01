"""Bundle integration source and intermediate labels with portable workspace paths."""
import hashlib
import json
import zipfile
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]
C=ROOT/'analysis/clustering'
sources=[C/'REPRODUCE.md',C/'restore_graph_arrays.py',Path(__file__).resolve(),
         ROOT/'analysis/pillars/source_anchors.csv',ROOT/'analysis/audit_source.py']
for method in ['selection','landmarks','statistical','hierarchy','overlap','communities','consensus']:
    for p in (C/method).iterdir():
        if p.suffix in ('.py','.ps1','.cs','.mjs','.cjs','.md') or p.name=='explorer_template.html':
            sources.append(p)
for name in ('statistical/output/cluster-profiles.csv','statistical/output/statistical-memberships.zip',
             'hierarchy/output/assignments.npz','hierarchy/output/transitive_assignments.npz',
             'communities/output/community-memberships.zip','overlap/out/strongest-family.tsv'):
    sources.append(C/name)
files=sorted(set(sources));checks={}
for p in files:
    with p.open('rb') as f:checks[p.relative_to(ROOT).as_posix()]={'sha256':hashlib.file_digest(f,'sha256').hexdigest(),'bytes':p.stat().st_size}
target=C/'cluster-reproduction-kit.zip'
with zipfile.ZipFile(target,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=7) as z:
    for p in files: z.write(p,p.relative_to(ROOT).as_posix())
    z.writestr('SHA256.json',json.dumps(checks,indent=2))
with zipfile.ZipFile(target) as z:
    assert z.testzip() is None
    for p,meta in checks.items(): assert hashlib.sha256(z.read(p)).hexdigest()==meta['sha256']
print(json.dumps({'files':len(files)+1,'bytes':target.stat().st_size,'sha256':hashlib.sha256(target.read_bytes()).hexdigest()}))
