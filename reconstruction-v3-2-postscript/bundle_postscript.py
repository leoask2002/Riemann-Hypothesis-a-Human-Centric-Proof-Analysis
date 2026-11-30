"""Make or check the companion to the immutable edition 3.2 zip."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

HERE = Path(__file__).resolve().parent
NAME = "rh-reconstruction-v3-2-historical-comparisons.zip"
FILES = ("comparison.md","earlier-window.md","phase-test.md","source-register.json",
         "check_postscript.py","bundle_postscript.py","historical-comparisons.md","postscript-replay.json")


def sha(data):
    return hashlib.sha256(data).hexdigest()


def make():
    with ZipFile(HERE / NAME, "w") as z:
        content = {name:(HERE / name).read_bytes() for name in FILES}
        hashes = {name:sha(data) for name,data in content.items()}
        content["MANIFEST.json"] = (json.dumps(hashes,indent=2)+"\n").encode()
        for name,data in sorted(content.items()):
            item = ZipInfo(name,(2026,11,29,0,0,0))
            item.compress_type = ZIP_DEFLATED
            z.writestr(item,data,compresslevel=9)


def verify(path):
    with ZipFile(path) as z, TemporaryDirectory(prefix="rh-post-") as tmp:
        root = Path(tmp)
        assert sorted(z.namelist()) == sorted([*FILES, "MANIFEST.json"])
        hashes = json.loads(z.read("MANIFEST.json"))
        assert set(hashes) == set(FILES)
        for name in FILES:
            data = z.read(name)
            assert sha(data) == hashes[name]
            (root/name).write_bytes(data)
        result = subprocess.run([sys.executable, "-X", "utf8", str(root/"check_postscript.py")],
                                check=True,capture_output=True,encoding="utf-8")
        checks = json.loads(result.stdout)
        expected = json.loads((root/"postscript-replay.json").read_bytes())
        for key in ("parts","combined_sha256","utf8_bytes","pinned_RH_locations"):
            assert checks[key] == expected[key]
        assert sha((root/"historical-comparisons.md").read_bytes()) == hashes["historical-comparisons.md"]
    return {"zip":path.name,"bytes":path.stat().st_size,"sha256":sha(path.read_bytes()),
            "files_checked":len(FILES),"regenerated_combined_document":True}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--verify",type=Path)
    args = parser.parse_args()
    if not args.verify:
        make()
    print(json.dumps(verify(args.verify or HERE / NAME)))

