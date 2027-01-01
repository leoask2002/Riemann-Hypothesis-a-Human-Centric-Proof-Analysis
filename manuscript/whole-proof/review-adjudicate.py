"""Reconcile two source partitions with nested applications, wrappers and kernel references."""
from collections import Counter, defaultdict
import csv
import gzip
from hashlib import sha256
from pathlib import Path
import re
import sys
from paths import check, connection

ROOT=Path(__file__).resolve().parent
BASE=ROOT/'receipts'
FINAL=1268099
PREFIX='UpperTheory.LiteratureTheorems.'
PINS={'binders':'396d21cba220e52f4c60679f0d10b081a29e98e0904e32b824898a07424db8aa',
      'deadlet':'47ea1840c9a79d7adad4dbee8d26d98ff71cb10d75938672abd805b618ef623f'}


def read(name,folder=BASE):
    with (folder/(name+'.csv')).open(newline='') as f:
        return list(csv.DictReader(f))


def save(out,name,cols,rows):
    with (out/('review-'+name+'.csv')).open('w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(cols.split())
        w.writerows(rows)


def digest(lines,lo,hi):
    assert 1 <= lo <= hi < len(lines)
    return sha256('\n'.join(lines[lo:hi+1]).encode()).hexdigest()


def checked(lean,site):
    lines=['']+(lean/site['file']).read_text().splitlines()
    assert digest(lines,int(site['lo']),int(site['hi']))==site['sha256']
    return lines


def key(x):
    return tuple(int(x[k]) for k in ('c','left','right'))


def covol(lean,sites,pairs,out):
    outer=checked(lean,sites[FINAL])[812]
    slots={r['letter']:int(r['p']) for r in read('reading-inputs') if int(r['c'])==FINAL}
    inputs={int(r['p']):r for r in read('family-priority') if int(r['c'])==FINAL}
    order='FGHIJKLMNOPQRSUT'
    nested=re.findall(r'\(?(?:_root_\.)?([\w.]+)( O\)|\b)',outer.strip()[1:-1])
    # F is the head. J,K are bare proof constants. Each other argument is applied to O.
    assert [(inputs[slots[z]]['name'],'' if z in 'FJK' else ' O)') for z in order]==nested
    inner=inputs[slots['F']]
    f=['']+(lean/inner['file']).read_text().splitlines()
    assert f[17].split()[1:-1]==['h₁','h₂','hPL','hU','hBig','hFar','hZar','hRR','hS','hK','hN','hSep','hDeg','hP','hGD']
    assert f[22].strip().endswith('deep_slim_use h₁ h₂ hPL hU hBig hFar hZar hRR)')
    assert all(v in f[18] for v in ['hK','hN','hSep','hP'])
    assert 'hK' in f[19] and all(v in f[20] for v in ['hS','hF','hDeg'])
    assert 'hX hP hH hGD' in f[21]
    letters={p:z for z,p in slots.items()}
    detail=[]
    rows=[]
    for k,r in sorted(pairs.items()):
        c,i,j=k
        if c!=FINAL:
            continue
        a,b=letters[i],letters[j]
        if a not in order or b not in order:
            assert r['mode_a']==r['mode_b'] and r['identical_supports']=='1'
            continue
        # A step for each actual nested application, never a grouping by topic.
        direct=sum(t in 'FJK' for t in (a,b))
        mode=['join','feed','together'][direct]
        def agrees(which):
            return r['mode_'+which]==mode and (which=='a' or r['identical_supports']=='1')
        verdict={(True,False):'first',(False,True):'second',(False,False):'revise'}[agrees('a'),agrees('b')]
        if a=='F':
            how='bare proof passed to the head' if b in 'JK' else 'separate O application passed to the head'
            use,lo,hi='head',16,17
        else:
            how={0:'two separate O applications',1:'a bare proof and a separate O application',
                 2:'two bare proofs'}[direct]
            if {a,b}<=set('GHIJKLMN'):
                use,lo,hi='deep_slim_use',22,22
            elif {a,b}<=set('PQRU'):
                use,lo,hi='hX',18,18
            elif {a,b}<=set('OPS'):
                use,lo,hi='hH via hF',19,20
            else:
                use,lo,hi='topCovolG including nested evidence',21,22
        reason=f'{a},{b} are {how} at 812. '
        reason+=('The head takes fifteen proofs.' if a=='F' else f'Inside the recipient inspect {use} at {lo}–{hi}.')
        rows.append([*k,812,812,verdict,reason])
        detail.append([*k,a,b,mode,verdict,use,lo,hi,digest(f,lo,hi)])
    assert len(rows)==120
    assert Counter(x[6] for x in detail)=={'first':3,'second':83,'revise':34}
    assert Counter(x[7] for x in detail)=={'head':15,'deep_slim_use':28,'hX':6,'hH via hF':3,
                                          'topCovolG including nested evidence':68}
    save(out,'covolume','c left right left_slot right_slot mode verdict recipient_use lo hi recipient_sha256',detail)
    print('Covolume',Counter(x[7] for x in detail),Counter(x[6] for x in detail))
    return rows


def merge(lean,out):
    sites={int(r['c']):r for r in read('reading-sites')}
    lines={c:checked(lean,r) for c,r in sites.items()}
    pairs={key(r):r for r in read('reading-pairs')}
    old={key(r):r for r in read('reading-decisions')}
    named={k for k,r in pairs.items() if r['mode_a']!='context'}
    changed={k for k in named if pairs[k]['mode_a']!=pairs[k]['mode_b'] or pairs[k]['identical_supports']=='0'}
    assert (len(pairs),len(named),len(changed),len(old.keys()&changed))==(1680,1494,442,85)
    new=covol(lean,sites,pairs,out)
    for file in ['arithmetic','field','geometry']:
        for r in read(file+'-twenty',ROOT):
            new.append([*key(r),int(r['lo']),int(r['hi']),r['verdict'],r['reason']])
    assert len(new)==357 and {tuple(v[:3]) for v in new}==changed-old.keys()
    decisions={}
    for c,i,j,lo,hi,v,reason in new:
        assert int(sites[c]['lo'])<=lo<=hi<=int(sites[c]['hi'])
        assert v in {'first','second','both','revise','uncertain'} and reason.strip()
        decisions[c,i,j]=[v,lo,hi,digest(lines[c],lo,hi),reason]
    full=[]
    for k,r in sorted(pairs.items()):
        if k in old:
            stage,detail='19',[old[k]['flag'],'','','',old[k]['discussion']]
        elif k in decisions:
            stage,detail='20',decisions[k]
        else:
            stage,detail=('context' if k not in named else 'agreement'),['']*5
        full.append([*k,r['mode_a'],r['mode_b'],int(k in changed),stage,*detail])
    assert Counter(x[5] for x in new)=={'first':44,'second':160,'both':104,'revise':49}
    assert len({k[0] for k in decisions})==22
    assert Counter(x[6] for x in full)=={'19':105,'20':357,'context':186,'agreement':1032}
    print('New decisions',len(new),len({k[0] for k in decisions}),Counter(x[5] for x in new))
    print('All',Counter(x[6] for x in full))
    save(out,'disposition','c left right mode_a mode_b differs review decision lo hi span_sha256 reason',full)
    return sites


def evidence(inputs,shore,lean,out,sites):
    db=connection(inputs)
    db.read_csv(str(BASE/'reading-implicit.csv'),header=True).create_view('ix')
    # Enumerate even the two-hop alternatives excluded by the first-theorem convention.
    paths=db.sql("""with a as (select c,supplier,hops,dst_id as m from ix join e on src_id=c where via='value'),
              b as (select c,supplier,hops,m,via from a join e on m=src_id and supplier=dst_id
                    union all select c,supplier,hops,m,'direct' from a where m=supplier)
        select b.*,kind,aux_rule,name,thm_mask from b join k on m=id order by c,supplier,m,via""").fetchall()
    counts=Counter()
    detail=[]
    for c,p,h,m,v,kind,rule,n,mask in paths:
        keep=v=='direct' or (v=='value' and kind=='theorem' and rule!='self')
        if keep:
            assert h==(1 if v=='direct' else 2)
            counts[c,p]+=1
        detail.append([c,p,h,m,v,kind,rule,n,mask,int(keep)])
    assert len(counts)==20 and len({p for c,p in counts})==12
    assert Counter((x[-1],x[4]) for x in detail)=={(1,'direct'):11,(1,'value'):13,(0,'type'):70,(0,'value'):55}
    assert len({x[3] for x in detail if x[-1] and x[4]=='value'})==7
    assert Counter(counts.values())=={1:16,2:4}
    print('Implicit paths',len(detail),sum(counts.values()),Counter(counts.values()))
    save(out,'implicit','c supplier reported_hops first_id last_edge kind ownership name mask counted',detail)
    path=sites[FINAL]['file']
    txt=checked(lean,sites[FINAL])
    removable={}
    for label,expected in PINS.items():
        p=shore/'data'/('removable-hypotheses-'+label+'.tsv.gz')
        check(p,expected)
        with gzip.open(p,'rt',newline='') as f:
            removable[label]={r['name']:r['removable'] for r in csv.DictReader(f,delimiter='\t')}
    db.execute("create temp table chapter as select id,name,start_line lo,end_line hi from k where file=? and kind='theorem' and (start_line>=219 or name like 'UpperTheory.LiteratureTheorems.OpenLiteratureStatements.%')",[path])
    loc={i:(name,lo,hi) for i,name,lo,hi in db.sql('from chapter order by lo,id').fetchall()}
    assert len(loc)==198
    refs=defaultdict(set)
    for i,j in db.sql("select src_id,dst_id from e where via='value' and src_id in (select id from chapter) and dst_id in (select id from chapter)").fetchall():
        refs[i].add(j)
    carriers={}
    fields={972442:'localLanglandsExists',973422:'galoisRepOfPolarizedPairLit',1018905:'caraianiLocalGlobalDual'}
    for i in sorted(loc):
        if i in fields:
            assert loc[i][0]==PREFIX+'OpenLiteratureStatements.'+fields[i]
            carriers[i]={i}
        else:
            assert all(j<i for j in refs[i])
            carriers[i]=set().union(*(carriers[j] for j in refs[i]))
    targets={int(x['p']) for x in read('family-priority') if int(x['c'])==FINAL}
    seen=set()
    queue=[FINAL]
    while queue:
        i=queue.pop()
        if i not in seen:
            seen.add(i)
            queue.extend(refs[i])
    data=[]
    for i,(n,lo,hi) in loc.items():
        if i in fields:
            continue
        assert '(O :' in txt[lo] and 'OpenLiteratureStatements' in txt[lo],(i,lo)
        choices=[removable[k].get(n,'') for k in PINS]
        data.append([i,n,lo,hi,digest(txt,lo,hi),int(i in seen),int(i in targets),
                     ' '.join(map(str,sorted(refs[i]))),' '.join(fields[f] for f in sorted(carriers[i])),
                     *choices])
    assert len(data)==195 and len(seen-set(fields))==195
    assert sum(map(len,refs.values()))==315
    assert all(x[9]==x[10] and x[9] in ('','0:O') for x in data)
    assert Counter((bool(x[8]),bool(x[9])) for x in data)=={(False,True):182,(True,True):2,(True,False):11}
    assert {x[2] for x in data if x[8] and x[9]}=={421,423}
    assert len(targets.intersection(loc))==17
    assert {x[0] for x in data if x[6] and not x[9]}=={1016303,1045955}
    print('Wrappers',Counter((bool(x[8]),*x[9:]) for x in data))
    print('At final call',[(x[0],x[8],x[9]) for x in data if x[6]])
    print('Reached',len(seen-set(fields)), 'marked',sum(bool(x[9]) and x[5] for x in data))
    save(out,'wrappers','id name lo hi hash in_call_tree direct local_body_references reachable_fields binders deadlet',data)


if __name__=='__main__':
    if not __debug__:
        raise ValueError('Enable assertions')
    lean,inputs,shore,out=map(Path,sys.argv[1:])
    out.mkdir(exist_ok=True,parents=True)
    evidence(inputs,shore,lean,out,merge(lean,out))
