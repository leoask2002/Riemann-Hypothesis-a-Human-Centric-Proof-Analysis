"""Read the three Notion data ZIPs directly. Example: python lookup.py . --node 1022210."""
import argparse
import csv
import io
import sys
from pathlib import Path
import zipfile


def rows(archive,name):
    with zipfile.ZipFile(archive) as z,z.open(name) as raw,io.TextIOWrapper(raw,encoding='utf-8',newline='') as f:
        yield from csv.DictReader(f,delimiter='\t')


def main(folder,node,family):
    contexts=folder/'theorem-contexts.zip'
    families=folder/'overlapping-families.zip'
    index=folder/'theorem-source-index.zip'
    links={}
    if node is not None:
        record=next((r for r in rows(contexts,'theorem-context.tsv') if int(r['node_id'])==node),None)
        if record is None: raise SystemExit('No theorem/lemma with that project ID.')
        links[node]='requested theorem'
        for mode,col in [('premises','premise_class'),('users','user_class')]:
            gid=record[col]
            span=next(r for r in rows(contexts,mode+'-classes.tsv') if r['class']==gid)
            print(mode, 'class',gid, 'context size',span['context_size'], 'same-class rows',span['member_count'])
            if gid=='0': print('No eligible neighbors in this direction.')
            for token in span['sorted_context_node_ids'].split(): links[int(token)]=mode
            for name in [mode+'-neighbors.tsv',mode+'-weighted-neighbors.tsv']:
                neighbors=[r for r in rows(contexts,name) if gid in (r['class_a'],r['class_b'])]
                print(name, len(neighbors),'qualifying nearby classes:',[(r['class_b'] if r['class_a']==gid else r['class_a']) for r in neighbors])
        info=next(r for r in rows(families,'strongest-family.tsv') if int(r['node_id'])==node)
        print('family ranking',info)
        print('all family IDs',[r['community'] for r in rows(families,'community-membership.tsv') if r['premise_class']==record['premise_class']])
    if family is not None:
        info=next((r for r in rows(families,'families-with-weights.tsv') if int(r['community'])==family),None)
        if info is None: raise SystemExit('No family with that ID.')
        print(info)
        for key in ['premise_a','premise_b']: links[int(info[key])]='shared prerequisite'
        groups={r['premise_class'] for r in rows(families,'community-membership.tsv') if int(r['community'])==family}
        for r in rows(contexts,'theorem-context.tsv'):
            if r['premise_class'] in groups: links[int(r['node_id'])]='family member'
    files={r['file_id']:r['path'] for r in rows(index,'paths.tsv')}
    for item in rows(index,'nodes.tsv'):
        nodeid=int(item['node_id'])
        if nodeid in links: print(nodeid,links[nodeid],item['name'],files[item['file_id']],item['line'],sep='\t')


if __name__=='__main__':
    # Lean identifiers contain subscripts and mathematical Unicode, including on Windows.
    if hasattr(sys.stdout,'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8')
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('folder',type=Path)
    mode=p.add_mutually_exclusive_group(required=True);mode.add_argument('--node',type=int);mode.add_argument('--family',type=int)
    a=p.parse_args();main(a.folder,a.node,a.family)
