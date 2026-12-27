"""Verify this companion with Python 3.11+. No network calls or proof builds."""
from pathlib import Path
import argparse, hashlib, json, os, subprocess, sys, re
D=Path(__file__).resolve().parent
def run(*args):
    cp=subprocess.run([sys.executable,'-B',*map(str,args)],cwd=D,check=True,encoding='utf-8',
                      stdout=subprocess.PIPE,env={**os.environ,'PYTHONIOENCODING':'utf-8'})
    return cp.stdout
def inventory():
    return {p.relative_to(D).as_posix():hashlib.sha256(p.read_bytes()).hexdigest()
            for p in sorted(D.rglob('*')) if p.is_file() and p.name!='release.json'
            and '__pycache__' not in p.parts and p.suffix in ('.md','.py','.json','.txt','.tsv')}
def main():
    if not __debug__ or sys.version_info<(3,11):raise RuntimeError('Use Python 3.11+ without -O')
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--repo',type=Path)
    p.add_argument('--record',action='store_true')
    a=p.parse_args()
    f=D/'release.json'
    files=inventory()
    if not a.record:
        recorded=json.loads(f.read_text('utf8'))
        if files!=recorded:raise ValueError('Files changed: '+str([k for k in set(files)|set(recorded) if files.get(k)!=recorded.get(k)]))
    for name in files:
        if not name.endswith('.md'):continue
        s=(D/name).read_text('utf8')
        for link in re.findall(r'\]\(([^ \n)]+)\)',s):
            if link.startswith(('https://','http://','#','mailto:')):continue
            dest=((D/name).parent/link.split('#')[0]).resolve()
            if not dest.is_relative_to(D) or not dest.exists():raise ValueError((name,link))
        if s.count('$$')%2:raise ValueError('unpaired display '+name)
    if a.repo:
        root=a.repo.resolve()
        print(run('ideas/build.py','--check','--operations',root/'data/operations.csv').strip())
        print(run('methods/check.py','--repo',root).strip())
    else:
        print(run('ideas/build.py','--check').strip())
        print(run('methods/check.py').strip())
    for script in ('route/verify.py','crosswalk.py','check_spans.py'):
        print(run(script).strip())
    results=run('examples.py')
    if not results.rstrip().endswith('Passed 14 finite test programs including their component checks.'):raise ValueError('Finite tests incomplete')
    print(results.strip().splitlines()[-1])
    if len(list((D/'notes').glob('*.md')))!=49:raise ValueError('Chapter count')
    if files!=inventory():raise ValueError('Verification modified the inputs')
    if a.record:f.write_text(json.dumps(files,sort_keys=True,indent=2)+'\n',encoding='utf8',newline='\n')
    print('Integrity and structural checks passed for',len(files),'files. No new Lean replay or proof claim.')
if __name__=='__main__':main()
