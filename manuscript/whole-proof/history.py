"""Build read-only crosswalks of the historical evidence underlying Edition 16."""
import argparse
from collections import Counter, defaultdict
import csv
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

M = Path(__file__).resolve().parents[1]
V = M / "v2"
TRACE = M / "trace"
PIN = "40e56bab026552e089d7afcfeff08d2defb9c005"
BLOB = f"https://github.com/leanprover-community/riemann-hypothesis/blob/{PIN}/src/"
MIXED = {"H02", "H13", "H15"}
LIVE = {"C04", "C16", "V08", "V09", "V17"}
GRADES = "WCT"


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def read_csv(path):
    with path.open(encoding="utf-8-sig", newline="") as fp:
        return list(csv.DictReader(fp))


def index(rows, key="id"):
    result = {r[key]: r for r in rows}
    assert len(result) == len(rows)
    return result


def replay():
    # The historical scripts write alongside themselves. Run copies, never the originals.
    with tempfile.TemporaryDirectory() as temp:
        root = Path(temp)
        for src in [TRACE / "extensions.py", TRACE / "sensitivity.py", *TRACE.glob("*.json"),
                    V / "methods/register.json", V / "ideas/catalogue.json", V / "route/README.md",
                    V / "route/rows.json", V / "route/paths.json"]:
            dst = root / src.relative_to(M)
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(src, dst)
        work = root / "trace"
        for script in ("extensions.py", "sensitivity.py"):
            subprocess.run([sys.executable, "-B", "-X", "utf8", script], cwd=work,
                           check=True, stdout=subprocess.DEVNULL)
        return [load(work / (x + ".json")) for x in
                ("populations", "chronology", "grades", "witnesses", "sensitivity")]


def anchors(route):
    result = []
    for r in route["rows"]:
        for side in ("left", "right"):
            for pos, (node, pinpoint) in enumerate(r[side], 1):
                d = route["declarations"][str(node)]
                f = route["source_files"][d["file"]]
                line = d["line"] if pinpoint is None else pinpoint
                assert 1 <= d["line"] <= line <= f["lines"]
                result.append(dict(id=r["id"], side=side, position=pos, declaration_id=node,
                                    declaration=d["name"], declaration_start=d["line"],
                                    cited_line=line, locator_type="start" if pinpoint is None else "pinpoint",
                                    source=BLOB + d["file"] + f"#L{line}", file_sha256=f["sha256"]))
    assert len(result) == 224
    return result


def chapters(name, expected):
    spans = {}
    for path in sorted((V / name / "chapters").glob("*.md")):
        lines = path.read_text(encoding="utf-8").splitlines()
        headings = [(i, m[1]) for i, line in enumerate(lines, 1)
                    if (m := re.match(r"^## (\S+) · ", line))]
        for j, (first, k) in enumerate(headings):
            last = headings[j + 1][0] - 1 if j + 1 < len(headings) else len(lines)
            assert k not in spans
            spans[k] = f"{path.relative_to(M.parent).as_posix()}#L{first}-L{last}"
    assert set(spans) == set(expected)
    return spans


def joins(rows):
    historic = read_csv(M.parent / "backwards-audit/junctions.csv")
    notes = load(TRACE / "junctions.json")
    assert set(index(historic)) == set(notes) == {i for i, r in rows.items() if r["kind"] == "junction"}
    result = []
    for b in historic:
        k = b["id"]
        r = rows[k]
        assert b["status"] == r["status"]
        old, expanded = r["linked_cards"], json.loads(b["operation_ids_json"])
        change = "membership" if set(old) != set(expanded) else "order" if old != expanded else "same"
        result.append(dict(id=k, name=r["name"], status=r["status"], trace_note=notes[k],
                           route_cards=" ".join(old), backwards_cards=" ".join(expanded), change=change,
                           route_example=r.get("historical_example", {}).get("source", ""),
                           contract=b["producer_consumer_contract"], missing=b["first_missing_implication"],
                           rejected=b["failed_comparison"], anchors=b["checked_anchors_json"],
                           forward_path=b["formal_forward_path_json"], reverse_path=b["formal_reverse_path_json"],
                           mediated_paths=b["selected_mediated_paths_json"]))
    assert Counter(j["change"] for j in result) == {"same": 22, "membership": 10, "order": 2}
    assert {j["id"] for j in result if j["route_example"]} == {j["id"] for j in result if j["status"] == "open"}
    return result


def passages(chrono, wider, catalogue, methods, rows):
    # Grade is local to pool. A blank grade is deliberately distinct from a failed comparison.
    records = []

    def add(k, pool, slot, locator, url, preserved, missing, grade="", date="", basis="",
            date_url="", note="", selected="", scope=""):
        assert k in catalogue or k in rows
        assert grade in ("", *GRADES, "U") and locator and url
        records.append(dict(id=k, pool=pool, slot=slot, grade=grade, selected_2019=selected,
                            date_as_recorded=date, date_basis=basis, date_source=date_url,
                            locator=locator, url=url, preserved_or_proposed=preserved, limitation=missing,
                            source_note=note, comparison_scope=scope))

    for pool, seq in (("fixed", chrono["pool"]), ("date-check", chrono["targeted_26"])):
        for p in seq:
            k, slot = p["id"], p["slot"]
            src = methods[k]["comparisons"][slot - 1] if k in methods else {}
            date = src.get("date", p["year"]) if pool == "fixed" else p["year"]
            assert str(date)[:4] == str(p["year"])
            chosen = "yes" if chrono["selected_2019"][k] == p else "no"
            add(k, pool, slot, p["locator"], p["url"], p["transfer"], p["limit"], p["grade"],
                date, p["date_basis"], p["date_url"], src.get("comparison", ""),
                chosen if pool == "fixed" else "", src.get("basis", "R guide"))
    for p in load(TRACE / "passages.json"):
        if p["id"] == "G07":
            s = methods["G07"]["comparisons"][p["slot"] - 1]
            add("G07", "withdrawn", p["slot"], s["locator"], s["url"], p["preserved"],
                p["missing"], p["grade"], s["date"], s.get("date_basis", ""), s["date_evidence_url"])
    for k, r in catalogue.items():
        for slot, s in enumerate(r["sources"], 1):
            chosen = k in wider and wider[k]["slot"] == slot
            w = wider[k] if chosen else {}
            if chosen:
                assert w["url"] == s["url"] and w["locator"] == s["locator"]
            date, basis, source = s.get("date", ""), s.get("date_basis", ""), s.get("date_source", "")
            if chosen and k in MIXED:
                date, basis, source = "2026-08-12", "AI-assisted exposition, Edition 16 p. 55", s["url"]
            if k == "L30" and slot == 1:
                date, basis = "2026-11-02 to 2026-11-05", "UIST proceedings dates, Edition 16"
                source = "https://andrewhead.info/assets/pdf/explorable-proofs.pdf#page=2"
            if k == "L38" and slot == 2:
                date, basis = "2026", "Proceedings year only. Pre-release date unresolved."
            add(k, "wider-selected" if chosen else "catalogue", slot, s["locator"], s["url"],
                w.get("reason", s["comparison"]), w.get("limit", r["limit"]), w.get("grade", ""),
                date, basis, source, s["comparison"] if chosen else "", scope=r.get("scope_note", ""))
    for k, r in rows.items():
        if h := r.get("historical_example"):
            y = re.search(r"\((\d{4})\)", h["source"])
            add(k, "route-example", 1, h["source"], h["url"], h["comparison"],
                r.get("remaining", r["argument"]), date=y[1] if y else "",
                basis="Year in route label" if y else "", note=r.get("later", ""), scope=h["level"])
    guide = (V / "route/README.md").read_text(encoding="utf-8")
    for line in guide.splitlines():
        if not re.match(r"^\| R0[1-8] \|", line):
            continue
        k, text, limit = [s.strip() for s in line.strip("|").split("|")]
        for slot, (loc, url) in enumerate(re.findall(r"\[([^]]+)\]\((https?://[^ ]+?)\)(?=[., ]|$)", text), 1):
            if wider[k]["slot"] == slot:
                assert wider[k]["url"] == url
            else:
                add(k, "R-guide", slot, loc, url, "", limit, note=text,
                    scope="Unselected pointer. The guide describes the group of sources jointly.")
    for r in read_csv(M / "v1/anc/worked-evidence.csv"):
        promoted = r["record"] == "G16-AS"
        add(r["operation"], "augmentation" if promoted else "v1-worked", r["record"],
            r["earlier_work"] + ", " + r["locator"], r["source_url"], r["earlier_input_and_output"],
            r["target_substitution_or_failure"], "W" if promoted else "", r["version_or_publication"],
            "v1 worked record", note=r["attribution"], scope=r["judgment_at_stated_scope"])
    add("G35", "augmentation", 1, "Fraser, Lemma 6.2 and (17), pp. 18–19",
        "https://par.nsf.gov/servlets/purl/10382110#page=19",
        "Absorb fixed factors with predetermined small exponent losses.",
        "The number of extra surviving characters still requires a bound.", "C",
        "2022-11-27", "Edition 16 bibliography, Fraser")
    add("G18", "repair", 2, "Gan and Ichino, §6.4", "https://arxiv.org/pdf/1409.6824#page=23",
        "Realize the required local extension at a specified finite place.",
        "The globalization argument runs in the reverse direction.", "C", "2014-09", "arXiv identifier month")
    add("G50", "repair", 2, "Gan, Qiu and Takeda, §2.6 and Theorem 1.2",
        "https://arxiv.org/pdf/1207.4709#page=11", "Impose complementary ranks with preserved parity.",
        "The entire rank schedule and bounds still require verification.", "C", "2012-07", "arXiv identifier month")
    # Edition 16, p. 55. These are alternate leads, never substitutions into the wider counts.
    for k, loc, url, date, shared, missing in [
        ("H02", "Thurston, §2", "https://arxiv.org/pdf/math/9404236#page=3", "1994",
         "Derivative as tangent slope and local linear approximation.", "Prove the moment identity."),
        ("H13", "Tao, Example 1.4", "https://arxiv.org/pdf/2012.04125#page=3", "2020",
         "A boundary polynomial rules out strict improvement.", "Account for all exponent losses."),
        ("H15", "Pólya, How to Solve It, Looking Back, pp. 14–15",
         "https://sites.math.rutgers.edu/~zeilberg/math436/polya.pdf#page=19", "",
         "Recheck a completed argument.", "Unaided reconstruction and scoring missing joins go further.")]:
        add(k, "human-lead", 1, loc, url, shared, missing, date=date, basis="Edition 16 p. 55")
    assert len({(r["id"], r["pool"], r["slot"]) for r in records}) == len(records)
    return records


def summary(pop, chrono, grades, wider, methods, route, catalogue, pins):
    records = []
    cards = index(route["rows"])
    catalogue_spans = chapters("ideas", catalogue)
    route_spans = chapters("route", cards)
    early = index(read_csv(M / "v1/anc/earlier-labels.csv"), "record")
    by_id = defaultdict(list)
    for p in chrono["pool"]:
        by_id[p["id"]].append(p)
    assert set(by_id) == set(pop["proof_operations"])
    for k in sorted(catalogue.keys() | cards.keys()):
        c, r = catalogue.get(k, {}), cards.get(k, {})
        kind = "forwarding" if k == "G07" else r.get("kind", "wider")
        fixed = by_id.get(k, [])
        flags = []
        if kind == "wider":
            flags.append("Verify use date, source version, human authorship and both applications")
            if k in MIXED:
                flags.append("AI-assisted selected exposition. See separate human lead")
            if k in LIVE:
                flags.append("Archive dated revision of live page")
            if k == "L38":
                flags.append("Proceedings year alone cannot establish availability before release")
        elif kind == "junction":
            flags.append("Grade joint inference on common inputs")
            if "historical_example" not in r:
                flags.append("No explicit historical_example in route register")
        elif kind == "forwarding":
            flags.append("Retired large-image label. R05 has the separate residual span argument")
        else:
            flags.append("Check primary version, human authorship and exact application")
            if k == "G31":
                flags.append("Shared determinant tradition. Check 1983 correction and changing theta chain")
            if k in {"G18", "G50"}:
                flags.append("Rejected second passage retained. Inspect constituent repair separately")
        counts = {}
        for year, cutoff in (("2019", 2019), ("all", 9999)):
            accepted = [p["grade"] for p in fixed if p["grade"] in GRADES and p["year"] <= cutoff]
            if fixed:
                assert accepted
                if len(accepted) < 2:
                    flags.append(f"Only one eligible fixed placement ({year})")
                if "W" not in accepted:
                    flags.append(f"No whole use in fixed pool ({year})")
            counts.update({f"grades_{year}": "".join(sorted(accepted, key=GRADES.index)),
                           f"broad_{year}": len(accepted) if fixed else "",
                           f"whole_{year}": accepted.count("W") if fixed else ""})
        urls = re.findall(r"https?://[^\s)]+", c.get("role", ""))
        target = [p for p in pins if p["id"] == k]
        e = early.get(k, {})
        records.append(dict(
            id=k, population=kind, scope=c.get("scope", r.get("pin_basis", "")),
            title=r.get("name") or c["title"], role=r.get("argument") or c["role"],
            catalogue_span=catalogue_spans.get(k, ""), route_span=route_spans.get(k, ""),
            left_ids=" ".join(str(x[0]) for x in r.get("left", [])),
            right_ids=" ".join(str(x[0]) for x in r.get("right", [])),
            target=" ".join(p["source"] for p in target if p["side"] == "left") or c.get("target_url") or " ".join(urls),
            consumer_or_right_anchor=" ".join(p["source"] for p in target if p["side"] == "right"),
            extra_target_passages=" ".join(c.get("route", {}).get("passages", [])),
            direct_pair_mask=route["pair_masks"].get(k, ""),
            original_direct_labels=e.get("number_of_qualifying_direct_labels", ""),
            frozen_bin=methods.get(k, {}).get("frozen", ""), catalogue_label=c.get("verdict", ""),
            catalogue_note=c.get("scope_note", ""), catalogue_extra=c.get("evidence", ""),
            **counts, best_2019_slot=chrono["selected_2019"].get(k, {}).get("slot", ""),
            best_2019=chrono["selected_2019"].get(k, {}).get("grade", ""),
            fixed_all=grades["fixed"].get(k, ""), with_G16=grades["graph"].get(k, ""),
            with_G16_G35=grades["graph_and_scalar"].get(k, ""),
            alternate_date_test=chrono["alternate_ledger"].get(k, {}).get("grade", ""),
            version_caution=chrono["version_notes"].get(k, ""),
            version_link=chrono["version_url_G24"] if k == "G24" else "",
            wider_candidate=wider[k]["grade"] if kind == "wider" else "",
            route_example=r.get("historical_example", {}).get("level", ""),
            independent_pair="outside scope" if k == "G07" else "unverified",
            credit=c.get("credit", ""), credit_note=c.get("credit_note", ""),
            local_status=r.get("status", ""), remaining=r.get("remaining", ""),
            review=" | ".join(flags)))
    return records


def validate(records, evidence, checks):
    assert Counter(r["population"] for r in records) == {
        "operation": 65, "wider": 197, "junction": 34, "forwarding": 1}
    assert len(index(records)) == 297
    assert set(r["id"] for r in evidence) == {r["id"] for r in records} - {
        j["id"] for j in checks if not j["route_example"]}
    assert Counter(r["wider_candidate"] for r in records if r["population"] == "wider") == {"W": 98, "C": 99}
    assert Counter(r["local_status"] for r in records if r["population"] == "junction") == {"derived": 28, "open": 6}
    ops = [r for r in records if r["population"] == "operation"]
    assert Counter(r["local_status"] for r in ops) == {"derived": 60, "open": 5}
    for name, expected in [("best_2019", (30, 33, 2)), ("fixed_all", (32, 31, 2)),
                           ("with_G16", (33, 30, 2)), ("with_G16_G35", (33, 31, 1)),
                           ("alternate_date_test", (29, 34, 2))]:
        assert Counter(r[name] for r in ops) == dict(zip(GRADES, expected))
    for year, broad, whole in [("2019", 47, 6), ("all", 55, 8)]:
        assert sum(r["broad_" + year] == 2 for r in ops) == broad
        assert sum(r["whole_" + year] == 2 for r in ops) == whole
    assert {r["id"] for r in evidence if r["grade"] == "U"} == {"G18", "G50", "G07"}
    assert sum(r["selected_2019"] == "yes" for r in evidence) == 65
    assert len(evidence) == 702
    assert {r["id"] for r in evidence if r["pool"] == "human-lead"} == MIXED
    assert sum(r["pool"] == "fixed" for r in evidence) == 122
    assert sum(r["pool"] in ("catalogue", "wider-selected") for r in evidence) == 510


def main(out):
    if not __debug__ or sys.version_info < (3, 11):
        raise RuntimeError("Use Python 3.11 or later with assertions enabled.")
    route = load(V / "route/rows.json")
    assert route["release"] == PIN
    catalogue = index(load(V / "ideas/catalogue.json"))
    methods = index(load(V / "methods/register.json"))
    rows = index(route["rows"])
    pop, chrono, grades, wider, sensitivity = replay()
    assert sensitivity["matchings"]["corrected"]["WCT"]["maximum"] == 41
    pins = anchors(route)
    checks = joins(rows)
    records = summary(pop, chrono, grades, wider, methods, route, catalogue, pins)
    evidence = passages(chrono, wider, catalogue, methods, rows)
    validate(records, evidence, checks)
    out.mkdir(parents=True, exist_ok=True)
    for filename, data in [("history.csv", records), ("history-passages.csv", evidence),
                           ("history-anchors.csv", pins), ("history-junctions.csv", checks)]:
        dest = out / filename
        with dest.open("w", encoding="utf-8", newline="") as fp:
            writer = csv.DictWriter(fp, fieldnames=data[0].keys(), lineterminator="\n")
            writer.writeheader()
            writer.writerows(data)
        assert read_csv(dest) == [{k: str(v) for k, v in row.items()} for row in data]
        print(filename, len(data))
    print("Passages by pool", dict(Counter(p["pool"] for p in evidence)))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output_directory", type=Path)
    main(parser.parse_args().output_directory)
