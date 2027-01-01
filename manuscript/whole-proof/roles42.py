"""Reconcile last-input readings and recompute selection from supplier sets."""
import argparse
from collections import Counter, defaultdict
import csv
from itertools import combinations
from pathlib import Path
from roles41 import (HERE, RECEIPTS, KEY, READING, INVENTORY, LINK, ROLES,
                     graph_path, load_graph, key, read, require)


def write(out, name, rows, columns=None):
    with (out / (name+'.csv')).open('w', newline='', encoding='utf-8') as stream:
        writer = csv.DictWriter(stream, fieldnames=columns or list(rows[0]), lineterminator='\n',
                                extrasaction='ignore')
        writer.writeheader()
        writer.writerows(rows)


def selection(nodes, inventory, edges, out):
    # A first meeting requires two suppliers which no single input already reaches.
    # Recompute from the graph alone, including nodes absent from joins38.csv.
    supp = {c: set(n['suppliers'].split()) for c,n in nodes.items()}
    all_rows, other, totals = [], [], Counter()
    sites = set()
    revisited = []
    # Arbitrary reaches need not obey the one-input characterization.
    example = [set(s) for s in ('ab','c','ac','bc')]
    require(all(any({a,b}<=w for w in example) for a in 'ab' for b in 'c') and
            not any(set('abc')<=w for w in example), 'Counterexample changed')
    for c in sorted(nodes, key=int):
        inputs = sorted(nodes[c]['inputs'].split(), key=int)
        if len(inputs)<2:
            continue
        first = Counter()
        for u,v in combinations(inputs,2):
            i,j = supp[u],supp[v]
            if i==j:
                why = 'equal'
            elif i<j or j<i:
                why = 'contained'
            else:
                count = sum(not any(a in supp[t] and b in supp[t] for t in inputs)
                            for a in i-j for b in j-i)
                why = 'first' if count else 'covered'
            covering = [t for t in inputs if (i|j)<=supp[t]]
            require(bool(covering)==(why!='first'), f'Single input test failed at {c,u,v}')
            k = c,u,v
            require((why=='first')==(k in inventory), f'Selection disagrees at {k}')
            if why=='first':
                row = inventory[k]
                require(count==int(row['direct'])+int(row['indirect']), str(k))
            else:
                known = sum((c,t) in edges for t in (u,v))
                other.append(dict(meeting=c,input1=u,input2=v,reason=why,known_roles=known,
                                  cover=covering[0]))
                if why=='covered' and known==2:
                    t=covering[0]
                    revisited.append(dict(meeting=c,input1=u,input2=v,role1=edges[c,u],
                        role2=edges[c,v],cover=t,cover_name=nodes[t]['name'],caller=nodes[c]['url'],
                        target1=nodes[u]['url'],target2=nodes[v]['url'],cover_span=nodes[t]['url']))
            first[why]+=1
        totals.update(first)
        if first['first']:
            sites.add(c)
        all_rows.append(dict(meeting=c,mask=nodes[c]['mask'],inputs=len(inputs),pairs=sum(first.values()),
                             selected=first['first'],equal=first['equal'],contained=first['contained'],
                             covered=first['covered'],other=sum(first.values())-first['first']))
    require((len(all_rows),len(sites),sum(totals.values()),len(other))==(667,58,11755,11425),
            'Graph screening population changed')
    write(out,'screen42',all_rows)
    write(out,'outside42',other)
    require(len(revisited)==27 and Counter(r['cover'] for r in revisited)==
            {'1045946':1,'1143840':22,'1159276':2,'1268098':2}, 'Revisited pairs changed')
    write(out,'revisited42',revisited)
    print('Direct pairs by supplier relation', totals, 'other by known roles',
          Counter(r['known_roles'] for r in other))
    print('Other pairs at selected sites',sum(r['meeting'] in sites for r in other),
          'callers with other pairs',len({r['meeting'] for r in other}))


def run(out,graph):
    out.mkdir(parents=True, exist_ok=True)
    nodes = load_graph(graph_path(out,graph))
    inventory = read(RECEIPTS/'inputs40.csv', INVENTORY)
    pending = read(RECEIPTS/'pending41.csv')
    prev = read(RECEIPTS/'roles41.csv') + read(RECEIPTS/'further41.csv')
    old = {key(r):r for r in prev}
    new = {}
    for name,total,sites in [('early42',24,14),('middle42',30,15),('link42',27,13),('late42',24,11)]:
        table = read(HERE/(name+'.csv'), KEY+READING)
        group = set(map(key,table))
        require(len(table)==total and len({k[0] for k in group})==sites, name)
        require(list(map(key,table))==[key(r) for r in pending if key(r) in group], name)
        for line,r in enumerate(table,2):
            require(key(r) not in new and None not in r and all(x.strip() for x in r.values()), name)
            new[key(r)] = dict(r,reading=f'{name}.csv#L{line}')
    require(len(old)==len(prev)==225 and len(new)==len(pending)==105 and
            not (old.keys() & new.keys()) and old.keys()|new.keys()==set(map(key,inventory)),
            'Invalid partition')
    for r in pending:
        for role in ('role1','role2'):
            require(r[role] in ('pending',new[key(r)][role]), str(key(r)))
    pairs, fresh, edges, kinds = [], [], {}, defaultdict(set)
    for line,r in enumerate(inventory,2):
        c,i,j = k = key(r)
        require(int(i)<int(j) and {i,j}<=set(nodes[c]['inputs'].split()), str(k))
        note = old[k] if k in old else new[k]
        for node,field in [(c,'user'),(i,'name1'),(j,'name2')]:
            d = nodes[node]
            m = LINK.fullmatch(d['url'])
            require(m and int(m[1])<=int(m[2]) and d['mask']=='31' and d['name']==r[field], str(k))
        for n,target in enumerate((i,j),1):
            role = note[f'role{n}']
            require(role in ROLES and edges.setdefault((c,target),role)==role, str(k))
            kinds[target].add(role)
        row = dict(r, **{f:note[f] for f in READING},reading=note['reading'],
                   inventory=f'receipts/inputs40.csv#L{line}',mask=nodes[c]['mask'],
                   caller=nodes[c]['url'],target1=nodes[i]['url'],target2=nodes[j]['url'])
        if k in old:
            require(row==old[k], str(k))
        else:
            fresh.append(row)
        pairs.append(row)
    require((len(pairs),len({c for c,_ in edges}),len(edges),len(kinds))==(330,58,235,175),
            'Unexpected pair population')
    counts = Counter(edges.values())
    require(counts==dict(apply=104,relay=58,unused=20,type=19,projection=18,definition=9,bundle=7),
            'Role counts changed')
    write(out,'roles42',fresh,list(prev[0]))
    write(out,'all-pairs42',pairs,KEY+['path_pairs','reading']+READING)
    write(out,'edges42',[dict(meeting=c,dependency=t,role=role,caller=nodes[c]['name'],
                              name=nodes[t]['name'],consumer=nodes[c]['url'],target=nodes[t]['url'])
                         for (c,t),role in sorted(edges.items(),key=lambda kv:tuple(map(int,kv[0])))])
    print('Last pairs and sites',len(fresh),len({r['meeting'] for r in fresh}),counts)
    print('Distinct inputs, changing roles',len(kinds),sum(len(v)>1 for v in kinds.values()))
    for what,rows in [('all',pairs),('new',fresh),('both applied',[r for r in pairs
                           if r['role1']==r['role2']=='apply']),('unused',[r for r in pairs
                           if 'unused' in (r['role1'],r['role2'])])]:
        print(what,len(rows),sum(int(r['path_pairs']) for r in rows))
    selection(nodes,{key(r):r for r in pairs},edges,out)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('out',type=Path)
    parser.add_argument('--graph',type=Path)
    args=parser.parse_args()
    run(args.out,args.graph)
