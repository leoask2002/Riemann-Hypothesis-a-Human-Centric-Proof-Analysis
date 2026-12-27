"""Check every explicit upstream Lean line range in the text, using the source census or source tree."""
import argparse, csv, hashlib, json, re
from pathlib import Path
from urllib.parse import unquote
D=Path(__file__).resolve().parent
PIN='40e56bab026552e089d7afcfeff08d2defb9c005'
PAT=re.compile(PIN+r'/([^ \t\n"<>()#]+\.lean)#L(\d+)(?:-L?(\d+))?')
def spans():
    got={}
    for f in sorted(D.rglob('*')):
        if f.suffix not in ('.md','.json') or f.name in ['spans.json','release.json']:continue
        for path,lo,hi in PAT.findall(f.read_text('utf-8')):
            key=unquote(path)
            a,b=int(lo),int(hi or lo)
            if not (1<=a<=b and key.startswith('src/') and '..' not in Path(key).parts):raise ValueError((path,a,b))
            got.setdefault(key,{}).setdefault((a,b),set()).add(f.relative_to(D).as_posix())
    return {key:[{'lines':list(pair),'records':sorted(refs)} for pair,refs in sorted(groups.items())] for key,groups in sorted(got.items())}
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--census',type=Path)
    p.add_argument('--lean-root',type=Path)
    p.add_argument('--write',action='store_true')
    args=p.parse_args()
    loc=spans()
    if args.write and not args.census:p.error('--write requires the original file census')
    target=D/'spans.json'
    if args.census:
        with args.census.open(encoding='utf-8') as fh:
            records={r['archive_path'].removeprefix('lean/'):r for r in csv.DictReader(fh,delimiter='\t') if r['archive_path'].removeprefix('lean/') in loc}
        if set(records)!=set(loc):raise ValueError(sorted(set(loc)-set(records)))
        snapshot={k:{'sha256':records[k]['sha256'],'count':int(records[k]['physical_lines']),'locations':v} for k,v in loc.items()}
        if args.write:target.write_text(json.dumps(snapshot,ensure_ascii=False,sort_keys=True,indent=1)+'\n',encoding='utf8',newline='\n')
    stored=json.loads(target.read_text('utf8'))
    if args.census and snapshot!=stored:raise ValueError('Census differs')
    if {k:v['locations'] for k,v in stored.items()}!=loc:raise ValueError('Pinned locations have changed')
    for path,rec in stored.items():
        if any(x['lines'][1]>rec['count'] for x in rec['locations']):raise ValueError((path,rec['count'],rec['locations']))
        if args.lean_root:
            raw=(args.lean_root/path).read_bytes()
            if hashlib.sha256(raw).hexdigest()!=rec['sha256']:raise ValueError(path)
            if any(not b''.join(raw.split(b'\n')[a-1:b]).strip() for a,b in (x['lines'] for x in rec['locations'])):raise ValueError('Blank range '+path)
    print(sum(map(len,loc.values())),'unique pinned ranges across',len(loc),'Lean files. Source bytes checked:',bool(args.lean_root))
if __name__=='__main__':main()
