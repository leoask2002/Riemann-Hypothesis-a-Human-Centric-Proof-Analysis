"""Read all exported on-path value callers of the 23 selected constants, including generated uses."""
from hashlib import sha256
from collections import Counter,defaultdict
from pathlib import Path
from single32 import connection,save,read,R
import sys

BASE='https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/'


def run(work,lean,out):
    calls={}
    for line in (R.parent/'calls45.txt').read_text().splitlines():
        key,span,body=line.split(' ',2)
        assert int(key) not in calls
        calls[int(key)]=(*map(int,span.split('-')),body)
    db=connection(work)
    labels=defaultdict(set)
    selected=set()
    for r in read('routes45'):
        t=int(r['target'])
        selected.add((int(r['caller']),t))
        labels[t].add(r['id'])
    assert len(labels)==23 and len(selected)==24
    sql="""select t.id,t.name,k.id,k.name,k.aux_rule,k.file,k.start_line,k.end_line,k.thm_mask
      from e join k on e.src_id=k.id join k t on e.dst_id=t.id
      where e.via='value' and e.dst_id in ("""+','.join(map(str,labels))+""")
        and k.thm_mask>0 order by 1,3"""
    rows=[]
    seen=set()
    counts=Counter()
    for i,name,j,caller,rule,file,a,b,mask in db.execute(sql).fetchall():
        assert mask==31 and (j,i) not in seen
        seen.add((j,i))
        counts[rule]+=1
        if rule=='self':
            lo,hi,body=calls[j]
            assert a<=lo<=hi<=b,(j,a,b,lo,hi)
        else:
            assert i==137548
            lo,hi=a,b
            body='Generated record projection' if rule=='nested' else 'Recursor or matcher'
        data=(lean/file).read_bytes().split(b'\n')
        assert hi<=len(data)
        part=b'\n'.join(data[lo-1:hi])
        assert part.strip()
        rows.append([' '.join(sorted(labels[i])),i,name,j,caller,rule,int((j,i) in selected),
                    BASE+file+f'#L{lo}-L{hi}',sha256(part).hexdigest(),body])
    assert counts=={'self':78,'nested':46,'prefix':3}
    assert selected<=seen and set(calls)=={r[3] for r in rows if r[5]=='self'}
    assert len(calls)==40 and len({j for j,i in seen})==89
    known={(int(r['meeting']),int(r['dependency'])) for k in ['edges42','anchors44'] for r in read(k)}
    absent={(int(r['meeting']),int(r[k])) for r in read('outside42') for k in ['input1','input2']}-known
    assert len(absent)==2118 and not (seen & (known|absent))
    save(out,'fan45','spans target target_name caller caller_name kind selected reading span_sha256 observation',rows)
    print('127 value edges at 89 callers, 40 source declarations, 46 projections, 3 other generated callers')


if __name__=='__main__':
    run(*map(Path,sys.argv[1:4]))
