"""Exact external-library references in Shore v0.2.1's five-theorem kernel cone.

Install duckdb==1.4.4, pandas, numpy. Run: python analysis/external_frontier.py
The ranked objects and consumers are kernel constants, including generated ones.
"""
import argparse
import csv
import hashlib
import json
import sys
import tempfile
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "external_packages"))
import duckdb

HASH = {"constants.parquet": "ba43068ff85ee20b3e8aa11f9437dc7976233a0bf56937d0553e4fe487aa132a",
        "edges.parquet": "423a8dfe2150b5a5937679a5822f1477b7d10f241702afc6abd254813203aaae"}
KINDS = ("type", "value", "lit", "quot")
THEOREMS = ("riemannHypothesis", "riemannZeta_eq_zero_re", "LFunction_ne_zero_of_half_lt_re",
            "LFunction_eq_zero_re", "LFunction_eq_zero_re_of_isPrimitive")


def write_csv(path, rows, columns):
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(columns)
        writer.writerows(rows)


def increments(array, indices, weights=1):
    np.add.at(array, indices, weights)


def spool(handle, src, dst, selection):
    np.column_stack((src[selection], dst[selection])).astype("<u4").tofile(handle)


def walks(path, weights, output):
    with path.open("rb") as f:
        while len(pairs := np.fromfile(f, dtype="<u4", count=2000000)):
            src, dst = pairs.reshape(-1, 2).T
            increments(output, dst, weights[src])


def group_complete_sources(cursor):
    """Keep the last consumer until its complete edge list is available."""
    last = np.empty((0, 3), dtype=np.int64)
    while len(frame := cursor.fetch_df_chunk(256)):
        data = np.concatenate((last, frame.to_numpy(dtype=np.int64)))
        end = np.searchsorted(data[:, 0], data[-1, 0], side="left")
        if end:
            yield data[:end]
        last = data[end:]
    if len(last):
        yield last


def main(args):
    for filename, expected in HASH.items():
        with (args.inputs / filename).open("rb") as f:
            if hashlib.file_digest(f, "sha256").hexdigest() != expected:
                raise ValueError(f"Input digest mismatch for {filename}")
    args.out.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=args.out) as work:
        path = Path(work)
        db = duckdb.connect()
        db.execute("SET threads=3")
        db.execute("SET memory_limit='4GB'")
        db.execute("SET temp_directory=?", [str(path)])
        cpath = str(args.inputs / "constants.parquet")
        epath = str(args.inputs / "edges.parquet")
        meta = db.execute("""SELECT id,name,origin,module,kind,in_cone,thm_mask
                           FROM read_parquet(?) ORDER BY id""", [cpath]).fetchdf()
        n = len(meta)
        if not np.array_equal(meta.id.to_numpy(), np.arange(n)):
            raise ValueError("Expected dense IDs in constants table")
        origins, origin_names = pd.factorize(meta.origin, sort=True)
        project = meta.origin.to_numpy() == "project"
        cone = meta.in_cone.astype(bool).to_numpy()
        ext = cone & ~project
        masks = meta.thm_mask.to_numpy(dtype=np.uint8)
        common_direct = np.zeros(n, dtype=np.int64)
        exceptional_direct = np.zeros((5, n), dtype=np.int64)
        domain = meta.loc[ext, ["id","name","origin","module","kind","thm_mask"]].copy()
        domain["area"] = [m.split(".")[1] if o == "mathlib" and m.startswith("Mathlib.") else o
                          for o, m in zip(domain.origin, domain.module.fillna(""))]
        area_ids, areas = pd.factorize(domain.area, sort=True)
        area = np.full(n, -1, dtype=np.int16)
        area[domain.id.to_numpy()] = area_ids
        area_users = np.zeros(len(areas), dtype=np.int64)
        raw = np.zeros((len(origin_names), len(origin_names), 4), dtype=np.int64)
        scalars = {s: 0 for s in ("input_rows","distinct_all_pairs","project_pairs","frontier_pairs",
                                   "rooted_external_pairs","all_self_pairs","rows_in_cone","out_of_cone_edges")}
        names = ["project_consumers","type","value","lit","quot","two_step_walks","three_step_walks"]
        scores = {k: np.zeros(n, dtype=np.int64) for k in names}
        p1 = np.zeros(n, dtype=np.int64)
        p2 = np.zeros(n, dtype=np.int64)
        print("Scanning and deduplicating bound kernel references", flush=True)
        via_case = "CASE via " + " ".join(f"WHEN '{v}' THEN {i}" for i,v in enumerate(KINDS)) + " ELSE -1 END"
        cursor = db.execute(f"SELECT src_id,dst_id,{via_case} AS code FROM read_parquet(?) ORDER BY src_id",
                            [epath])
        previous = -1
        with (path/"project.bin").open("wb") as pp, (path/"frontier.bin").open("wb") as pe:
            for block in group_complete_sources(cursor):
                src, dst, via = block.T
                if src[0] <= previous or np.any(src[:-1] > src[1:]):
                    raise ValueError("Source groups out of order")
                previous = src[-1]
                if via.min() < 0 or src.min() < 0 or dst.min() < 0 or max(src.max(), dst.max()) >= n:
                    raise ValueError("Unknown reference kind or missing endpoint")
                scalars["input_rows"] += len(src)
                scalars["rows_in_cone"] += int(np.count_nonzero(cone[src] & cone[dst]))
                scalars["out_of_cone_edges"] += int(np.count_nonzero(cone[src] & ~cone[dst]))
                origin_key = (origins[src] * len(origin_names) + origins[dst]) * 4 + via
                raw += np.bincount(origin_key, minlength=raw.size).reshape(raw.shape)
                packed = (src * n + dst) * 16 + (1 << via)
                packed.sort()
                pairs = packed >> 4
                first = np.flatnonzero(np.r_[True, pairs[1:] != pairs[:-1]])
                mask = np.bitwise_or.reduceat(packed & 15, first)
                key = pairs[first]
                src, dst = key // n, key % n
                scalars["distinct_all_pairs"] += len(src)
                scalars["all_self_pairs"] += int(np.count_nonzero(src == dst))
                active = cone[src] & cone[dst] & (src != dst)
                pp_mask = active & project[src] & project[dst]
                pe_mask = active & project[src] & ~project[dst]
                scalars["project_pairs"] += int(np.count_nonzero(pp_mask))
                scalars["frontier_pairs"] += int(np.count_nonzero(pe_mask))
                scalars["rooted_external_pairs"] += int(np.count_nonzero(active & ~project[src] & ~project[dst]))
                spool(pp, src, dst, pp_mask)
                spool(pe, src, dst, pe_mask)
                increments(p1, dst[pp_mask])
                subjects, targets, bits = src[pe_mask], dst[pe_mask], mask[pe_mask]
                increments(scores["project_consumers"], targets)
                memberships = masks[subjects]
                if np.any(memberships & ~masks[targets]):
                    raise ValueError("A theorem's consumer refers outside its declared closure")
                common = memberships == 31
                increments(common_direct, targets[common])
                for position in range(5):
                    individual = ~common & ((memberships & (1 << position)) != 0)
                    increments(exceptional_direct[position], targets[individual])
                for i, key in enumerate(KINDS):
                    increments(scores[key], targets[(bits & (1 << i)) != 0])
                consumer_areas = np.unique(subjects * len(areas) + area[targets])
                increments(area_users, consumer_areas % len(areas))
        if (n, int(cone.sum()), scalars["input_rows"]) != (1484733,1484729,160315873):
            raise ValueError(f"Unexpected release dimensions: {n}, {int(cone.sum())}, {scalars}")
        if scalars["out_of_cone_edges"]:
            raise ValueError("Reachable source depends on an unreachable external target")
        print("Calculating direct, two- and three-step project reuse", flush=True)
        # Dependencies are oriented prerequisite -> consumer. A two-step walk
        # starts with one boundary crossing and then one project-to-project use.
        if int(p1.max()) * int(p1.max()) > np.iinfo(np.int64).max:
            raise OverflowError("Project walk count may exceed int64")
        walks(path/"project.bin", p1, p2)
        max_direct = int(scores["project_consumers"].max())
        if max_direct * max(int(p1.max()), int(p2.max())) >= np.iinfo(np.int64).max:
            raise OverflowError("Frontier walk count may exceed int64")
        walks(path/"frontier.bin", p1, scores["two_step_walks"])
        walks(path/"frontier.bin", p2, scores["three_step_walks"])
        ids = domain.id.to_numpy()
        for k, values in scores.items():
            domain[k] = values[ids]
        domain = domain.sort_values(["project_consumers","name","id"], ascending=[False,True,True])
        headline_rows = []
        for position, theorem in enumerate(THEOREMS):
            direct = common_direct + exceptional_direct[position]
            reached = (masks & (1 << position)) != 0
            headline_rows.append([theorem,int(reached.sum()),int((reached & ext).sum()),
                                  int((direct > 0).sum()),int(direct.sum())])
        write_csv(args.out/"per-headline.csv",headline_rows,
                  ["theorem","closure_constants","external_closure_constants","direct_external_constants","direct_pairs"])
        archive = args.out / "external-kernel-constants.zip"
        with zipfile.ZipFile(archive,"w",compression=zipfile.ZIP_DEFLATED,compresslevel=8) as zipout:
            csv_bytes = domain.to_csv(index=False,lineterminator="\n").encode()
            entry = zipfile.ZipInfo("external-kernel-constants.csv",date_time=(1980,1,1,0,0,0))
            zipout.writestr(entry,csv_bytes,compress_type=zipfile.ZIP_DEFLATED,compresslevel=8)
        area_rows = []
        for a, name in enumerate(areas):
            subset = domain[domain.area == name]
            area_rows.append([name,len(subset),int((subset.project_consumers>0).sum()),int(area_users[a]),
                              *[int(subset[k].sum()) for k in names]])
        write_csv(args.out/"areas.csv", sorted(area_rows,key=lambda r:-r[4]),
                  ["module_area","closure_constants","direct_frontier_constants","distinct_project_consumers",
                   "distinct_project_to_external_pairs",*names[1:]])
        rows = [(a,b,KINDS[z],int(raw[i,j,z])) for i,a in enumerate(origin_names)
                for j,b in enumerate(origin_names) for z in range(4) if raw[i,j,z]]
        write_csv(args.out/"edge-origins.csv",rows,["consumer_origin","prerequisite_origin","reference_kind","rows_full_export"])
        leaders = []
        for label, subset in [("All",domain),("Mathlib",domain[domain.origin=="mathlib"]),
                              ("Mathlib theorem",domain[(domain.origin=="mathlib") & (domain.kind=="theorem")])]:
            for metric in ("project_consumers","two_step_walks","three_step_walks"):
                for rank, (_, r) in enumerate(subset.nlargest(30,metric).iterrows(), 1):
                    leaders.append([label,metric,rank,r["id"],r["name"],r["module"],r["kind"],r[metric]])
        write_csv(args.out/"leaders.csv", leaders, ["group","metric","rank","id","name","module","kind","score"])
        external_by_origin = {}
        for ori, subset in domain.groupby("origin"):
            external_by_origin[ori] = {"closure_constants":len(subset),"direct_frontier_constants":int((subset.project_consumers>0).sum()),
                                        **{k:int(subset[k].sum()) for k in names}}
        report = {"release":"james-shore/rh-proof-dependencies v0.2.1", "sha256_inputs":HASH,
                  "constants":n, "five_target_closure":int(cone.sum()), "sources_by_origin":meta[cone].origin.value_counts().to_dict(),
                  "external_by_origin":external_by_origin, "walk_scope":"one external-to-project crossing, then only project-to-project links",
                  "direct_projection":"type, value/recursor rules, literals and quotient edges, no implicit block links; self-pairs excluded from walks",
                  **scalars}
        report["outputs"] = {}
        for fname in ["external-kernel-constants.zip","areas.csv","edge-origins.csv","leaders.csv","per-headline.csv"]:
            file = args.out/fname
            with file.open("rb") as f:
                report["outputs"][fname] = {"bytes":file.stat().st_size, "sha256":hashlib.file_digest(f,"sha256").hexdigest()}
        (args.out/"summary.json").write_text(json.dumps(report,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
        print(json.dumps(report,indent=2),flush=True)
        db.close()


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--inputs",type=Path,default=ROOT/"data"/"shore-v0.2.1")
    cli.add_argument("--out",type=Path,default=ROOT/"external_results")
    main(cli.parse_args())
