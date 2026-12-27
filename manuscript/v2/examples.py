from pathlib import Path
from subprocess import run,PIPE
import sys, os
if not __debug__: raise RuntimeError("Run without -O")
root=Path(__file__).resolve().parent
checks="flexible-check arithmetic-replay arithmetic-window-bridge-check common-field-replay common-field-pages-replay arithmetic-cost-check trace-integer-check character-window-check character-window-history-check dyadic-page-replay theta-transport-check weighted-height-check chow-projection-replay odd-weight-replay".split()
for name in checks:
    res=run([sys.executable,'-B',str(root/'checks'/(name+'.py'))],cwd=root,stdout=PIPE,stderr=PIPE,encoding='utf-8',env={**os.environ,'PYTHONIOENCODING':'utf-8'})
    print('### '+name,flush=True)
    print(res.stdout.rstrip(),flush=True)
    if res.returncode:
        raise RuntimeError(name+' '+res.stderr)
    if not res.stdout.strip():
        raise ValueError('No evidence emitted for '+name)
print('Passed',len(checks),'finite test programs including their component checks.')
