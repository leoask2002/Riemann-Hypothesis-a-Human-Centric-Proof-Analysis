"""Count uses at local method and literal scopes. Keep the three historical registers unchanged."""
from collections import Counter
from pathlib import Path
from tempfile import TemporaryDirectory
import runpy,sys

HERE=Path(__file__).resolve().parent
R=HERE/'receipts'
old=runpy.run_path(str(HERE/'status32.py'))
read,save,uses=(old[k] for k in ('read','save','uses'))


def run(out):
    out.mkdir(exist_ok=True,parents=True)
    with TemporaryDirectory() as tmp:
        old['run'](Path(tmp))
        for key in ('local32','status32','optima32'):
            name=key+'.csv'
            assert (Path(tmp)/name).read_bytes()==(R/name).read_bytes()
    source=read(R/'local32.csv')
    summary=read(R/'reach33.csv')
    sites={r['body']:r for r in summary if r['scope']!='relay'}
    assert set(sites)=={r['body'] for r in source} and len(sites)==35
    evidence={k:[] for k in sites}
    earlier=uses('body32')+[dict(row,id='203032') for row in uses('applications32')[3:5]]
    current=uses('places33')+uses('character33')
    assert Counter(r['assessment'] for r in current)=={'W':8,'C':12,'U':1}
    for r in earlier+current:
        assert r['independent']=='unverified'
        evidence[r['id']].append(r)
    rows=[]
    for s in source:
        k=s['body']
        entries=evidence[k]
        assert all(r['target']==s['target'] for r in entries)
        full=[r for r in entries if r['assessment']=='W']
        assert len(full)==len({r['application'] for r in full})<=2
        # Count both prime-interval applications. In the CM pair keep the explicit quadratic base.
        narrow=[r for r in full if k=='1359909' or (k=='1361219' and 'sagemath/sage' in r['step'])]
        rows.append(dict(body=k,classification=sites[k]['scope'],direct_uses=sites[k]['read'],
                         target=s['target'],grades=' '.join(r['assessment'] for r in entries),
                         urls=' '.join(r['application'] for r in entries),first_32=s['first_gap'],second_32=s['second_gap'],
                         first_gap=int(not full),second_gap=int(len(full)<2),
                         strict_first_gap=int(not narrow),strict_second_gap=int(len(narrow)<2),
                         independent='unverified'))
    assert sum(int(r['direct_uses']) for r in rows)==245
    for col,a,b in [('',29,31),('strict_',33,34)]:
        totals=[sum(r[col+q+'_gap'] for r in rows) for q in ('first','second')]
        assert totals==[a,b]
        print(col or 'method',totals)
    best=Counter(next((g for g in 'WCTU' if g in r['grades']),'unread') for r in rows)
    print('Local best',best)
    assert len(rows)==35 and best['W']==6
    save(out/'local33.csv',rows)


if __name__=='__main__':
    if not __debug__:
        raise ValueError('Enable assertions')
    run(Path(sys.argv[1]))
