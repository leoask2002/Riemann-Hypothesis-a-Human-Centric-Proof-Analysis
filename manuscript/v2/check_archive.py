"""Authenticate the 14-part upstream archive and hash each cited line range, without extracting it."""
from pathlib import Path
import json, io, tarfile, gzip, hashlib, sys
D=Path(__file__).resolve().parent
expected='9631b4f020199e580ba86178cb56c6e9b09f690c2369a80dc4334aa93f49c7fc'
def check(parts):
    data=io.BytesIO()
    for i in range(1,15):
        data.write((parts/f'lean.tar.gz.part{i:02}').read_bytes())
    if hashlib.sha256(data.getbuffer()).hexdigest()!=expected:raise ValueError('Unexpected archive digest')
    data.seek(0)
    files={'lean/'+k:v for k,v in json.loads((D/'spans.json').read_text(encoding='utf8')).items()}
    seen=set();rows=[]
    with gzip.GzipFile(fileobj=data) as stream,tarfile.open(mode='r|',fileobj=stream,bufsize=1024*1024) as tar:
        for member in tar:
            if member.name not in files:continue
            if member.name in seen or not member.isfile():raise ValueError(member.name)
            seen.add(member.name)
            raw=tar.extractfile(member).read()
            r=files[member.name]
            lines=raw.splitlines(keepends=True)
            if len(lines)!=r['count'] or hashlib.sha256(raw).hexdigest()!=r['sha256']:raise ValueError(member.name)
            for ref in r['locations']:
                a,b=ref['lines'];chunk=b''.join(lines[a-1:b])
                if not chunk.strip() or not 1<=a<=b<=len(lines):raise ValueError((member.name,a,b))
                rows.append(f'{member.name}#{a}-{b} {hashlib.sha256(chunk).hexdigest()}')
    if seen!=set(files):raise ValueError('Incomplete archive')
    print('Archive SHA-256',expected)
    print('Pinned files',len(seen),'nonempty ranges',len(rows))
    print('Sorted source-span digest',hashlib.sha256('\n'.join(sorted(rows)).encode()).hexdigest())
if __name__=='__main__':check(Path(sys.argv[1]))
