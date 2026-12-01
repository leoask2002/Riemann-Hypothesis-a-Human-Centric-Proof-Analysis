"""Verify the frozen review export and render its browsable mathematical atlas."""
import csv
import hashlib
import html
import json
import re
from collections import Counter, defaultdict
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"


def read_table(name):
    with (DATA / name).open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def unique_index(rows):
    index = {row["id"]: row for row in rows}
    if len(index) != len(rows):
        raise ValueError("Duplicate record ID")
    return index


def link(url, label):
    if urlsplit(url).scheme != "https":
        return html.escape(label)
    return f'<a href="{html.escape(url, quote=True)}">{html.escape(label)}</a>'


def main():
    snapshot = json.loads((DATA / "review-snapshot.json").read_text(encoding="utf-8"))
    for name, digest in snapshot["file_sha256"].items():
        if hashlib.sha256((DATA / name).read_bytes()).hexdigest() != digest:
            raise ValueError(f"Snapshot mismatch: {name}")
    ops = unique_index(read_table("operations.csv"))
    joins = unique_index(read_table("junctions.csv"))
    citations = defaultdict(list)
    for row in read_table("historical-evidence.csv"):
        if row["operation"] not in ops:
            raise ValueError(f"Missing operation for {row}")
        citations[row["operation"]].append(row)
    consumers = defaultdict(list)
    for j in joins.values():
        for key in json.loads(j["operation_ids_json"]):
            if key not in ops:
                raise ValueError(f"{j['id']} refers to absent operation {key}")
            consumers[key].append(j["id"])
    frozen = [r for r in ops.values() if r["original_58_whole_use_bin"]]
    totals = Counter((r["original_58_whole_use_bin"], r["reconstruction_status"]) for r in frozen)
    print("Frozen historical evidence by local reconstruction")
    print("Earlier whole uses | derived | open | corrected scope")
    for kind in ("2+", "1", "0"):
        print(kind, *(totals[kind, state] for state in ("derived", "open", "scope")), sep=" | ")
    print("Routes:", dict(Counter(r["route"] for r in ops.values())))
    print("Junctions:", dict(Counter(r["status"] for r in joins.values())))
    e = html.escape
    body = ['<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>Mathematical reading atlas</title>',
            '<style>body{max-width:58rem;margin:3rem auto;padding:0 1rem;font:17px/1.5 system-ui;color:#172331}a{color:#195778}summary{cursor:pointer}details{margin:.7rem 0;border-bottom:1px solid #ccd5db;padding:.4rem 0}details:target{border-left:4px solid #195778;padding-left:.7rem}p{overflow-wrap:anywhere}</style>',
            '<h1>Mathematical reading atlas</h1><p>Start with <a href="#A01">the signed window</a>, <a href="#G17">the common host</a> or <a href="#B01">the Newton-polygon pilot</a>. Open a record to compare its mathematical role, historical evidence and consumers. Each status is the baseline audit label. The B and C pilot judgments are also recorded in the historical-status field.</p>',
            '<h2>Proof operations</h2>']
    for key, r in ops.items():
        body.extend([f'<details id="{e(key)}"><summary><strong>{e(key)}</strong> · {e(r["name"])}</summary>',
                     f'<p>{e(r["route"])} · {e(r["historical_status"])} · Ledger disposition: {e(r["reconstruction_status"])}</p>',
                     f'<p>{e(r["hypothesis_check"])}</p>'])
        if r["remaining"]:
            body.append(f'<p><strong>Outstanding</strong> {e(r["remaining"])}</p>')
        anchors = [link(url, label) for col, label in (("producer_source", "Producer"), ("consumer_source", "Consumer"))
                   for url in r[col].split(" | ") if url]
        if anchors:
            body.append('<p>' + ' · '.join(anchors) + '</p>')
        for c in citations[key]:
            parts = [link(c["url"], c["locator"]), e(c["comparison"])]
            if not c["url"]:
                parts.extend(link(url, f"Source {i}") for i, url in enumerate(re.findall(r"https?://[^ ]+", c["locator"]), 1))
            if c["date_evidence_url"] and c["date_evidence_url"] != c["url"]:
                parts.append(link(c["date_evidence_url"], "Date evidence"))
            body.append("<p>" + " ".join(parts) + "</p>")
        if consumers[key]:
            body.append('<p>Junctions: '+' · '.join(f'<a href="#{j}">{j}</a>' for j in consumers[key])+'</p>')
        body.append('</details>')
    body.append('<h2>Junctions</h2>')
    for key,j in joins.items():
        body.extend([f'<details id="{e(key)}"><summary>{e(key)} · {e(j["name"])} · {e(j["status"])}</summary>',
                     f'<p>{e(j["producer_consumer_contract"])}</p>'])
        if j["first_missing_implication"]:
            body.append(f'<p><strong>First missing implication</strong> {e(j["first_missing_implication"])}</p>')
        body.append('<p>'+' · '.join(f'<a href="#{k}">{k}</a>' for k in json.loads(j["operation_ids_json"]))+'</p></details>')
    body.append('<script>function reveal(){const node=document.getElementById(location.hash.slice(1));if(node instanceof HTMLDetailsElement)node.open=true}addEventListener("hashchange",reveal);reveal()</script></html>')
    target = ROOT / "figures" / "atlas.html"
    target.parent.mkdir(exist_ok=True)
    target.write_bytes(("\n".join(body)+"\n").encode("utf-8"))
    print(f"Built {target.name} ({len(ops)} operations and {len(joins)} junctions).")


if __name__ == "__main__":
    main()
