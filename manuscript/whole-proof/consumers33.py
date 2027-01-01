"""Direct value callers, as distinct from the selected paths or the use of a particular projection."""
from collections import Counter
from pathlib import Path
from hashlib import sha256
import csv,re,sys
from functools import lru_cache
from urllib.parse import quote
from paths import check,connection

R=Path(__file__).resolve().parent/'receipts'
BASE='https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/'


def read(k):
    with (R/(k+'.csv')).open(newline='') as f:
        return list(csv.DictReader(f))


def write(out,k,fields,rows):
    with (out/(k+'.csv')).open('w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(fields.split())
        w.writerows(rows)


def keys(rs):
    return {(int(r['body']),int(r['consumer'])) for r in rs}


def spans(s,a,b):
    mentions=re.findall(r'L(\d+)-L(\d+)',s)
    assert mentions and all(a<=int(x)<=int(y)<=b for x,y in mentions),(s,a,b)


def run(work,lean,out):
    out.mkdir(exist_ok=True,parents=True)
    db=connection(work)
    first,second=read('targets32'),read('second33')
    check(R/'second33.csv','4255c83f9ba2d1d7b3a47f3b795ffad169f3495049ddf53a0eac5e7121e1a7c8')
    check(R/'uses33.csv','503e1a04c370fc40efbc717fa22c9288c1f2f6734d992e4f7551469e68572eba')
    assert [r['body'] for r in first]==[r['body'] for r in second]
    assert Counter(r['scope'] for r in second)=={'relay':26,'operation':13,'composition':22}
    assert [(r['body'],r['scope'],s['scope']) for r,s in zip(first,second) if r['scope']!=s['scope']]==[
        (i,'operation','composition') for i in ('242363','1359552','1361221')]
    bodies=tuple(int(r['body']) for r in second)
    labels=dict(zip(bodies,second))
    old=read('body32')
    pairs=keys(old)
    check(R/'more33.csv','a1fb7d2a1c5a814c451c9b4984801210916e720f25c6f3c1e0e670f058745de9')
    allnotes=read('uses33')+read('more33')
    chosen=keys(allnotes)
    assert len(pairs)==62 and pairs==keys(read('uses33')) and len(chosen)==len(allnotes)==273
    notes={(int(r['body']),int(r['consumer'])):r['placement'] for r in allnotes}
    @lru_cache(None)
    def lines(p):
        return (lean/p).read_bytes().split(b'\n')
    def cite(p,a,b):
        f=lines(p)
        assert 1<=a<=b<=len(f)-int(not f[-1])
        return BASE+quote(p,safe='/')+f'#L{a}-L{b}',sha256(b'\n'.join(f[a-1:b])).hexdigest()
    urls={}
    for i,p,a,b in db.sql('select id,file,start_line,end_line from k where id in '+str(bodies)).fetchall():
        spans(labels[i]['steps'],a,b)
        urls[i]=cite(p,a,b)
    results=db.sql("""select dst_id,src_id,kind,aux_rule,thm_mask,file,start_line,end_line
                       from e join k on src_id=id where via='value' and dst_id in """
                       +str(bodies)+' order by all').fetchall()
    assert len(results)==len(set((x,y) for x,y,*_ in results))==1422
    assert set(r[4] for r in results)=={31}
    symbols={int(r['body']):r['name'].split('.')[-1] for r in old}
    explicit=Counter()
    totals=Counter()
    small=[]
    large=[]
    for i,j,kind,aux,mask,p,a,b in results:
        group=kind if aux=='self' else 'auxiliary'
        url,digest=cite(p,a,b) if a and b else ('','')
        totals[i,group]+=1
        if (i,j) in chosen:
            assert group=='theorem'
            spans(notes[i,j],a,b)
            if i in (242316,355979,828458,1334169):
                pat=re.compile(r"(?<![\w'])"+symbols[i]+r"(?![\w'])")
                hits={n for n in range(a,b+1) if pat.search(lines(p)[n-1].decode())}
                ranges=re.findall(r'L(\d+)-L(\d+)',notes[i,j])
                assert hits and all(any(int(x)<=n<=int(y) for x,y in ranges) for n in hits),(i,j,hits,notes[i,j])
                explicit[i]+=len(hits)
            small.append([i,j,*urls[i],url,digest,notes[i,j]])
        large.append([i,j,kind,aux,mask,url,digest,int((i,j) in chosen)])
    print('Distinct named lines',explicit)
    assert all((i,j) in chosen for i,j,*_ in results if labels[i]['scope']!='relay')
    assert len(small)==273
    for r in old:
        matches=[s for s in small if s[:2]==[int(r['body']),int(r['consumer'])]]
        assert matches[0][2:6]==[r[k] for k in ['target','target_sha256','application','consumer_sha256']]
    assert set((i,j) for i,j,*_ in results if i in (242286,242320,867965,1359557,1359671,1361221,1361224))<=chosen
    write(out,'checked33','body consumer target body_hash application consumer_hash placement',small)
    write(out,'direct33','body consumer kind aux_rule mask url sha256 placed',large)
    T=Counter(r[0] for r in results)
    table=[]
    for i in bodies:
        table.append([i,labels[i]['scope'],totals[i,'theorem'],totals[i,'def'],totals[i,'auxiliary'],
                      sum(k==i for k,j in chosen),T[i]-sum(k==i for k,j in chosen)])
    write(out,'reach33','body scope theorem definition auxiliary read unplaced',table)
    totals=[sum(r[j] for r in table) for j in range(2,7)]
    assert totals==[1100,174,148,273,1149]
    file=out/'direct33.csv'
    write(out,'index33','file edges consumers sha256',[[file.name,len(large),len({r[1] for r in large}),sha256(file.read_bytes()).hexdigest()]])
    print('Direct references',totals,'distinct users',len({r[1] for r in large}))
    assert [sum(r[j] for r in table if r[1]!='relay') for j in range(2,7)]==[245,0,0,245,0]
    # A fourth textual application must not be charged to an export without a path.
    outside='src/Development/AutomorphicArithmetic/PrimeDiscriminants/ExistsHostWithPrimesCyclicTwoPower.lean'
    assert not db.execute('select id from k where file=? and start_line<=196 and end_line>=196',[outside]).fetchall()
    assert b'normOne_modEq_one_and_of_dvd' in lines(outside)[195]


if __name__=='__main__':
    run(*map(Path,sys.argv[1:]))
