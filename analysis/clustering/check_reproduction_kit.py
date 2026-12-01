"""Replay the published comparison from a fresh extraction and compare all result files."""
import hashlib
import json
import os
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]
workroot=(ROOT/'analysis/clustering').resolve()
with tempfile.TemporaryDirectory(prefix='replay-',dir=workroot) as temporary:
    stage=Path(temporary).resolve()
    assert stage.parent==workroot and stage.name.startswith('replay-')
    with zipfile.ZipFile(workroot/'cluster-reproduction-kit.zip') as z:
        assert all(stage in (stage/name).resolve().parents for name in z.namelist())
        z.extractall(stage)
    results=stage/'analysis/results';results.mkdir(exist_ok=True)
    os.link(ROOT/'analysis/results/rankings.sqlite',results/'rankings.sqlite')
    tasks=[['analysis/clustering/restore_graph_arrays.py','analysis/results/rankings.sqlite','analysis/results'],
           ['analysis/clustering/consensus/compare.py'],['analysis/clustering/consensus/flow_view.py'],
           ['analysis/clustering/consensus/verify.py']]
    for args in tasks:
        run=subprocess.run([sys.executable,*args],cwd=stage,capture_output=True,text=True)
        if run.returncode: raise RuntimeError(run.stderr)
    same=[]
    compare=Path('analysis/clustering/consensus')
    expected=json.loads((ROOT/compare/'expected-replay.json').read_text())
    with zipfile.ZipFile(stage/compare/'joined-clustering-results.zip') as actual:
        assert set(expected['joined'])==set(actual.namelist())
        for name,digest in expected['joined'].items():
            with actual.open(name) as stream:
                assert hashlib.file_digest(stream,'sha256').hexdigest()==digest, name
            same.append(name)
    assert hashlib.sha256((stage/compare/'proof-context-flows.html').read_bytes()).hexdigest()==expected['explorer']
    print(json.dumps({'byte_identical_join_files':same,'identical_explorer':True}))
