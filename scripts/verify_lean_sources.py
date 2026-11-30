"""Compare every regular member of the authenticated original archive with its Git tree."""
import argparse
from contextlib import ExitStack
import hashlib
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "analysis"))
from audit_source import authenticated_parts, regular_members

EXPECTED_TREE = "e517b335d21898fd2506ad538a1e1775c0aaa4e4"


def git_object(kind, payload):
    header = kind + b" " + str(len(payload)).encode("ascii") + b"\0"
    return hashlib.sha1(header + payload).digest()


def tree_id(entries):
    children = []
    for name, value in entries.items():
        is_dir = isinstance(value, dict)
        oid = tree_id(value) if is_dir else value
        sort_key = name + (b"/" if is_dir else b"")
        record = (b"40000 " if is_dir else b"100644 ") + name + b"\0" + oid
        children.append((sort_key, record))
    return git_object(b"tree", b"".join(record for _, record in sorted(children)))


def verify(parts_dir):
    files = lines = 0
    entries = {}
    with ExitStack() as stack:
        streams, parts = authenticated_parts(parts_dir, stack)
        for path, data in regular_members(streams):
            prefix, *pieces = path.encode("utf-8").split(b"/")
            if prefix != b"lean" or not pieces or any(p in (b"", b".", b"..") for p in pieces):
                raise ValueError(f"Unexpected archive path {path}")
            branch = entries
            for piece in pieces[:-1]:
                branch = branch.setdefault(piece, {})
            if pieces[-1] in branch:
                raise ValueError(f"Duplicate archive path {path}")
            branch[pieces[-1]] = git_object(b"blob", data)
            if path.startswith("lean/src/") and path.endswith(".lean"):
                files += 1
                lines += data.count(b"\n") + int(bool(data) and not data.endswith(b"\n"))
    digest = tree_id(entries).hex()
    if (digest, files, lines) != (EXPECTED_TREE, 175187, 17374215):
        raise ValueError(f"Release mismatch: {digest}, {files} files, {lines} lines")
    print(f"Verified {len(parts)} archive parts, {files:,} Lean files, {lines:,} lines and Git tree {digest}.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("parts", type=Path)
    verify(parser.parse_args().parts)
