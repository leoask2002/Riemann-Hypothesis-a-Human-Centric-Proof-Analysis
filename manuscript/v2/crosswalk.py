"""Build the cross-register comparison and replay the small endpoint graph. Python 3.11+."""
from pathlib import Path
from collections import Counter
import json, sys, csv, re
D=Path(__file__).resolve().parent
def read(f):
    return json.loads((D/f).read_text(encoding='utf8'))
def check(ok,what):
    if not ok:raise ValueError(what)
def lookup(dir):
    out={}
    for f in sorted((D/dir/'chapters').glob('*.md')):
        for k in re.findall(r'^## ([A-Z][\w-]+) ·',f.read_text('utf8'),flags=re.M):
            check(k not in out,'duplicate '+k)
            out[k]=f.relative_to(D).as_posix()
    return out
def comparison():
    ideas=read('ideas/catalogue.json')
    a={x['id']:x for x in ideas if x['scope']=='route'}
    b={x['id']:x for x in read('methods/register.json')}
    c={x['id']:x for x in read('route/rows.json')['rows']}
    check(len(ideas)==255 and len(a)==58 and a.keys()==b.keys() and len(c)==100,'ID sets')
    ia,ic=lookup('ideas'),lookup('route')
    check(set(ia)=={r['id'] for r in ideas} and set(ic)==set(c),'chapter headings')
    rows=[]; overlap=Counter()
    for k,m in b.items():
        i=a[k];r=c[k]
        check(i['title']==m['name'] and r['status']==m['status'],k+' name or local status')
        check(str(i['route']['input'])==m['prerequisite'] and str(i['route']['output'])==m['consumer'],k+' I/O mismatch')
        check(int(m['prerequisite']) in {x[0] for x in r['left']} and int(m['consumer']) in {x[0] for x in r['right']}, k+' proof anchors')
        match=len({z['url'] for z in i['sources']}&{z['url'] for z in m['comparisons']})
        overlap[match]+=1
        verdict='use' if i['verdict']=='Pre-existent' else 'parts'
        methods='methods/'+m['chapter']+'.md'
        check(('## '+k+' ') in (D/methods).read_text('utf8'),k+' methods chapter')
        rows.append(f"| **{k}** · {m['name']} | [{m['prerequisite']}]({m['producer_source']}) → [{m['consumer']}]({m['consumer_source']}) | {m['frozen']} | [{verdict}](../{ia[k]}) | [2](../{methods}) | {match} | [{m['status']}](../{ic[k]}) |")
    check(overlap=={2:33,1:13,0:12},'source URL overlap')
    body="""# One method, three records · all 58 selected operations

Follow the input and output declaration IDs to the formal source. Open **Inventory** for the idea and its two original comparisons, **Later pair** for the expanded applications and **Inference** for the local proof judgment. Search the opened chapter for the ID. The linked declarations delimit the role. Consult the route chapter for intervening wrappers or specializations.

**V1** counts comparable whole applications in the frozen study. **Inventory** distinguishes prior comparable use from components only. **Later pair** admits indirect parallels. **Shared URLs** counts exact URL strings common to the inventory pair and the later pair. The two lists share both strings in 33 rows, one in 13 and neither in 12. A change of URL alone cannot distinguish different works from different editions or section links. **Inference** is a conditional derivation at the given inputs, a remaining mathematical problem or a correction of scope.

| ID and operation | Formal input → use | V1 | Inventory | Later pair | Shared URLs | Inference |
|---|---|---:|---|---:|---:|---|
"""
    return body+'\n'.join(rows)+'\n'
def endpoints():
    with (D/'checks/endpoint-edges.tsv').open(encoding='utf8') as f:edges=list(csv.DictReader(f,delimiter='\t'))
    check(Counter(e['kind'] for e in edges)=={'type':7,'body':27,'both':7},'edge masks')
    check(Counter(e['projection'] for e in edges)=={'both graphs':36,'folded _proof_1':5},'owner projection')
    check(len({(e['producer'],e['consumer']) for e in edges})==41,'unique ordered edges')
    for exclude,expected,total,count in [('none',[6,7,5,15,8],27,41),('type',[6,6,2,12,6],23,31)]:
        groups=[];used=set()
        for end in range(1022210,1022215):
            seen={str(end)};old=set()
            while old!=seen:
                old=seen.copy()
                for e in edges:
                    if e['kind']!=exclude and e['consumer'] in seen:
                        seen.add(e['producer']);used.add((e['producer'],e['consumer']))
            groups.append(seen)
        check(list(map(len,groups))==expected and len(set.union(*groups))==total and len(used)==count,'endpoint replay')
    print('Conditional endpoint cut: 27 declarations, 41 pairs. Body projection: 23 declarations, 31 pairs.')
if __name__=='__main__':
    p=D/'report/matrix.md'; result=comparison()
    if '--write' in sys.argv:p.write_text(result,encoding='utf8',newline='\n')
    check(p.read_text('utf8')==result,'matrix stale')
    print('58 IDs agree across three registers. Producer, consumer and local status joins passed.')
    endpoints()
