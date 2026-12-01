"""Convert the pinned public declaration graph into arrays used by check_graph.py."""
import argparse
from array import array
import gzip
import hashlib
import json
from pathlib import Path

import numpy as np

GRAPH_SHA = "e36b1a4774c55d042706f5f3bacdefc411d5baa9b7c2d32c51855bcfcfca4c96"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    with args.archive.open("rb") as source:
        if hashlib.file_digest(source, "sha256").hexdigest() != GRAPH_SHA:
            raise ValueError("Compressed input does not match the original graph snapshot")
    sources, consumers, masks = array("i"), array("i"), bytearray()
    with gzip.open(args.archive, "rt", encoding="utf-8") as src:
        first = src.readline().strip()
        count = json.loads(first.removesuffix(",") + "}")["meta"]["declarations"]
        if src.readline().strip().replace(" ", "") != '"nodes":[':
            raise ValueError("Missing nodes array")
        for i in range(count):
            row = json.loads(src.readline().strip().removesuffix(","))
            if i != row["id"]:
                raise ValueError(f"Unexpected declaration ID at {i}")
            kinds = dict.fromkeys(row["uses_in_signature"], 1)
            for prior in row["uses_in_body"]:
                kinds[prior] = kinds.get(prior, 0) | 2
            for prior, mask in kinds.items():
                sources.append(prior)
                consumers.append(i)
                masks.append(mask)
    src_ids = np.asarray(sources)
    order = np.argsort(src_ids, kind="stable")
    offsets = np.r_[0, np.cumsum(np.bincount(src_ids, minlength=count))]
    args.output.mkdir(parents=True, exist_ok=True)
    np.save(args.output / "offsets.npy", offsets)
    np.save(args.output / "dest.npy", np.asarray(consumers)[order])
    np.save(args.output / "edge_kind_mask.npy", np.frombuffer(masks, dtype="uint8")[order])


if __name__ == "__main__":
    main()
