"""Build a compact native Notion exhibit of complete, exact example contexts."""
import argparse
import json
import sqlite3
from pathlib import Path
import pandas as pd
from validate_and_rank import read_sets


def run(dbpath,folder):
    run=json.loads((folder/'verification-and-examples.json').read_text(encoding='utf-8'))
    heads=pd.read_csv(folder/'theorem-context.tsv',sep='\t').set_index('node_id')
    source=sqlite3.connect((dbpath/'rankings.sqlite').resolve().as_uri()+'?mode=ro',uri=True)
    pairs=[];all_ids=set()
    for mode,idxs in [('premises',[0,2]),('users',[0])]:
        column='premise_class' if mode=='premises' else 'user_class'
        examples=[run[mode]['examples'][i] for i in idxs]+[run[mode]['weight_only_example']]
        if mode=='premises':
            examples.append({'a':{'id':1022210},'b':{'id':1022211},'weighted':1})
        groups={int(heads.at[ex[side]['id'],column]) for ex in examples for side in ('a','b')}
        sets={g:set(v) for g,v in enumerate(read_sets(folder/(mode+'.bin'))) if g in groups}
        for ex in examples:
            a,b=ex['a']['id'],ex['b']['id']
            sa=sets[heads.at[a,column]];sb=sets[heads.at[b,column]]
            xs=[sorted(sa-sb),sorted(sa&sb),sorted(sb-sa)]
            pairs.append({'d':mode,'a':a,'b':b,'w':ex['weighted'],'groups':xs})
            all_ids.update([a,b]);all_ids.update(sa|sb)
    files=[]; fids={}; nodes={}
    for i in sorted(all_ids):
        name,path,line=source.execute('select name,file,line from nodes where id=?',(i,)).fetchone()
        if path not in fids:
            fids[path]=len(files);files.append(path)
        nodes[i]=[name,fids[path],line]
    data=json.dumps({'pairs':pairs,'files':files,'nodes':nodes},ensure_ascii=False,separators=(',',':')).replace('<','\\u003c')
    html=(Path(__file__).parent/'lens.html').read_text(encoding='utf-8').replace('DATA_JSON',data)
    out=folder/'proof-context-lens.html';out.write_text(html,encoding='utf-8')
    print(json.dumps({'examples':len(pairs),'different_linked_nodes':len(nodes),'bytes':out.stat().st_size}))
    assert out.stat().st_size<=200*1024
    source.close()


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('results',type=Path);p.add_argument('output',type=Path)
    a=p.parse_args();run(a.results,a.output)
