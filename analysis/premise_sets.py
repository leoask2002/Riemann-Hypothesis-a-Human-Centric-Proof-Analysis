"""Summarize the directed hyperedge formed by each declaration's reference set."""
import argparse
import csv
import json
import sqlite3
from pathlib import Path

import numpy as np


def summarize(results, destination):
    destination.mkdir(parents=True, exist_ok=True)
    database = sqlite3.connect((results / 'rankings.sqlite').resolve().as_uri() + '?mode=ro', uri=True)
    database.row_factory = sqlite3.Row
    consumers = np.load(results / 'dest.npy', mmap_mode='r')
    flags = np.load(results / 'edge_kind_mask.npy', mmap_mode='r')
    offsets = np.load(results / 'offsets.npy', mmap_mode='r')
    n = len(offsets) - 1
    width = np.bincount(consumers, minlength=n)
    type_size = np.bincount(consumers[(flags & 1) != 0], minlength=n)
    body_size = np.bincount(consumers[(flags & 2) != 0], minlength=n)
    theorem_ids = np.fromiter((r[0] for r in database.execute('select id from nodes where is_theorem=1 order by id')), dtype=np.int32)
    report = {}
    for label, ids in [('whole release', np.arange(n)), ('theorems and lemmas', theorem_ids)]:
        sizes = width[ids]
        top = ids[np.argsort(-sizes, kind='stable')[:10]]
        report[label] = {'nodes': len(ids), 'empty': int((sizes == 0).sum()),
            'singleton': int((sizes == 1).sum()), 'multiple': int((sizes > 1).sum()),
            'at_least_ten': int((sizes >= 10).sum()), 'edges': int(sizes.sum()),
            'percentiles_nearest_rank': {str(p): int(np.quantile(sizes, p / 100, method='inverted_cdf')) for p in (50, 75, 90, 95, 99, 100)},
            'widest': [dict(database.execute('select id, name, file, line, kind from nodes where id=?', (int(i),)).fetchone(),
                          width=int(width[i]), type=int(type_size[i]), body=int(body_size[i])) for i in top]}
    selected = ['Formalism.BasicNotions.D7', 'Formalism.BasicNotions.Ranks', 'GlobalTheory.LocalData.isLocalField',
                'UpperTheory.FinalTheorems.everyCharacter_of_row', 'UpperTheory.Gal.Int.galoisLocalGlobalStrong_recParameter']
    stats = {}
    for name in selected:
        row, = database.execute('select id from nodes where name=?', (name,))
        i = row[0]
        stats[name] = consumers[offsets[i]:offsets[i + 1]]
    report['co_use'] = []
    for i, left in enumerate(selected):
        for right in selected[i + 1:]:
            common = np.intersect1d(stats[left], stats[right], assume_unique=True)
            report['co_use'].append({'left': left, 'right': right, 'both_used_by': len(common),
                'jaccard': len(common) / (len(stats[left]) + len(stats[right]) - len(common))})
    report['headline'] = []
    query = '''select n.id,n.name,e.kind_mask from edges e join nodes n on n.id=e.prerequisite
               where e.consumer=? order by n.id'''
    for row in database.execute("select id,name from nodes where file='Main.lean' and kind='theorem' order by id"):
        report['headline'].append({'target': row['name'], 'premises': [dict(r) for r in database.execute(query, (row['id'],))]})
    assert width.sum() == len(consumers) and np.array_equal(width, type_size + body_size - np.bincount(consumers[flags == 3], minlength=n))
    (destination / 'premise_sets.json').write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding='utf-8')
    with (destination / 'width_distribution.csv').open('w', newline='', encoding='utf-8') as out:
        writer = csv.writer(out)
        writer.writerow(['number_of_distinct_internal_prerequisites', 'all_consumers', 'theorem_lemma_consumers'])
        all_counts = np.bincount(width)
        theorem_counts = np.bincount(width[theorem_ids], minlength=len(all_counts))
        writer.writerows((w, int(count), int(theorem_counts[w])) for w, count in enumerate(all_counts) if count)
    database.close()


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('results', type=Path)
    parser.add_argument('destination', type=Path)
    args = parser.parse_args()
    summarize(args.results, args.destination)
