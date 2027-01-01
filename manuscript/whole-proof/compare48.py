"""Compare an independently written four-file reading to released owners and prior target spans."""
from collections import Counter,defaultdict
from hashlib import sha256
from pathlib import Path
from urllib.parse import unquote
import re,sys
from roles41 import HERE,read
from paths import connection
from single32 import save

ROOT='https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/'
SPAN=r'(src/[^#\s)]+)#L(\d+)(?:-L(\d+))?'


def run(out,work,lean):
    out.mkdir(exist_ok=True,parents=True)
    assert sha256((HERE/'blind48.csv').read_bytes()).hexdigest()=='6bb6c1a09018a267182691c938ae594b4ee9d1990c118ca083928d6db6c3b4cc'
    rows=read(HERE/'blind48.csv')
    assert len(rows)==len({r['key'] for r in rows})==147
    paths={r['file'] for r in rows}
    texts={f:(lean/f).read_text().splitlines() for f in paths}
    assert len(paths)==4 and sum(map(len,texts.values()))==780
    db=connection(work)
    owners=defaultdict(list)
    for f in paths:
        for i,name,a,b,mask in db.execute(
            "select id,name,start_line,end_line,thm_mask from k where aux_rule='self' and file=? order by id",[f]).fetchall():
            owners[f].append((str(i),name,a,b,mask))
    assert sum(map(len,owners.values()))==38
    scope={r['id'] for r in read(HERE/'receipts/scope-nodes.csv')}
    local={r['body'] for r in read(HERE/'receipts/local47.csv')}
    def parse(url):
        m=re.fullmatch(SPAN,url.removeprefix(ROOT))
        if m:
            return unquote(m[1]),int(m[2]),int(m[3] or m[2])
        return None
    references=defaultdict(list)
    for f in sorted(HERE.glob('*-uses.csv')):
        if f.name.endswith('48-uses.csv') or re.search(r'(\d+)-uses\.csv$',f.name) and int(re.search(r'(\d+)-uses\.csv$',f.name)[1])>48:
            continue
        for n,r in enumerate(read(f),2):
            label=r.get('assessment') or r.get('grade')
            t=parse(r.get('target',''))
            if t and t[0] in paths:
                references[t[0]].append((*t[1:],label,f.name+'#L'+str(n)))
    old=defaultdict(list)
    for r in read(HERE/'blind44.csv'):
        for k in ['target','consumer']:
            f,a,b=parse(r[k])
            old[f].append((a,b,r['id']+'-'+k))
    output=[]
    summary=defaultdict(list)
    for r in rows:
        assert all(r.values())
        f=r['file']
        a,b=int(r['first']),int(r['last'])
        assert 1<=a<=b<=len(texts[f])
        data='\n'.join(texts[f][a-1:b])
        hits=[(u,name,mask) for u,name,x,y,mask in owners[f] if x<=a<=b<=y]
        assert len(hits)<=1
        u,name,mask=hits[0] if hits else ('','','')
        if hits:
            assert mask==31
        matches=[(grade,pos) for x,y,grade,pos in references[f] if x<=a<=b<=y]
        overlaps=[pos for x,y,pos in old[f] if x<=b and y>=a]
        row=[r['key'],r['declaration'],r['kind'],ROOT+f+'#L%d-L%d'%(a,b),sha256(data.encode()).hexdigest(),
             u,mask,int(u in scope),int(u in local),' '.join(overlaps),' '.join(p for g,p in matches),
             ' '.join(p for g,p in matches if g=='W')]
        summary[f,r['declaration']].append(row)
        output.append(row)
    save(out,'alignment48','key declaration kind url sha256 body path_mask scope local blind44_overlap prior_target_contains prior_W_contains',output)
    assert len(summary)==65
    by=[]
    for (f,name),g in summary.items():
        ids=sorted({r[5] for r in g if r[5]})
        by.append([Path(f).name,name,' '.join(ids),len(g),' '.join(r[0] for r in g),
                   sum(bool(r[9]) for r in g),sum(bool(r[10]) for r in g),sum(bool(r[11]) for r in g)])
    save(out,'declarations48','file declaration bodies rows keys blind44_overlap prior_target_contains prior_W_contains',by)
    for key in ('F','S','T','K',''):
        g=[x for x in output if x[0].startswith(key)]
        print(key or 'Total',len(g),len({r[5] for r in g if r[5]}),
              'owned, scope, local, blind44, target, prior W',*[sum(bool(x[i]) for x in g) for i in (5,7,8,9,10,11)])
    print("Rows outside direct owners",Counter(x[2] for x in output if not x[5]))
    print("Contained under prior uses",Counter(x[2] for x in output if x[10]))
    print("First inspection",[(v[1],v[3]) for v in by if v[2] and not v[-2] and not v[-3]])


if __name__=='__main__':
    if not __debug__:
        raise ValueError('Enable assertions')
    run(*map(Path,sys.argv[1:4]))
