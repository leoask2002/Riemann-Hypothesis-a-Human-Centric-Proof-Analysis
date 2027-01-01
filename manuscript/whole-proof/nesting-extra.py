"""Adjudicate the nine inputs at the unique deepest omitted case."""
import sys
import csv
from itertools import combinations
from pathlib import Path
from hashlib import sha256
from collections import Counter
from paths import connection,check

HERE=Path(__file__).resolve().parent
R=HERE/"receipts"
C=1247196
KEYS=[493031,1076124,1225235,1225239,1246711,1246911,1247191,1247192,1247195]


def run(work,index,out,lean):
    db=connection(work)
    with (R/"address-digest.csv").open() as f:
        [record]=csv.DictReader(f)
    check(index/"pairs.csv",record["sha256"])
    for key,path in [("idx",index/"pairs.csv"),("arcs",out/"arcs.csv"),("dist",out/"distances.csv"),
                     ("chosen",R/"address-pairs.csv"),("routes",out/"nesting-paths.csv")]:
        db.read_csv(str(path),header=True).create_view(key)
    q=lambda sql: db.sql(sql).fetchall()
    assert q(f"select p,depth from arcs where c={C} order by p")==[(p,1) for p in KEYS]
    assert q(f"select count(*) from chosen where c={C}")==[(0,)]
    rows=q(f"""select ordinal,left_id,right_id,right_to_left from idx join dist using(ordinal)
        where c={C} and full_mask=31 and body_mask=31 order by ordinal""")
    assert sorted((i,j) for o,i,j,d in rows)==list(combinations(KEYS,2))
    assert q("""select ordinal,c,left_id,right_id from idx join dist using(ordinal)
             where right_to_left=(select max(right_to_left) from dist)""")==[(4006376,C,KEYS[0],KEYS[5])]
    assert q(f"""select ordinal,count(*) from routes where consumer={C} group by ordinal order by ordinal""")==[
        (o,d) for o,i,j,d in rows if d]
    locations=q(f"""select id,name,file,start_line,end_line from k
         where id={C} or id in (select p from arcs where c={C}) order by id""")
    assert [r[0] for r in locations]==KEYS+[C]
    _,name,path,lo,hi=locations[-1]
    assert (lo,hi)==(94,131)
    lines=(lean/path).read_text().splitlines()
    def digest(data,lo,hi):
        return sha256("\n".join(data[lo-1:hi]).encode()).hexdigest()
    def read(key):
        with (HERE/f"nesting-addition-{key}.tsv").open() as f:
            data=list(csv.reader(f,delimiter="\t"))
        assert len(data)==9
        result={}
        for p,(c,label,role,a,b,why) in zip(KEYS,data):
            assert int(c)==C and ord(label)-65==KEYS.index(p) and role and why
            assert lo<=int(a)<=int(b)<=hi
            result[p]=[role,a,b,digest(lines,int(a),int(b)),why]
        return result
    first,second=read("a"),read("b")
    def write(k,cols,data):
        with (out/("nesting-extra"+k+".csv")).open("w",newline="") as f:
            w=csv.writer(f,lineterminator="\n")
            w.writerow(cols.split())
            w.writerows(data)
    write("-inputs","c consumer file lo hi sha256 label p supplier source start end source_sha256 "
          "first low1 high1 hash1 reason1 second low2 high2 hash2 reason2",[
        [C,name,path,lo,hi,digest(lines,lo,hi),chr(65+i),p,t,s,a,b,
         digest((lean/s).read_text().splitlines(),a,b),*first[p],*second[p]]
        for i,(p,t,s,a,b) in enumerate(locations[:-1])])
    def classify(data,i,j):
        x,y=data[i][0],data[j][0]
        return "context" if "context" in (x,y) else ("same" if x==y else "different")
    results=[]
    for o,i,j,d in rows:
        labels="".join(chr(65+KEYS.index(k)) for k in (i,j))
        x,y=classify(first,i,j),classify(second,i,j)
        assert (x!=y)==(labels=="AF")
        results.append([o,C,i,j,labels,d,x,y,y])
    write("","ordinal c left_id right_id labels hops first second proposed",results)
    print("Additional pairs",Counter((x[-1],x[5]) for x in results))
    print("Reachable",sum(d>0 for o,i,j,d in rows))


if __name__=="__main__":
    if not __debug__:
        raise ValueError("Enable assertions")
    run(*map(Path,sys.argv[1:]))
