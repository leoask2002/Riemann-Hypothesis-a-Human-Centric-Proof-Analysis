from pathlib import Path
from itertools import combinations
from collections import Counter
import csv, io, zipfile, shutil
import argparse
parser=argparse.ArgumentParser(description="Extract partition summaries from the released proof-analysis artifact")
parser.add_argument("repo",type=Path)
parser.add_argument("output",type=Path)
args=parser.parse_args()
r=args.repo/'analysis/clustering'
d=args.output
d.mkdir(exist_ok=True,parents=True)
def write_table(name, header, rows):
    with (d/name).open('w',encoding='utf-8',newline='') as stream:
        w=csv.writer(stream,lineterminator='\n');w.writerow(header);w.writerows(rows)
keys=['context','premises','heat','ward']
counts={pair:Counter() for pair in combinations(range(4),2)}
with zipfile.ZipFile(r/'cluster-reproduction-kit.zip') as outer:
    with zipfile.ZipFile(io.BytesIO(outer.read('analysis/clustering/statistical/output/statistical-memberships.zip'))) as inner:
        with inner.open('memberships.tsv') as src:
            for row in csv.DictReader(io.TextIOWrapper(src,encoding='utf-8'),delimiter='\t'):
                labels=[int(row[k+'_cluster']) for k in keys]
                for (i,j),table in counts.items():
                    if labels[i] and labels[j]:
                        table[labels[i],labels[j]]+=1
write_table('partition-contingencies.csv',['view1','view2','label1','label2','count'],
            ([keys[i],keys[j],u,v,n] for (i,j),cells in counts.items() for (u,v),n in sorted(cells.items())))
for file in ['model-selection.csv','independent-silhouette.csv']:
    shutil.copyfile(r/'statistical/output'/file,d/file)
