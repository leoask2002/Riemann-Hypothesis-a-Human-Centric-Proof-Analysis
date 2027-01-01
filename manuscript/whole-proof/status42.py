"""Carry the 64 candidate bodies forward without conflating them with the main registers."""
import csv,sys
from collections import Counter,defaultdict
from pathlib import Path
from single32 import R, read, save
from pins42 import TABLES


def run(out):
    out.mkdir(exist_ok=True,parents=True)
    items={r['body']:r for r in read('extra41')}
    untreated={k for k,v in items.items() if not v['references']}
    assert len(items)==64
    new=defaultdict(list)
    allrows=[]
    for t in TABLES:
        with (R.parent/(t+'-uses.csv')).open(newline='') as stream:
            for lineno,r in enumerate(csv.DictReader(stream),2):
                k=r['id']
                ref=f'{t}-uses.csv#L{lineno}'
                assert r['independent']=='unverified' and r['assessment'] in ('C','W')
                if k in items:
                    row=items[k]
                    assert all(row[col]==r[col] for col in ('target','consumer'))
                    scope='additional'
                    new[k].append((ref,r))
                else:
                    scope={'G17':'tower descent','G31':'extremal model'}[k]
                    assert r['assessment']=='C'
                allrows.append([ref,k,scope,r['assessment'],r['application']])
    print('additional evidence',Counter((a[2],a[3]) for a in allrows))
    assert len(allrows)==51 and len(new)==28
    save(out,'changes42','source id scope grade application',allrows)
    for k,ls in new.items():
        a=items[k]
        assert not a['references']
        a['references']=' '.join(p for p,r in ls)
        a['grades']=' '.join(r['assessment'] for p,r in ls)
        cnt=sum(r['assessment']=='W' for p,r in ls)
        assert len({r['application'] for p,r in ls})==len(ls)
        a.update(whole=cnt,first_gap=int(cnt==0),second_gap=int(cnt<2))
    assert sum(bool(r['references']) for r in items.values())==64
    assert Counter(int(r['whole']) for r in items.values())=={2:4,1:2,0:58}
    save(out,'extra42',' '.join(next(iter(items.values())).keys()),[list(r.values()) for r in items.values()])
    pairs=read('extra-pairs41')
    assert {k for k,v in items.items() if int(v['whole'])==2}=={r['body'] for r in pairs}
    assert untreated==set(new)
    cross=[]
    for k,a in items.items():
        refs=a['references'].split()
        assert len(refs)==len(a['grades'].split())==len(set(refs))
        for ref,g in zip(refs,a['grades'].split()):
            fname,line=ref.split('#L')
            with (R.parent/fname).open(newline='') as stream:
                x=list(csv.DictReader(stream))[int(line)-2]
            assert (x['id'],x['assessment'])==(k,g) and x['independent']=='unverified'
            assert (a['target'],a['consumer'])==(x['target'],x['consumer']), ref
            assert all(x.values()) and (not cross or list(cross[0])==['ref']+list(x))
            cross.append(dict(ref=ref,**x))
        assert a['grades'].split().count('W')==int(a['whole'])
    save(out,'crosswalk42',' '.join(cross[0]),[list(x.values()) for x in cross])
    seen=defaultdict(list)
    repeat=[]
    for r in cross:
        path,span=r['application'].split('#L')
        ln=list(map(int,span.split('-L')))
        a,b=ln[0],ln[-1]
        for c,d,t in seen[path]:
            if a>d or b<c:
                continue
            repeat.append([t['ref'],t['id'],r['ref'],r['id'],path,max(a,c),min(b,d),
                           'equal' if (a,b)==(c,d) else 'overlap'])
        seen[path].append((a,b,r))
    save(out,'reuse42','left left_id right right_id file start end relation',repeat)
    print('Comparisons, unique application spans, steps, files',len(cross),
          len(set(r['application'] for r in cross)),len(set(r['step'] for r in cross)),len(seen))
    print('Applications per body',Counter(Counter(x['id'] for x in cross).values()),
          'grades',Counter(x['assessment'] for x in cross),'reuse',Counter(t[-1] for t in repeat))
    assert len(cross)==105 and len({x['ref'] for x in cross})==105
    totals=[]
    def add(pop,rule,counts):
        a,b,c=(sum(k==j for k in counts) for j in (0,1,2))
        assert a+b+c==len(counts)
        totals.append([pop,rule,len(counts),a,b,c,a+b])
    main=read('status38')
    assert len(main)==297
    for pop in ['operation','junction','wider']:
        add(pop,'register',[int(r['whole_count_38']) for r in main if r['population']==pop])
    add('local','method',[int(r['counted']) for r in read('local38')])
    add('local','narrow',[2-int(r['strict_first_gap'])-int(r['strict_second_gap']) for r in read('local38')])
    for rule,orbit,lift in [('method',1,2),('hold_mixed',0,2),('hold_mixed_and_one_tensor',0,1),
                               ('hold_mixed_and_both_tensor',0,0)]:
        add('additional',rule,[{'1199762':lift,'1271979':orbit}.get(k,int(r['whole'])) for k,r in items.items()])
    add('additional','entire statement',[0]*len(items))
    meetings=read('meetings40')
    assert len(meetings)==12 and all(int(r['whole'])==0 for r in meetings)
    add('direct meetings','selected subset',[0]*len(meetings))
    assert [(r[3],r[6]) for r in totals]==[(31,50),(32,33),(84,183),(20,23),(33,34),
        (58,60),(59,60),(59,61),(60,61),(64,64),(12,12)]
    save(out,'gaps42','population scope denominator need_first one two_or_more need_second',totals)
    assert len(read('pairs38'))==46 and len(pairs)==4 and not any(
        k['independent']!='unverified' for k in read('pairs38')+pairs)
    for row in totals:
        print(*row)


if __name__=='__main__':
    if not __debug__:
        raise ValueError('Enable assertions')
    run(Path(sys.argv[1]))
