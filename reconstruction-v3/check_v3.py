"""Replay version-three crosswalk, compiled dependency paths and pinned source headers."""
import argparse
import collections
import csv
import hashlib
import json
import sqlite3
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
PIN = '40e56bab026552e089d7afcfeff08d2defb9c005'
DB_HASH = 'aec73f1b3024beb2e60fe1d362c97fe7eb0e9c1933875a454d4a4c4188e62875'


def digest(file):
    h = hashlib.sha256()
    with file.open('rb') as stream:
        for data in iter(lambda: stream.read(1048576), b''):
            h.update(data)
    return h.hexdigest()


def read_csv(path):
    with path.open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))


def validate(tables, baseline, routes, score):
    assert routes['release'] == score['pin'] == PIN
    residual = set()
    for table, expected in [('operations', 63), ('junctions', 34)]:
        current, frozen = tables[table], baseline[table]
        assert len(current) == len(frozen) == expected
        assert len({r['id'] for r in current}) == expected
        assert [r['id'] for r in current] == [r['id'] for r in frozen]
        for row, old in zip(current, frozen):
            key = row['id']
            for field, val in old.items():
                assert row['v2_decision' if field == 'decision' else field] == val, (key, field)
            if old['decision'] == 'open':
                residual.add(key)
                assert row['v3_decision'] in {'derived', 'open'}
                assert row['v3_report_files'] and row['v3_derived_at_stated_inputs']
                assert row['v3_decision'] != 'open' or row['v3_outstanding']
                assert row['v3_alternate_route'] and row['v3_report_pages']
                assert list(map(int, row['v3_pinned_anchor_ids'].split())) == routes['operation_and_junction_anchors'][key]
                for doc in row['v3_report_files'].split(' | '):
                    assert (HERE / doc).is_file(), doc
            else:
                assert row['v3_decision'] == old['decision']
        assert dict(collections.Counter(r['v3_decision'] for r in current)) == score[table]
    assert len(residual) == 31 and residual == set(routes['operation_and_junction_anchors'])
    assert residual == set().union(*map(set, routes['shared_obligations'].values()))
    assert routes['exports'] == list(range(1022210, 1022215))
    assert routes['header_count'] == len(routes['headers']) == score['route_headers']
    for ns in routes['operation_and_junction_anchors'].values():
        for start in ns:
            for target in routes['exports']:
                seq = routes['paths'][f'{start}>{target}']['nodes']
                assert seq[0] == start and seq[-1] == target
    for pair, path in routes['paths'].items():
        nodes = path['nodes']
        assert all(str(n) in routes['headers'] for n in nodes)
        assert len(path['mask']) == max(0, len(nodes) - 1)
        if nodes:
            assert pair == f'{nodes[0]}>{nodes[-1]}'
    assert score['original_whole_operation_bins'] == {'0': 10, '1': 14, '2+': 34}
    extension = json.loads((HERE/'adjacent-route.json').read_text(encoding='utf-8'))
    assert extension['pin'] == PIN and extension['id'] == 'R06' and extension['frozen_rows'] == 63
    assert score['new_inventory_candidates_in_v3'] == 1
    additional, = read_csv(HERE/'additional-operations-v3.csv')
    assert additional['id'] == 'R06' and additional['consumer_ids'] == '555072 555558'
    assert (HERE/additional['report']).is_file() and additional['notion_page'].startswith('[workspace reference]')
    assert score['supplementary_operations'] == {'R06':additional['status']}
    expanded = collections.Counter(score['operations'])
    expanded[additional['status']] += 1
    assert score['expanded_operations'] == dict(expanded)
    assert all(extension['exports_by_anchor'][k] == routes['exports'] for k in ('555558','555072'))
    assert extension['exports_by_anchor']['247090'] == []


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--database', type=Path)
    parser.add_argument('--archive', type=Path)
    parser.add_argument('--receipt', type=Path)
    args = parser.parse_args()
    assert bool(args.database) == bool(args.archive)
    tables = {t: read_csv(HERE / (t + '-v3.csv')) for t in ['operations', 'junctions']}
    baseline = {t: read_csv(HERE.parent / 'reconstruction-v2' / (t + '-v2.csv')) for t in tables}
    routes = json.loads((HERE / 'route-evidence.json').read_text(encoding='utf-8'))
    score = json.loads((HERE / 'scoreboard.json').read_text(encoding='utf-8'))
    validate(tables, baseline, routes, score)
    controls = {}
    import copy
    for label in ['changed_frozen_field', 'missing_row', 'changed_pinned_endpoint', 'false_promotion']:
        ts, rs = copy.deepcopy(tables), copy.deepcopy(routes)
        if label == 'changed_frozen_field':
            ts['operations'][0]['name'] = 'altered'
        elif label == 'missing_row':
            ts['operations'].pop()
        elif label == 'changed_pinned_endpoint':
            rs['exports'][0] += 1
        else:
            next(r for r in ts['operations'] if r['v3_decision'] == 'open')['v3_decision'] = 'derived'
        try:
            validate(ts, baseline, rs, score)
        except AssertionError:
            controls[label] = 'rejected'
        else:
            raise RuntimeError(label)
    result = {'pin': PIN, 'ledger_counts':score, 'negative_controls':controls}
    if args.database:
        assert digest(args.database) == DB_HASH
        db = sqlite3.connect(args.database.resolve().as_uri() + '?mode=ro', uri=True)
        db.row_factory = sqlite3.Row
        arcs = set()
        for path in routes['paths'].values():
            nodes = path['nodes']
            for a, b, mask in zip(nodes, nodes[1:], path['mask']):
                assert db.execute('select kind_mask from edges where prerequisite=? and consumer=?', (a,b)).fetchone()[0] == mask
                arcs.add((a,b))
        for hid, h in routes['headers'].items():
            real = dict(db.execute('select id,name,file,line from nodes where id=?', (int(hid),)).fetchone())
            assert all(h[k] == v for k,v in real.items())
        # Read the individually hashed original source files, including an exact line check.
        from inspect_release import lines, index, PROJECT
        assert json.loads((PROJECT / 'receipt.json').read_text(encoding='utf-8'))['project'] == PIN
        files = sorted({h['file'] for h in routes['headers'].values()})
        archive = zipfile.ZipFile(args.archive)
        with archive.open('project/files.tsv') as file:
            archived = {r['path']: r for r in csv.DictReader((l.decode('utf-8') for l in file), delimiter='\t')}
        source_blocks = {int(index['lean/src/' + f]['block']) for f in files}
        for i in source_blocks:
            name = f'blocks/{i:03}.xz'
            assert archive.read('project/' + name) == (PROJECT / name).read_bytes()
        for h in routes['headers'].values():
            path = h['file']
            assert archived['lean/src/' + path]['sha256'] == index['lean/src/' + path]['sha256']
            assert lines(path)[h['line']-1] == h['header']
        result['compiled_checks'] = dict(database_sha256=DB_HASH, unique_arcs=len(arcs), headers=len(routes['headers']), source_files=len(files), archive_blocks=len(source_blocks))
        result['compiled_checks']['positive_routes'] = sum(bool(p['nodes']) for p in routes['paths'].values())
        adjacent = json.loads((HERE/'adjacent-route.json').read_text(encoding='utf-8'))
        for pair, path in adjacent['paths'].items():
            nodes = path['nodes']
            assert pair == f'{nodes[0]}>{nodes[-1]}' and len(path['edge_masks']) == len(nodes)-1
            for a,b,mask in zip(nodes,nodes[1:],path['edge_masks']):
                assert db.execute('select kind_mask from edges where prerequisite=? and consumer=?',(a,b)).fetchone()[0] == mask
        for key, header in adjacent['headers'].items():
            row = db.execute('select file,line,name from nodes where id=?',(int(key),)).fetchone()
            assert all(row[k] == header[k] for k in row.keys())
            assert lines(row['file'])[row['line']-1] == header['text']
        result['supplementary_R06'] = {'paths':len(adjacent['paths']), 'headers':len(adjacent['headers']), 'compared_export_ids':routes['exports']}
        result['compiled_checks']['scope'] = 'Saved positive witnesses replayed. Negative reachability was recomputed by route_audit.py. No Lean rebuild.'
    out = json.dumps(result, indent=2, ensure_ascii=False) + '\n'
    if args.receipt:
        args.receipt.write_text(out, encoding='utf-8')
    print(out)


if __name__ == '__main__':
    main()
