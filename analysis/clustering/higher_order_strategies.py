"""Count recurrent sets of two to five direct theorem premises on the archived release."""
import argparse
import csv
import hashlib
import itertools
import json
import math
from collections import Counter, defaultdict
from pathlib import Path


def read_classes(path):
    with path.open(encoding='utf-8') as stream:
        for row in csv.DictReader(stream, delimiter='\t'):
            items = tuple(map(int, row['sorted_context_node_ids'].split()))
            assert len(items) == int(row['context_size'])
            yield int(row['class']), int(row['member_count']), items


def main(source):
    thresholds = (20, 40, 80)
    minimum = thresholds[0]
    pair_support = {}
    neighbors = defaultdict(set)
    with (source / 'families-with-weights.tsv').open(encoding='utf-8') as f:
        for r in csv.DictReader(f, delimiter='\t'):
            support = int(r['theorem_members'])
            if support >= minimum:
                a, b = sorted((int(r['premise_a']), int(r['premise_b'])))
                pair_support[a, b] = support
                neighbors[a].add(b)
    anchors = set(itertools.chain.from_iterable(pair_support))
    weights = []
    postings = defaultdict(set)
    exposure = Counter()
    eligible = Counter()
    for group, weight, items in read_classes(source / 'premises-classes.tsv'):
        assert group == len(weights)
        weights.append(weight)
        for a in anchors.intersection(items):
            postings[a].add(group)
        for k in range(2, 6):
            if len(items) >= k:
                eligible[k] += weights[group]
                exposure[k] += weights[group] * math.comb(len(items), k)
    assert group + 1 == len(weights)
    counts = Counter()
    closed = Counter()
    pair_partners = defaultdict(set)
    for a, b in pair_support:
        pair_partners[a].add(b)
        pair_partners[b].add(a)
    best = {}
    supports = {}
    covered = defaultdict(set)
    def walk(items, groups, future):
        total = sum(weights[g] for g in groups)
        if len(groups) < 2 or total < minimum:
            return
        k = len(items)
        if k == 2:
            assert total == pair_support[items]
        supports[items] = total
        key = (-total, items)
        if k not in best or key < best[k][0]:
            best[k] = (key, sorted(groups))
        is_closed = not any(groups <= postings[c] for c in pair_partners[items[0]].difference(items))
        for threshold in thresholds:
            if total >= threshold:
                counts[threshold, k] += 1
                closed[threshold, k] += is_closed
                covered[threshold, k].update(groups)
        if k == 5:
            return
        for c in sorted(future):
            walk((*items, c), groups & postings[c], future & neighbors.get(c, set()))
    for (a, b) in sorted(pair_support):
        walk((a, b), postings[a] & postings[b], neighbors[a] & neighbors.get(b, set()))
    assert counts[minimum, 2] == len(pair_support)
    witness_families = []
    for k, ((neg_support, items), groups) in sorted(best.items()):
        face_counts = []
        for face in itertools.combinations(items, k - 1):
            if len(face) > 1:
                face_counts.append(supports[face])
            else:
                face_counts.append(sum(weights[g] for g in postings[face[0]]))
        witness_families.append({
            'arity': k, 'anchors': items, 'heads': -neg_support,
            'contexts': len(groups), 'face_supports': face_counts,
            'min_completion': -neg_support / max(face_counts),
            'max_completion': -neg_support / min(face_counts),
        })
    file_witnesses = [Counter() for _ in witness_families]
    group_to_best = defaultdict(list)
    for j, (_, groups) in enumerate(best[k] for k in sorted(best)):
        for g in groups:
            group_to_best[g].append(j)
    with (source / 'nodes.tsv').open(encoding='utf-8') as sources, (source / 'theorem-context.tsv').open(encoding='utf-8') as contexts:
        files = csv.DictReader(sources, delimiter='\t')
        links = csv.DictReader(contexts, delimiter='\t')
        for node, row in zip(files, links, strict=True):
            assert node['node_id'] == row['node_id']
            for j in group_to_best.get(int(row['premise_class']), ()):
                file_witnesses[j][int(node['file_id'])] += 1
    for w, by_file in zip(witness_families, file_witnesses):
        assert sum(by_file.values()) == w['heads']
        w['files'] = len(by_file)
        w['largest_file_heads'] = max(by_file.values())
        w['heads_outside_largest_file'] = w['heads'] - w['largest_file_heads']
    files = ['premises-classes.tsv','families-with-weights.tsv','nodes.tsv','theorem-context.tsv']
    return {
        'version': '40e56bab026552e089d7afcfeff08d2defb9c005',
        'sha256': {name: hashlib.sha256((source / name).read_bytes()).hexdigest() for name in files},
        'population': sum(weights), 'distinct_complete_contexts_including_empty': len(weights),
        'heads_with_at_least_k_distinct_filtered_premises': eligible,
        'incidences_if_all_subsets_enumerated': exposure,
        'families': [{'min_heads': t, 'k': k, 'families': counts[t,k], 'closed': closed[t,k],
                      'unique_heads_in_any': sum(weights[g] for g in covered[t,k])}
                     for t in thresholds for k in range(2,6)],
        'highest_head_support_per_arity_lexicographic_tiebreak': witness_families,
    }


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source', type=Path, help='directory containing the four archived TSV tables')
    parser.add_argument('result', type=Path)
    args = parser.parse_args()
    args.result.write_text(json.dumps(main(args.source), indent=2) + '\n', encoding='utf-8')
