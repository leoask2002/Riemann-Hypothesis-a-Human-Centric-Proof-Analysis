"""Inventory the original Alpöge release without unpacking its 175,187 source files.

Run: python analysis/audit_source.py
Inputs: analysis/data/lean.tar.gz.part01 through part14.
Outputs: analysis/source_audit. Only the Python standard library is required.
"""
import argparse
import csv
import gzip
import hashlib
import io
import json
import re
import tarfile
import zipfile
from collections import Counter, defaultdict
from contextlib import ExitStack
from pathlib import Path

BASE = Path(__file__).resolve().parent
PART_HASHES = """86974b1c242ca7b6748f3299df4fc64ee0f6e06c776ac964fb64888101a3de77
1c2a2477354a9dfa97ff1ce54861e96ed885bd456fffbaaabc2028314a229c42
1465a23b1b579a881e24e5ffaf7c4c3727af28ea24741f1ec80e1d67947530a3
3929e327eecb4e2c5c7cae30e104e6a4a52fa6b82d28325bcda8e9da1c86893b
f25d7e80f7c4ad6d674aa18b323ca760f848857c8755501c149317c38a66c75d
a8c651a68327811b37dce3cca8eda5e0b2102fa227c0d395cbb7553e4dd69939
65c7e502a9b236a0f68d9e0aa6e089d4c09b9fc7a0960a149384063ccbe5e869
71b027ad6e4179c3a50ce72921e3fec0a2dd751ec7472ac2c644ad145a50ec7e
47718977ebaa8613f1647e93134479780db9320c5fa911463fd312a6257b796f
1d85ece78e0779cec26b0cce29c6462d9f90180e56d78120b152df101715240b
cf83a159d1a9540012229c376562587dd966da10cd657cbcef53acfd03232448
1aa5415bd2db83b2689afeeb946419303b3c4f599ae790ad74d38465f768b502
2de4edbce8ebdbfd0b94bc89bab518c7294209f408ec5b14a7be9e4832d9da81
53f8ea43a9b5dcab97b84a52f3ac2848711c844a5420a4c56418093bacb3c6f6""".split()
ARCHIVE_HASH = "9631b4f020199e580ba86178cb56c6e9b09f690c2369a80dc4334aa93f49c7fc"
MANIFEST_BLOB = "04ad69b8e29fc19c3ceac6a2abd292df9f49f3c7"
SOURCE_FILES = 175187
PARTS_SOURCE = "https://github.com/tamnd/riemann-lean/blob/af705e0d9a5904326eb0693310e36d9484df7f8f/manifests/parts.sha256"
MANIFEST_SOURCE = PARTS_SOURCE.replace("parts.sha256", "files.sha256")
HEADER_IMPORT = re.compile(r"^[ \t]*(?:(?:public|private|meta|all)[ \t]+)*import[ \t]+")
ANY_IMPORT = re.compile(rb"(?m)^[ \t]*(?:(?:public|private|meta|all)[ \t]+)*import[ \t]+")
MODULE_NAME = re.compile(r"(?:[^\W\d][\w'!?]*|«[^»]+»)(?:\.(?:[^\W\d][\w'!?]*|«[^»]+»))*")

class PartStream(io.RawIOBase):
    """A forward-only view of several already-authenticated parts."""
    def __init__(self, handles):
        self.handles = iter(handles)
        self.active = next(self.handles, None)

    def readable(self):
        return True

    def readinto(self, buffer):
        while self.active is not None:
            count = self.active.readinto(buffer)
            if count:
                return count
            self.active = next(self.handles, None)
        return 0

def authenticated_parts(folder, stack):
    whole = hashlib.sha256()
    handles = []
    verified = []
    for index, digest in enumerate(PART_HASHES, 1):
        name = f"lean.tar.gz.part{index:02d}"
        fp = stack.enter_context((folder / name).open("rb"))
        local = hashlib.sha256()
        for block in iter(lambda: fp.read(1024 * 1024), b""):
            local.update(block)
            whole.update(block)
        size = fp.tell()
        if local.hexdigest() != digest or size != (18000000 if index < 14 else 5275554):
            raise ValueError(f"Part mismatch: {name}")
        verified.append({"file": name, "bytes": size, "sha256": digest})
        fp.seek(0)
        handles.append(fp)
    if whole.hexdigest() != ARCHIVE_HASH:
        raise ValueError("Joined archive checksum mismatch")
    return handles, verified

def scan_imports(data):
    """The release has simple, single-line import commands. Reject unparsed candidates."""
    parsed = []
    occurrences = list(ANY_IMPORT.finditer(data))
    for match in occurrences:
        end = data.find(b"\n", match.start())
        raw = data[match.start():end if end != -1 else len(data)].decode("utf-8").strip()
        rest = HEADER_IMPORT.sub("", raw, count=1).split("--", 1)[0].strip()
        names = rest.split()
        if not names or not all(MODULE_NAME.fullmatch(name) for name in names):
            raise ValueError(f"Import command needs inspection: {raw!r}")
        lineno = data.count(b"\n", 0, match.start()) + 1
        for name in names:
            parsed.append((lineno, name))
    return parsed

def regular_members(parts):
    stream = io.BufferedReader(PartStream(parts), buffer_size=1024 * 1024)
    with stream, gzip.GzipFile(fileobj=stream) as uncompressed:
        with tarfile.open(fileobj=uncompressed, mode="r|", bufsize=1024 * 1024) as archive:
            for entry in archive:
                if entry.isdir():
                    continue
                if not entry.isfile():
                    raise ValueError(f"Unexpected archive object: {entry.name!r}")
                member = archive.extractfile(entry)
                data = member.read()
                if len(data) != entry.size:
                    raise ValueError(f"Truncated archive member: {entry.name}")
                yield entry.name, data
        # Force validation of the gzip trailer.
        while uncompressed.read(1024 * 1024):
            pass

def run(folder, out):
    out.mkdir(parents=True, exist_ok=True)
    stats = Counter()
    groups = defaultdict(Counter)
    rows = []
    imports = []
    with ExitStack() as stack:
        parts, receipts = authenticated_parts(folder, stack)
        for path, data in regular_members(parts):
            if not path.startswith("lean/") or "\t" in path or "\n" in path:
                raise ValueError(f"Unexpected archive member path: {path!r}")
            source = path.startswith("lean/src/") and path.endswith(".lean")
            module = path[len("lean/src/"):-5].replace("/", ".") if source else ""
            text = True
            try:
                data.decode("utf-8")
            except UnicodeDecodeError:
                text = False
            if source and not text:
                raise ValueError(f"Lean source is not UTF-8: {path}")
            physical = data.count(b"\n") + int(bool(data) and not data.endswith(b"\n"))
            # Count only the explicitly named whitespace bytes. No Lean tokenization.
            blank = sum(not line.strip(b" \t\r\v\f") for line in data.split(b"\n")) - int(not data or data.endswith(b"\n"))
            digest = hashlib.sha256(data).hexdigest()
            edges = scan_imports(data) if source else []
            grouped = path.split("/")[2] if source and "/" in path[len("lean/src/"):] else "(src root)"
            if source:
                for scope in (stats, groups[grouped]):
                    scope.update(source_files=1,source_bytes=len(data),physical=physical,blank=blank,
                                 explicit_imports=len(edges),lf=data.count(b"\n"),
                                 missing_final_lf=int(bool(data) and not data.endswith(b"\n")))
                stats["source_files_with_block_comment_marker"] += int(b"/-" in data)
                stats["source_files_with_line_comment_marker"] += int(b"--" in data)
                stats["source_files_with_cr"] += int(b"\r" in data)
            rows.append((path,module,len(data),physical if text else "",blank if text else "",digest,len(edges),int(text)))
            imports.extend((module,line,target) for line,target in edges)
    rows.sort()
    if stats["source_files"] != SOURCE_FILES or len({r[0] for r in rows}) != len(rows):
        raise ValueError("Source count or unique regular-path check failed")
    modules = {row[1] for row in rows if row[1]}
    if len(modules) != SOURCE_FILES:
        raise ValueError("Archive paths map to duplicate module names")
    stats["archive_regular_files"] = len(rows)
    stats["archive_regular_bytes"] = sum(r[2] for r in rows)
    stats["non_source_files"] = len(rows) - len(modules)
    stats["nonblank"] = stats["physical"] - stats["blank"]
    stats["project_import_occurrences"] = sum(target in modules for _,_,target in imports)
    stats["external_import_occurrences"] = len(imports) - stats["project_import_occurrences"]
    edge_set = {(m,target) for m,_,target in imports}
    stats["unique_explicit_module_pairs"] = len(edge_set)
    stats["unique_project_module_pairs"] = sum(t in modules for _,t in edge_set)
    stats["unique_external_module_names"] = len({t for _,t in edge_set if t not in modules})
    stats["modules_with_no_explicit_imports"] = len(modules - {m for m,_,_ in imports})
    recipe = "".join(f"{row[5]}  {row[0]}\n" for row in rows).encode("utf-8")
    blob = hashlib.sha1(f"blob {len(recipe)}\0".encode() + recipe).hexdigest()
    if blob != MANIFEST_BLOB:
        raise ValueError(f"Recreated manifest differs from published Git blob: {blob}, {len(recipe)} bytes")
    path_to_id = {r[0]:n for n,r in enumerate(rows,1)}
    module_to_id = {r[1]:path_to_id[r[0]] for r in rows if r[1]}
    files = out / "files.tsv"
    deps = out / "imports.tsv"
    with files.open("w",encoding="utf-8",newline="") as fp:
        tab = csv.writer(fp,delimiter="\t",lineterminator="\n")
        tab.writerow(["file_id","archive_path","bytes","physical_lines","blank_lines","sha256","explicit_import_occurrences","utf8"])
        for path,_,size,lines,blank,digest,count,utf in rows:
            tab.writerow([path_to_id[path],path,size,lines,blank,digest,count,utf])
    with deps.open("w",encoding="utf-8",newline="") as fp:
        tab = csv.writer(fp,delimiter="\t",lineterminator="\n")
        tab.writerow(["source_file_id","import_line","project_target_file_id","external_target_module"])
        for mod,line,target in sorted(imports,key=lambda edge:(module_to_id[edge[0]],edge[1],edge[2])):
            tab.writerow([module_to_id[mod],line,module_to_id.get(target,""),"" if target in modules else target])
    graph = defaultdict(list)
    for m,t in edge_set:
        if t in modules:
            graph[m].append(t)
    visited, pending = set(), ["Main"]
    while pending:
        item = pending.pop()
        if item not in visited:
            visited.add(item)
            pending.extend(graph[item])
    stats["reachable_from_Main_via_explicit_project_imports_including_Main"] = len(visited)
    summary = dict(archive_sha256=ARCHIVE_HASH,archive_bytes=sum(p["bytes"] for p in receipts),
                   original_commit="40e56bab026552e089d7afcfeff08d2defb9c005",parts=receipts,
                   part_checksums_source=PARTS_SOURCE,published_file_manifest=MANIFEST_SOURCE,
                   recreated_manifest_git_blob=blob,recreated_manifest_bytes=len(recipe),
                   recreated_manifest_sha256=hashlib.sha256(recipe).hexdigest(),
                   counts=dict(stats),source_roots={k:dict(v) for k,v in sorted(groups.items())},
                   tsv_sha256={f.name:hashlib.sha256(f.read_bytes()).hexdigest() for f in (files,deps)},
                   method=["Physical lines count LF terminators plus a final nonempty unterminated line.",
                           "Blank lines contain only ASCII space, tab, CR, vertical tab or form feed. Nonblank includes all remaining lines.",
                           "Every regular archive file has an exact byte count and SHA-256. Line counts are given on UTF-8-decodable files.",
                           "Explicit line-initial Lean imports only. The graph records source file imports, not which mathematical declarations the kernel depends on. Implicit Init imports are excluded.",
                           "Module name = source path below lean/src, with .lean removed and slashes replaced by dots. External = named target absent from the release source tree."])
    report=out/"summary.json"
    report.write_text(json.dumps(summary,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    for name,items in [("file-inventory.zip",[files,report,Path(__file__)]),("imports.zip",[deps,report])]:
        with zipfile.ZipFile(out/name,"w",compression=zipfile.ZIP_DEFLATED,compresslevel=6) as archive:
            for f in items:
                archive.write(f,arcname=f.name)
    print(json.dumps(summary["counts"],indent=2))
    print(f"Verified per-file manifest blob {blob} ({len(recipe)} bytes).")
    for name in ("file-inventory.zip","imports.zip"):
        f=out/name
        print(f"{name} {f.stat().st_size} bytes sha256 {hashlib.sha256(f.read_bytes()).hexdigest()}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--parts",type=Path,default=BASE/"data")
    parser.add_argument("--output",type=Path,default=BASE/"source_audit")
    args=parser.parse_args()
    run(args.parts,args.output)
