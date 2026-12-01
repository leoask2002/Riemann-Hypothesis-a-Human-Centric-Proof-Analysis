"""Read the final ZIP and independently reproduce its two full flow tables in SQLite."""
import csv
import io
import json
import sqlite3
import zipfile
from pathlib import Path

HERE=Path(__file__).resolve().parent
DB=HERE.parents[1]/'results/rankings.sqlite'


def main():
    with sqlite3.connect(DB.resolve().as_uri()+'?mode=ro',uri=True) as db, zipfile.ZipFile(HERE/'joined-clustering-results.zip') as z:
        assert z.testzip() is None
        doc=json.load(z.open('integrated.json'))
        db.execute('PRAGMA temp_store=MEMORY')
        db.execute('CREATE TEMP TABLE tag(id INTEGER PRIMARY KEY,c INTEGER,target INTEGER, owner INTEGER)')
        with z.open('all-assignments.tsv') as stream:
            rows=csv.DictReader(io.TextIOWrapper(stream,encoding='utf8'),delimiter='\t')
            db.executemany('INSERT INTO tag VALUES(?,?,?,?)', ((int(r['node_id']),int(r['context_cluster']),int(r['five_target_mask']),int(r['pbs5'])) for r in rows))
        n=db.execute('SELECT COUNT(*) FROM tag').fetchone()[0]
        assert n==818755
        assert db.execute('SELECT COUNT(*) FROM nodes n LEFT JOIN tag t ON t.id=n.id WHERE (t.id IS NOT NULL) != n.is_theorem').fetchone()[0]==0
        assert db.execute('SELECT COUNT(*) FROM scores s JOIN tag t ON s.id=t.id WHERE s.target_mask!=t.target OR (t.owner>0)!=(t.target>0)').fetchone()[0]==0
        qry='''SELECT p.c,c.c,count(*),sum(p.target>0 AND c.target>0)
               FROM edges AS e JOIN tag AS p ON p.id=e.prerequisite JOIN tag AS c ON c.id=e.consumer
               WHERE e.kind_mask IN (2,3) GROUP BY p.c,c.c'''
        result=list(db.execute(qry));totals=[0,0]
        for a,b,release,target in result:
            assert a>0 and b>0
            for i,(scope,v) in enumerate([('release',release),('target_union',target)]):
                assert doc['flow'][scope]['matrix'][a-1][b-1]==v
                totals[i]+=v
        assert totals==[1699281,1346798] and len(result)==217
        actual=db.execute('SELECT owner,c,count(*) FROM tag WHERE owner>0 AND c>0 GROUP BY owner,c')
        for a,b,n in actual: assert doc['pbs_by_context'][a-1][b-1]==n
        checked=0
        for scope in doc['flow'].values():
            for key,(u,v) in scope['witnesses'].items():
                a,b=map(int,key.split(','));row=db.execute('SELECT p.c,c.c,e.kind_mask FROM edges e JOIN tag p ON p.id=e.prerequisite JOIN tag c ON c.id=e.consumer WHERE e.prerequisite=? AND e.consumer=?',(u,v)).fetchone()
                assert row[0:2]==(a,b) and row[2]&2
                checked+=1
        print(json.dumps({'matched_project_theorems':818755,'matching_full_cells':217,'matching_witnesses':checked,'edge_totals':totals}))


if __name__=='__main__': main()
