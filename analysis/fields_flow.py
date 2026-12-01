"""Measure fractional field use on the unique declaration edges from score_graph.

Run after rankings.sqlite, offsets.npy and dest.npy are ready. The database is
opened read-only. No proofs are executed or interpreted by these computations.
"""

import argparse
import csv
import json
import sqlite3
from collections import defaultdict
from functools import lru_cache
from pathlib import Path

import numpy as np

from fields import UNKNOWN


SCOPES = {
    "all": "All declarations",
    "theorem_consumers": "Theorem consumers",
    "theorem_pairs": "Theorem → theorem",
    "rh": "Ordinary RH cone",
    "rh_theorem_consumers": "Ordinary RH cone · theorem consumers",
    "union": "Union of five target cones",
    "union_theorem_consumers": "Five target cones · theorem consumers",
}


def read_labels(db, node_count):
    """Each node has two half-mass slots; single-field entries repeat a label."""
    labels = sorted({field for (raw,) in db.execute("SELECT DISTINCT fields FROM nodes")
                     for field in json.loads(raw)})
    index = {name: i for i, name in enumerate(labels)}

    @lru_cache(maxsize=None)
    def encode(raw):
        weights = json.loads(raw)
        slots = [index[name] for name, weight in weights.items() for _ in range(round(2 * weight))]
        if len(slots) != 2 or any(weight not in (0.5, 1.0) for weight in weights.values()):
            raise ValueError(f"Expected one or two equally weighted, exhaustive fields: {raw}")
        return tuple(slots)

    cats = np.empty((node_count, 2), dtype=np.int16)
    th = np.empty(node_count, dtype=bool)
    target = np.empty(node_count, dtype=np.uint8)
    count = 0
    for idx, raw, is_thm, mask in db.execute("SELECT id,fields,is_theorem,target_mask FROM ranked ORDER BY id"):
        if idx != count:
            raise ValueError("Noncontiguous database row IDs")
        cats[idx], th[idx], target[idx] = encode(raw), is_thm, mask
        count += 1
    if count != node_count:
        raise ValueError("Database node count differs from adjacency")
    return labels, cats, th, target


def field_flows(offsets, destinations, labels, categories, th, target):
    k = len(labels)
    size = len(categories)
    if offsets.shape != (size + 1,) or offsets[0] != 0 or offsets[-1] != len(destinations):
        raise ValueError("Invalid adjacency offsets")
    diff = np.diff(offsets)
    if np.any(diff < 0):
        raise ValueError("Offsets must be monotone")
    mats = {scope: np.zeros(k*k, dtype=np.int64) for scope in SCOPES}
    counts = dict.fromkeys(SCOPES, 0)
    for start in range(0, size, 10000):
        end = min(size, start + 10000)
        src = np.repeat(np.arange(start, end, dtype=np.int32), diff[start:end])
        dst = destinations[offsets[start]:offsets[end]]
        if not len(dst):
            continue
        if dst.min() < 0 or dst.max() >= size or np.any(src == dst):
            raise ValueError("Invalid endpoint or unexpected self-pair")
        if np.any((src[1:] == src[:-1]) & (dst[1:] <= dst[:-1])):
            raise ValueError("Duplicate or unsorted pair: source CSR must union type and body uses")
        rh = ((target[src] & 1) != 0) & ((target[dst] & 1) != 0)
        union = (target[src] != 0) & (target[dst] != 0)
        theorem = th[dst]
        masks = {"all": slice(None), "theorem_consumers": theorem,
                 "theorem_pairs": th[src] & theorem, "rh": rh,
                 "rh_theorem_consumers": rh & theorem, "union": union,
                 "union_theorem_consumers": union & theorem}
        for scope, mask in masks.items():
            counts[scope] += len(dst) if scope == "all" else int(mask.sum())
        for left in range(2):
            source_field = categories[src, left].astype(np.int32) * k
            for right in range(2):
                key = source_field + categories[dst, right]
                for scope, mask in masks.items():
                    mats[scope] += np.bincount(key[mask], minlength=k*k)
    for scope, mat in mats.items():
        if int(mat.sum()) != 4 * counts[scope]:
            raise ValueError(f"Fractional mass discrepancy in {scope}")
    return {s: m.reshape((k, k)) for s, m in mats.items()}, counts


def group_summaries(db):
    measures = ("node_mass", "direct_users_sum", "walk2_sum", "walk3_sum", "heat_sum")
    by_field = defaultdict(lambda: np.zeros(len(measures)))
    by_section = defaultdict(lambda: np.zeros(len(measures)))
    sql = """SELECT fields,section,is_theorem,(target_mask & 1)!=0 AS rh,target_mask!=0 AS in_union,
                    count(*),sum(direct),sum(w2),sum(w3),sum(heat)
             FROM ranked GROUP BY fields,section,is_theorem,rh,in_union"""
    for raw, section, thm, rh, union, *totals in db.execute(sql):
        values = np.asarray(totals, dtype=float)
        scopes = ["all"]
        if thm:
            scopes.append("theorems")
        if rh:
            scopes.append("rh")
            if thm:
                scopes.append("rh_theorems")
        if union:
            scopes.append("union")
            if thm:
                scopes.append("union_theorems")
        for scope in scopes:
            by_section[scope, section] += values
            for field, weight in json.loads(raw).items():
                by_field[scope, field] += values * weight
    return measures, by_field, by_section


def write_summaries(path, header, measures, groups):
    denominators = defaultdict(float)
    for (scope, _), vals in groups.items():
        denominators[scope] += vals[0]
    with path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(["population", header, *measures, "share_of_population", "mean_heat_global_scale"])
        for (scope, group), vals in sorted(groups.items()):
            writer.writerow([scope, group, *vals, vals[0] / denominators[scope], vals[-1] / vals[0]])
    return dict(denominators)


def write_pairs(path, labels, mats, counts):
    with path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(["scope", "prerequisite_field", "consumer_field", "quarter_units",
                         "pair_mass", "share_of_all_pairs", "share_of_source_row"])
        for scope, mat in mats.items():
            for i, label in enumerate(labels):
                row_sum = int(mat[i].sum())
                for j, other in enumerate(labels):
                    quarters = int(mat[i,j])
                    writer.writerow([scope, label, other, quarters, quarters/4,
                                     quarters/(4*counts[scope]) if counts[scope] else "",
                                     quarters/row_sum if row_sum else ""])


def heatmap(out, labels, mats, counts):
    template = Path(__file__).with_name("fields_heatmap.html").read_text(encoding="utf-8")
    incident = mats["all"].sum(axis=0) + mats["all"].sum(axis=1)
    order = list(np.argsort(-incident, kind="stable"))
    matrix_data = {scope: m[np.ix_(order,order)].tolist() for scope, m in mats.items()}
    payload = dict(labels=[labels[i] for i in order], scopes=SCOPES, counts=counts, matrices=matrix_data)
    html = template.replace("/*DATA*/{}", json.dumps(payload, separators=(",",":"), ensure_ascii=False))
    (out/"field-flow-heatmap.html").write_text(html, encoding="utf-8")
    (out/"field-flow-exact.json").write_text(json.dumps(payload,separators=(",",":"),ensure_ascii=False),encoding="utf-8")

    # Use top incident fields, an explicit unknown category, and an exhaustive remainder.
    keep = order[:6]
    if UNKNOWN in labels and labels.index(UNKNOWN) not in keep:
        keep.append(labels.index(UNKNOWN))
    if len(keep) == len(labels):
        grouped = [[i] for i in keep]
        tick_names = [labels[i] for i in keep]
    else:
        grouped = [[i] for i in keep] + [[i for i in order if i not in keep]]
        tick_names = [labels[i] for i in keep] + ["Other fields"]
    short = {"Modular and automorphic forms":"Automorphic forms",
             "Homological algebra and cohomology":"Homological algebra",
             "Rings and commutative algebra":"Ring theory"}
    tick_names = [short.get(n,n) for n in tick_names]
    show = ("all","theorem_consumers")
    def grouped_percent(scope):
        raw = mats[scope]
        return np.array([[raw[np.ix_(i,j)].sum() for j in grouped] for i in grouped]) * (25 / counts[scope])
    arrays = [grouped_percent(s) for s in show]
    from reportlab.pdfgen import canvas
    import pypdfium2 as pdfium

    pdf = out/"field-flow.pdf"
    draw = canvas.Canvas(str(pdf),pagesize=(940,560))
    draw.setTitle("Field-to-field use in the Alpoge proof declaration graph")
    draw.setFillColorRGB(.07,.16,.22)
    draw.setFont("Helvetica-Bold",21)
    draw.drawString(28,525,"Which fields supply declarations to which consumers?")
    draw.setFont("Helvetica",11)
    draw.drawString(28,504,"Rows are prerequisite fields. Columns are consumer fields. Values are percentages of the panel's distinct pairs.")
    maximum = max(1.0,max(a.max() for a in arrays))
    size = 35
    for panel, (scope, grid) in enumerate(zip(show,arrays)):
        x0 = 160 + panel*460
        top = 420
        draw.setFillColorRGB(.07,.16,.22)
        draw.setFont("Helvetica-Bold",15)
        draw.drawString(x0-130,466,SCOPES[scope])
        draw.setFont("Helvetica",10)
        draw.drawString(x0-130,448,f"{counts[scope]:,} distinct directed pairs")
        for i,label in enumerate(tick_names):
            y = top-(i+1)*size
            draw.setFillColorRGB(.07,.16,.22)
            draw.setFont("Helvetica",9)
            draw.drawRightString(x0-6,y+size/2-3,label)
            for j,value in enumerate(grid[i]):
                x = x0 + j*size
                intensity = float((value/maximum)**.5)
                draw.setFillColorRGB(.97-intensity*.83,.98-intensity*.60,.99-intensity*.43)
                draw.rect(x,y,size-.6,size-.6,fill=1,stroke=0)
                draw.setFillColorRGB(*((1,1,1) if intensity>.62 else (.07,.16,.22)))
                draw.setFont("Helvetica",8)
                draw.drawCentredString(x+size/2,y+size/2-3,f"{value:.1f}")
        bottom=top-len(tick_names)*size
        for j,label in enumerate(tick_names):
            draw.saveState()
            draw.translate(x0+(j+.5)*size,bottom-4)
            draw.rotate(49)
            draw.setFillColorRGB(.07,.16,.22)
            draw.setFont("Helvetica",9)
            draw.drawRightString(0,0,label)
            draw.restoreState()
    draw.setFillColorRGB(.22,.28,.32)
    draw.setFont("Helvetica",10)
    draw.drawString(28,52,"Both panels share a square-root colour scale. Source-field weights split any single pair into four quarter units.")
    draw.drawString(28,35,"Other fields combines the remaining labels. Display rounds to one decimal. Underlying data retain exact quarter counts.")
    draw.save()
    doc=pdfium.PdfDocument(str(pdf))
    doc[0].render(scale=1.65).to_pil().save(out/"field-flow.png")
    doc.close()


def section_heatmap(out, sections):
    scopes=("all","theorems","rh","rh_theorems","union","union_theorems")
    index = sorted((section for population,section in sections if population=="all"),
                   key=lambda section:-sections["all",section][0])
    rows = []
    for section in index:
        values = []
        for scope in scopes:
            group = sections.get((scope,section))
            values.append([int(group[0]),round(group[-1]/group[0],3)] if group is not None else [0,None])
        rows.append([section,values])
    template = Path(__file__).with_name("fields_sections.html").read_text(encoding="utf-8")
    (out/"section-heatmap.html").write_text(template.replace("/*DATA*/[]",json.dumps(rows,separators=(",",":"))), encoding="utf-8")


def run(results, out):
    dbpath = (results / "rankings.sqlite").resolve()
    db = sqlite3.connect(dbpath.as_uri() + "?mode=ro", uri=True)
    try:
        offsets = np.load(results/"offsets.npy", mmap_mode="r")
        dest = np.load(results/"dest.npy", mmap_mode="r")
        labels, cats, theorem, mask = read_labels(db, len(offsets)-1)
        mats, counts = field_flows(offsets, dest, labels, cats, theorem, mask)
        measures, fields, sections = group_summaries(db)
        if counts["all"] != db.execute("SELECT sum(direct) FROM scores").fetchone()[0]:
            raise ValueError("Full pair count differs from independent score total")
        if counts["theorem_consumers"] != db.execute("SELECT sum(theorem_users) FROM scores").fetchone()[0]:
            raise ValueError("Theorem-consumer pair count differs from independent score total")
    finally:
        db.close()
    out.mkdir(parents=True,exist_ok=True)
    write_pairs(out/"field-flow.csv",labels,mats,counts)
    den = write_summaries(out/"field-summary.csv","field",measures,fields)
    sec = write_summaries(out/"section-summary.csv","source_section",measures,sections)
    if den != sec or den["all"] != len(cats) or den["theorems"] != theorem.sum():
        raise ValueError("Scope-specific field and section counts disagree")
    report = {"node_denominators":den,"pair_denominators":counts,"field_labels":labels,
              "scope_names":SCOPES, "rank_database":dbpath.name,
              "field_units":"one half-weight slot twice per node; four quarter units per distinct pair"}
    (out/"flow-summary.json").write_text(json.dumps(report,indent=2), encoding="utf-8")
    heatmap(out,labels,mats,counts)
    section_heatmap(out,sections)
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--results",type=Path,default=Path(__file__).parent/"results")
    parser.add_argument("--out",type=Path,default=Path(__file__).parent/"fields_output")
    args=parser.parse_args()
    print(json.dumps(run(args.results,args.out), indent=2))
