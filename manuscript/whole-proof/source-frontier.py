"""Use D55 on distinct-source reading plans. No change to the historical grades."""
import csv,sys
from collections import defaultdict,Counter
from pathlib import Path

HERE=Path(__file__).resolve().parent
def read(path):
    with path.open() as stream:return list(csv.DictReader(stream))
def write(path,rows):
    with path.open('w') as stream:
        w=csv.DictWriter(stream,fieldnames=rows[0],lineterminator='\n')
        w.writeheader()
        w.writerows(rows)

def inputs():
    sites=defaultdict(list)
    for item in read(HERE/'receipts/wider-addresses.csv'):
        sites[item['id']].append((item['url'],item['chosen_grade']))
    assert len(sites)==197 and all(len(v)==2 for v in sites.values())
    for r in read(HERE/'additional-uses.csv'):
        if r['id'] in sites:
            sites[r['id']].append((r['application'],r['assessment']))
    assert {i for i,v in sites.items() if len(v)>2}=={'V08','V09'}
    assert len({a for choices in sites.values() for a,g in choices})==310
    return sites

def schedule(sites):
    # Among next IDs, minimize the number of URLs that straddle the cut.
    rest=Counter(a for v in sites.values() for a,g in v)
    live=set()
    pending=set(sites)
    order=[]
    while pending:
        def after(i):
            return live.symmetric_difference({a for a,g in sites[i] if a in live and rest[a]==1 or a not in live and rest[a]>1})
        i=min(pending,key=lambda j:(len(after(j)),-sum(a in live for a,g in sites[j]),j))
        live=after(i)
        order.append(i)
        pending.remove(i)
        rest.subtract(a for a,g in sites[i])
    return order

def dominates(u,v):
    return u!=v and all(a>=b for a,b in zip(u,v))

def solve(sites,order,cap=None):
    # A state records the selected URLs still available to later rows in the
    # input register (hence forbidden to the plan) and three benefit counts.
    # Keep path count, least slot string and intersection/union of deferred IDs.
    last={a:j for j,i in enumerate(order) for a,g in sites[i]}
    states={(frozenset(),(0,0,0)):(1,'',0,0)}
    peak=0
    discarded=0
    for j,i in enumerate(order):
        nextset=defaultdict(dict)
        for (used,(rows,graded,whole)),(num,plan,certain,possible) in states.items():
            for slot,(a,g) in enumerate([('', '')]+sites[i]):
                if a in used:continue
                key=frozenset(s for s in used|{a} if s and last[s]>j)
                value=(rows+bool(a),graded+bool(g),whole+(g=='W'))
                mark=0 if a else 1<<j
                path=plan+str(slot)
                f=nextset[key]
                if value in f:
                    n,t,c,p=f[value]
                    f[value]=(n+num,min(t,path),c&(certain|mark),p|possible|mark)
                else:
                    f[value]=(num,path,certain|mark,possible|mark)
        kept={(u,b):rec for u,f in nextset.items() for b,rec in f.items()
              if not any(dominates(other,b) for other in f)}
        peak=max(peak,len(kept))
        if cap and len(kept)>cap:
            discarded+=len(kept)-cap
            top=sorted(kept,key=lambda k:(tuple(-x for x in k[1]),kept[k][1]))
            kept={k:kept[k] for k in top[:cap]}
        states=kept
    assert all(not u for u,v in states)
    for (u,v),(num,plan,certain,possible) in states.items():
        choices=[sites[k][int(t)-1] for k,t in zip(order,plan) if t!='0']
        assert len(choices)==len({a for a,g in choices})
        assert (len(choices),sum(bool(g) for a,g in choices),sum(g=='W' for a,g in choices))==v
        bits=sum(1<<l for l,t in enumerate(plan) if t=='0')
        assert certain&bits==certain and possible&bits==bits
    return {v:rec for (u,v),rec in states.items()},peak,discarded

def run(out):
    if not __debug__:raise ValueError('Enable assertions')
    s=inputs()
    order=schedule(s)
    exact,size,_=solve(s,order)
    # The reverse order uses a different sequence of live sets.
    reverse=solve(s,order[::-1])[0]
    assert {v:h[0] for v,h in exact.items()}=={v:h[0] for v,h in reverse.items()}
    assert {v for v in exact if v[0]==197}=={(197,166,83),(197,165,84)}
    def names(bits,seq):
        return ' '.join(sorted(i for j,i in enumerate(seq) if bits>>j&1))
    table=[]
    for v,(num,w,c,p) in sorted(exact.items(),reverse=True):
        assert names(c,order)==names(reverse[v][2],order[::-1])
        assert names(p,order)==names(reverse[v][3],order[::-1])
        table.append(dict(assigned=v[0],graded=v[1],whole=v[2],plans=num,
                          always_deferred=names(c,order),sometimes_including_always=names(p,order),witness=w))
    write(out/'source-frontier.csv',table)
    write(out/'source-plan.csv',[dict(step=j+1,id=i,**{'slot'+str(k+1):v[0] for k,v in
        enumerate(s[i]+[('','')]*(3-len(s[i])))}) for j,i in enumerate(order)])
    beam=[]
    for how,seq in [('forward',order),('backward',order[::-1])]:
        for cap in [1,2,4,8,16,32,64,128,None]:
            trial,peak,lost=solve(s,seq,cap)
            best=max(trial)
            beam.append(dict(order=how,cap=cap or 'all',pruned=lost,largest_before_cap=peak,
                             assigned=best[0],graded=best[1],whole=best[2],
                             exact_points_kept=len(set(exact)&set(trial)),
                             best_plan=trial[best][1]))
    write(out/'source-beam.csv',beam)
    assert len(exact)==14 and len(exact[197,166,83][1])==197
    assert all(names(c,order)=='S05' for v,(n,w,c,p) in exact.items() if v[0]==196)
    # Re-run after independently inspecting one or both additional addresses.
    new=read(HERE/'wider-sixteen-uses.csv')
    assert [r['id'] for r in new]==['S05','S06']
    trials=[]
    for mask in range(4):
        options={k:list(v) for k,v in s.items()}
        for j,r in enumerate(new):
            if mask>>j&1:
                assert r['application'] not in {a for v in options.values() for a,_ in v}
                options[r['id']].append((r['application'],r['assessment']))
        answers=solve(options,order)[0]
        for (assigned,graded,whole),(count,witness,c,p) in sorted(answers.items(),reverse=True):
            if assigned==197:
                trials.append(dict(extra_S05=mask&1,extra_S06=mask>>1,assigned=assigned,graded=graded,
                   whole=whole,plans=count,witness=witness))
    assert [(r['graded'],r['whole']) for r in trials]==[(166,83),(165,84),(172,87),(171,88),
        (168,83),(167,84),(174,87),(173,88)]
    write(out/'source-additions.csv',trials)
    print(len(exact),size,max(exact))
if __name__=='__main__':run(Path(sys.argv[1]))
