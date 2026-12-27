"""Rebuild the edition from the original research workspace (Python 3.10+). For the
portable, offline check, run verify.py instead. No network requests or repo writes."""
import argparse
from array import array
from collections import defaultdict, deque
import csv
import hashlib
import json
import lzma
from pathlib import Path
import sqlite3
from urllib.parse import unquote
from verify import BASE, PIN, OUTPUTS, render, canonical, audit, db_check

HERE = Path(__file__).resolve().parent
INPUTS = [
    'reconstruction-v3-4-followup/ledger-3-4a.csv',
    'reconstruction-v3-1/operations-v31.csv',
    'reconstruction-v3-1/junctions-v31.csv',
    'reconstruction-v3-1/additional-operations-v31.csv',
    'reconstruction-v2/junction-routes.json',
    'reconstruction-audit/flexible-map.json',
]
# The seven supplementary joints had empty URLs. These reviewed pins give
# declaration IDs and optional exact internal lines. They are new annotations.
EXTRA = {
    'J-Aζ': ([(519508,149),(519508,168)], [(519508,191),(519508,229)]),
    'J-log': ([(519470,29),(519441,None),(519452,None)], [(519478,58),(519483,17)]),
    'J-native': ([(514688,31),(903102,76)],[(903103,87),(552487,25)]),
    'J-local': ([(546375,None)], [(533517,None),(556496,None)]),
    'J-Eis': ([(655523,None),(685973,None)],[(556496,None)]),
    'J-toric': ([(232335,None)],[(254339,None),(254347,None)]),
    'J-frame': ([(552922,95),(552922,97)],[(552922,125),(552922,129)]),
}
# Replace obsolete intermediate verdicts with the latest stated scope.
NOTES = {
    'G02': 'Average within the two congruence-restricted prime families. Control the weighted twists by the nested second moments and exclude the zero-density exceptions. Two Perron cutoffs handle the sum and logarithmic derivative tests. The conclusion is PairEx at these tests. It does not estimate the independent cohomology cost.',
    'G06': 'Reduce the required Satake powers to a finite list and impose the integral spectral congruences simultaneously on the enlarged local test set. The definite rank change and approximation use the same seed at coreAll_of. This comparison alone never supplies the later moving-field estimate.',
    'G07': 'The criterion called OpenImageCondition contains a supplied RowT. The window construction applies the same row twice, once by packaging it as that condition. This is transport of representation compatibility, with no conclusion about an open subgroup. The distinct residual spanning argument is R05. The inherited name is retained to expose the classification error.',
    'G08': 'Use duality to express a strict localization kernel as a dual kernel with the complementary twist. On fixed inputs the finite support and tower stabilization arguments control individual pieces. On the top dyadic core the strict 2-primary group vanishes at every weight. The full moving group has additional components, so fixed-field finiteness does not imply the required uniform estimate.',
    'G10': 'Separate parity and the dyadic contribution. On the critical odd sign, the tower and finite small-twist estimates supply the corresponding budget. Add the separate dyadic bound. Recombination still takes the opposite odd-sign estimate in G14 as an input.',
    'G13': 'At a separating element, a product of nonzero integral trace differences can pay the valuations of its factors. The missing inequality must first relate those valuations to the strict length for the actual representation. At the level-602 example over the field of discriminant −11, four rank-three adjoints account for 2,940 of 3,780 abelian classes. That is a class count and does not give a density for the remaining refined Frobenius conditions.',
    'G14': 'Partition primes according to the exceptional divisibility of the weight index. On the other part charge the sum of valuations to a nonzero integer. This gives a total estimate only with uniform control of both parts. Restriction and transfer handle a specified invariant piece, leaving components with varying conductor.',
    'G17': 'Keep the level, character, exponent and admissible family fixed for the given estimate. At each scale x use the geometric index i(x) and specialize the arithmetic inequality to that same index. The index may vary with x. The underlying windows and the constants must be the ones allowed by the theorem.',
    'G25': 'Weak separation holds on each supplied eligible grid. At a nonzero row, the fixed-grid comparison gives one archimedean test pair for that row space. The formal condition FunctionalsSeparate is used on that grid. No cross-grid identification, quantitative lower bound for the periods or uniformly small basis follows. See J18.',
    'G31': 'Each extra differentiated transfer can add local orders and archimedean losses. The comparison uses a signed mean and an integral determinant on one chain. Relative determinant, finite tests and a normalized Bergman estimate on an admitted cover do not determine the absolute signed cost. A nonzero period alone gives no uniform divisibility.',
    'G49': 'On a supplied host with a fixed frame, the same-character finite oscillator and rational unitary pullback give the descended kernels and integral row and column maps. Under the embedded period identification these concern the same admissible words. Choosing such a host and keeping the comparison uniform are G17 and G31.',
    'R02': 'Use the two-ideal Fourier series with its fixed ordinary ideal class and inverse different. Evaluate at all cusps and cancel the scale factors, including the elliptic correction. The common local valuation then passes to the twelfth power and its integral ceiling. This step passes a single-lattice denominator, without giving the whole theta-chain slope.',
    'J09': 'The representation row supplies the literature hypotheses and the window construction through the same input. This identifies the two occurrences of the row. Supplying the numerical bound for the varying signed obstruction, with the required characters, is a separate premise.',
    'J11': 'Select the auxiliary pair satisfying the joint tests, apply the assumed VWinAt to that very pair, and rescale at x/κ. The pair is not replaced after specializing VWinAt.',
    'J12': 'A common threshold exists for a preassigned finite list of fields and odd primes. A maximum over that list depends on the list. When the pair is chosen later and the coefficient primes vary, the same maximum is unavailable without a uniform bound.',
    'J14': 'The dyadic part and the critical odd sign can be added. The complementary part still needs a uniform weighted estimate. A count of exceptional indices controls the sum only after bounding their depths on that very interval.',
    'J16': 'Conditional on the incoming geometric and arithmetic estimates, take the maximum of their common thresholds and the core threshold. On the chosen window specialize the universal arithmetic assertion at the geometric witness for each x. Proving that the same family supplies these inputs is the remaining step.',
    'J18': 'Weak separation on an admitted grid and the identification of a literal period on a fixed host are available. Quantitative covolume and short-section bounds are needed on the same arithmetic grid. Linear independence alone does not bound the size of a basis.',
    'J20': 'The local orders of minors and derivative costs enter the weighted sum with a fixed sign and normalization. Summing the local inequalities presupposes a common period and metrics for the composite. Relative height comparisons alone leave its absolute signed height unknown.',
    'J-frame': 'The rank producer gives an equality R.toFrame = φ. Substitute it before transporting H₀ and before projecting the field, lattice and valuation data. The bounded-twist and field tests then refer to that same frame. Constructing eligible hosts remains G17.',
}
LATER = {
    'G13': 'On growing levels, for the two studied conductor-301 cubic orientations and their admitted fixed twists, a preassigned finite set of ordinary primes can be treated simultaneously at all the required weights and separating marks. The all-ordinary-prime version restricts the weight range. These quantifiers cannot be combined by taking a union.',
    'G17': 'For a fixed character, one can instead seek the exact fixed observable on arbitrarily late power windows at every required exponent above one half. A bounded numerical window does not supply this quantifier.',
    'G31': 'In the decoding comparison, each order buys one prime factor in evaluation while the lattice index pays a triangular exponent. In the orthogonal modular example a primitive coefficient survives repeated restriction. Neither fact gives the required theta-period gain.',
    'J12': 'The fixed-list estimate permits all required weights and depths, but its interval-selection exponent and constants depend on the list.',
}
# Links express the relation to neighbouring method cards, never a claim that
# all supporting historical uses prove this junction.
RELATED = {'J-Aζ':['A04','A05'], 'J-log':['A08','A09','A11','A15'], 'J-native':['G17','G32'],
           'J-local':['G18','G05','G06'],'J-Eis':['G23','G24'],'J-toric':['R02','G31'],
           'J-frame':['G50','G49','G17']}
def records(p):
    with p.open(encoding='utf-8-sig',newline='') as fh:
        return {r['id']:r for r in csv.DictReader(fh)}

def graph_paths(db, starts):
    """Reverse breadth-first search in the complete directed project graph."""
    count = db.execute('select count(*) from nodes').fetchone()[0]
    ptr=array('I'); prev=array('I'); masks=array('B')
    for v,u,m in db.execute('select consumer,prerequisite,kind_mask from edges order by consumer,prerequisite'):
        while len(ptr)<=v:
            ptr.append(len(prev))
        prev.append(u); masks.append(m)
    while len(ptr)<=count: ptr.append(len(prev))
    if (count,len(prev))!=(1063440,10944946): raise ValueError('Different graph')
    result={}
    for target in OUTPUTS:
        parent=array('i',[-1])*count
        parent[target]=target
        incoming=array('B',[0])*count
        q=deque([target])
        while q:
            v=q.popleft()
            for j in range(ptr[v],ptr[v+1]):
                u=prev[j]
                if parent[u]<0:
                    parent[u]=v; incoming[u]=masks[j]; q.append(u)
        tree={}
        for u in sorted(starts):
            if parent[u]<0: continue
            while u!=target and str(u) not in tree:
                tree[str(u)]=[parent[u],incoming[u]]
                u=parent[u]
        result[str(target)]={'edges':tree,'absent':sorted(u for u in starts if parent[u]<0)}
    return result

def labels(db, sources, src):
    """Check source file digest and line bounds from the frozen archive."""
    archive=src/'proof-comprehension-v5/.build/formal/project'
    if json.loads((archive/'receipt.json').read_text(encoding='utf8'))['project']!=PIN: raise ValueError('Wrong pin')
    ids={}
    byfile=defaultdict(set)
    for n,detail in sources:
        name,file,line=db.execute('select name,file,line from nodes where id=?',(n,)).fetchone()
        ids[str(n)]={'name':name,'file':file,'line':line}
        byfile[file].add(line)
        if detail: byfile[file].add(detail)
    blocks=defaultdict(list)
    with (archive/'files.tsv').open(encoding='utf-8-sig',newline='') as fh:
        for d in csv.DictReader(fh,delimiter='\t'):
            if d['path'][9:] in byfile and d['path'].startswith('lean/src/'):
                blocks[d['block']].append(d)
    hashes={}
    for b,rows in blocks.items():
        block=lzma.decompress((archive/'blocks'/f'{int(b):03}.xz').read_bytes())
        for d in rows:
            f=d['path'][9:]; start=int(d['offset']); raw=block[start:start+int(d['bytes'])]
            if hashlib.sha256(raw).hexdigest()!=d['sha256']: raise ValueError('Bad file '+f)
            lines=raw.decode().splitlines()
            if not 1<=min(byfile[f])<=max(byfile[f])<=len(lines): raise ValueError('Outside '+f)
            hashes[f]={'sha256':d['sha256'],'lines':len(lines)}
    if set(byfile)!=set(hashes): raise ValueError('Missing source files')
    return ids,hashes

def collect(root, db):
    files=[root/s for s in INPUTS]
    frozen=records(files[0])
    earlier={k:r for f in files[1:4] for k,r in records(f).items()}
    joints={r['junction']:r for r in json.loads(files[4].read_text(encoding='utf8'))}
    analogues={r['id']:r for r in json.loads(files[5].read_text(encoding='utf8'))}
    if set(frozen)!=set(earlier):raise ValueError('Ledger disagreement')
    sources=set((n,None) for n in OUTPUTS)
    rows=[]
    for key,d in frozen.items():
        r=earlier[key]
        supplement=key in EXTRA
        related=RELATED.get(key,[])
        if supplement:
            sides=EXTRA[key]
        elif d['kind']=='junction':
            pair=joints[d['name']]
            related=json.loads(pair['all_original_ids_json'])
            sides=[[(pair[side]['id'],pair[side]['line'])] for side in ('left','right')]
        else:
            sides=[[(int(k),None) for k in d[role].split()] for role in ('producer','consumer')]
        for side in sides:sources.update(side)
        if 'input' in r:
            body=r['input']+' '+r['derived']+' '+r['outstanding']
        elif key in NOTES: body=NOTES[key]
        elif r['v3_derived_at_stated_inputs']:body=r['v3_derived_at_stated_inputs']
        else:body=r['summary']
        status=d['v34a']
        if status=='open' and not d['remaining']: raise ValueError(key)
        row={'id':key,'kind':d['kind'],'name':d['name'],'status':status,'argument':body,
             'left':sides[0],'right':sides[1],'linked_cards':related,
             'pin_basis':'supplementary' if supplement else ('multi-anchor' if 'input' in r else 'register')}
        if key in LATER:row['later']=LATER[key]
        if key in analogues:
            a=analogues[key]
            row['historical_example']={k:a[k] for k in ('source','url','level','comparison')}
        if status=='open':row['remaining']=d['remaining']
        if 'source_passages' in r:row['passages']=r['source_passages']
        rows.append(row)
    ids,hashes=labels(db,sources,root)
    for row in rows:
        d=frozen[row['id']]
        if row['pin_basis']!='register':continue
        r=earlier[row['id']]
        for side,raw in zip(('left','right'),(r['source'],r['consumer_source']) if row['kind']=='operation' else (d['producer'],d['consumer'])):
            n,exact=row[side][0]
            label=ids[str(n)]
            f,L=unquote(raw).split('/src/')[-1].split('#L')
            if f!=label['file'] or int(L)!=(exact or label['line']): raise ValueError((row['id'],raw,n,label))
    direct={}
    for row in rows:
        if row['kind']=='operation' and row['pin_basis']=='register':
            a,b=row['left'][0][0],row['right'][0][0]
            edge=db.execute('select kind_mask from edges where prerequisite=? and consumer=?',(a,b)).fetchone()
            direct[row['id']]=edge[0] if edge else 0
    return {'release':PIN,'inputs':{p:hashlib.sha256((root/p).read_bytes()).hexdigest() for p in INPUTS},
            'rows':rows,'declarations':ids,'source_files':hashes,'pair_masks':direct}

if __name__=='__main__':
    a=argparse.ArgumentParser(description=__doc__)
    a.add_argument('workspace',type=Path,help='Original research workspace, with its archived report inputs, Lean index and rankings.sqlite')
    opt=a.parse_args()
    root=opt.workspace.resolve()
    db=sqlite3.connect((root/'analysis/results/rankings.sqlite').as_uri()+'?mode=ro',uri=True)
    data=collect(root,db)
    paths=graph_paths(db,set(map(int,data['declarations'])))
    data=json.loads(canonical(data));paths=json.loads(canonical(paths))
    print(audit(data,paths))
    db_check(data,paths,db)
    (HERE/'rows.json').write_text(canonical(data),encoding='utf8',newline='\n')
    (HERE/'paths.json').write_text(canonical(paths),encoding='utf8',newline='\n')
    render(data,paths,True)

