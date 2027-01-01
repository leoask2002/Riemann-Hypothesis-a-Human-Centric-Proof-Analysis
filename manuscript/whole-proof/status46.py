"""Reconcile source comparisons, previous credit and remaining role gaps at distinct scopes."""
from collections import Counter
import csv
from pathlib import Path
import sys
from pins46 import TABLES,HERE,anchors
from single32 import read,save


def run(out):
    out.mkdir(exist_ok=True,parents=True)
    entries=[]
    for table in TABLES:
        name=table+'-uses.csv'
        with (HERE/name).open(newline='') as f:
            for line,r in enumerate(csv.DictReader(f),2):
                assert all(r.values()) and r['independent']=='unverified'
                entries.append(dict(ref=f'{name}#L{line}',**r))
    assert len(entries)==24 and Counter(r['assessment'] for r in entries)=={'C':17,'U':7}
    assert len({(r['id'],r['application']) for r in entries})==len(entries)
    assert len({r['step'].split('#')[0] for r in entries})==19
    order=sorted(entries,key=lambda r:r['id'])
    save(out,'crosswalk46',' '.join(order[0]),[list(r.values()) for r in order])
    reg=read('register44')
    assert len(reg)==297
    op={r['id']:r for r in reg if r['population'] in ('operation','junction')}
    save(out,'changes46','source id scope grade application',[
        [r['ref'],r['id'],op[r['id']]['title'],r['assessment'],r['application']]
        for r in entries])
    pri=[]
    routes={r['id']:r for r in read('connections') if r['test']=='value'}
    for i,left,right,meet in anchors():
        obs=[r for r in entries if r['id']==i]
        status=op[i]
        n=sum(r['assessment']=='C' for r in obs)
        assert n and int(status['count'])==(2 if i=='G17' else 0)
        assert all(r['target']==left and (i=='J18' or r['consumer']==meet) for r in obs)
        w=routes[i]
        pri.append([i,status['title'],left,right,meet,obs[0]['consumer'],w['relation'],
                    w['left_hops'],w['right_hops'],status['count'],n,len(obs)-n,
                    ' '.join(r['ref'] for r in obs),1,1])
    save(out,'priority46','id scope left right meeting consumer relation left_hops right_hops whole_method new_constituents withheld references reconstruction_gap independent_gap',pri)
    assert len(pri)==11
    pairs=[r for name in ('pairs38','extra-pairs41','pairs43','pairs45') for r in read(name)]
    assert len(pairs)==57 and all(r['independent']!='yes' for r in pairs)
    gaps=read('gaps45')
    def confirm(label,rule,rows):
        s=next(q for q in gaps if q['population']==label and q['scope']==rule)
        n,f,g=len(rows),sum(int(r['first_gap']) for r in rows),sum(int(r['second_gap']) for r in rows)
        assert list(s.values())[2:]==list(map(str,[n,f,g-f,n-g,g]))
    for pop in ('operation','junction','wider'):
        rows=[r for r in reg if r['population']==pop]
        assert all((int(r['count'])<1)==int(r['first_gap']) and
                   (int(r['count'])<2)==int(r['second_gap']) for r in rows)
        confirm(pop,'method',rows)
    confirm('additional','method',read('extra44'))
    confirm('local','method',read('local38'))
    confirm('direct meetings','selected subset',read('meetings40'))
    confirm('new target spans','local operation',read('pilot45'))
    save(out,'gaps46',' '.join(gaps[0]),[list(q.values()) for q in gaps])
    todo=read('pending46')
    assert sum(int(r['open_pairs']) for r in todo)==4949
    assert sum(int(r['equal']) for r in todo)==4386
    assert len(todo)==585 and sum(len(r['missing_inputs'].split()) for r in todo)==2022
    print('24 comparisons in 19 files on 11 labels, no new whole-use credit')
    print('Pair checks without independent verification',len(pairs))
    print('Need first',*[i for i,r in op.items() if r['population']=='operation' and r['first_gap']=='1'])


if __name__=='__main__':
    if not __debug__:
        raise ValueError('Enable assertions')
    run(Path(sys.argv[1]))
