"""Check the later commentary against the pinned source and kernel inventory."""
from collections import Counter,defaultdict
from fractions import Fraction as Q
from pathlib import Path
from hashlib import sha256
import csv,sys
from urllib.request import urlopen
from paths import connection,check,HASHES

R=Path(__file__).resolve().parent/'receipts'
REPO='CBirkbeck/rh-formal-proof-notes'
COMMIT='558e56680f7fd5fa57057a455d5e0c84c85c7664'
RELEASE='40e56bab026552e089d7afcfeff08d2defb9c005'


def read(path):
    with path.open(newline='') as f:
        return list(csv.DictReader(f))


def log_check(x):
    # Enclose log(1+x) by the atanh series through degree 199.
    v=x/(2+x)
    assert 0<v<1
    lo=sum(2*v**k/k for k in range(1,200,2))
    return lo,lo+2*v**201/(201*(1-v*v))


def run(lean,work,out):
    a=Q('9.346651929052')
    b=Q('9.346651929053')
    assert 4*log_check(a)[0]>a and 4*log_check(b)[1]<b
    assert 4*log_check(Q('9.347'))[1]<Q('9.347')<Q('9.35')
    out.mkdir(exist_ok=True,parents=True)
    pins=read(R/'afterpins36.csv')
    refs=[]
    for p in pins:
        assert p['repository']==REPO and p['version']==COMMIT and p['created_at']=='2026-11-27T09:36:00Z'
        file=p['file']
        url=f'https://raw.githubusercontent.com/{REPO}/{COMMIT}/{file}'
        cache=work/'applied'/sha256(url.encode()).hexdigest()
        if not cache.exists():
            cache.parent.mkdir(exist_ok=True,parents=True)
            with urlopen(url,timeout=45) as f:
                data=f.read()
            assert sha256(data).hexdigest()==p['sha256']
            cache.write_bytes(data)
        data=cache.read_bytes()
        assert sha256(data).hexdigest()==p['sha256']
        if file=='README.md':
            assert RELEASE in data.decode()
            continue
        lines=data.decode().splitlines()
        for n,line in enumerate(lines,1):
            if line.startswith('lean: '):
                name,path,span,_=line[6:].split(' | ')
                a,b=map(int,span.split('-'))
                refs.append((file,n,name,path,a,b))
    assert len(pins)==33 and len(refs)==254
    db=connection(work)
    check(work/'decls.csv.gz',HASHES['decls.csv.gz'])
    db.read_csv(str(work/'decls.csv.gz'),quotechar='"',escapechar='"').create_view('decls')
    db.execute('create temp table links(file_note varchar,n int,claimed varchar,path varchar,a int,b int)')
    db.executemany('insert into links values (?,?,?,?,?,?)',refs)
    rows=db.execute("""select file_note,n,claimed,path,a,b,k.id,k.name,d.start_line,d.end_line,k.thm_mask,d.in_cone
        from links join decls d on d.decl=links.claimed and d.file=links.path
        left join k on k.name=links.claimed and k.file=links.path and k.aux_rule='self'
        order by file_note,n,k.id""").fetchall()
    matched=defaultdict(set)
    for t in read(R/'statement-anchors.csv'):
        if t['kernel'].isdigit():
            matched[int(t['kernel'])].add(t['id'])
    assert len(rows)==254
    outrows=[]
    for note,n,claimed,path,a,b,i,name,c,d,mask,reached in rows:
        assert reached==(i is not None) and (not reached or name==claimed)
        assert c<=a<=d
        overshoot=b>d
        if overshoot:
            assert i==191059 and d==24 and b==25
        assert path.startswith('src/') and '..' not in path.split('/')
        lines=(lean/path).read_bytes().split(b'\n')
        assert 1<=a<=b<=len(lines) and b'\n'.join(lines[a-1:b]).strip()
        if overshoot:
            assert not lines[b-1].strip()
        outrows.append(dict(item=Path(note).stem,source=f'https://github.com/{REPO}/blob/{COMMIT}/{note}#L{n}',
                     claimed=claimed,target=f'https://github.com/leanprover-community/riemann-hypothesis/blob/{RELEASE}/{path}#L{a}-L{b}',
                     kernel=i,lo=c,hi=d,overshoot=int(overshoot),in_cone=int(reached),mask=mask,labels=' '.join(sorted(matched[i]))))
    assert Counter(r['mask'] for r in outrows)=={31:247,None:7}
    assert sum(r['overshoot'] for r in outrows)==1
    assert len({r['kernel'] for r in outrows if r['in_cone']})==234
    print('32 articles, 254 references, 247 reached, 234 distinct reached declarations')
    assert len({r['claimed'] for r in outrows})==241
    assert len({r['kernel'] for r in outrows if r['labels']})==16
    assert len({k for r in outrows for k in r['labels'].split()})==24
    assert sum(bool(r['labels']) for r in outrows)==23
    print('Labels',Counter(k for r in outrows for k in r['labels'].split()))
    with (out/'after36.csv').open('w',newline='') as f:
        writer=csv.DictWriter(f,list(outrows[0]),lineterminator='\n')
        writer.writeheader()
        writer.writerows(outrows)


if __name__=='__main__':
    if not __debug__:
        raise ValueError('Enable assertions')
    run(*map(Path,sys.argv[1:]))
