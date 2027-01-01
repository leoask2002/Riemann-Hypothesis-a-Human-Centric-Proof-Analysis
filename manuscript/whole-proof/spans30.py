"""Join the analytics table by file, name and span. The two ID spaces are different."""
from pathlib import Path
from tempfile import TemporaryDirectory
import csv
import re
import sys
import zipfile
from bridge import AUDIT, ZIPHASH
from paths import check, connection

HERE=Path(__file__).resolve().parent
ref=re.compile(r'\[(\d+)\]\((https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/(.*?)#L(\d+)-L(\d+))\)')


def run(work,out):
    db=connection(work)
    archive=AUDIT/'rh-backwards-audit.zip'
    check(archive,ZIPHASH)
    with TemporaryDirectory() as tmp, zipfile.ZipFile(archive) as z:
        for i in (1,2):
            z.extract(f'declarations-{i}.csv.gz',tmp)
        db.execute("""create table b as select declaration_id, name, file, line, export_mask
                      from read_csv(?,quote='"',escape='"',
                      types={'operation_occurrences':'varchar','pilot_disposition':'varchar'})""",
                      [str(Path(tmp)/'declarations-*.csv.gz')])
    rows=[]
    for line in (HERE/'analytic26.md').read_text().splitlines():
        if not re.match(r'^\| A\d\d \|',line):
            continue
        tag=line.split('|')[1].strip()
        data=[]
        for decl,url,path,lo,hi in ref.findall(line):
            [(name,file,start,fold)]=db.execute('select name,file,line,export_mask from b where declaration_id=?',[int(decl)]).fetchall()
            candidates=db.execute("""select id,name,start_line,end_line,thm_mask from k
                where aux_rule='self' and file=? and (name=? or ends_with(name,'.0.'||?))""",
                ['src/'+file,name,name]).fetchall()
            assert len(candidates)==1,(tag,decl,name,candidates)
            k,full,x,y,mask=candidates[0]
            data.append((int(decl),k,name,start,fold,mask,url))
            assert file==path and x<=int(lo)<=int(hi)<=y,(tag,file,start,x,y,lo,hi,full)
        assert len(data)==2,(tag,len(data))
        p,c=(v[1] for v in data)
        via=' '.join(sorted({a for a, in db.execute('select via from e where src_id=? and dst_id=?',[c,p]).fetchall()}))
        rows.append([tag,*data[0],*data[1],via or 'no direct reference'])
    assert len(rows)==21
    assert all(x[-1]=="value" and x[5]==x[6] and x[12]==x[13] for x in rows)
    assert len({(x[2],x[9]) for x in rows})==20
    print('Masks differing',[(x[0],x[5:7],x[12:14]) for x in rows if x[5]!=x[6] or x[12]!=x[13]])
    print('Direct',[(x[0],x[-1]) for x in rows if x[-1]!='value'])
    with (out/'spans30.csv').open('w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(['id']+[p+'_'+k for p in ('target','consumer') for k in
            ('declaration','kernel','name','archive_start','folded_mask','theorem_mask','url')]+['direct_via'])
        w.writerows(rows)


if __name__=='__main__':
    if not __debug__:
        raise ValueError('Enable assertions')
    run(*map(Path,sys.argv[1:]))
