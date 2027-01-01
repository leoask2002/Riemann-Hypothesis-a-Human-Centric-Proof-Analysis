"""Test later markers against the project declaration and kernel exports, with independent row decisions."""
from pathlib import Path
from collections import Counter,defaultdict
import csv,sys,re,hashlib
from paths import connection,check,HASHES

# Indexed by record in the pinned CSV counting its header as record 1.
# Each tuple specifies a hypothesis to test. Never infer a historical grade.
REVIEW={}
def review(ids,target,grade,reason,consumer=0):
    for n in ids:
        assert n not in REVIEW
        REVIEW[n]=(target,grade,reason,consumer)

review([19],135762,'analogy','Successive minima upper bound over the reals. Need adelic frame, root discriminant and independent vectors over E.',135767)
review([22],595637,'analogy','Finite quotient measure. Compare lattice GL with the later unitary space and check measure normalization.')
review([27],357337,'analogy','Fixed periods descend to the local base field. The unique matching name tail 452323 instead concerns units of a local field.',357491)
review([43],1359533,'interface','Later finite component annihilator is one input toward the odd minus estimate. Still need detection, scalar descent and weighted aggregation.',1359579)
review([50,51],878460,'contrast','A local finite-cocycle bound does not produce the global auxiliary set or the dual Selmer comparison.')
review([59],1471621,'analogy','Weighted trace in the definite setting. Identify double cosets and stabilizer weights before comparing test functions.')
review([63],380043,'analogy','Same Gram matrix to unitary orbit. Original assumes nonsingular Gram over a CM extension. Later uses left inverses over its coefficient ring.',381363)
review([64],378716,'contrast','Artinian reduced extension with invertible Gram determinant leaves the simultaneous integral adelic level unresolved.')
review([65],1374838,'analogy','Descent of almost fixed elements at odd primes with loss of one step. The closure claim also requires approximation and a passage to limits.')
review([75],295675,'lead','Unitary Mahler statement HtMin. Need the height comparison and compact reduction for the stated group.')
review([85,174],412336,'contrast','The name hit lies outside the traversal. The reached statement concerns a class mean. A mean alone cannot give a normalized period for every conjugate.')
review([87,88,89],1209747,'analogy','Real independent Gram bound. Later complex columns also require treatment of dependence, unitary blocks or projections.',1209748)
review([104,105],874621,'lead','Prime power killing a Breuil–Kisin cokernel. Relate tame data and numerical bounds before transferring the unramified estimate.',874623)
review([108],1046376,'contrast','At corresponding ranks the earlier upper bound B ≤ 2A excludes the later strict range 2A < B.',1046378)
review([109],392732,'contrast','Norm of a selected nonzero test lift does not give one normalization for the full pairing across all tame characters.',392745)
review([110,111],392732,'analogy','Norm square and arithmetic factors. Need matching vectors, level, L-values and normalization.',392745)
review([121,122],87031,'analogy','Kernel on full ideles contains diagonal units. Removing infinite factors needs the character or positivity condition.')
review([123,124],87031,'lead','Compare the full idele quotient and kernel with finite-idelic norm or character factorization. Explicit norm description still required.')
review([126],996757,'analogy','Local to global norm. Original has a self-reciprocal field and finite and infinite tensor-place witnesses. Later has cyclicity, local closures and total positivity.',996758)
review([130,131],802647,'lead','Local invariant family requires bijectivity and normalization. Check identification, restriction and degree multiplier separately.')
review([134,135],1012037,'lead','An open subgroup and fixed-field equivalence. This alone gives neither full equality for arbitrary intermediate fields nor descent to general closed subgroups.')
review([136,139],133962,'analogy','Norm-one descent by a multiplicative coboundary. Compare quadratic adelic tensor with field involution or finite-idelic action.')
review([137],409484,'analogy','Euler product to sum. Original sums integral idele classes with character and level conditions. Need ideal correspondence and multiplicities.')
review([140],87031,'analogy','Inertia image equals local unit image. Need local/global compatibility and pullback to the particular character.')
review([141,142,143],479652,'lead','Theta uniformisation theorem. Need period lattice and scheme-to-analytic identifications.')
review([147],1009324,'analogy','Cohomology via the continuous complex. Need comparison of the representation, complexes and coefficient actions.',1010765)
review([148],88117,'interface','Same quotient input. Constructing the isomorphism to abstract continuous cohomology is additional work.',1038944)
review([149],88113,'formula','Continuous functions satisfying the identical crossed homomorphism equation.',1038944)
review([150],88116,'formula','Same image of degree-zero differential. The original pulls it back to cocycles in H1 and the later version in B1.',1038944)
review([151],105107,'interface','Same explicit quotient input. The comparison theorem with abstract degree-two cohomology needs another map.',1038944)
review([152],105107,'formula','Continuous two-cocycles modulo continuous coboundaries after rearranging the equation.',1038944)
review([157,158],1010802,'analogy','Shapiro for discrete coinduced representations. Need the explicit evaluation map and coboundary model in the stated degree.',1010808)
review([159],1010802,'contrast','An isomorphism alone does not identify the composite with multiplication by the index.',1010808)
review([175],1428486,'lead','Proper base change. Expand E2 and check the valuation test and prime invertibility.')
review([189],226843,'contrast','Original addresses a nonprincipal boundary value at one. Later uses an open half-plane and corrects the principal pole.')
review([192],None,'collision','Unique tail in an unreached forms declaration. It does not establish the Noether normalization pullback.')

review([2],1347361,'contrast','Scalar effect on conjugated classes does not prove vanishing of a cocycle with the prescribed restrictions.',1347367)
review([4],590233,'contrast','Transporting jumps under conjugation supplies neither the eigenform label nor finite type.')
review([9],105452,'analogy','Compare dimension of finite cohomology with rank of crystalline cocycles. Need the coboundary term and identification of the Hodge filtration with the negative jumps.',105515)
review([24],1471433,'analogy','Definite double-coset finiteness under a commensurability condition. Identify the subgroups and auxiliary factor.',1471467)
review([23],997209,'contrast','Compact restricted product of chosen local sets still lacks quotient reduction and finiteness of double cosets.')
review([47],981768,'contrast','Comparison of two given stable lattices for one matrix differs from producing a common invariant lattice for a compact representation.')
review([71],235290,'contrast','Unipotent equivariance for GL. The real unitary action and bounded measurable conditions are additional.',235397)
review([73,74],1390500,'analogy','Character extension for a finite group and cyclic automorphisms. Explicit product over conjugates and norm values on cosets still required.')
review([115],1396077,'analogy','Finite order via compactness and rational conjugation. Need comparison with the integral scalar condition.')
review([116],364671,'contrast','Local degree inequality does not give the equality after counting all places above the base place.')
review([185],243531,'formula','The conductor change of level identity occurs at lines 23–24 and 30–31. The surrounding analytic argument additionally compares zeros and orders.',243532)
review([39],1340786,'contrast','Vanishing of a cuspidal block integral fails the finite Hall multiplication test. Need the stable-subspace summation identity.')
review([76,78],849053,'lead','Green regular characters only parametrize a cuspidal family here. Need the general label and orthogonality calculation.',849054)
review([82,83],411103,'contrast','Representative independence for weighted sums does not give evaluation injectivity or surjectivity with trivial stabilizers.',411104)
review([138],453032,'formula','Power index divided by root count agrees with n times the size of the local quotient via the uniformizer filtration.',453033)
review([170],810225,'contrast','Splitting symmetric two-cocycles after etale extension does not construct congruence-level matching pairs.',810228)
review([193],399308,'formula','Realize conjugated invariants by a period pair after checking the discriminant. Conjugating the extra CM coefficient remains separate.',399872)

PAT=re.compile(r'^(?:(?:private|protected|noncomputable) )*(lemma|theorem|def|instance|abbrev|structure|inductive)\s+(\S+)')
def command(lines,no):
    a=next(i for i in range(no-1,-1,-1) if lines[i].lstrip().startswith('/-'))
    b=next(i for i in range(no-1,len(lines)) if '-/' in lines[i])
    assert lines[b].strip().endswith('-/')
    if lines[a].startswith('/-!'):
        return a+1,b+1,None,'module','',''
    assert lines[a].startswith('/--')
    c=b+1
    while lines[c].startswith('@['):
        c+=1
    kind,name=PAT.match(lines[c]).groups()
    assert name not in (':','(')
    text='\n'.join(lines[c:c+80])
    return a+1,b+1,c+1,kind,name,raw(text,name)

def raw(text,name):
    # A surface check only. Stop at the first assignment, where or deriving.
    body=text.split(name,1)[1]
    return ' '.join(re.split(r':=|\bwhere\b|\bderiving\b',body,maxsplit=1)[0].split())

def output(out,name,rows):
    with (out/name).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=rows[0],lineterminator='\n')
        w.writeheader()
        w.writerows(rows)

def run(lean,work,dec,out):
    out.mkdir(parents=True,exist_ok=True)
    p=Path('receipts/later36.csv')
    check(p,'ab8d532bbda5a04cf5b0d55a44ebfa50fd851ecdb9a034c970d50aed5fc4d4b3')
    sites=[]
    heads={}
    for i,r in enumerate(csv.DictReader(p.open()),2):
        if not r['file']: continue
        f='src/'+r['file']+'.lean'
        lines=(dec/f).read_text().splitlines()
        no=int(r['marker_line'])
        assert r['key'] in lines[no-1]
        a,b,n,kind,name,rawtext=command(lines,no)
        heads[i]=rawtext
        group='table' if r['table_lines_for_file'] else 'unsampled' if r['unsampled_line_for_file'] else 'outside'
        sites.append(dict(record=i,key=r['key'],section=group,dec_file=f,marker=no,note_start=a,note_end=b,
                          dec_line=n,kind=kind,written_name=name))
    assert len(sites)==202
    db=connection(work)
    check(work/'decls.csv.gz',HASHES['decls.csv.gz'])
    db.read_csv(str(work/'decls.csv.gz'),quotechar='"',escapechar='"').create_view('d')
    db.sql("""create temp table project as select decl, file,start_line a,end_line b,in_cone,
      regexp_extract(decl,'([^.]+)$',1) tail from d where origin='project' and not generated""")
    db.sql("create temp table tags(tail varchar)")
    db.executemany("insert into tags values (?)",[(k,) for k in sorted({x['written_name'].split('.')[-1] for x in sites if x['written_name']})])
    stems=Counter(Path(k).stem for k, in db.sql("select distinct file from project").fetchall())
    tails=defaultdict(list)
    for t,name,f,a,b,reached in db.sql("select tail,decl,file,a,b,in_cone from project join tags using(tail) order by file,a,decl").fetchall():
        lines=(lean/f).read_text().splitlines()
        text='\n'.join(lines[a-1:b])
        hit=next((v for v in text.splitlines() if PAT.match(v) and PAT.match(v)[2].split('.')[-1]==t),None)
        expr=raw(text[text.index(hit):],PAT.match(hit)[2]) if hit else None
        tails[t].append((name,f,a,b,reached,expr))
    exact=[]
    for x in sites:
        i=x['record']
        name=x['written_name']
        hits=tails[name.split('.')[-1]]
        for decl,f,a,b,reached,expr in hits:
            if len(hits)==1 or (heads[i] and heads[i]==expr):
                exact.append(dict(record=i,name=decl,file=f,start=a,end=b,in_cone=int(reached),
                       unique_tail=int(len(hits)==1),same_raw=int(bool(heads[i]) and heads[i]==expr)))
        proj,level,why,_=REVIEW.get(i,(None,'module' if not name else 'name_only' if hits else 'unresolved','',None))
        x.update(same_stem_files=stems[Path(x['dec_file']).stem],same_tail=len(hits),in_cone=sum(int(t[4]) for t in hits),
            same_written=sum(t[0]==name for t in hits),same_text_after_name=sum(bool(heads[i]) and heads[i]==t[5] for t in hits),
            unique_tail=hits[0][0] if len(hits)==1 else '',target=proj,assessment=level,reason=why)
    assert set(REVIEW)<=set(x['record'] for x in sites)
    output(out,'citations37.csv',sites)
    output(out,'cittails37.csv',exact)
    for key in ('outside','table','unsampled','all'):
        group=[x for x in sites if key=='all' or x['section']==key]
        print(key,len(group),Counter(x['assessment'] for x in group),sum(bool(x['target']) for x in group),len({x['dec_file'] for x in group if x['target']}))
        print('stem,tail,unique,head,full',*[sum(bool(x[k]) for x in group) for k in ('same_stem_files','same_tail','unique_tail','same_text_after_name','same_written')])
    print('Unresolved outside',[(x['record'],x['written_name']) for x in sites if x['section']=='outside' and not x['target']])
    print('Distinct comments',len({(x['dec_file'],x['note_start']) for x in sites}),len({(x['dec_file'],x['dec_line']) for x in sites if x['dec_line']}))
    sites_by_id={x['record']:x for x in sites}
    pick={target:c for target,_,_,c in REVIEW.values() if target}
    # Additional controls: the G08 continuation and a false final-name match.
    pick.update({1038944:1038945,452323:0,108851:1046376,135602:135762})
    seeds=','.join(map(str,sorted(pick)))
    links=db.execute(f"""select e.dst_id,e.src_id,e.via,c.depth from e join k c on c.id=e.src_id
         where e.dst_id in ({seeds}) and c.origin='project' and c.aux_rule='self'
           and c.thm_mask=31 order by e.dst_id, e.via='value' desc,c.depth,c.id,e.via""").fetchall()
    pairs={}
    for src,con,via,_ in links:
        if pick[src] in (0,con):
            pairs.setdefault(src,(con,via))
    assert pairs.keys()==pick.keys(),pick.keys()-pairs.keys()
    ids=','.join(str(k) for k in sorted(set(pick)|{c for c,v in pairs.values()}))
    rows=db.sql(f"select id,name,file,start_line,end_line,thm_mask from k where id in ({ids}) and aux_rule='self'").fetchall()
    vertices={}
    for i,name,f,a,b,mask in rows:
        assert mask==31 and f.startswith('src/')
        text=(lean/f).read_text().splitlines()
        assert 0<a<=b<=len(text)
        vertices[i]=(name,f,a,b,mask)
    result=[]
    for i,(c,via) in sorted(pairs.items()):
        rec=' '.join(str(n) for n,(j,*_) in sorted(REVIEW.items()) if i==j)
        row=dict(records=rec,target=i,consumer=c,via=via,chosen='specified' if pick[i] else 'first')
        for label,j in [('target',i),('consumer',c)]:
            for k,v in zip(['name','file','start','end','mask'],vertices[j]):
                row[label+'_'+k]=v
        result.append(row)
    assert all(pairs[i]==(1038944,'value') for i in (88113,88116,88117,105107))
    assert pairs[1038944]==(1038945,'value')
    def snippet(j):
        _,f,a,b,_=vertices[j]
        return '\n'.join((lean/f).read_text().splitlines()[a-1:b])
    assert 'B.rank ≤ 2 * A.rank' in snippet(108851)
    assert 'changeLevel_primitiveCharacter' in snippet(243531)
    assert '2 * card n < card m' in (dec/sites_by_id[108]['dec_file']).read_text().splitlines()[605]
    print('links',len(result),Counter(r['via'] for r in result))
    output(out,'citlinks37.csv',result)
    inputs={('release',f):lean/f for _,f,_,_,_ in vertices.values()}
    inputs.update({('release',f):lean/f for xs in tails.values() for _,f,*_ in xs})
    inputs.update({('later',x['dec_file']):dec/x['dec_file'] for x in sites})
    h=hashlib.sha256()
    for (version,f),path in sorted(inputs.items()):
        h.update((version+'/'+f).encode()+b'\0'+hashlib.sha256(path.read_bytes()).digest())
    print(len(inputs),h.hexdigest())
    assert 'rootsOfUnity' in snippet(453032) and 'ord' in snippet(453032)
    assert 'invariants_dictionary' in snippet(399872)
    assert h.hexdigest()=='09f6e3365d539e380a92067e3d4f71f9a3568def0a4fc9c723e9470b54f378cd'
    assert Counter(r['assessment'] for r in sites if r['section']=='outside')==dict(
        formula=6,interface=2,analogy=24,contrast=14,lead=14,collision=1)
    assert len(pairs)==51 and sum(v=='value' for _,v in pairs.values())==49
    tests()


def tests():
    # Independent small checks of sign conventions and pullback of coboundaries.
    from itertools import product
    for p in (2,3,5):
        for u in {1,p-1}:   # C2 acts by u
            X=range(2)
            maps=list(product(range(p),repeat=2))
            z1={f for f in maps if all((f[i^j]-f[i]-u**i*f[j])%p==0 for i,j in product(X,repeat=2))}
            b1={tuple((u**i*m-m)%p for i in X) for m in range(p)}
            assert b1<=z1
            z2=set()
            for a in product(range(p),repeat=4):
                def f(i,j):
                    return a[2*i+j]
                old=all((u**i*f(j,k)-f(i^j,k)+f(i,j^k)-f(i,j))%p==0 for i,j,k in product(X,repeat=3))
                new=all(f(i^j,k)==(f(i,j^k)-f(i,j)+u**i*f(j,k))%p for i,j,k in product(X,repeat=3))
                assert old==new
                if old:
                    z2.add(a)
            b2={tuple((u**i*c[j]-c[i^j]+c[i])%p for i,j in product(X,repeat=2)) for c in maps}
            assert b2<=z2 and len(z1)==len(b1)*(2 if p==2 else 1) and len(z2)==len(b2)*(2 if p==2 else 1)
    # A finite residue-unit group cannot substitute for the local multiplicative group.
    for p in (2,3,5,7):
        for r in (1,2,3,4):
            U=range(1,p**r)
            image=[pow(x,p,p**r) for x in U if x%p]
            assert len(image)==len(set(image))*image.count(1)
            assert len(image)!=p**2*len(set(image))*image.count(1)

if __name__=='__main__':
    run(*map(Path,sys.argv[1:]))
