"""Build and verify the native ZIPs. The TSV files are UTF-8 with LF newlines."""
import argparse
import csv
import hashlib
import json
import sqlite3
from pathlib import Path
import zipfile


def digest(path):
    with path.open('rb') as f: return hashlib.file_digest(f,'sha256').hexdigest()


def main(src,out):
    db=sqlite3.connect((src/'rankings.sqlite').resolve().as_uri()+'?mode=ro',uri=True)
    paths={}
    with (out/'nodes.tsv').open('w',encoding='utf-8',newline='') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n')
        w.writerow(['node_id','name','file_id','line','five_target_mask'])
        for i,name,path,line,mask in db.execute('select n.id,n.name,n.file,n.line,s.target_mask from nodes n join scores s using(id) where n.is_theorem=1 order by n.id'):
            fi=paths.setdefault(path,len(paths))
            w.writerow((i,name,fi,line,mask))
    with (out/'paths.tsv').open('w',encoding='utf-8',newline='') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(['file_id','path']);w.writerows((i,p) for p,i in paths.items())
    code=Path(__file__).resolve().parent
    bundles={'theorem-contexts':[out/i for i in ['theorem-context.tsv','premises-classes.tsv','users-classes.tsv','premises-neighbors.tsv','users-neighbors.tsv','premises-weighted-neighbors.tsv','users-weighted-neighbors.tsv']],
        'overlapping-families':[out/i for i in ['families-with-weights.tsv','community-membership.tsv','strongest-family.tsv']],
        'theorem-source-index':[out/'nodes.tsv',out/'paths.tsv']}
    kits=['contexts.py','Join.cs','join.ps1','validate_and_rank.py','publish_data.py','README.md','lookup.py']
    meta=['counts.json','premises-join.txt','users-join.txt','premises-weighted-join.txt','users-weighted-join.txt','communities-counts.txt','verification-and-examples.json']
    manifests={}
    for name,files in bundles.items():
        zip_file=out/(name+'.zip')
        with zipfile.ZipFile(zip_file,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as target:
            for p in files: target.write(p,p.name)
        with zipfile.ZipFile(zip_file) as check: assert check.testzip() is None
        assert zip_file.stat().st_size<20*1024**2
        manifests[zip_file.name]={'sha256':digest(zip_file),'bytes':zip_file.stat().st_size,'files':{p.name:digest(p) for p in files}}
    (out/'manifest.json').write_text(json.dumps(manifests,indent=2),encoding='utf-8')
    with zipfile.ZipFile(out/'overlap-reproducibility.zip','w',zipfile.ZIP_DEFLATED,compresslevel=6) as target:
        for path in [*(code/f for f in kits),*(out/f for f in meta),out/'manifest.json']: target.write(path,path.name)
    with zipfile.ZipFile(out/'overlap-reproducibility.zip') as check: assert check.testzip() is None
    db.close();print(json.dumps({k:v['bytes'] for k,v in manifests.items()}))


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('results',type=Path);p.add_argument('output',type=Path)
    a=p.parse_args();main(a.results,a.output)
