"""Keep readings of the additional 64 bodies separate from the frozen label populations."""
from pathlib import Path
from collections import Counter,defaultdict
import csv,sys
from single32 import read,save,R


def run(out):
    inv={r['kernel']:r for r in read('inventory38') if r['role'] in ('argument','assembly')}
    assert len(inv)==64 and set(inv).isdisjoint(r['body'] for r in read('local37'))
    by=defaultdict(list)
    for t in ('first38','middle38','late38'):
        path=t+'-uses.csv'
        with (R.parent/path).open(newline='') as f:
            for i,a in enumerate(csv.DictReader(f),2):
                k=a['id']
                assert k in inv and (inv[k]['target'],inv[k]['consumer'])==(a['target'],a['consumer'])
                assert a['independent']=='unverified'
                by[k].append([path+'#L'+str(i),a])
    summary=[]
    for k,r in inv.items():
        whole=[a['application'] for p,a in by[k] if a['assessment']=='W']
        assert len(set(whole))==len(whole)
        summary.append([k,r['role'],r['name'],r['target'],r['consumer'],' '.join(p for p,a in by[k]),
            ' '.join(a['assessment'] for p,a in by[k]),len(whole),int(not whole),int(len(whole)<2),'unverified'])
    print('additional methods',Counter(r[7] for r in summary),'assessed',len([r for r in summary if r[5]]))
    assert sum(r[8] for r in summary)==sum(r[9] for r in summary)==62
    save(out,'extra38','body role name target consumer references grades whole first_gap second_gap independence',summary)
    pairs=[]
    for k,why in [('1271036','Distinct implementations. Check the cited finite linear group literature and possible common sources.'),
                ('1273298','Same author and same simultaneous avoidance lemma in two root-system applications.')]:
        a,b=[a for _,a in by[k] if a['assessment']=='W']
        pairs.append([k,a['application'],b['application'],why,'unverified'])
    save(out,'extra-pairs38','body left right relation independent',pairs)


if __name__=='__main__':
    if not __debug__:
        raise ValueError('Enable assertions')
    run(Path(sys.argv[1]))
