"""Build the frozen-to-current crosswalk from explicitly recorded mathematical judgments."""
import csv
import json
from collections import Counter
from pathlib import Path


HERE = Path(__file__).resolve().parent
BASE = HERE.parent / 'reconstruction-v2'


def read_rows(path):
    with path.open(encoding='utf-8-sig', newline='') as stream:
        return list(csv.DictReader(stream))


def load(name):
    return json.loads((HERE / name).read_text(encoding='utf-8'))


def save_rows(name, rows):
    with (HERE / name).open('w', encoding='utf-8', newline='') as stream:
        writer = csv.DictWriter(stream, list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def build():
    route = load('route-evidence.json')
    extra = load('supplements.json')
    incoming = {}
    for group in ('host', 'chain', 'theta', 'galois'):
        data = load(f'{group}-decisions.json')
        assert data['release'] == route['release']
        for item in data['rows']:
            key = item['id']
            if key == 'G25/J18':
                # Auxiliary observation on two existing rows, never an extra observation.
                continue
            assert key not in incoming, key
            change = extra.get(key, {})
            incoming[key] = {
                'decision': change.get('decision') or item.get('decision') or item['after'],
                'derived': change.get('derived') or item['derived'],
                'remaining': change.get('remaining', item.get('remaining', item.get('first_unverified', ''))),
                'alternate': change.get('alternate') or item['alternate'],
                'credit': change.get('credit') or item.get('credit', 'No additional author credit established by this reconstruction.'),
                'documents': change.get('documents', [data.get('writeup', group + '.md')])
            }
    assert set(incoming) == set(route['operation_and_junction_anchors'])
    assert set(extra) <= set(incoming)
    assert len(incoming) == 31
    counts = {}
    history = {r['method_id']: r for r in read_rows(BASE / 'rh-methods.csv')}
    register = load('notion-report-index.json')
    for table, size in [('operations', 63), ('junctions', 34)]:
        rows = read_rows(BASE / (table + '-v2.csv'))
        assert len(rows) == len({r['id'] for r in rows}) == size
        for row in rows:
            key = row['id']
            prior = row.pop('decision')
            change = incoming.get(key)
            assert (prior == 'open') == bool(change)
            row['v2_decision'] = prior
            row['v3_decision'] = change['decision'] if change else prior
            row['v3_action'] = 're-examined' if change else 'carried forward from v2'
            row['v3_derived_at_stated_inputs'] = change['derived'] if change else ''
            row['v3_outstanding'] = (change['remaining'] or '') if change else ''
            row['v3_alternate_route'] = change['alternate'] if change else ''
            docs = change['documents'] if change else []
            for doc in docs:
                assert (HERE / doc).is_file(), doc
            row['v3_report_files'] = ' | '.join(docs)
            row['v3_report_pages'] = ' | '.join('[workspace reference]' + register[doc].replace('-', '') for doc in docs if doc in register)
            row['v3_shared_work_packages'] = ' '.join(k for k, v in route['shared_obligations'].items() if key in v)
            row['v3_pinned_anchor_ids'] = ' '.join(map(str, route['operation_and_junction_anchors'].get(key, [])))
            row['v3_author_credit'] = change['credit'] if change else 'See frozen report.'
            row['v3_documented_influence'] = 'No new dependency inferred from reconstruction. See credit and frozen report.'
            row['original_58_qualifying_uses'] = history.get(key, {}).get('qualifying_uses_bin', '')
            row['original_58_scope_of_match'] = history.get(key, {}).get('historical_limit', '')
        save_rows(table + '-v3.csv', rows)
        counts[table] = dict(Counter(r['v3_decision'] for r in rows))
    adjacent = load('adjacent-operation.json')
    assert adjacent['id'] == 'R06' and adjacent['status'] in {'derived','open'}
    adjacent['notion_page'] = '[workspace reference]'+register[adjacent['report']].replace('-','')
    save_rows('additional-operations-v3.csv', [adjacent])
    expanded = Counter(counts['operations'])
    expanded[adjacent['status']] += 1
    counts.update({
        'pin': route['release'], 'original_whole_operation_bins': dict(Counter(r['qualifying_uses_bin'] for r in history.values())),
        'revisited_rows': len(incoming), 'route_headers': route['header_count'],
        'ordered_reachability_tests': len(route['paths']),
        'reachable': sum(bool(v['nodes']) for v in route['paths'].values()),
        'conditional_exports': 5, 'unconditional_historical_export_derivations': 0,
        'untested_named_joins': 0, 'new_inventory_candidates_in_v3': 1,
        'supplementary_operations': {'R06': adjacent['status']},
        'expanded_operations': dict(expanded),
    })
    (HERE / 'scoreboard.json').write_text(json.dumps(counts, indent=2) + '\n', encoding='utf-8')
    return counts


if __name__ == '__main__':
    print(json.dumps(build(), ensure_ascii=False))
