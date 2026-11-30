"""Build, inspect and check the fifth edition's portable formal source archive.

The build machine has the original release parts and the previous source audit.
The lookup and verification commands in the resulting ZIP use only Python 3.12+.
"""
import argparse
import csv
from datetime import datetime
import gzip
import hashlib
import io
import json
import lzma
import os
from pathlib import Path, PurePosixPath
import re
import shutil
import subprocess
import sys
import tarfile
import tempfile
import time
import urllib.request
import zipfile
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from contextlib import ExitStack
from itertools import islice

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
WORK = HERE / ".build" / "formal"
ARCHIVE = WORK / "formal-proof-sources.zip"
PROJECT = "40e56bab026552e089d7afcfeff08d2defb9c005"
LEAN = "819816b2e0a3bf405af45ae5c7af2491d8f5bee6"
UPSTREAM = "https://math.mit.edu/~drew/grh/"
TARGETS = ["riemannHypothesis", "riemannZeta_eq_zero_re", "LFunction_ne_zero_of_half_lt_re",
           "LFunction_eq_zero_re", "LFunction_eq_zero_re_of_isPrimitive"]


def sha(data):
    return hashlib.sha256(data).hexdigest()


def file_sha(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def json_bytes(data):
    return (json.dumps(data, ensure_ascii=False, indent=2) + "\n").encode()


def project_stream(stack):
    sys.path.insert(0, str(ROOT / "analysis"))
    import audit_source
    handles, parts = audit_source.authenticated_parts(ROOT / "analysis/data", stack)
    return audit_source.regular_members(handles), parts


def configuration():
    with ExitStack() as stack:
        members, _ = project_stream(stack)
        return dict(islice(members, 3))


def pins():
    packages = json.loads(configuration()["lean/lake-manifest.json"])["packages"]
    return [{"name": "lean4", "url": "https://github.com/leanprover/lean4", "rev": LEAN},
            *[{key: package[key] for key in ("name", "url", "rev")} for package in packages]]


def transfer(url, dest, ceiling):
    dest.parent.mkdir(parents=True, exist_ok=True)
    if dest.exists():
        return
    with tempfile.NamedTemporaryFile(dir=dest.parent, delete=False) as out:
        partial = Path(out.name)
    try:
        for attempt in range(3):
            try:
                req = urllib.request.Request(url, headers={"User-Agent": "RH-public-source-edition/1.0"})
                with urllib.request.urlopen(req, timeout=120) as response, partial.open("wb") as out:
                    while block := response.read(1024 * 1024):
                        out.write(block)
                        if out.tell() > ceiling:
                            raise ValueError(f"Unanticipated download size for {url}")
                partial.replace(dest)
                return
            except OSError:
                if attempt == 2:
                    raise
                time.sleep(1 + attempt)
    finally:
        partial.unlink(missing_ok=True)


def fetch():
    def acquire(pkg):
        name, revision = pkg["name"], pkg["rev"]
        repo = pkg["url"].removeprefix("https://github.com/")
        stem = WORK / "upstream" / name
        transfer(f"https://api.github.com/repos/{repo}/git/commits/{revision}", stem.with_suffix(".json"), 2_000_000)
        transfer(f"https://codeload.github.com/{repo}/tar.gz/{revision}", stem.with_suffix(".tar.gz"), 250_000_000)
        print(f"Downloaded {name} {revision}: {stem.with_suffix('.tar.gz').stat().st_size:,} bytes", flush=True)
    with ThreadPoolExecutor(max_workers=5) as executor:
        list(executor.map(acquire, pins()))
    for name in ["SHA256SUMS", "Audit.lean", "audit.log", "sandbox-build.sh", "sandbox-build-continue.sh",
                 "sandbox-timeline.txt", "nanoda.log", "con-leche-compare.log", "comparator.json"]:
        transfer(UPSTREAM + name, WORK / "verification" / name, 3_000_000)


def pack_project():
    out = WORK / "project"
    (out / "blocks").mkdir(parents=True, exist_ok=True)
    census = ROOT / "analysis/source_audit/files.tsv"
    with census.open(encoding="utf-8", newline="") as source:
        expected = {r["archive_path"]: r["sha256"] for r in csv.DictReader(source, delimiter="\t")}
    rows = []
    size, lines, lean_count = 0, 0, 0
    recipe = []
    segment = bytearray()
    jobs = []
    number = 0
    def compress(n, chunk):
        (out / "blocks" / f"{n:03}.xz").write_bytes(lzma.compress(chunk, preset=1))
    with ExitStack() as stack, ThreadPoolExecutor(max_workers=5) as pool:
        members, parts = project_stream(stack)
        for name, data in members:
            digest = sha(data)
            if expected.pop(name, None) != digest:
                raise ValueError(f"Missing, duplicated or changed project file {name}")
            if len(segment) >= 5 * 1024**2:
                jobs.append(pool.submit(compress, number, bytes(segment)))
                if len(jobs) >= 6:
                    jobs.pop(0).result()
                number += 1
                segment.clear()
            rows.append(f"{name}\t{number}\t{len(segment)}\t{len(data)}\t{digest}\n")
            recipe.append(f"{digest}  {name}\n")
            segment.extend(data)
            size += len(data)
            if name.endswith(".lean"):
                lines += data.count(b"\n")
                lean_count += 1
        jobs.append(pool.submit(compress, number, bytes(segment)))
        for job in jobs:
            job.result()
    if expected or (len(rows), lean_count, size, lines) != (175190, 175187, 1030536719, 17374215):
        raise ValueError("Incomplete original archive")
    recipe.sort(key=lambda line: line[66:])
    manifest_sha = sha("".join(recipe).encode())
    if manifest_sha != "380706b2ca07209ec036033503a2cfb11ce3d5a7dc002d172174f4b41d65d0a6":
        raise ValueError("Published SHA-256 manifest agreement failed")
    (out / "files.tsv").write_text("path\tblock\toffset\tbytes\tsha256\n"+"".join(rows),encoding="utf-8",newline="\n")
    (out / "receipt.json").write_bytes(json_bytes(dict(project=PROJECT, parts=parts, files=len(rows),
        lean_files=lean_count, file_bytes=size, physical_lean_lines=lines, blocks=number+1,
        original_tar_gz_sha256="9631b4f020199e580ba86178cb56c6e9b09f690c2369a80dc4334aa93f49c7fc",
        published_file_manifest_sha256=manifest_sha)))
    print("Confirmed all project files against the release manifest;", number+1, "indexed XZ blocks", flush=True)


def git_hash(kind, data):
    return hashlib.sha1(f"{kind} {len(data)}\0".encode()+data).hexdigest()


def commit_object(record):
    verification = record["verification"]
    if verification["signature"]:
        prefix, message = verification["payload"].split("\n\n", 1)
        sg = verification["signature"]
        for signature in (sg, sg.rstrip("\n")):
            candidate = prefix + "\ngpgsig " + signature.replace("\n", "\n ") + "\n\n" + message
            for extra in ("", "\n"):
                raw = (candidate+extra).encode()
                if git_hash("commit",raw) == record["sha"]:
                    return raw
    else:
        header = "tree "+record["tree"]["sha"]+"\n"+"".join("parent "+p["sha"]+"\n" for p in record["parents"])
        people = []
        for key in ("author", "committer"):
            person = record[key]
            when = int(datetime.fromisoformat(person["date"]).timestamp())
            people.append(f"{key} {person['name']} <{person['email']}> {when}")
        # GitHub supplies UTC timestamps for unsigned commits. Recover the
        # original timezone bytes, accepting only an exact full commit hash.
        zones = [f"{s}{hour:02}{m:02}" for s in ("+", "-") for hour in range(15) for m in (0,15,30,45)]
        for a in zones:
            for b in zones:
                for extra in ("\n", ""):
                    raw = f"{header}{people[0]} {a}\n{people[1]} {b}\n\n{record['message']}{extra}".encode()
                    if git_hash("commit",raw) == record["sha"]:
                        return raw
    raise ValueError("Could not reconstruct commit "+record["sha"])


def track_snapshot(stream, pkg, expected, imports=None):
    """Hash Git blobs and ordered Git trees, respecting file modes and symlinks."""
    tree = {}
    modules = set()
    total, lean_files, regular, links = 0, 0, 0, 0
    with tarfile.open(fileobj=stream, mode="r|gz") as tar:
        for item in tar:
            parts = PurePosixPath(item.name).parts
            if ".." in parts or item.name.startswith("/") or not parts[0].endswith("-"+pkg["rev"]):
                raise ValueError("Invalid path or snapshot revision "+item.name)
            if item.isdir():
                continue
            if item.isfile():
                data = tar.extractfile(item).read()
                mode = "100755" if item.mode & 0o111 else "100644"
                regular += 1
                total += len(data)
                if item.name.endswith(".lean"):
                    lean_files += 1
                    if imports is not None:
                        modpath = "/".join(parts[1:])[:-5]
                        for prefix in ("src/lean/", "src/", "stdlib/", "src/lake/"):
                            if modpath.startswith(prefix):
                                modules.add(modpath.removeprefix(prefix).replace("/", "."))
                        modules.add(modpath.replace("/", "."))
            elif item.issym():
                mode, data = "120000", item.linkname.encode()
                links += 1
            else:
                raise ValueError("Unknown Git archive entry "+item.name)
            node = tree
            for parent in parts[1:-1]:
                node = node.setdefault(parent,{})
            if parts[-1] in node:
                raise ValueError("Duplicate Git file "+item.name)
            node[parts[-1]] = (mode, git_hash("blob",data))
        if tar.pax_headers.get("comment") != pkg["rev"]:
            raise ValueError("Archive commit comment differs for "+pkg["name"])
    def directory(node):
        entries = []
        for name, child in node.items():
            if isinstance(child,dict):
                mode, digest = "40000", directory(child)
            else:
                mode, digest = child
            key = name.encode() + (b"/" if mode == "40000" else b"")
            entries.append((key, mode.encode()+b" "+name.encode()+b"\0"+bytes.fromhex(digest)))
        return git_hash("tree",b"".join(entry for _, entry in sorted(entries)))
    actual = directory(tree)
    if actual != expected:
        raise ValueError(f"{pkg['name']}: reconstructed {actual}, expected tree {expected}")
    return dict(files=regular,symlinks=links,lean_files=lean_files,regular_file_bytes=total,tree=actual,
                resolved_imports=sorted(modules & (imports or set())))


def inspect_foundations():
    d = WORK/"upstream"
    out = []
    with (ROOT/"analysis/source_audit/imports.tsv").open(encoding="utf-8",newline="") as stream:
        external = {r["external_target_module"] for r in csv.DictReader(stream,delimiter="\t")} - {""}
    if len(external) != 348:
        raise ValueError("Wrong external import census")
    def check(pkg):
        name = pkg["name"]
        record = json.loads((d/(name+".json")).read_bytes())
        if record["sha"] != pkg["rev"]:
            raise ValueError("Commit metadata mismatch "+name)
        raw = commit_object(record)
        (d/(name+".commit")).write_bytes(raw)
        archive = d/(name+".tar.gz")
        with archive.open("rb") as source:
            info = track_snapshot(source,pkg,record["tree"]["sha"],external)
        print("Verified pinned commit and entire Git tree of",name,info["files"],flush=True)
        return dict(**pkg,**info,tar_gz_bytes=archive.stat().st_size,tar_gz_sha256=file_sha(archive))
    with ThreadPoolExecutor(max_workers=3) as pool:
        out = list(pool.map(check,pins()))
    reached = set().union(*(set(pkg["resolved_imports"]) for pkg in out))
    if reached != external:
        raise ValueError("Missing explicit external modules: "+str(sorted(external-reached)))
    (d/"snapshot-receipt.json").write_bytes(json_bytes(out))


README = """# Offline proof sources

This ZIP is both an ordinary archive and an executable Python zipapp. Save it as formal-proof-sources.zip. Use Python 3.12 or later, without installing any third-party Python package.

    python formal-proof-sources.zip info
    python formal-proof-sources.zip read src/Main.lean
    python formal-proof-sources.zip lookup riemannHypothesis
    python formal-proof-sources.zip lookup Deduction.landau_window_contra
    python formal-proof-sources.zip read src/Development/AutomorphicArithmetic/CharacterBoxes/ClaimStrip.lean 23 35
    python formal-proof-sources.zip external mathlib Mathlib/NumberTheory/LSeries/RiemannZeta.lean
    python formal-proof-sources.zip verify

Lookup prints an indexed declaration and its numbered source lines. A final unqualified name is accepted if unique. The release contains compiler-generated declarations and repeated short names; supply the qualified form or use the printed file and bounds when several match. The location index is derived from James Shore's v0.2.1 source-to-environment projection. Reading does not extract the source tree. Each file is checked against its recorded SHA-256 as it is displayed. 'external' prints an upstream regular file; optional beginning and ending line numbers work there too.

The 197 independently compressed project blocks preserve all regular-file contents. The paths and offsets are in project/files.tsv. The ten upstream archives are unmodified GitHub commit snapshots, including their licenses, with the exact raw Git commit objects. Their complete Git trees have been reproduced, including executable bits and symlink targets. The Lean archive includes the source of Lean core, the kernel and bootstrapping stage. No installed compiler, binary dependency cache, .olean build or exported kernel term file is distributed.

## Restoring the checkable project

On Linux or a case-sensitive POSIX filesystem with Git, use a fresh path for each of the following commands. The first restores all project files plus the original Lake packages under .lake/packages. The second is optional for an environment already equipped with the indicated toolchain.

    python formal-proof-sources.zip restore ./rh-project
    python formal-proof-sources.zip checkout lean4 ./lean4-v4.33.1

The packages are exact, shallow Git checkouts. The restored project directory contains lakefile.toml and lean-toolchain. 'checkout mathlib PATH' or another package name restores just that upstream repository. The checkout command needs POSIX symlinks, executable permissions and Git. A single failed restoration can be diagnosed via its message and repeated in a fresh directory. The read, lookup and verify commands also run on Windows.

In a provisioned Lean v4.33.1 environment, run these commands from the restored project directory:

    lean --version
    lake build Main
    lake env lean ../Audit.lean

For the last command, first save the embedded audit source next to the project via 'python formal-proof-sources.zip export-record Audit.lean ../Audit.lean'. This audits targets in the resulting local build. The submission's source lock pins all nine Lake packages. For build tools, native dependencies, memory and disk provisioning, consult the Lean source's build instructions and verification/sandbox-build.sh in this ZIP; the published sandbox run started with an installed toolchain and pre-provisioned dependency artifacts. The complete project build was not rerun for this edition. We tested source authentication, lookup, and restoration of a pinned dependency. The PDF separates these checks from independent kernel replay.

## Records and reference identities

The source archive originally distributed as fourteen parts has joined SHA-256 9631b4f020199e580ba86178cb56c6e9b09f690c2369a80dc4334aa93f49c7fc. Its canonical list of per-file SHA-256 values has SHA-256 380706b2ca07209ec036033503a2cfb11ce3d5a7dc002d172174f4b41d65d0a6. The repacking changes the container; it preserves and verifies all 175,190 regular member paths and contents.

The project's sources are identified by https://github.com/leanprover-community/riemann-hypothesis/tree/40e56bab026552e089d7afcfeff08d2defb9c005 . The import inventory and source census cover the entire author release. The kernel dependency counts use https://github.com/james-shore/rh-proof-dependencies/releases/tag/v0.2.1 . They record constants and graph relationships, with no proof bodies.

The small audit and independent check records were downloaded from https://math.mit.edu/~drew/grh/ and were individually compared with that site's SHA256SUMS. The full elaborated Main export can be checked independently through the procedure on that page. Its compressed SHA-256 is 61a8938ad5f5e57397c1c0e3b954916af546d9004ade01c3555744a681b05381. Its 61,570,595,788 uncompressed bytes have SHA-256 5ea74b912147c5c93cc2b6d70cc727cf908df2f62ac6a20480a3fa02f6be244e.
"""


def build_archive():
    project = WORK/"project"
    snapshots = WORK/"upstream"
    source_locations = ROOT/"analysis/data/shore-v0.2.1/decls.csv.gz"
    if file_sha(source_locations) != "bdfeae289f2db8b279816439049f26ba69ec993af2bab3b30d53340fe02493b9":
        raise ValueError("Declaration locations differ from Shore v0.2.1")
    with (project/"files.tsv").open(encoding="utf-8") as stream:
        ids = {row["path"].removeprefix("lean/"):n for n,row in enumerate(csv.DictReader(stream,delimiter="\t"))}
    mini = WORK/"declarations.tsv"
    with gzip.open(source_locations,"rt",encoding="utf-8",newline="") as source, mini.open("w",encoding="utf-8",newline="\n") as target:
        count = 0
        for row in csv.DictReader(source):
            target.write(f"{row['decl']}\t{ids[row['file']]}\t{row['start_line']}\t{row['end_line']}\n")
            count += 1
    if count != 1063284:
        raise ValueError("Incomplete declaration index")
    verified = WORK/"verification"
    published = dict(line.split(maxsplit=1)[::-1] for line in (verified/"SHA256SUMS").read_text().splitlines())
    for record in verified.iterdir():
        if record.name != "SHA256SUMS" and file_sha(record) != published.get(record.name):
            raise ValueError("MIT checksum mismatch for "+record.name)
    files = {"__main__.py":Path(__file__),"index/declarations.tsv":mini,
        "index/kernel-closure.csv":ROOT/"analysis/external_results/per-headline.csv",
        "index/kernel-closure-union.json":ROOT/"analysis/external_results/summary.json"}
    for p in sorted(project.rglob("*")):
        if p.is_file():
            files["project/"+p.relative_to(project).as_posix()]=p
    for p in sorted(snapshots.iterdir()):
        if p.name == "snapshot-receipt.json" or p.suffix in (".gz",".commit"):
            files["foundations/"+p.name]=p
    for p in sorted(verified.iterdir()):
        files["verification/"+p.name]=p
    partial = ARCHIVE.with_suffix(".partial.zip")
    hashes = {}
    def write(z,name,data,compression):
        entry = zipfile.ZipInfo(name,(2026,11,25,0,0,0))
        entry.compress_type = compression
        entry.external_attr = 0o100644 << 16
        z.writestr(entry,data)
        hashes[name] = sha(data)
    with zipfile.ZipFile(partial,"w",allowZip64=True) as z:
        write(z,"README.md",README.encode(),zipfile.ZIP_DEFLATED)
        for name,path in files.items():
            method = zipfile.ZIP_STORED if name.endswith((".gz",".xz")) else zipfile.ZIP_DEFLATED
            write(z,name,path.read_bytes(),method)
        write(z,"SHA256SUMS",("".join(h+"  "+n+"\n" for n,h in sorted(hashes.items()))).encode(),zipfile.ZIP_DEFLATED)
    partial.replace(ARCHIVE)
    print(ARCHIVE,ARCHIVE.stat().st_size,file_sha(ARCHIVE),flush=True)


def project_rows(z):
    with z.open("project/files.tsv") as f, io.TextIOWrapper(f,encoding="utf8",newline="") as text:
        return list(csv.DictReader(text,delimiter="\t"))


def one_file(z, row, chunk=None):
    if chunk is None:
        chunk = lzma.decompress(z.read(f"project/blocks/{int(row['block']):03}.xz"))
    offset, size = int(row["offset"]),int(row["bytes"])
    data = chunk[offset:offset+size]
    if len(data) != size or sha(data) != row["sha256"]:
        raise ValueError("Project content hash mismatch: "+row["path"])
    return data


def print_lines(data, start=1, end=None):
    lines=data.decode("utf8").splitlines()
    if start < 1 or start > len(lines) or (end is not None and (end<start or end>len(lines))):
        raise ValueError(f"Line range outside 1–{len(lines)}")
    for n,line in enumerate(lines[start-1:end],start):
        print(f"{n:>5}  {line}")


def lookup(z, query):
    rows=project_rows(z)
    exact, partial = [],[]
    with z.open("index/declarations.tsv") as src, io.TextIOWrapper(src,encoding="utf-8") as lines:
        for line in lines:
            name, index, start, end = line.rstrip("\n").split("\t")
            if query == name or name.endswith("."+query):
                matches=exact if query == name else partial
                matches.append((name,rows[int(index)],int(start),int(end)))
    choices=exact or partial
    if not choices:
        raise ValueError("No indexed source declaration: "+query)
    for name,row,start,end in choices:
        print(f"{name} — {row['path']} lines {start}–{end}")
        if len(choices)==1:
            print_lines(one_file(z,row),start,end)


def snapshot_info(z):
    return json.loads(z.read("foundations/snapshot-receipt.json"))


def snapshot(z,name):
    return next(p for p in snapshot_info(z) if p["name"]==name)


def verify(z):
    members = dict(line.split("  ",1)[::-1] for line in z.read("SHA256SUMS").decode().splitlines())
    if len(z.namelist())!=len(set(z.namelist())) or set(members) != set(z.namelist())-{"SHA256SUMS"}:
        raise ValueError("Archive membership differs from SHA256SUMS")
    for name,digest in members.items():
        with z.open(name) as stream:
            if hashlib.file_digest(stream,"sha256").hexdigest()!=digest:
                raise ValueError("Archive checksum mismatch: "+name)
    rows=project_rows(z)
    block,chunk,offset=-1,b"",0
    recipe=[]
    config={}
    for r in rows:
        current=int(r["block"])
        if current!=block:
            if current!=block+1 or len(chunk)!=offset:
                raise ValueError("Project indexing discontinuity")
            block,offset,chunk=current,0,lzma.decompress(z.read(f"project/blocks/{current:03}.xz"))
        if int(r["offset"])!=offset:
            raise ValueError("Overlapping project index")
        data=one_file(z,r,chunk)
        offset+=len(data)
        if r["path"] in ("lean/lake-manifest.json","lean/lean-toolchain"):
            config[r["path"]]=data
        recipe.append(f"{r['sha256']}  {r['path']}\n")
    if len(rows)!=175190 or offset!=len(chunk) or sha("".join(sorted(recipe,key=lambda r:r[66:])).encode())!= \
            "380706b2ca07209ec036033503a2cfb11ce3d5a7dc002d172174f4b41d65d0a6":
        raise ValueError("Source tree differs from the published per-file manifest")
    expected={p["name"]:p["rev"] for p in json.loads(config["lean/lake-manifest.json"])["packages"]}
    expected["lean4"]=LEAN
    packages=snapshot_info(z)
    if config["lean/lean-toolchain"].strip()!=b"leanprover/lean4:v4.33.1" or expected!={p["name"]:p["rev"] for p in packages}:
        raise ValueError("Foundation revisions differ from original locks")
    for p in packages:
        name=p["name"]
        raw=z.read(f"foundations/{name}.commit")
        if git_hash("commit",raw)!=p["rev"] or raw.splitlines()[0]!=("tree "+p["tree"]).encode():
            raise ValueError("Bad commit: "+name)
        with z.open(f"foundations/{name}.tar.gz") as stream:
            stats=track_snapshot(stream,p,p["tree"])
        if any(stats[k]!=p[k] for k in ("files","symlinks","lean_files","regular_file_bytes")):
            raise ValueError("Foundation inventory differs: "+name)
    print(f"Verified {len(rows):,} original project files, {len(packages)} complete pinned Git trees, and all archive member hashes.")


def checkout(z, pkg, destination):
    if os.name != "posix" and pkg["symlinks"]:
        raise ValueError("This checkout needs POSIX symlink support. Source reads and verification also run on Windows.")
    if destination.exists():
        raise ValueError(f"Destination must be a fresh path: {destination}")
    destination.parent.mkdir(parents=True,exist_ok=True)
    name=pkg["name"]
    with tempfile.TemporaryDirectory(dir=destination.parent) as temporary:
        staging=Path(temporary)
        with z.open(f"foundations/{name}.tar.gz") as stream, tarfile.open(fileobj=stream,mode="r|gz") as tar:
            tar.extractall(staging,filter="data")
        folders=list(staging.iterdir())
        if len(folders)!=1 or not folders[0].name.endswith("-"+pkg["rev"]):
            raise ValueError("Invalid checkout root")
        repo=folders[0]
        def git(*args, data=None):
            return subprocess.run(["git","-C",str(repo),"-c","core.autocrlf=false",*args],input=data,
                stdout=subprocess.PIPE,check=True).stdout.decode().strip()
        git("init","--quiet")
        git("config","core.filemode","true")
        git("add","-f","--all")
        if git("write-tree")!=pkg["tree"]:
            raise ValueError(f"Filesystem cannot reproduce the exact Git tree for {name}")
        revision=git("hash-object","-w","-t","commit","--stdin",data=z.read(f"foundations/{name}.commit"))
        if revision!=pkg["rev"]:
            raise ValueError("Restored Git revision mismatch")
        (repo/".git/shallow").write_text(revision+"\n",encoding="ascii")
        git("update-ref","HEAD",revision)
        git("remote","add","origin",pkg["url"])
        repo.rename(destination)
    print(f"Restored {name} at {revision}")


def restore(z,destination):
    if destination.exists() or os.name!="posix":
        raise ValueError("Use a fresh path on a case-sensitive POSIX filesystem")
    destination.mkdir(parents=True)
    previous=-1
    for row in project_rows(z):
        block=int(row["block"])
        if block!=previous:
            chunk=lzma.decompress(z.read(f"project/blocks/{block:03}.xz"))
            previous=block
        relative=PurePosixPath(row["path"]).relative_to("lean")
        if ".." in relative.parts:
            raise ValueError("Invalid project path")
        path=destination/relative
        path.parent.mkdir(parents=True,exist_ok=True)
        with path.open("xb") as f:
            f.write(one_file(z,row,chunk))
    for p in snapshot_info(z):
        if p["name"]!="lean4":
            checkout(z,p,destination/".lake/packages"/p["name"])


def main():
    if not zipfile.is_zipfile(sys.argv[0]):
        if len(sys.argv)>1 and sys.argv[1] in {"fetch","project","foundations","build"}:
            return {"fetch":fetch,"project":pack_project,"foundations":inspect_foundations,"build":build_archive}[sys.argv[1]]()
        raise SystemExit("Builder commands: fetch, project, foundations, build. Use the resulting ZIP to read or verify.")
    if hasattr(sys.stdout,"reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    parser=argparse.ArgumentParser(description="Read the complete formal proof source archive")
    verbs=parser.add_subparsers(dest="cmd",required=True)
    for cmd in ("info","verify"):
        verbs.add_parser(cmd)
    for cmd in ("read","external"):
        sub=verbs.add_parser(cmd)
        if cmd=="external": sub.add_argument("package")
        sub.add_argument("path")
        sub.add_argument("start",nargs="?",type=int,default=1)
        sub.add_argument("end",nargs="?",type=int)
    verbs.add_parser("lookup").add_argument("query")
    for cmd in ("checkout","export-record","restore"):
        sub=verbs.add_parser(cmd)
        if cmd!="restore": sub.add_argument("name")
        sub.add_argument("destination",type=Path)
    args=parser.parse_args()
    with zipfile.ZipFile(sys.argv[0]) as z:
        if args.cmd=="info": print(z.read("README.md").decode())
        elif args.cmd=="verify": verify(z)
        elif args.cmd=="lookup": lookup(z,args.query)
        elif args.cmd=="read":
            name="lean/"+args.path.removeprefix("lean/")
            row=next((r for r in project_rows(z) if r["path"]==name),None)
            if row is None: raise ValueError("Unknown source path: "+name)
            print_lines(one_file(z,row),args.start,args.end)
        elif args.cmd=="external":
            p=snapshot(z,args.package)
            with z.open(f"foundations/{p['name']}.tar.gz") as stream, tarfile.open(fileobj=stream,mode="r|gz") as tar:
                for m in tar:
                    if m.isfile() and m.name.partition("/")[2]==args.path:
                        print_lines(tar.extractfile(m).read(),args.start,args.end)
                        break
                else: raise ValueError("Unknown upstream file: "+args.path)
        elif args.cmd=="restore": restore(z,args.destination)
        elif args.cmd=="checkout": checkout(z,snapshot(z,args.name),args.destination)
        elif args.cmd=="export-record":
            data=z.read("verification/"+args.name)
            with args.destination.open("xb") as f: f.write(data)


if __name__ == "__main__":
    main()
