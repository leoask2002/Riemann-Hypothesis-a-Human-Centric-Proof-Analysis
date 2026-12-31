"""Recheck the signed comparison, its controls and the wider applications."""
from argparse import ArgumentParser
import csv
from importlib.util import module_from_spec,spec_from_file_location
from pathlib import Path

HERE=Path(__file__).resolve().parent
spec=spec_from_file_location("pinned_notes",HERE/"second-pins.py")
module=module_from_spec(spec)
spec.loader.exec_module(module)
module.FILES="g31-back g31-global g31-cutoff wider-applications global-history adele-site finite-history".split()
module.ALLOWED.update({"isabelle-prover/mirror-afp-devel","OriBarGendel/maths-notes",
                     "jrh13/hol-light","affeldt-aist/infotheo","isabelle-prover/mirror-isabelle"})
TABLE=HERE/"receipts"/"applied-pins.csv"


def records(lean,cache):
    return list(module.collect(lean,cache))


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    p=ArgumentParser(description=__doc__)
    p.add_argument("lean",type=Path)
    p.add_argument("cache",type=Path)
    a=p.parse_args()
    with TABLE.open(newline="") as fp:
        header,*r=csv.reader(fp)
    assert records(a.lean,a.cache)==r
    with (HERE/"applied-uses.csv").open(newline="") as fp:
        placements=list(csv.DictReader(fp))
    urls={v[1] for v in r}
    for row in placements:
        assert all(row.values()) and row["independent"]=="unverified"
        for key in ("target","consumer","step","application"):
            assert row[key] in urls,(row["id"],key)
        assert row["version"]==row["application"].partition("/blob/")[2].split("/")[0]
        assert row["date"]<"2026-11-20"
    print(len(r),"note and range pairs,",len(urls),"URLs,",len({v[2] for v in r}),"file digests")
    print("Placement links verified",len(placements))
