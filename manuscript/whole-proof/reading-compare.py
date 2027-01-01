"""Compare independent readings on common source occurrences and minimal meetings."""
from collections import Counter,defaultdict
import csv
from importlib.util import module_from_spec,spec_from_file_location
from pathlib import Path
from tempfile import TemporaryDirectory
import sys

HERE=Path(__file__).resolve().parent
BASE=HERE/"receipts"
spec=spec_from_file_location('inventory',HERE/'argument-map.py')
mod=module_from_spec(spec)
spec.loader.exec_module(mod)
READERS=["arithmetic","field","geometry"]
POSITIONS={(242365,242301,'214:15'):'firstpair',(242365,242301,'214:36'):'firstpair',
           (242365,242301,'214:57'):'nextpair',(242365,242301,'215:9'):'nextpair',
           (242365,242301,'215:49'):'lastprime',(1268099,1075226,'811:247'):'integral',
           (1268099,1075226,'811:346'):'matching'}


def rows(folder,name):
    with (folder/('argument-'+name+'.csv')).open(newline='') as f:
        return list(csv.DictReader(f))


def indexed(folder,name):
    return {(x["c"],x["left_id"],x["right_id"]):x for x in rows(folder,name)}


def stages(folder):
    trace,spans={},{}
    for row in rows(folder,'steps'):
        c,v=row['c'],row['stage']
        trace[c,v]=frozenset(row['suppliers'].split()).union(
            *(trace[c,w] for w in row['depends_on'].split()))
        spans[c,v]=frozenset(range(int(row["lo"]),int(row["hi"])+1))
    return trace,spans


def locations(folder):
    result={}
    for row in rows(folder,"inputs"):
        c,p=row["c"],row["p"]
        if row["kind"]=="context":
            result[c,p,"implicit"]=row["stages"]
            continue
        for pair in row["suffix_line_column"].split():
            tag,locations=pair.split("=")
            for position in locations.split(","):
                assert (c,p,position) not in result
                result[c,p,position]=tag
    return result


def write(out,name,header,data):
    with (out/("reading-"+name+".csv")).open('w',newline='') as f:
        writer=csv.writer(f,lineterminator='\n')
        writer.writerow(header.split())
        writer.writerows(data)


def compare(other,out):
    old,second=stages(BASE),stages(other)
    assert (len(old[0]),len(second[0]))==(310,554)
    calls=locations(BASE)
    calls2=locations(other)
    assert calls.keys()==calls2.keys() and len(calls)==299
    assert rows(BASE,'rejected')==rows(other,'rejected')
    site_ids={row['c']:row['ids'].split() for row in rows(BASE,'sites')}
    tagged=[]
    for (c,p,pos),v in calls.items():
        w=calls2[c,p,pos]
        tagged.append([c,p,pos,v,w])
    write(out,'calls','c supplier position first second',tagged)
    first=indexed(BASE,'pairs')
    new=indexed(other,'pairs')
    assert first.keys()==new.keys() and len(first)==1680
    records=[]
    totals=defaultdict(Counter)
    changes=Counter()
    for key,r in first.items():
        c,i,j=key
        prev,current=r['category'],new[key]['category']
        assert (prev=='context')==(current=='context')
        changes[prev,current]+=1
        def profile(info,lookup):
            tags=[z.split('=')[0] for z in info["minimal_meetings"].split()]
            sets=[lookup[0][c,z] for z in tags]
            assert sets and all({i,j}<=q for q in sets)
            return " ".join(tags),Counter(sets),set.union(*(set(lookup[1][c,z]) for z in tags))
        u,a,x=profile(r,old)
        v,b,y=profile(new[key],second)
        # The union records every supplier present at one or more minimal meetings.
        t=set().union(*a)
        s=set().union(*b)
        def relation(left,right):
            if left==right:
                return 'same'
            if left<right:
                return 'larger'
            if left>right:
                return 'smaller'
            return 'cross' if left&right else 'disjoint'
        line=relation(x,y)
        suppliers=relation(t,s)
        def ids(values):
            return ' '.join(sorted(values,key=int))
        record=[c,i,j,prev,current,u,v,int(a==b),suppliers,ids(t-s),ids(s-t),line]
        records.append(record)
        for group in ['union',*site_ids[c],c]:
            count=totals[group]
            count['pairs']+=1
            if prev=='context':
                count['implicit']+=1
                continue
            count['named']+=1
            count['same_mode']+=prev==current
            count['same_inputs']+=a==b
            count['both']+=prev==current and a==b
            count['multiple_either']+=max(sum(a.values()),sum(b.values()))>1
            count['multiple_both']+=min(sum(a.values()),sum(b.values()))>1
            count['same_lines']+=line=='same'
            count['disjoint_lines']+=line=='disjoint'
            count['lost']+=bool(t-s)
            count['added']+=bool(s-t)
    write(out,'pairs','c left right mode_a mode_b first second identical_supports union_b removed added span_b',records)
    write(out,'modes','first second pairs',[[*k,v] for k,v in sorted(changes.items())])
    cols="pairs implicit named same_mode same_inputs both multiple_either multiple_both same_lines disjoint_lines lost added"
    data=[[k]+[totals[k][x] for x in cols.split()] for k in ['union',*mod.FOCUS,*site_ids]]
    write(out,'summary','label '+cols,data)
    for n in ('steps','sites','inputs','pairs','totals'):
        dest=out/('reading-'+('meetings' if n=='pairs' else n)+'.csv')
        dest.write_bytes((other/('argument-'+n+'.csv')).read_bytes())
    print(cols)
    print(*data[0])
    print('First and second partitions',dict(changes))


if __name__=="__main__":
    if not __debug__:
        raise ValueError("Enable assertions")
    lean,out=map(Path,sys.argv[1:])
    out.mkdir(exist_ok=True,parents=True)
    source="\n".join((HERE/f"reader-{r}.txt").read_text().strip() for r in READERS)
    with TemporaryDirectory() as temp:
        other=Path(temp)
        mod.replay(lean,other,source,POSITIONS)
        compare(other,out)
