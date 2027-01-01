"""Reconcile the December community tree and its tagged places. No network or Lean needed."""
from pathlib import Path
from collections import defaultdict, Counter
from hashlib import sha256
import re, csv, json, sys

REV = "cd181234705059a5719c24808d66945e79a23cab"
HERE = Path(__file__).resolve().parent / "receipts"
tree, out = map(Path,sys.argv[1:])
out.mkdir(exist_ok=True,parents=True)

def save(name,fields,rows):
    with (out/name).open("w",newline="",encoding="utf-8") as f:
        w = csv.writer(f,lineterminator="\n")
        w.writerow(fields.split())
        w.writerows(rows)

def old(name):
    with (HERE/("variant-"+name+".csv")).open(encoding="utf-8") as f:
        return list(csv.DictReader(f))

def digest(paths):
    # Sorted path then NUL then raw SHA-256 digest, per file.
    h = sha256()
    for p in sorted(paths):
        h.update(p.relative_to(tree).as_posix().encode()+b"\x00"+sha256(p.read_bytes()).digest())
    return h.hexdigest()

root = tree/"src"
files = {p.relative_to(root).as_posix()[:-5]:p for p in sorted(root.rglob("*.lean"))}
md = tree/"REFERENCES.md"
bib = tree/"docs/references.bib"
place = tree/"docs/literature-links/places"
inputs = [md,bib,*files.values(),*place.glob("*/places.jsonl"),*place.glob("*/_defaults.json")]
pin = digest(inputs)
print("pin",len(inputs),pin)
assert pin=="46bd82c104e74128eafee845f8875a7f40fb77048029bc6b1e91070293f6da3d"

refs,uns = {},{}
byfile = defaultdict(list)
for i,s in enumerate(md.read_text().splitlines(),1):
    if s.startswith("| ") and i>=14:
        title,status,group = [a.strip() for a in s.split("|")[1:-1]]
        names = re.findall(r"`([^`]+)`",group)
        assert names
        for name in names:
            byfile[name].append(str(i))
        refs[i]=(title,status," | ".join(names))
    if s.startswith("- `"):
        name=s.split("`")[1]
        assert name not in uns
        uns[name]=(i,str(int(s.endswith("*"))))
print("md",len(refs),Counter(r[1] for r in refs.values()),len(uns),sum(int(f) for i,f in uns.values()))
print("src",len(files),len(byfile),len(set(byfile)&uns.keys()),len(set(files)-byfile.keys()-uns.keys()))
assert byfile.keys() | uns.keys() <= files.keys()
editions=["grh","grh-compact"]
prev=old("references")
skipped=old("unsampled")
delta=[]
for ed in editions:
    before={int(r["line"]):(r["citation"],r["authors_state"],r["files"]) for r in prev if r["edition"]==ed}
    names={r["file"]:(int(r["line"]),r["place_listed"]) for r in skipped if r["edition"]==ed}
    print(ed,"absent paths",len({k for _,_,group in before.values() for k in group.split(" | ")}-files.keys()),len(names.keys()-files.keys()))
    for kind,left,right in (("table",before,refs),
          ("unsampled",{i:(k,v,k) for k,(i,v) in names.items()},{i:(k,v,k) for k,(i,v) in uns.items()})):
        # Pair duplicates in table order, assigning identical full tuples first.
        a,b={},{}
        rem=dict(right)
        for i,v in left.items():
            j=next((j for j,w in rem.items() if w==v),None)
            if j:
                a[i]=i
                b[i]=j
                del rem[j]
        for i,v in left.items():
            if i in a:
                continue
            a[i]=i
            j=next((j for j,w in rem.items() if w[0]==v[0]),None)
            if j:
                b[i]=j
                del rem[j]
        for j in rem:
            b[-j]=j
        tally=Counter()
        for k in sorted(a.keys()|b.keys()):
            i,j=a.get(k),b.get(k)
            if not i: tag="dec_only"
            elif not j: tag="old_only"
            elif left[i]==right[j]: tag="same"
            elif left[i][1]!=right[j][1]: tag="state_change"
            else: tag="files_change"
            tally[tag]+=1
            delta.append([ed,kind,i,j,tag," | ".join(k for k in (left[i][2].split(" | ") if i else []) if k not in files)])
        print(ed,kind,tally)
save("laterdiff36.csv","earlier section earlier_line dec_line comparison earlier_files_absent_in_dec",delta)
keys={m[1]:i for i,l in enumerate(bib.read_text().splitlines(),1) if (m:=re.match(r'^@\w+\{\s*(\S+),',l))}
assert keys.keys()=={p.parent.name for p in place.glob("*/places.jsonl")}
places={}
for key in sorted(keys):
    folder=place/key
    default=json.loads((folder/"_defaults.json").read_text())["subject"]
    for i,l in enumerate((folder/"places.jsonl").read_text().splitlines(),1):
        subject,=json.loads(l)["subject"]
        desc=default|subject
        assert (key,subject["title"]) not in places
        places[key,subject["title"]]=(i,subject["location"].get("page",""),desc.get("sha256",""),desc.get("uri",""))
hits=defaultdict(list)
ignored=Counter()
syntax=Counter()
for name,p in files.items():
    s=p.read_text()
    for m in re.finditer(r'\{cite\s+"([^"]+)"\}|\]\[([\w\-.]+)\]',s):
        key=m[1] or m[2]
        if key not in keys:
            ignored[key]+=1
            continue
        label=s[m.end():].split("]",1)[0] if m[1] else s[:m.start()].rsplit("[",1)[-1]
        label=" ".join(label.split())
        item,=[k for k in places if k[0]==key and "("+k[1]+")" in label]
        syntax["cite" if m[1] else "brackets"]+=1
        hits[item].append([name,s.count("\n",0,m.start())+1," ".join(byfile.get(name,[])),uns.get(name,("",))[0]])
rows=[]
for (key,title),(line,page,pinpdf,uri) in places.items():
    for info in hits.get((key,title),[[""]*4]):
        rows.append([key,keys[key],line,title,page,pinpdf,uri,*info])
save("later36.csv","key bib_line places_line place location_page supplied_sha256 supplied_uri file marker_line table_lines_for_file unsampled_line_for_file",rows)
tagged={r[7] for r in rows if r[7]}
print("keys places used places used keys",len(keys),len(places),len(hits),len({k for k,t in hits}),syntax,ignored)
print("tagged files total, table, unsampled, neither",len(tagged),len(tagged&byfile.keys()),len(tagged&uns.keys()),len(tagged-byfile.keys()-uns.keys()))
print("rows",len(rows),Counter((bool(r[9]),bool(r[10])) for r in rows if r[7]))
assert len(files)==818 and len(refs)==223 and len(uns)==118
assert (len(keys),len(places),len(hits),len(tagged),len(rows))==(94,177,173,113,206)
assert ignored==Counter(G=67,X=16,T=2)
for name,line,token in [
    ("Lib/Cyclotomic/Kolyvagin/ReciprocityComponentBounds",874,"lemma nsmul_component_eq_zero"),
    ("Lib/Cyclotomic/OddSha",584,"using nsmul_component_eq_zero"),
    ("New/Determinant/Norms/AdjointThetaLift",810,"theorem exists_hasSum_rallisTerm_inner_singleLift"),
    ("New/Determinant/Norms/AdjointThetaLift",864,"D.exists_hasSum_rallisTerm_inner_singleLift j")]:
    assert token in files[name].read_text().splitlines()[line-1]
