"""Read the extracted release by declaration name, ID or source suffix."""
import argparse
import sqlite3
import sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'reconstruction-v2'))
from replay_reconstruction import lines, rows, PROJECT, index

def connect():
    conn=sqlite3.connect((ROOT/'analysis/results/rankings.sqlite').resolve().as_uri()+'?mode=ro',uri=True)
    conn.row_factory=sqlite3.Row
    return conn

def main():
    p=argparse.ArgumentParser()
    p.add_argument('terms',nargs='+')
    p.add_argument('--kind',choices=['name','id','file','uses'],default='name')
    p.add_argument('--text',type=int,default=0)
    p.add_argument('--limit',type=int,default=22)
    p.add_argument('--from-line',type=int)
    args=p.parse_args()
    with connect() as db:
        for term in args.terms:
            if args.kind=='file':
                for path in [q[9:] for q in index if q.startswith('lean/src/') and q.endswith(term)][:args.limit]:
                    print(path)
                    if args.text:
                        lo=args.from_line or 1
                        print('\n'.join(f'{i} {s}' for i,s in enumerate(lines(path),1) if lo<=i<lo+args.text))
                continue
            if args.kind=='id':
                data=db.execute('select id,name,file,line from nodes where id=?',(int(term),))
            elif args.kind=='uses':
                data=db.execute('select n.id,n.name,n.file,n.line from edges e join nodes n on n.id=e.prerequisite where e.consumer=? order by n.name limit ?',(int(term),args.limit))
            else:
                data=db.execute('select id,name,file,line from nodes where name like ? order by length(name),name limit ?',('%'+term,args.limit))
            for r in data:
                print(*list(r),sep=' | ')
                if args.text:
                    lo=args.from_line or r['line']
                    print('\n'.join(f'{i} {s}' for i,s in enumerate(lines(r['file']),1) if lo<=i<lo+args.text))
if __name__=='__main__':
    main()
