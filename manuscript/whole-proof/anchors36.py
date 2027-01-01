"""Join the 98 wider records with an empty old consumer field. No source grades change."""
from collections import Counter,defaultdict
from hashlib import sha256
from pathlib import Path
from urllib.parse import unquote
import csv,re,sys

HERE=Path(__file__).resolve().parent
if not (HERE/'receipts'/'whole35.csv').is_file():
    HERE=Path.cwd()
ROOT=HERE.parents[1]
PIN='b06ff6a84ac0d7c5124739227238281e86ac42fe'
REPO='https://github.com/leoask2002/Riemann-Hypothesis-a-Human-Centric-Proof-Analysis/blob/'+PIN+'/'
V3='proof-comprehension-v3/'
VIEWS={'V10':('01-one-zero','exponent-room.svg'),'V13':('04-geometric-comparison','chain-balance.svg'),
       'V16':('06-reconstruct','change-a-condition.html')}


def read(p):
    with p.open(encoding='utf-8',newline='') as f:
        return list(csv.DictReader(f,delimiter='\t' if p.suffix=='.tsv' else ','))


def contents(path):
    assert '..' not in Path(path).parts and not Path(path).is_absolute()
    return (ROOT/path).read_bytes()


def excerpt(path,start,end=None):
    end=start if end is None else end
    data=contents(path)
    lines=data.splitlines()
    assert 1<=start<=end<=len(lines),(path,start,end)
    portion=b'\n'.join(lines[start-1:end])
    assert portion.strip()
    return REPO+path+'#L'+str(start)+'-L'+str(end),sha256(data).hexdigest(),sha256(portion).hexdigest()


def span(key):
    file,lo,hi=re.fullmatch(r'(.+)#L(\d+)-L(\d+)',key).groups()
    return excerpt(file,int(lo),int(hi))


def heading(item):
    path=V3+item['v3_document']
    lines=contents(path).decode().splitlines()
    [at]=[n for n,s in enumerate(lines) if s.startswith('#') and s.strip('# ')==item['v3_heading']]
    end=next((n for n in range(at+1,len(lines)) if lines[n].startswith('#')),len(lines))
    return excerpt(path,at+1,end)[0]


def visual(k,description):
    if k in VIEWS:
        chapter,name=VIEWS[k]
        assert name in description
        path=V3+'chapters/'+chapter+'.md'
        [line]=[n for n,s in enumerate(contents(path).decode().splitlines(),1) if name in s]
        return excerpt(path,line)[0]
    if k=='V17':
        path='analysis/roadmap_v1/explorer/check.cjs'
        assert b'Order mismatch' in contents(path) and b'Bad route source' in contents(path)
        return excerpt(path,18,30)[0]
    if k=='V23':
        return ''
    figures=re.findall(r'`([0-9]{2}-[a-z-]+)-(\d+)\.svg`',description)
    assert figures,k
    ret=[]
    for chapter,n in figures:
        path=V3+'chapters/'+chapter+'.md'
        lines=contents(path).decode().splitlines()
        start=[i for i,line in enumerate(lines) if line=='```mermaid'][int(n)-1]
        end=lines.index('```',start+1)
        ret.append(excerpt(path,start+1,end+1)[0])
    return ' '.join(ret)


def run(out):
    R=HERE/'receipts'
    empty=[r for r in read(R/'whole35.csv') if not r['consumer']]
    assert len(empty)==len({r['id'] for r in empty})==98
    assert all(r['population']=='wider' and r['pool']=='wider-selected' for r in empty)
    wider=defaultdict(list)
    for row in read(R/'wider-targets.csv'):
        wider[row['id']].append(row)
    assert sum(map(len,wider.values()))==200 and len(wider)==197
    assert {k for k,v in wider.items() if len(v)>1}=={'C09','C10','C11'}
    lean=[r for v in wider.values() for r in v if r['source_span']]
    assert len({r['id'] for r in lean})==17 and len(lean)==20
    assert Counter(r['reach'] for r in lean)=={'in all five':14,'outside five':6}
    assert {r['id'] for r in empty}=={k for k,v in wider.items() if v[0]['wider_candidate']=='W'}
    methods={r['id']:r for t in ('early','later') for r in read(HERE/(t+'-methods.csv'))}
    pins={(r['id'],r['role']):r for r in read(R/'method-spans.csv')}
    assert len(pins)==109 and len(methods)==55
    hfile=V3+'checks/method-crosswalk.tsv'
    sfile=V3+'checks/study-crosswalk.tsv'
    assert sha256(contents(hfile)).hexdigest()=='0b96de88a48be3dfc9d0fbfa0362d143379d485ad7b12451c69a042548c1c4a3'
    assert sha256(contents(sfile)).hexdigest()=='9d13ac1d79d4e95189dbbfa94652e5d48b4293373616f86f383e2abfc8762769'
    hrows=read(ROOT/hfile)
    studies=read(ROOT/sfile)
    rows=[]
    for r in empty:
        k=r['id']
        group=wider[k]
        z=group[0]
        assert all(w['catalogue_span']==z['catalogue_span'] and w['scope']==z['scope'] for w in group)
        path,lo,hi=re.fullmatch(r'(.+)#L(\d+)-L(\d+)',z['catalogue_span']).groups()
        lines=contents(path).decode().splitlines()
        assert lines[int(lo)-1].startswith('## '+k)
        line=int(lo)+4
        description=lines[line-1]
        assert description.strip() and line<int(hi)
        a=dict(id=k,slot=r['slot'],application=r['application'],scope=z['scope'],
               catalogue=span(z['catalogue_span'])[0],proposal_or_example=excerpt(path,line)[0],
               description=description,status='unlocated',target='',consumer='',nearest='',inventory='',
               project_location='',project_status='',limit='',independent=r['independence'])
        if k.startswith('D'):
            method=methods[k]
            for role in ('target','consumer'):
                w=pins[k,role]
                assert method[role]==w['span']
                a[role],digest,part=span(method[role])
                assert (digest,part)==(w['file_sha256'],w['lines_sha256'])
            a.update(status='project pair',project_status=method['scope'],limit=method['limit'])
        elif z['scope']=='cluster':
            assert all(w['source_span'] and w['reach']==z['reach'] for w in group)
            a['target']=' '.join(w['source_span'] for w in group)
            if z['reach']=='in all five':
                assert all(w['nearest_span'] and w['own_mask']=='31' for w in group)
                a.update(status='structural only',nearest=' '.join(w['nearest_span'] for w in group),
                         limit='Nearest named use in the earlier graph. The exact historical inference is unverified.')
            else:
                assert all(not w['nearest_span'] for w in group)
                a.update(status='outside five',limit='No nearest consumer in the pinned five paths.')
        elif k[0] in 'HLS':
            if k[0]=='H':
                number=int(k[1:])
                item=hrows[number-1]
                assert item['family']=='Mathematical practice'
                ref=excerpt(hfile,number+1)[0]
            else:
                items=[(i,m) for i,m in enumerate(studies,2) if unquote(m['url'])==unquote(r['application'])]
                if items:
                    [(i,item)]=items
                    ref=excerpt(sfile,i)[0]
                else:
                    assert k in ('S01','S07','S10')
                    item=None
            if item:
                a.update(inventory=ref,project_location=heading(item),project_status=item['v3_status'],
                         limit=item['v3_feature_or_caution'])
            else:
                a['limit']='Catalogue design only. No matching study URL in the V3 study table.'
        elif k[0]=='V':
            a.update(project_location=visual(k,description),
                     limit='Figure source, reader link or interface check only. A downstream application is unverified.')
            if not a['project_location']:
                a['limit']='The catalogue describes the V1 central roadmap. The separate application is unlocated.'
        else:
            assert z['scope'] in ('alternative','discovery')
            a.update(target=z['original_target'],limit='External account or variant. No pinned release consumer established.')
        rows.append(a)
    tally=Counter(r['status'] for r in rows)
    contexts=Counter(r['id'][0] for r in rows if r['project_location'])
    assert tally=={'project pair':20,'structural only':9,'outside five':3,'unlocated':66}
    assert contexts=={'H':14,'L':25,'S':2,'V':9}
    assert sum(bool(r['consumer']) for r in rows)==20
    assert sum(len(r['nearest'].split()) for r in rows)==10
    assert all(r['independent']=='unverified' for r in rows)
    out.mkdir(exist_ok=True,parents=True)
    with (out/'anchors36.csv').open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,list(rows[0]),lineterminator='\n')
        w.writeheader()
        w.writerows(rows)
    print('98 wider applications',tally,'context only',contexts)


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    run(Path(sys.argv[1]))
