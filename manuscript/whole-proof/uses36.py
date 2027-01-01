"""Separate graph proximity, a type obligation, a forwarding step and an applied use."""
from collections import Counter
from pathlib import Path
import csv,sys
from paths import connection

ROOT=Path(__file__).resolve().parent
URL='https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/'
USES={
 233345:(233346,'Forward multiplication closure. The cell construction consumes it on a conjugated factor.'),
 1271649:(1271650,'Apply the center theorem to an ideal selected by lying over.'),
 571321:(571322,'Retain a uniform bound in Bdd.sum.'),
 1249487:(1249488,'Recover the chosen functions from their sections to prove generation pointwise.'),
 217728:(217729,'Supply the signed inert-prime bound as the second member of a pair.'),
 1021391:(1021393,'Given existence, identify every other candidate lowest K-type with the chosen one.'),
 654846:(1046422,'Package multiplicity one and uniqueness in the published statement.'),
 921023:(921283,'Pass the degree statement into globalCores. This is packaging.'),
 749336:(749339,'DegreeFacts is the proposition being proved. Follow its proof to sizesSup.'),
 553152:(553359,'Rewrite evaluations at zero displacement back to the maximizing frame in no_pos_max.'),
 831366:(831373,'Provide smoothness of the descended form in the codomain of annMap.'),
 1398762:(1428795,'Rewrite both composite pullbacks in the reversed order to use compatibility.'),
 1382003:(1382004,'Fix the coset factor under right translation in a smooth tensor.'),
 1411304:(1411305,'Specialize the scalar ring in additive cohomology vanishing to the base field.')
}
FOLLOW={233346:(233349,276,'isUpUni_mul'),749339:(936431,31,'degreeFacts_statement')}


def run(lean,work,out):
    db=connection(work)
    def declaration(k):
        [(name,p,a,b,m)]=db.execute("""select name,file,start_line,end_line,thm_mask from k
                     where id=? and aux_rule='self'""",[k]).fetchall()
        assert m==31 and p.startswith('src/')
        lines=(lean/p).read_text().splitlines()
        assert 1<=a<=b<=len(lines)
        return name,URL+p[4:]+'#L'+str(a)+'-L'+str(b),lines
    def edge(i,j):
        [(mode,)]=db.execute('select via from e where src_id=? and dst_id=?',[j,i]).fetchall()
        assert mode==('type' if i==749336 else 'value')
        return mode
    result=[]
    with (ROOT/'receipts/wider-targets.csv').open(newline='') as f:
        for r in csv.DictReader(f):
            if not r['nearest_span']:
                continue
            i=int(r['main_id'])
            j,role=USES[i]
            a,target,_=declaration(i)
            b,consumer,_=declaration(j)
            assert (target,consumer)==(r['source_span'],r['nearest_span']),(i,target,consumer)
            follow=''
            if j in FOLLOW:
                k,n,t=FOLLOW[j]
                _,follow,lines=declaration(k)
                assert t in lines[n-1] and edge(j,k)=='value'
            result.append(dict(id=r['id'],supplier=i,receiver=j,via=edge(i,j),name=a,target=target,
                       user=b,consumer=consumer,follow=follow,role=role,mask=31))
    assert {r['supplier'] for r in result}==USES.keys()
    assert len(result)==14 and len({r['id'] for r in result})==12
    print('Wider placements',Counter(r['via'] for r in result),'and two subsequent value uses')
    with (out/'uses36.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(result[0]),lineterminator='\n')
        w.writeheader()
        w.writerows(result)


if __name__=='__main__':
    if not __debug__:
        raise ValueError('Enable assertions')
    run(*map(Path,sys.argv[1:4]))
