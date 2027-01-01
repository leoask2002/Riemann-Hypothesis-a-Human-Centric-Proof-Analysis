"""Reconcile the full unassigned queue, all individually archived pairs and the 34 fixed tests."""
from pathlib import Path
from collections import Counter
import csv,sys,json,zipfile
import duckdb
from bridge import AUDIT,ZIPHASH
from paths import check

HERE=Path(__file__).resolve().parent
def read(path):
    with path.open(newline='') as f:return list(csv.DictReader(f))

def run(env,out):
    if not __debug__:raise ValueError('Enable assertions')
    a=AUDIT/"rh-backwards-audit.zip"
    check(a,ZIPHASH)
    with zipfile.ZipFile(a) as z:
        old=json.loads(z.read('graph-receipt.json'))
    db=duckdb.connect()
    db.sql("set threads=3")
    for v,f in [('old',env/'reconcile'),('before',env/'credits'),('now',out/'credits'),
                  ('d',out/'all-declarations'),('q',out/'queue')]:
        db.read_parquet(str(f)+'.parquet').create_view(v)
    db.read_csv(str(AUDIT/'explicit-pairs.csv'),header=True).create_view('xp')
    db.read_csv(str(out/'source-roles.csv'),header=True).create_view('r')
    db.sql('create table known as select producer,consumer from old union select producer,consumer from xp')
    def one(q):return db.sql(q).fetchone()
    assert one('select count(*) from old')==(806998,)
    assert one('select count(*) from xp')==(2345,)
    assert one('select count(*) from known')==(807670,)
    for x,y in [('known','now'),('now','known'),('before','now')]:
        assert one(f'select count(*) from {x} anti join {y} using(producer,consumer)')==(0,)
    assert one('select count(*) from now')==(807670,)
    assert one('select count(*) from before join r using(producer,consumer)')==(0,)
    assert one('select count(*),countif(pending),countif(consumer_mask>0 and input_mask>0) from r')[:2]==(361,345)
    assert one('select count(*) from d')==(old['declarations_unassigned_to_operations'],)
    assert one("select count(*) from q where source_scope='pending'")==(0,)
    db.sql("""select role,count(*) as pairs,countif(pending) as declarations,
         countif(input_mask>0) as environment_input,countif(consumer_mask>0) as environment_consumer,
         countif(coalesce(kernel_input>0 and kernel_consumer>0,false)) as both_kernel_nodes,
         countif(alternatives>1) as multiple_candidates from r group by all order by role""").write_csv(
         str(out/'source-totals.csv'),header=True)
    db.sql("select source_scope,count(*) as records from d group by all order by 1").write_csv(
         str(out/'source-scopes.csv'),header=True)
    assert old['union_pairs']-807670==7389975
    assert Counter(t['role'] for t in read(out/'source-roles.csv'))=={
        'direct':69,'mediated':160,'shared input':71,'other proof body':20,'unreferenced simp helper':41}
    # Preserve the 68 original leads, and only aggregate explicitly graded applications
    # against the same registered test. A citation for a smaller step stays separate.
    earlier=read(HERE/'receipts/env-junctions.csv')
    new=read(HERE/'transfers-sixteen-uses.csv')
    assert len(earlier)==34 and sum(int(r['old_leads']) for r in earlier)==68
    assert {r['id'] for r in earlier if r['local']=='open'}=={'J09','J12','J14','J16','J18','J20'}
    assert len(new)==5 and set(v['id'] for v in new)<set(r['id'] for r in earlier)
    for row in earlier:
        adds=[v for v in new if v['id']==row['id']]
        whole=[v['application'] for v in adds if v['assessment']=='W']
        row['whole_sources']=' '.join(row['whole_sources'].split()+whole)
        row['whole_15_16']=int(row.pop('new_whole'))+len(whole)
        row['parts_15_16']=int(row.pop('new_constituents'))+len(adds)-len(whole)
        row['limitation']={'J26':'Exterior exclusion only. Independence unverified.',
            'J24':'Induction at regular points. Guard implication and factor check implicit. No primitive estimate.'}.get(
                row['id'],'No whole comparison at the stated test in reviews 15 and 16.')
    assert {r['id']:r['whole_15_16'] for r in earlier if r['whole_15_16']}=={'J26':2,'J24':1}
    with (out/'source-junctions.csv').open('w') as f:
        writer=csv.DictWriter(f,earlier[0].keys(),lineterminator='\n')
        writer.writeheader()
        writer.writerows(earlier)
    print('803528 structural dispositions. 807670 pairs individually recorded. 7389975 outside those registers.')
    print('34 compatibility tests. Two covered at stated scope. Six locally open.')

if __name__=='__main__':run(*map(Path,sys.argv[1:]))
