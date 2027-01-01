"""Compare the frozen second reading against Review 30 and replay the signed decisions."""
import csv
from collections import Counter
from hashlib import sha256
from pathlib import Path
import sys

import reader30
import second31

HERE = Path(__file__).resolve().parent
KEY = ['c','left_id','right_id']
VAL = ['relation','recipient','common_recipient']
KEEP = {(1359889,1334900,1334904), (1359889,1334900,1359584), (1361170,1361143,1361148)}


def read(file):
    with (HERE/'receipts'/file).open(newline='') as handle:
        return list(csv.DictReader(handle))


def save(path, entries):
    with path.open('w',newline='') as handle:
        writer=csv.DictWriter(handle,fieldnames=list(entries[0]),lineterminator='\n')
        writer.writeheader()
        writer.writerows(entries)


def key(row):
    return tuple(int(row[name]) for name in KEY)


def values(row):
    return tuple(row[name] for name in VAL)


def run(out):
    for name,digest in [('second31.py','44814b6090e58dc535d6d12bd0ca63671f822e8aa2dfbd10ea6dd128933cbb35'),
                        ('receipts/second31.csv','fc80bdc06f2233642150c326f741cecd501c414b653ab3c9ac53862c6b8d6636')]:
        assert sha256((HERE/name).read_bytes()).hexdigest()==digest
    out.mkdir(exist_ok=True,parents=True)
    pairs=read('paths30-readings.csv')
    frozen=read('second31.csv')
    assert [(*key(r), *values(r)) for r in frozen]==list(second31.readings())
    second={key(r): values(r) for r in frozen}
    assert len(second)==len(frozen)==1894
    assert len(pairs)==len(set(map(key,pairs)))==3732
    assert set(second)=={key(r) for r in pairs if key(r)[0] in second31.SITE_IDS}
    assert set(reader30.groups).isdisjoint(second31.SITE_IDS)
    assert {key(r)[0] for r in pairs}==set(reader30.groups)|set(second31.SITE_IDS)
    disputes=[]
    nested=[]
    for r in pairs:
        k=key(r)
        if k not in second:
            continue
        a,b=values(r),second[k]
        if a==b:
            continue
        take='first' if k in KEEP else 'second'
        record=dict(zip(KEY,k))
        for label,val in [('first',a),('second',b)]:
            record.update({label+'_'+f:v for f,v in zip(VAL,val)})
        record['chosen']=take
        disputes.append(record)
        if int(r['hops']):
            nested.append(k)
        if take=='second':
            r.update(zip(VAL,b))
    assert len(disputes)==17 and sum(r['chosen']=='first' for r in disputes)==3
    assert Counter(r['c'] for r in disputes)=={1334900:1,1359615:6,1359669:1,1359889:3,1361170:6}
    assert nested==[(1361170,1275794,1276227)]
    prev=read('disputes30.csv')
    assert len(prev)==36 and sum(r['first_relation']!=r['second_relation'] for r in prev)==35
    def totals(group):
        counts=Counter(r['relation'] for r in group)
        return tuple(counts[x] for x in ['context','feeds','joint','separate'])
    assert totals(pairs)==(979,190,350,2213)
    assert totals([r for r in pairs if int(r['hops'])])==(227,7,25,170)
    assert sum(bool(r['common_recipient']) for r in pairs if r['relation']=='feeds')==34
    assert totals([r for r in pairs if key(r) in second])==(571,125,143,1055)
    print('Pairs, new disputes, changed, cumulative disputes',len(pairs),len(disputes),len(disputes)-len(KEEP),len(disputes)+len(prev))
    save(out/'disputes31.csv',disputes)
    save(out/'decisions31.csv',pairs)
    owners={r['c']:r['records'].split() for r in read('paths30-consumers.csv')}
    assert len(owners)==171
    changed={tuple(r[f] for f in KEY) for r in disputes if r['chosen']=='second'}
    assert len(changed)==14
    scopes=[]
    for label in 'G31 G08 G13 G14 G17 J09 J12 J14 J16 J18 J20 union'.split():
        cells=[r for r in pairs if label=='union' or label in owners[r['c']]]
        counts=totals(cells)
        scopes.append(dict(scope=label,pairs=len(cells),nested=sum(int(r['hops'])>0 for r in cells),
                           second_this_review=sum(key(r) in second for r in cells),
                           changed_this_review=sum(key(r) in changed for r in cells),
                           context=counts[0],feeds=counts[1],joint=counts[2],separate=counts[3]))
    assert [r['pairs'] for r in scopes]==[1246,550,1477,375,1,5,1,117,70,0,2,3732]
    assert [r['changed_this_review'] for r in scopes]==[0,0,5,9,0,0,0,8,0,0,0,14]
    save(out/'scopes31.csv',scopes)


if __name__=='__main__':
    if not __debug__:
        raise ValueError('Enable assertions')
    run(Path(sys.argv[1]))
