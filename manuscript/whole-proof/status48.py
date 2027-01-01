"""Reconcile source comparisons, previous credit and remaining role gaps at distinct scopes."""
from collections import Counter
import csv
from pathlib import Path
import sys
from pins48 import TABLES,HERE,PAIRS
from roles41 import read as read_file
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
    assert len(entries)==11 and Counter(r['assessment'] for r in entries)=={'W':7,'C':2,'U':1,'T':1}
    assert len({(r['id'],r['application']) for r in entries})==len(entries)
    assert len({r['step'].split('#')[0] for r in entries})==6
    order=sorted(entries,key=lambda r:r['id'])
    save(out,'crosswalk48',' '.join(order[0]),[list(r.values()) for r in order])
    reg=read('register44')
    assert len(reg)==297
    op={r['id']:r for r in reg if r['population'] in ('operation','junction')}
    scope={k:v['title'] for k,v in op.items()}
    scope['1361233']='Local product valuation comparison'
    scope['203032']='Divisibility by cancellation in a shifted minor'
    scope['F07']='Reading the exponent on roots of unity'
    scope['F17']='Cancellation of an injective coefficient map'
    scope['T07']='Proving laws by projection for the reciprocity map'
    assert set(PAIRS)=={r['id'] for r in entries}
    save(out,'changes48','source id scope grade application',[
        [r['ref'],r['id'],scope[r['id']],r['assessment'],r['application']]
        for r in entries])
    loc=read('local47')
    for r in loc:
        k=r['body']
        vals=[a for a in entries if a['id']==k]
        r['first_47'],r['second_47']=r['first_gap'],r['second_gap']
        r['new_reviews_48']=' '.join(a['ref'] for a in vals)
        for a in vals:
            assert r['target']==a['target']
            r['grades']=(r['grades']+' '+a['assessment']).strip()
            r['urls']=(r['urls']+' '+a['application']).strip()
        full=[u for g,u in zip(r['grades'].split(),r['urls'].split(),strict=True) if g=='W']
        assert len(full)==len(set(full))
        r.update(uncapped=len(full),counted=min(len(full),2),first_gap=int(not full),second_gap=int(len(full)<2))
    totals=[sum(int(r[col]) for r in loc) for col in ('first_gap','second_gap','strict_first_gap','strict_second_gap')]
    assert totals==[18,22,33,34] and len(loc)==35 and sum(r['uncapped'] for r in loc)==32
    assert [r['body'] for r in loc if int(r['first_47'])!=r['first_gap']]==['203032']
    assert [r['body'] for r in loc if int(r['second_47'])!=r['second_gap']]==['1361233']
    save(out,'local48',' '.join(loc[0]),[list(r.values()) for r in loc])
    pairs=[r for name in ('pairs38','extra-pairs41','pairs43','pairs45') for r in read(name)]
    assert len(pairs)==57 and all(r['independent']!='yes' for r in pairs)
    vals=next(r for r in loc if r['body']=='1361233')
    old,new=[v for g,v in zip(vals['grades'].split(),vals['urls'].split(),strict=True) if g=='W']
    assert '183011' in old and '195240' in new
    buyers=[r['application'] for r in entries if r['id']=='F17']
    assert len(buyers)==2
    newer=[
        ['local','1361233',old,new,'Different graph and abelian variety settings use the valuation of an integer product. Both use equality. Separate author lists do not verify independence.', 'unverified'],
        ['four-file reading','F17',*buyers,'Two applications call the same Mathlib implication with a shared file-header author.','no']]
    newer.append(['four-file reading','T07',*[r['application'] for r in entries if r['id']=='T07'],
                  'Two clients share the same pairing lemma.','no'])
    save(out,'pairs48','population id left right relation independent',newer)
    gaps=read('gaps47')
    gaps=[r for r in gaps if r['scope']!='hold equality case']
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
    confirm('local','method',read('local47'))
    confirm('direct meetings','selected subset',read('meetings40'))
    confirm('new target spans','local operation',read('pilot45'))
    s=next(q for q in gaps if q['population']=='local' and q['scope']=='method')
    # Remove specified witnesses and recount from their uncapped application lists.
    def withheld(label,ids):
        vals=[]
        for r in loc:
            w=[u for g,u in zip(r['grades'].split(),r['urls'].split(),strict=True) if g=='W']
            vals.append(sum(not any('/sources/'+i+'/' in u for i in ids) for u in w))
        return dict(s,scope=label,need_first=vals.count(0),one=vals.count(1),
                    two_or_more=sum(x>=2 for x in vals),need_second=sum(x<2 for x in vals))
    cut=gaps.index(s)+1
    gaps[cut:cut]=[withheld('hold repeated coefficient',['199789']),
                   withheld('hold both valuation equalities',['183011','195240']),
                   withheld('hold all three specializations',['183011','195240','199789'])]
    s.update(need_first='18',one='4',two_or_more='13',need_second='22')
    confirm('local','method',loc)
    pilot=read('alignment48')
    addressed={r['id'] for r in entries if r['id'] in ('F07','F17','T07')}
    assert len(pilot)==147 and sum(x['path_mask']=='31' for x in pilot)==110
    assert addressed=={'F07','F17','T07'}
    for r in pilot:
        if r['key'] in addressed:
            assert not r['prior_target_contains']
            assert all(e['target']==r['url'] for e in entries if e['id']==r['key'])
    seeds=[r for r in pilot if r['body'] and not (r['blind44_overlap'] or r['prior_target_contains'])]
    assert len(seeds)==25 and addressed<={r['key'] for r in seeds}
    notes={r['key']:r for r in read_file(HERE/'blind48.csv')}
    seedrows=[]
    for r in seeds:
        k=r['key']
        uses=[a for a in entries if a['id']==k and a['assessment']=='W']
        seedrows.append([k,r['url'],r['body'],r['kind'],notes[k]['operation'],notes[k]['consumer'],
                         len(uses),int(not uses),int(len(uses)<2),len({a['step'] for a in uses}),
                         ' '.join(a['ref'] for a in uses)])
    save(out,'focus48','key target body kind operation consumer count first_gap second_gap shared_proof_adjusted references',seedrows)
    gaps.append(dict(s,population='four-file reading',scope='25 comparison candidates',
                     denominator=25,need_first=22,one=1,two_or_more=2,need_second=23))
    gaps.append(dict(s,population='four-file reading',scope='collapse common proof',
                     denominator=25,need_first=22,one=3,two_or_more=0,need_second=25))
    assert sum(r[7] for r in seedrows)==22 and sum(r[8] for r in seedrows)==23
    save(out,'gaps48',' '.join(gaps[0]),[list(q.values()) for q in gaps])
    todo=read('pending48')
    assert sum(int(r['open_pairs']) for r in todo)==2149
    assert sum(int(r['equal']) for r in todo)==1971
    assert len(todo)==499 and sum(len(r['missing_inputs'].split()) for r in todo)==1542
    print('11 comparisons on 8 labels, one new first and one new second in the 35')
    print('Pair checks without independent verification',len(pairs)+1,'and two shared proofs on four clients')
    print('Need first',*[i for i,r in op.items() if r['population']=='operation' and r['first_gap']=='1'])


if __name__=='__main__':
    if not __debug__:
        raise ValueError('Enable assertions')
    run(Path(sys.argv[1]))
