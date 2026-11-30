"""Build the edition 3.2 evidence archive and replay it in an empty directory."""
import argparse
import hashlib
import json
import subprocess
import sys
from pathlib import Path, PurePosixPath
from tempfile import TemporaryDirectory
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

HERE = Path(__file__).resolve().parent
PREFIX = "reconstruction-v3-2/"
TARGET = "rh-historical-reconstruction-v3-2.zip"
BASE = "reconstruction-v3-1/rh-historical-reconstruction-v3-1.zip"
BASE_SHA = "d20bf67cb788828d17b230bfe3e67057930613c81c98c7921385a816aa0be9a0"


def digest(data):
    return hashlib.sha256(data).hexdigest()


def build():
    frozen = (HERE.parent / BASE).read_bytes()
    assert digest(frozen) == BASE_SHA
    files = {BASE: frozen, "README.md": (HERE / "REPLAY.md").read_bytes()}
    for path in sorted(HERE.iterdir()):
        if path.suffix in {".md", ".py", ".json", ".gp", ".csv"} and path.name not in {
            "attachment-readback.json", "extracted-replay.json",
        }:
            files[PREFIX + path.name] = path.read_bytes()
    manifest = {"edition":"3.2", "release":"40e56bab026552e089d7afcfeff08d2defb9c005",
                "previous_archive_sha256":BASE_SHA,
                "files":[{"path":p,"bytes":len(b),"sha256":digest(b)} for p,b in sorted(files.items())]}
    files["MANIFEST.json"] = (json.dumps(manifest, indent=2) + "\n").encode()
    with ZipFile(HERE / TARGET, "w") as archive:
        for path, data in sorted(files.items()):
            info = ZipInfo(path, (2026, 11, 29, 0, 0, 0))
            info.compress_type = ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            archive.writestr(info, data, compresslevel=9)


def unpack(path, root):
    with ZipFile(path) as archive:
        manifest = json.loads(archive.read("MANIFEST.json"))
        names = {row["path"] for row in manifest["files"]}
        assert len(archive.namelist()) == len(names) + 1
        assert set(archive.namelist()) == names | {"MANIFEST.json"}
        for row in manifest["files"]:
            name = PurePosixPath(row["path"])
            dest = (root / name).resolve()
            assert dest.is_relative_to(root) and not name.is_absolute()
            data = archive.read(row["path"])
            assert len(data) == row["bytes"] and digest(data) == row["sha256"], name
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(data)
        return len(names)


def verify(path):
    with TemporaryDirectory(prefix="rh32-") as directory:
        root = Path(directory).resolve()
        count = unpack(path, root)
        assert digest((root / BASE).read_bytes()) == BASE_SHA
        previous_count = unpack(root / BASE, root)
        def run(*args):
            return subprocess.run([sys.executable, "-X", "utf8", *map(str, args)], cwd=root,
                                  capture_output=True, text=True, encoding="utf-8", check=True).stdout
        ledger = root / PREFIX / "ledger.csv"
        source_rows = ledger.read_text(encoding="utf-8-sig").splitlines()
        score = root / PREFIX / "scoreboard.json"
        old_score = json.loads(score.read_bytes())
        run(PREFIX + "build32.py")
        assert old_score == json.loads(score.read_bytes())
        assert source_rows == ledger.read_text(encoding="utf-8-sig").splitlines()
        checks = json.loads(run(PREFIX + "replay32.py", "--ledger"))
        prior_checks = json.loads(run("reconstruction-v3-1/bundle.py", "--verify", BASE))
        return dict(sha256=digest(path.read_bytes()), bytes=path.stat().st_size,
                    edition_files=count, edition_31_files=previous_count, controls=checks,
                    previous_replay=prior_checks, identical_ledger=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--verify", type=Path)
    parser.add_argument("--receipt", type=Path)
    args = parser.parse_args()
    if args.verify:
        report = verify(args.verify.resolve())
        if args.receipt:
            args.receipt.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
        print(json.dumps(report))
    else:
        build()
