"""Validate and package an immutable ranking database and its companion table into Notion-sized ZIP parts."""
import argparse
import csv
import gzip
import hashlib
import json
import sqlite3
import zipfile
from contextlib import closing
from pathlib import Path

from restore_rankings import BLOCK, checksum

CHUNK_BYTES = 18 * 1024 * 1024


def validate(results):
    dbfile = results / "rankings.sqlite"
    summary = json.loads((results / "summary.json").read_text("utf-8"))
    if summary.get("shells_max_horizon") != 4 or summary.get("unique_reach_nodes") != summary["nodes"]:
        raise ValueError("Final four-shell computation has not completed")
    with closing(sqlite3.connect(dbfile.resolve().as_uri()+"?mode=ro&immutable=1", uri=True)) as conn:
        checks = [row[0] for row in conn.execute("PRAGMA integrity_check")]
        if checks != ["ok"]:
            raise ValueError(f"SQLite validation failed: {checks[:3]}")
        nodes = conn.execute("SELECT COUNT(*) FROM nodes").fetchone()[0]
        links = conn.execute("SELECT COUNT(*) FROM edges").fetchone()[0]
        scores = conn.execute("SELECT COUNT(*) FROM scores").fetchone()[0]
        ranked = conn.execute("SELECT COUNT(*) FROM ranked").fetchone()[0]
        shell_rows = conn.execute("SELECT COUNT(*) FROM all_shells").fetchone()[0]
        schema = dict(conn.execute("SELECT name,type FROM sqlite_master WHERE type IN ('table','view')"))
    if nodes != summary["nodes"] or links != summary["unique_links"] or nodes != scores or ranked != nodes or shell_rows != nodes:
        raise ValueError("SQLite inventory does not match the finished computation")
    tab = results/"all-rankings.tsv.gz"
    with gzip.open(tab,"rt",encoding="utf-8",newline="") as stream:
        reader = csv.reader(stream,delimiter="\t")
        columns = next(reader)
        records = sum(1 for _ in reader)
    required_columns = {"id","name","shell1","shell2","shell3","shell4","reach4"}
    if records != nodes or not required_columns.issubset(columns):
        raise ValueError("Rankings table differs from the database inventory")
    return {"sqlite_integrity_check":"ok","nodes":nodes,"edges":links,"scores":scores,
            "ranked_rows":ranked,"all_shells_rows":shell_rows,"table_data_rows":records,
            "table_columns":columns,"schema_objects":schema}


def info(name,compression):
    meta = zipfile.ZipInfo(name, date_time=(1980,1,1,0,0,0))
    meta.compress_type = compression
    meta.external_attr = 0o644 << 16
    return meta


def split_artifact(out, name, output, stream, container):
    parts = []
    whole = hashlib.sha256()
    length = stream.stat().st_size
    count = (length+CHUNK_BYTES-1)//CHUNK_BYTES
    with stream.open("rb") as src:
        for order in range(1,count+1):
            segment = src.read(CHUNK_BYTES)
            whole.update(segment)
            filename = f"alpoge-{name}-{order:03d}-of-{count:03d}.zip"
            destination = out / filename
            with zipfile.ZipFile(destination,"w") as wrapper:
                wrapper.writestr(info("segment.bin",zipfile.ZIP_STORED),segment)
            with zipfile.ZipFile(destination) as reopened:
                recovered = reopened.read("segment.bin")
                if recovered != segment:
                    raise ValueError(f"ZIP read-back mismatch: {filename}")
            parts.append({"order":order,"filename":filename,"bytes":destination.stat().st_size,
                          "sha256":checksum(destination),"segment_bytes":len(segment)})
    return {"output":output.name,"output_bytes":output.stat().st_size,"output_sha256":checksum(output),
            "container":container,"stream":stream.name,"stream_bytes":length,"stream_sha256":whole.hexdigest(),
            "part_count":count,"parts":parts}


def main(results,out):
    out.mkdir(parents=True,exist_ok=True)
    evidence = validate(results)
    print(json.dumps(evidence),flush=True)
    db = results/"rankings.sqlite"
    inner = out/"rankings-database.zip"
    with zipfile.ZipFile(inner,"w",compression=zipfile.ZIP_DEFLATED,compresslevel=5) as archive:
        with db.open("rb") as original, archive.open(info(db.name,zipfile.ZIP_DEFLATED),"w",force_zip64=True) as target:
            for block in iter(lambda: original.read(BLOCK), b""):
                target.write(block)
    with zipfile.ZipFile(inner) as archive, archive.open(db.name) as source:
        if hashlib.file_digest(source,"sha256").hexdigest() != checksum(db):
            raise ValueError("Compressed database failed full read-back")
    table = results/"all-rankings.tsv.gz"
    artifacts = {"database":split_artifact(out,"database",db,inner,"zip"),
                 "table":split_artifact(out,"table",table,table,"unchanged")}
    result = {"format":"alpoge-notion-multipart-v1","payload_per_part_bytes":CHUNK_BYTES,
              "validation":evidence,"artifacts":artifacts}
    (out/"manifest.json").write_text(json.dumps(result,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    print(json.dumps({k:{"parts":v["part_count"],"bytes":v["stream_bytes"],"sha256":v["output_sha256"]}
                      for k,v in artifacts.items()}),flush=True)


if __name__ == "__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("results",type=Path)
    parser.add_argument("output",type=Path)
    args=parser.parse_args()
    main(args.results,args.output)
