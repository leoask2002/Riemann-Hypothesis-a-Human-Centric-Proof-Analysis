"""Replay both full-size graph optimizations in a separate directory; test disconnected triangles."""
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import numpy as np


def digest(file):
    return hashlib.sha256(file.read_bytes()).hexdigest()


def run(out):
    here=Path(__file__).resolve().parent
    ps=shutil.which("pwsh") or shutil.which("powershell")
    if ps is None:raise RuntimeError("PowerShell is needed to run the C# implementation")
    def call(where):
        subprocess.run([ps,"-NoProfile","-File",str(here/"run.ps1"),"-OutputDirectory",str(where)],check=True,stdout=subprocess.DEVNULL)
    with tempfile.TemporaryDirectory() as tmp:
        dest=Path(tmp)
        for f in ("active_ids.i32","directed_pairs.i32"):
            shutil.copyfile(out/f,dest/f)
        call(dest)
        names=[stage+"-"+tag+".i32" for stage in ("raw","connected") for tag in ("g1","g2")]
        names+=["levels-"+t+".csv" for t in ("g1","g2")]
        hashes={f:digest(dest/f) for f in names}
        if hashes!={f:digest(out/f) for f in names}:raise AssertionError("Full rerun changed assignments or logs")
        np.arange(6,dtype="<i4").tofile(dest/"active_ids.i32")
        np.asarray([[0,1],[1,2],[0,2],[3,4],[4,5],[3,5]],dtype="<i4").tofile(dest/"directed_pairs.i32")
        call(dest)
        for tag in ("g1","g2"):
            groups=np.fromfile(dest/("connected-"+tag+".i32"),dtype="<i4")
            assert list(groups)==[1,1,1,2,2,2]
    (out/"replay.json").write_text(json.dumps({"identical_full_outputs":hashes,"two_triangles_both_resolutions":"passed"},indent=2),encoding="utf-8")
    print("Full rerun matched 6 artifacts and passed disjoint-triangles fixture.")


if __name__=="__main__":run(Path(sys.argv[1]).resolve())
