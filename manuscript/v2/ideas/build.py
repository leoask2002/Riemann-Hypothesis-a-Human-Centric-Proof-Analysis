"""Build or independently check the 255-entry catalogue. Python 3.9+, standard library."""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
from collections import Counter, defaultdict
from pathlib import Path
from urllib.parse import unquote, urlsplit

BASE = Path(__file__).resolve().parent
REV = "40e56bab026552e089d7afcfeff08d2defb9c005"
UPSTREAM = "https://github.com/leanprover-community/riemann-hypothesis/blob/" + REV + "/src/"
CENSUS = "aab513080c72260bf05a5bf89192d3c10bf62b9c45bfb08ab09d754f1cb82639"
FAMILIES = {
    "A": (26, "Analytic", "Windows, concentration, poles and reflection"),
    "G": (51, "Arithmetic and geometry", "Arithmetic, geometry and discovery"),
    "C": (16, "Cluster representatives", "Sixteen representative declarations"),
    "M": (20, "Other RH approaches", "Alternative approaches and companion texts"),
    "D": (55, "Proof analytics", "Dependency analysis and clustering"),
    "V": (23, "Visual method", "Diagrams, plots and interactive figures"),
    "H": (15, "Reading practice", "How readers reconstruct arguments"),
    "L": (39, "Learning research", "Learning studies and their applications"),
    "S": (10, "Strategy and evaluation", "Reading strategies and evaluation"),
}
SCOPE = {
    "route": "Released route",
    "discovery": "Discovery proposal",
    "teaching": "Teaching model",
    "cluster": "Cluster representative",
    "alternative": "Alternative approach",
    "project": "Research or teaching method"
}
VERDICT = {"Pre-existent": "Comparable use", "Earlier components": "Earlier components"}
SPLITS = {"route": (49, 9), "discovery": (12, 6), "teaching": (1, 0),
          "cluster": (15, 1), "alternative": (12, 8), "project": (105, 37)}


def require(ok, error):
    if not ok:
        raise ValueError(error)


def role(key):
    n = int(key[1:])
    if key.startswith("A"):
        return "route" if n <= 21 else "discovery"
    if key.startswith("G"):
        if key == "G28":
            return "teaching"
        return "discovery" if 36 <= n <= 48 else "route"
    return {"C": "cluster", "M": "alternative"}.get(key[0], "project")


def decode(path):
    return json.loads(path.read_text(encoding="utf-8"))


def check_url(url):
    s = urlsplit(url)
    require(s.scheme == "https" and s.hostname and not s.username and not s.password
            and not s.hostname.endswith(("notion.com", "notion.so"))
            and " " not in url, "Invalid public URL " + url)


def refs(x):
    if x["scope"] == "route":
        route = x["route"]
        return [route["input_url"], route["output_url"], *route["passages"]]
    if x["scope"] == "cluster":
        return re.findall(r"\]\((https://github\.com/leanprover-community/riemann-hypothesis/blob/[^)]+)\)", x["role"])
    if x["scope"] == "teaching":
        return [x["target_url"]]
    return []


def validate(rows, inventory, args):
    expected = [f"{f}{n:02}" for f, (count, _, _) in FAMILIES.items() for n in range(1, count+1)]
    require(len(rows) == len(expected) == 255 and sorted(x["id"] for x in rows) == sorted(expected), "Roster differs")
    require(inventory["revision"] == REV and inventory["census_sha256"] == CENSUS, "Wrong release")
    source_urls, anchor_urls, target_paths, matched = set(), set(), set(), Counter()
    for x in rows:
        ident = x["id"]
        group = role(ident)
        require(group == x["scope"] and x["family"] == FAMILIES[ident[0]][1], ident + " scope")
        for k in ("title", "role", "earlier", "limit", "credit", "credit_note"):
            require(x[k].strip(), ident + " missing " + k)
        require(x["verdict"] in VERDICT, ident + " verdict")
        matched[(group, x["verdict"])] += 1
        pair = x["sources"]
        require(len(pair) == 2 and pair[0]["url"] != pair[1]["url"], ident + " comparison pair")
        for s in pair:
            check_url(s["url"])
            source_urls.add(s["url"])
            require(s["locator"].strip() and s["comparison"].strip(), ident + " incomplete comparison")
            if group == "route":
                check_url(s["date_source"])
                require(s["date_basis"].strip() and re.match(r"^\d{4}", s["date"]), ident + " date")
                require(int(s["date"][:4]) < 2026 or (s["date"] < "2026-11-20" and len(s["date"]) >= 7),
                        ident + " date requires review")
        if x.get("evidence"):
            check_url(x["evidence"])
        if group == "discovery":
            require(x["chronology"] and x["target_url"] == "https://alpo.ge/remark.pdf", ident + " chronology")
        if group == "alternative":
            require("](https://" in x["role"], ident + " missing target text")
        if group == "route":
            require(x["route"]["passages"] and all(isinstance(x["route"][q], int) for q in ("input", "output")), ident + " route")
        if group in {"route", "cluster", "teaching"}:
            require(refs(x), ident + " statement anchor")
        for url in refs(x):
            check_url(url)
            anchor_urls.add(url)
            require(url.startswith(UPSTREAM), ident + " wrong release")
            rel, sep, line = url[len(UPSTREAM):].partition("#")
            file = "lean/src/" + unquote(rel)
            target_paths.add(file)
            require(sep and re.fullmatch(r"L\d+(-L\d+)?", line), ident + " line")
            nums = [int(a) for a in re.findall(r"\d+", line)]
            require(0 < nums[0] <= nums[-1] <= inventory["files"][file]["lines"], ident + " out of range")
    for bucket, pair in SPLITS.items():
        require(tuple(matched[bucket, v] for v in VERDICT) == pair, "Verdict changes for " + bucket)
    require(len(source_urls) == 365, "Source roster differs")
    require(len(anchor_urls) == 176 and target_paths == set(inventory["files"]) and len(target_paths) == 124,
            "Anchor or file inventory differs")
    if args.census:
        require(hashlib.sha256(args.census.read_bytes()).hexdigest() == CENSUS, "Different source census")
        with args.census.open(encoding="utf-8-sig", newline="") as f:
            facts = {r["archive_path"]: {"lines": int(r["physical_lines"]), "sha256": r["sha256"]}
                     for r in csv.DictReader(f, delimiter="\t") if r["archive_path"] in target_paths}
        require(facts == inventory["files"], "Census subset differs")
    if args.lean_root:
        for file, meta in inventory["files"].items():
            raw = (args.lean_root / file.removeprefix("lean/")).read_bytes()
            require(hashlib.sha256(raw).hexdigest() == meta["sha256"], "Lean bytes differ for " + file)
    if args.operations:
        with args.operations.open(encoding="utf-8-sig", newline="") as f:
            table = {r["id"]: r for r in csv.DictReader(f) if r["id"] in set(expected) and role(r["id"]) == "route"}
        require(len(table) == 58, "Operation table incomplete")
        for x in rows:
            if x["scope"] != "route":
                continue
            op = table[x["id"]]
            require((x["title"], x["route"]["input_url"], x["route"]["output_url"]) ==
                    (op["name"], op["producer_source"], op["consumer_source"]), x["id"] + " operation differs")
    print("255 unique records, 510 paired slots, 365 distinct literal URLs, 194 comparable uses, 61 component records.")
    print("58 route records with two dated source slots, 176 release anchors across 124 inventoried files.")
    print("These checks establish roster, link and source-location consistency. Mathematical equivalence needs expert review.")


def card(x):
    ident = x["id"]
    a = [f"## {ident} · {x['title']}", f"**{SCOPE[x['scope']]} · {VERDICT[x['verdict']]}**",
         x["role"]]
    if x["scope"] == "route":
        r = x["route"]
        pins = [(f"Input {r['input']}", r["input_url"]), (f"Output {r['output']}", r["output_url"])]
        for u in r["passages"]:
            if u not in [z[1] for z in pins]:
                pins.append((f"Passage {len(pins)-1}", u))
        a.append(" · ".join(f"[{t}]({u})" for t, u in pins))
    if x["scope"] == "discovery":
        a.append(f"[Alpöge, discovery note, item(s) {x['chronology']}]({x['target_url']})")
    if x["scope"] == "teaching":
        a.append(f"[ChainInt, line 40]({x['target_url']})")
    for i, s in enumerate(x["sources"], 1):
        a.append(f"**{i}.** [{s['locator']}]({s['url']})" + (f" · {s['date']}" if s.get("date") else "") +
                 "  \n" + s["comparison"])
    a.append("**Scope of the comparison**  \n" + x["limit"] +
             (" [Additional evidence](" + x["evidence"] + ")" if x.get("evidence") else ""))
    if x.get("scope_note"):
        a.append(x["scope_note"])
    if x["scope"] in {"route", "discovery", "cluster", "teaching", "alternative"}:
        a.append(f"**{x['credit']}**  \n{x['credit_note']}")
    return "\n\n".join(a)


def pages(rows):
    groups = defaultdict(list)
    for x in sorted(rows, key=lambda a: a["id"]):
        groups[x["id"][0]].append(x)
    results = {}
    for f, (_, _, name) in FAMILIES.items():
        cards = groups[f]
        spans = []
        current = []
        for x in cards:
            body = card(x)
            if current and sum(len(t) + 2 for _, t in current) + len(body) > 27000:
                spans.append(current)
                current = []
            current.append((x["id"], body))
        spans.append(current)
        if len(spans) > 1 and len(spans[-1]) < 4:
            while len(spans[-1]) < 4:
                spans[-1].insert(0, spans[-2].pop())
        for part in spans:
            first, last = part[0][0], part[-1][0]
            title = f"{first}–{last} · {name}"
            summary = ("Each pair records two comparisons. The heading gives the inventory verdict for the idea as a whole. "
                       "A component match supports only the part described. The source labels retain the precision of the evidence register.")
            if f in {"A", "G"}:
                summary += " Input and output IDs identify two locations in the pinned release. A path between them may have intervening declarations."
            elif f == "C":
                summary += " Each entry describes its representative only. These C identifiers are local to this catalogue."
            elif f == "M":
                summary += " These are companion approaches. Comparison here makes no claim to verify those approaches."
            else:
                summary += " These entries concern the study or its teaching. They are outside the proof dependency count."
            article = "# " + title + "\n\n" + summary + "\n\n" + "\n\n".join(c for _, c in part) + "\n"
            require(len(article) < 32000, "Oversize " + title)
            results["chapters/" + first + "-" + last + ".md"] = article
    return results


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--check", action="store_true", help="Check the committed chapters without changing files.")
    ap.add_argument("--operations", type=Path, help="Cross-check names and anchors against the public data/operations.csv.")
    ap.add_argument("--census", type=Path, help="Verify files.json against the pinned files.tsv.")
    ap.add_argument("--lean-root", type=Path, help="Path containing the original release's src directory for byte verification.")
    args = ap.parse_args()
    rows, inventory = decode(BASE/"catalogue.json"), decode(BASE/"files.json")
    validate(rows, inventory, args)
    results = pages(rows)
    require(sum(t.count("\n## ") for t in results.values()) == 255, "Chapter count")
    if args.check:
        require(set(results) == {p.relative_to(BASE).as_posix() for p in (BASE/"chapters").glob("*.md")}, "Chapter roster differs")
    for name, article in results.items():
        path = BASE / name
        if args.check:
            require(path.read_text(encoding="utf-8") == article, "Regenerate " + name)
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(article.encode("utf-8"))
    print("Checked" if args.check else "Wrote", len(results), "chapters. Largest", max(map(len, results.values())), "characters.")


if __name__ == "__main__":
    main()

