"""Check literal URLs and identifiers of mapped comparisons against the frozen Lean development."""
import csv
import hashlib
import json
import lzma
import re
from collections import defaultdict
from pathlib import Path
from urllib.parse import unquote, urlsplit

HERE = Path(__file__).resolve().parent
PROJECT = HERE.parents[1] / "proof-comprehension-v5" / ".build" / "formal" / "project"

def read(name):
    return json.loads((HERE / name).read_text(encoding="utf8"))

def tokens(url):
    address = urlsplit(url)
    path = unquote(address.path).lower().rstrip("/")
    terms = {((address.hostname or "") + path).encode()}
    if address.netloc in {"doi.org","dx.doi.org"}:
        terms.add(path.lstrip("/").encode())
    if address.netloc in {"arxiv.org","www.arxiv.org"}:
        identifier = re.sub(r"^/(abs|pdf|html)/|\.pdf$|v\d+$", "", path)
        terms.add(identifier.encode())
    return {x for x in terms if len(x) >= 7}

def main():
    sources = {row["id"]:set(row["urls"]) for row in read("rh-reference-urls.json")}
    for filename in ("rh-math.json","rh-other.json"):
        if (HERE/filename).exists():
            for row in read(filename):
                if row["id"] in sources:
                    sources[row["id"]].update(i["url"] for i in row["evidence"])
    terms=defaultdict(set)
    for row,urls in sources.items():
        for url in urls:
            for term in tokens(url):
                terms[term].add((row,url))
    representatives=defaultdict(list)
    for row in read("representative-locators.json"):
        for url in row["links"]:
            path="lean/"+url.split("/40e56bab026552e089d7afcfeff08d2defb9c005/",1)[1].split("#")[0]
            representatives[path].append(row["id"])
    pattern=re.compile(b"|".join(map(re.escape, sorted(terms, key=len,reverse=True))))
    by_block=defaultdict(list)
    with (PROJECT/"files.tsv").open(encoding="utf8") as manifest:
        for row in csv.DictReader(manifest,delimiter="\t"):
            if row["path"].endswith(".lean"):
                by_block[int(row["block"])].append(row)
    hits=[]
    local_notes={}
    for block,rows in sorted(by_block.items()):
        data=lzma.decompress((PROJECT/"blocks"/f"{block:03}.xz").read_bytes())
        # Almost all files have no literal scholarly identifier or URL.
        if not any(r["path"] in representatives for r in rows) and not pattern.search(data.lower()):
            continue
        for row in rows:
            offset,size=int(row["offset"]),int(row["bytes"])
            body=data[offset:offset+size]
            if row["path"] in representatives:
                assert hashlib.sha256(body).hexdigest()==row["sha256"]
                local_notes[row["path"]]={"rows":representatives[row["path"]],"signals":[s[:420] for s in body.decode().splitlines() if re.search(r'https?://|bibliograph|\breferences\b|\bcited\b|\bsee (also )?[A-Z]|Cartier dual|Harish.Chandra|Artin.Schreier|[Ii]wahori|[Ss]tacks [Pp]roject', s)][:18]}
            for m in pattern.finditer(body.lower()):
                hits.extend(dict(id=id_,url=url,path=row["path"],line=body.count(b"\n",0,m.start())+1) for id_,url in terms[m.group()])
    result=dict(files=sum(map(len,by_block.values())),rows=len(sources),unique_urls=len(set.union(*sources.values())),hits=hits,representative_modules=local_notes)
    assert set(local_notes)==set(representatives)
    (HERE/"rh-literal-citation-scan.json").write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding="utf8")
    print({k:v if type(v) is int else len(v) for k,v in result.items()})

if __name__=="__main__":
    main()
