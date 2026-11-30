"""Reproduce the statistical partitions from the released rankings.sqlite, read-only.

Python 3.12 and NumPy 2.3+. Usage: python cluster.py path/to/rankings.sqlite output
All randomness has fixed PCG64 seeds. Input declaration IDs break deterministic ties.
"""
import argparse
import csv
import hashlib
import heapq
import io
import json
import os
from pathlib import Path
import sqlite3
import zipfile

os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["OMP_NUM_THREADS"] = "1"
import numpy as np


GRID = (2, 4, 8, 12, 16, 24, 32, 48)
TOP_SECTIONS = 24
TOP_ANCHORS = 16
SP = TOP_SECTIONS + 1
BLOCK = SP + TOP_ANCHORS


def write_csv(path, rows):
    with path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def load(db):
    count = db.execute("select count(*) from nodes").fetchone()[0]
    sec_names = [r[0] for r in db.execute("select distinct section from nodes order by section")]
    sec_idx = {name: i for i, name in enumerate(sec_names)}
    records = [(id_, sec_idx[section], direct, heat, pr, mask)
               for id_, section, direct, heat, pr, mask in db.execute(
                   "select id,section,direct,heat,pagerank_ppm,target_mask from ranked where is_theorem=1 order by id")]
    data = np.asarray(records, dtype=np.float64)
    del records
    ids = data[:, 0].astype(np.int32)
    lookup = np.full(count, -1, dtype=np.int32)
    lookup[ids] = np.arange(len(ids), dtype=np.int32)
    # Read by primary-key order. Chunking bounds all temporary edge arrays.
    cursor = db.execute("select prerequisite,consumer from edges where kind_mask in (2,3) order by prerequisite,consumer")
    pieces = []
    while rows := cursor.fetchmany(100000):
        indices = lookup[np.asarray(rows, dtype=np.int32)]
        keep = (indices >= 0).all(axis=1)
        pieces.append(indices[keep])
    pairs = np.concatenate(pieces)
    return ids, data[:, 1].astype(np.int16), data[:, 2:5].copy(), data[:, 5].astype(np.uint8), pairs, sec_names


def feature_blocks(ids, sec, importance, pairs, sec_names):
    n = len(ids)
    u, v = pairs.T
    outgoing = np.bincount(u, minlength=n)
    incoming = np.bincount(v, minlength=n)
    activity = np.bincount(sec[u], minlength=len(sec_names)) + np.bincount(sec[v], minlength=len(sec_names))
    sections = np.argsort(-activity, kind="stable")[:TOP_SECTIONS]
    section_code = np.full(len(sec_names), TOP_SECTIONS)
    section_code[sections] = np.arange(TOP_SECTIONS)
    result = np.zeros((n, 2 * BLOCK + 3), dtype=np.float32)
    anchors = {}
    for start, owner, other, degree, neighbour_degree, key in [
        (0, v, u, incoming, outgoing, "prerequisites"), (BLOCK, u, v, outgoing, incoming, "consumers")]:
        col = section_code[sec[other]]
        counts = np.bincount(owner.astype(np.int64) * SP + col, minlength=n * SP).reshape(n, SP)
        # Hellinger embedding of normalized section frequencies. The zero row signifies no evidence.
        np.sqrt(counts / np.maximum(1, degree[:, None]), out=result[:, start:start + SP], casting="unsafe")
        del counts
        picks = np.argsort(-neighbour_degree, kind="stable")[:TOP_ANCHORS]
        anchor_map = np.full(n, -1, dtype=np.int16)
        anchor_map[picks] = np.arange(TOP_ANCHORS)
        keep = anchor_map[other] >= 0
        # An exact shared named anchor adds 0.5 to its coordinate.
        result[owner[keep], start + SP + anchor_map[other[keep]]] = .5
        anchors[key] = [{"id": int(ids[i]), "degree": int(neighbour_degree[i])} for i in picks]
    for j, x in enumerate(importance.T):
        # Fraction of all formal results with strictly smaller score. No tie splits.
        result[:, 2*BLOCK + j] = np.searchsorted(np.sort(x), x) / (n - 1)
    return result, incoming, outgoing, [sec_names[i] for i in sections] + ["Other sections"], anchors


def sqdist(x, c):
    return np.maximum(0, np.einsum("ij,ij->i", x, x)[:, None] +
                      np.einsum("ij,ij->i", c, c)[None, :] - 2 * (x @ c.T))


def assign(x, c, second=False):
    labels, other, d1, d2 = [], [], [], []
    for lo in range(0, len(x), 16384):
        dist = sqdist(x[lo:lo+16384], c)
        a = dist.argmin(axis=1)
        row = np.arange(len(a))
        labels.append(a.astype(np.int16))
        d1.append(dist[row, a].copy())
        if second:
            dist[row, a] = np.inf
            b = dist.argmin(axis=1)
            other.append(b.astype(np.int16))
            d2.append(dist[row, b].copy())
    a, d = np.concatenate(labels), np.concatenate(d1)
    return (a, d, np.concatenate(other), np.concatenate(d2)) if second else (a, d)


def update(x, a, old, d):
    k = len(old)
    counts = np.bincount(a, minlength=k)
    centers = old.copy()
    used = counts > 0
    # Double-precision group means avoid large-accumulator drift.
    for j in range(x.shape[1]):
        s = np.bincount(a, weights=x[:, j], minlength=k)
        centers[used, j] = s[used] / counts[used]
    if np.any(~used):
        far = np.argsort(-d, kind="stable")
        centers[~used] = x[far[:int((~used).sum())]]
    return centers


def seed_pp(x, k, seed):
    rng = np.random.default_rng(seed)
    centers = [x[rng.integers(len(x))]]
    d = np.full(len(x), np.inf)
    for i in range(1, k):
        d = np.minimum(d, sqdist(x, np.asarray(centers[-1:])).ravel())
        total = d.sum(dtype=np.float64)
        j = int(np.searchsorted(np.cumsum(d, dtype=np.float64), rng.random() * total, side="right"))
        centers.append(x[min(j, len(x) - 1)])
    return np.asarray(centers)


def refine(x, centers, iterations):
    previous = None
    history = []
    for i in range(iterations):
        a, d = assign(x, centers)
        history.append(float(d.mean(dtype=np.float64)))
        if previous is not None and (a == previous).all():
            break
        previous = a
        centers = update(x, a, centers, d)
    return centers, history


def sample_indices(n, size, seed):
    return np.sort(np.random.default_rng(seed).choice(n, min(n, size), replace=False))


def silhouette(distance, labels):
    groups, inv, sizes = np.unique(labels, return_inverse=True, return_counts=True)
    means = np.column_stack([distance[:, inv == j].mean(axis=1) for j in range(len(groups))])
    rows = np.arange(len(inv))
    a = means[rows, inv] * sizes[inv] / np.maximum(1, sizes[inv] - 1)
    means[rows, inv] = np.inf
    b = means.min(axis=1)
    s = (b - a) / np.maximum(np.maximum(a, b), 1e-20)
    s[sizes[inv] == 1] = 0
    return float(s.mean())


def ari(a, b):
    _, ia = np.unique(a, return_inverse=True)
    _, ib = np.unique(b, return_inverse=True)
    q = int(ib.max()) + 1
    cells = np.bincount(ia * q + ib, minlength=(int(ia.max())+1) * q).reshape(-1, q).astype(float)
    pairs = lambda x: np.sum(x * (x - 1) / 2)
    n = len(a) * (len(a) - 1) / 2
    ci, cj = pairs(cells.sum(axis=0)), pairs(cells.sum(axis=1))
    expected = ci * cj / n
    den = (ci + cj) / 2 - expected
    return float((pairs(cells) - expected) / den) if den else 1.


def ward(x, groups, k):
    # Exact minimum variance merge, conditional on the initial weighted microclusters.
    m = len(groups)
    active = set(range(m))
    centroid = {j: x[j].astype(np.float64) for j in active}
    mass = {j: int(groups[j]) for j in active}
    members = {j: [j] for j in active}
    def cost(a, b):
        d = centroid[a] - centroid[b]
        return float(d @ d * mass[a] * mass[b] / (mass[a] + mass[b]))
    heap = [(cost(a, b), a, b) for a in range(m) for b in range(a+1, m)]
    heapq.heapify(heap)
    merges = []
    cut = None
    for new in range(m, 2*m-1):
        while True:
            val, a, b = heapq.heappop(heap)
            if a in active and b in active:
                break
        size = mass[a] + mass[b]
        centroid[new] = (mass[a] * centroid[a] + mass[b] * centroid[b]) / size
        mass[new] = size
        members[new] = members[a] + members[b]
        merges.append({"left": a, "right": b, "merged": new, "size": size, "sse_increase": val})
        active.remove(a)
        active.remove(b)
        for other in sorted(active):
            heapq.heappush(heap, (cost(other, new), other, new))
        active.add(new)
        if len(active) == k:
            cut = np.empty(m, dtype=np.int16)
            for i, h in enumerate(sorted(active, key=lambda j: min(members[j]))):
                cut[members[h]] = i + 1
    return cut, merges


def benchmark(x, k, seed_train, test, sd, diagnostics):
    trial = []
    for seed in (341, 1531, 7429):
        c = seed_pp(seed_train, k, seed + k)
        c, _ = refine(seed_train, c, 28)
        labels, losses = assign(test, c)
        trial.append((float(losses.mean(dtype=np.float64)), c, labels, seed))
    trial.sort(key=lambda v: (v[0], v[3]))
    loss, c, labels, seed = trial[0]
    diagnostics.append({"k": k, "test_mean_squared_distance": loss, "silhouette": silhouette(sd, labels),
                        "start_agreement_ari": sum(ari(trial[i][2],trial[j][2]) for i,j in ((0,1),(0,2),(1,2))) / 3,
                        "chosen_seed": seed + k})
    return c


def partition(db, out):
    ids, sec, importance, mask, pairs, section_names = load(db)
    feats, indeg, outdeg, section_features, anchors = feature_blocks(ids, sec, importance, pairs, section_names)
    all_active = (indeg + outdeg) > 0
    print("features", len(pairs), int(all_active.sum()), flush=True)
    counts = {"cohort": len(ids), "body_theorem_pairs": len(pairs), "both_directions": int(((indeg>0)&(outdeg>0)).sum()),
              "premises_only": int(((indeg>0)&(outdeg==0)).sum()), "users_only": int(((indeg==0)&(outdeg>0)).sum()),
              "none": int((~all_active).sum()), "cone_total": int((mask>0).sum()),
              "cone_active": int((all_active & (mask>0)).sum())}
    methods = {}
    diagnostics, profiles = [], []
    primary_data = {}
    def name(i):
        a = db.execute("select name,file,line from nodes where id=?", (int(i),)).fetchone()
        return {"id": int(i), "name": a[0], "file": a[1], "line": int(a[2] or 0)}
    for key, eligible, columns in (("context", all_active, slice(0, 2*BLOCK)),
                                   ("premises", indeg>0, slice(0, BLOCK)),
                                   ("heat", all_active, slice(None))):
        ix = np.flatnonzero(eligible)
        x = np.ascontiguousarray(feats[ix, columns])
        eval_idx = sample_indices(len(x), 1536, 50017)
        pool = np.setdiff1d(np.arange(len(x)), eval_idx, assume_unique=True)
        train_idx = pool[sample_indices(len(pool), 18000, 28123)]
        train, test = x[train_idx], x[eval_idx]
        sd = np.sqrt(sqdist(test, test))
        np.fill_diagonal(sd, 0)
        options = []
        starts = {k: benchmark(x, k, train, test, sd, options) for k in GRID}
        # Interior point furthest below the chord through normalized endpoint SSEs versus actual k.
        first, last = options[0]["test_mean_squared_distance"], options[-1]["test_mean_squared_distance"]
        for d in options:
            d["elbow_gain"] = (first-d["test_mean_squared_distance"]) / (first-last) - (d["k"]-GRID[0])/(GRID[-1]-GRID[0])
            d["method"] = key
        selected = max(options[1:-1], key=lambda d:d["elbow_gain"])["k"]
        diagnostics.extend(options)
        center, history = refine(x, starts[selected], 35)
        a, d, b, d2 = assign(x, center, True)
        margin_ratio = np.sqrt(d / np.maximum(d2,1e-20))
        margin_ratio[(d == 0) & (d2 == 0)] = 1
        # Relabel by descending population; the old center ID breaks tied counts.
        order = np.argsort(-np.bincount(a, minlength=selected), kind="stable")
        rank = np.argsort(order) + 1
        labels = np.zeros(len(ids), dtype=np.int16)
        labels[ix] = rank[a]
        second = np.zeros_like(labels); second[ix] = rank[b]
        ratio = np.zeros(len(ids), dtype=np.uint16); ratio[ix] = np.rint(10000 * margin_ratio).astype(np.uint16)
        methods[key] = labels
        primary_data[key] = {"k": selected, "silhouette_best_k": max(options,key=lambda z:z["silhouette"])["k"],
            "eligible":len(ix), "full_mean_sse":float(d.mean(dtype=np.float64)), "lloyd_objective":history,
            "soft_ratio_mins":{str(v):int(np.sum(margin_ratio>=v)) for v in (.75,.85,.9,.95)},
            "silhouette_after_refit":silhouette(sd, a[eval_idx])}
        if key == "context":
            methods["second"] = second; methods["ratio"] = ratio
            # Fit 96 initial microcenters on the disjoint training sample.
            micro, _ = refine(train, seed_pp(train, 96, 889), 24)
            proto, proto_loss = assign(x, micro)
            micro_centers = update(x, proto, micro, proto_loss)
            masses = np.bincount(proto, minlength=len(micro))
            if np.any(masses==0):
                raise ValueError("empty microcluster")
            cut, merges = ward(micro_centers, masses, selected)
            ward_label = np.zeros_like(labels); ward_label[ix] = cut[proto]
            methods["ward"] = ward_label
            proto_labels = np.zeros_like(labels); proto_labels[ix] = proto+1
            methods["micro"] = proto_labels
            primary_data["ward"] = {"k":selected, "microclusters":len(micro),"silhouette":silhouette(sd, cut[proto[eval_idx]]),
                                    "ari_vs_context":ari(ward_label[ix], labels[ix])}
            write_csv(out/"ward-merges.csv", merges)
        for group in range(1, selected+1):
            where = np.flatnonzero(labels == group)
            j = int(np.flatnonzero(rank==group)[0])
            inside = np.flatnonzero(a==j)
            representative = inside[np.argmin(d[inside])]
            count_by_section = np.bincount(sec[where], minlength=len(section_names))
            tops = np.argsort(-count_by_section, kind="stable")[:3]
            profile = {"method":key,"cluster":group,"size":len(where),"in_five_cone":int((mask[where]>0).sum()),
                 "share_with_prerequisite":round(float(np.mean(indeg[where]>0)),5),
                 "share_with_consumer":round(float(np.mean(outdeg[where]>0)),5),
                 "mean_heat":round(float(np.mean(importance[where,1])),3),
                 "main_source_section":section_names[tops[0]],"main_source_share":round(count_by_section[tops[0]] / len(where),5),
                 "next_source_section":section_names[tops[1]],"third_source_section":section_names[tops[2]],
                 "main_prerequisite_section":section_features[int(np.argmax(center[j,:SP]))] if np.any(center[j,:SP]) else "",
                 "main_consumer_section":section_features[int(np.argmax(center[j,BLOCK:BLOCK+SP]))] if key!="premises" and np.any(center[j,BLOCK:BLOCK+SP]) else "",
                 **{f"representative_{z}":val for z,val in name(ids[ix[representative]]).items()}}
            profiles.append(profile)
        print(key, selected, primary_data[key]["eligible"], flush=True)
    comparisons = []
    for a,b in (("context","premises"),("context","heat"),("context","ward"),("premises","heat"),("heat","ward")):
        shared = (methods[a]>0)&(methods[b]>0)
        comparisons.append({"left":a,"right":b,"shared":int(shared.sum()),"ari":ari(methods[a][shared],methods[b][shared])})
    u,v=pairs.T
    # Draw one uniform pair per distinct prerequisite with at least two distinct theorem users.
    starts=np.r_[0,np.cumsum(outdeg)]
    src=np.flatnonzero(outdeg>=2); rng=np.random.default_rng(86905)
    first=rng.integers(outdeg[src]); second=rng.integers(outdeg[src]-1); second+=second>=first
    lhs,rhs=v[starts[src]+first],v[starts[src]+second]
    checks = {}
    for key in ("context","heat","ward","premises"):
        lab=methods[key]; keep=(lab[lhs]>0)&(lab[rhs]>0)
        left,right=lab[lhs[keep]],lab[rhs[keep]]
        freq1=np.bincount(left,minlength=int(lab.max())+1)/len(left)
        freq2=np.bincount(right,minlength=len(freq1))/len(right)
        edge_keep=(lab[u]>0)&(lab[v]>0)
        checks[key]={"sampled_shared_prerequisites":int(keep.sum()),"co_user_agreement":float((left==right).mean()),
            "independent_label_baseline":float(freq1@freq2),"direct_pairs_considered":int(edge_keep.sum()),
            "direct_pair_same_group":float(np.mean(lab[u[edge_keep]]==lab[v[edge_keep]]))}
    for key in anchors:
        anchors[key] = [{**a, **name(a["id"])} for a in anchors[key]]
    write_csv(out/"model-selection.csv", diagnostics)
    write_csv(out/"cluster-profiles.csv", profiles)
    write_csv(out/"partition-comparisons.csv", comparisons)
    with zipfile.ZipFile(out/"statistical-memberships.zip","w",zipfile.ZIP_DEFLATED, compresslevel=6) as arc:
        with arc.open("memberships.tsv","w") as binary, io.TextIOWrapper(binary,encoding="utf-8",newline="") as f:
            wr=csv.writer(f,delimiter="\t",lineterminator="\n")
            wr.writerow(["node_id","five_target_mask","proof_prerequisites","proof_users","context_cluster","ward_cluster",
                         "ward_microcluster","premises_cluster","heat_cluster","second_context_cluster","distance_ratio_x10000"])
            wr.writerows(zip(ids,mask,indeg,outdeg,methods["context"],methods["ward"],methods["micro"],methods["premises"],
                             methods["heat"],methods["second"],methods["ratio"]))
    pairs_of_interest = [(r[0], r[1]) for r in db.execute("select id,name from ranked where file='Main.lean' and is_theorem=1 or name in ('allChi','rhOfAll','UpperTheory.FinalTheorems.everyCharacter','UpperTheory.FinalTheorems.everyCharacter_of_row','UpperTheory.Lit.every_character_of_theta_integrals_local_matching','GlobalTheory.LocalData.isLocalField','Deduction.zeroFree_of_rpow_window')")]
    interest=[]
    for id_, label in pairs_of_interest:
        i=int(np.searchsorted(ids,id_))
        interest.append({**name(id_), "prerequisites":int(indeg[i]),"consumers":int(outdeg[i]), **{k:int(methods[k][i]) for k in ("context","ward","premises","heat","second","ratio")}})
    write_csv(out/"selected-proof-statements.csv", interest)
    metadata={"counts":counts, "results":primary_data,"comparisons":comparisons,"context_checks":checks,
              "section_dimensions":section_features,"exact_named_anchors":anchors}
    (out/"results.json").write_text(json.dumps(metadata,ensure_ascii=False,indent=2),encoding="utf-8")
    print("complete", counts, flush=True)


if __name__ == "__main__":
    arg=argparse.ArgumentParser(description=__doc__)
    arg.add_argument("database",type=Path);arg.add_argument("output",type=Path); args=arg.parse_args()
    args.output.mkdir(exist_ok=True,parents=True)
    db=sqlite3.connect(args.database.resolve().as_uri()+"?mode=ro",uri=True)
    partition(db,args.output)
    db.close()
