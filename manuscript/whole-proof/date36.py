"""Exact-URL dating leads for the 94 undated wider W records in Review 35."""
import csv
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
YEAR = re.compile(r'\b(?:19|20)[0-9][0-9]\b')
GALLO = 'https://github.com/WaliDev/WALi-OpenNWA/blob/af9f5cafd7fa6c450fb21735a6528a1e7be05bbc/Doc/opennwa/df.bib#L2487-L2494'
PATHS = {
    'C10': ('https://annals.math.princeton.edu/2018/187-2/p03', '2018'),
    'C13': ('https://www.numdam.org/item/ASENS_1977_4_10_4_441_0/', '1977'),
    'C15': ('https://www.numdam.org/article/PMIHES_1965__25__5_0.pdf', '1965')
}


def read(path):
    with path.open(encoding='utf-8', newline='') as fp:
        return list(csv.DictReader(fp))


def run(out):
    # The row references use actual physical CSV line numbers, even for wrapped cells.
    papers = defaultdict(list)
    path = ROOT / 'cross-study-audit/update/historical-use-and-attribution.csv'
    with path.open(encoding='utf-8', newline='') as fp:
        reader = csv.DictReader(fp)
        _ = reader.fieldnames
        while True:
            first = reader.line_num + 1
            row = next(reader, None)
            if row is None:
                break
            for i in range(1, 5):
                url = row[f'source_{i}_url']
                if url:
                    ref = f'L{first}-L{reader.line_num}/{row["id"]}/source_{i}'
                    papers[url].append((ref, row[f'source_{i}_name']))
    indexes = defaultdict(list)
    files = sorted((ROOT / 'literature_understanding').glob('*.json'))
    assert len(files) == 7
    for p in files:
        for n, item in enumerate(json.loads(p.read_text(encoding='utf-8'))):
            for key, value in item.items():
                if isinstance(value, str) and value.startswith('https://'):
                    indexes[value].append((f'{p.name}[{n}].{key}', str(item['year'])))
    wider = [r for r in read(HERE/'receipts/whole35.csv') if r['population'] == 'wider']
    missing = [r for r in wider if not r['date']]
    assert len(wider) == 121 and len(missing) == 94
    rows = []
    for r in missing:
        k, u = r['id'], r['application']
        names, entries = papers[u], indexes[u]
        years = {y for _, name in names for y in YEAR.findall(name)}
        if k == 'V06':
            assert years == {'2020'} and 'PRISMA' in names[0][1]
            years.clear()
        db = {y for _, y in entries}
        assert all(YEAR.fullmatch(y) for y in db)
        prev = r['date_or_lead']
        path_year = ''
        if k in PATHS:
            expected_url, path_year = PATHS[k]
            assert u == expected_url
        candidates = (years | db | {prev[:4], path_year}) - {''}
        assert len(candidates) <= 1, (k, candidates)
        extra = ''
        if k in ('D19', 'D50'):
            assert candidates == {'1992'} and 'directed_hypergraphs_and_applications.pdf' in u
            extra = GALLO
            candidates.add('1993')
        if len(candidates) > 1:
            status, lead = 'conflict', ''
        elif not candidates:
            status, lead = 'unresolved', ''
        else:
            status = 'retained' if prev else ('journal path' if path_year else 'catalogue')
            lead = prev or next(iter(candidates))
        rows.append(dict(id=k, slot=r['slot'], application=u, original_date=r['date'],
                         lead_35=prev, basis_35=r['lead_basis'], catalogue_refs=' | '.join(t for t,_ in names),
                         catalogue_names=' | '.join(s for _,s in names), catalogue_years=' '.join(sorted(years)),
                         index_refs=' | '.join(t for t,_ in entries), index_years=' '.join(sorted(db)),
                         journal_path_year=path_year, contrary_reference=extra, years_considered=' '.join(sorted(candidates)),
                         lead_36=lead, status=status))
    totals = Counter(r['status'] for r in rows)
    assert totals == {'retained':48,'catalogue':31,'journal path':3,'conflict':2,'unresolved':10}
    print('Dating', totals)
    print('Exact matches and dates', {col:sum(bool(r[col]) for r in rows)
                                     for col in ('catalogue_refs','catalogue_years','index_refs','index_years')})
    for name, allowed in [('date only', set()), ('with earlier leads', {'retained'}),
                          ('with catalogue', {'retained','catalogue'}),
                          ('with path dates', {'retained','catalogue','journal path'})]:
        counts = Counter(r['id'] for r in wider if r['date'])
        counts.update(r['id'] for r in rows if r['status'] in allowed)
        print(name, sum(counts.values()), 'records, gaps', 197-len(counts), 197-sum(n>=2 for n in counts.values()))
    print('Unresolved', ' '.join(r['id'] for r in rows if r['status']=='unresolved'))
    out.mkdir(exist_ok=True, parents=True)
    with (out/'dating36.csv').open('w', encoding='utf-8', newline='') as f:
        writer = csv.DictWriter(f, list(rows[0]), lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)


if __name__ == '__main__':
    if not __debug__:
        raise ValueError('Enable assertions')
    run(Path(sys.argv[1]))
