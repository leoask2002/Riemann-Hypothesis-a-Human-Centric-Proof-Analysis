# Run as: python replay-refit.py PATH_TO_PINNED_ATLAS PATH_TO_rankings.sqlite
from hashlib import sha256
from io import BytesIO
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile

if not __debug__:
    raise RuntimeError("Run this verification with Python assertions enabled.")
atlas, db = (Path(x).resolve() for x in sys.argv[1:])
stat = atlas / "analysis/clustering/statistical"
kit = atlas / "analysis/clustering/cluster-reproduction-kit.zip"
assert sha256(kit.read_bytes()).hexdigest() == (
    "de0916a13f8081ba00154153d5d748a692226b634a401a64e45727b340f1f91e"
)
with ZipFile(kit) as outer:
    archive = outer.read("analysis/clustering/statistical/output/statistical-memberships.zip")
with ZipFile(BytesIO(archive)) as inner:
    expected = inner.read("memberships.tsv")
with TemporaryDirectory() as tmp:
    output = Path(tmp)
    for script in ("cluster.py", "validate.py"):
        subprocess.run([sys.executable, "-B", str(stat / script),
                        str(db), str(output)], check=True)
    with ZipFile(output / "statistical-memberships.zip") as fitted:
        actual = fitted.read("memberships.tsv")
    assert actual == expected
    print("memberships.tsv", sha256(actual).hexdigest())
    for name in ("results.json", "model-selection.csv", "independent-silhouette.csv",
                 "ward-merges.csv", "partition-comparisons.csv", "cluster-profiles.csv"):
        assert (output / name).read_text(encoding="utf-8") == (
            stat / "output" / name
        ).read_text(encoding="utf-8")
