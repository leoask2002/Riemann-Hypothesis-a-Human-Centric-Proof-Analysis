"""Check the named field projections in review 45 using only the pinned release."""
import argparse
import csv
import re
import subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
PIN = '40e56bab026552e089d7afcfeff08d2defb9c005'
BASE = 'src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/'
HREF = 'https://github.com/leanprover-community/riemann-hypothesis/blob/' + PIN + '/'


def check(repo):
    def lines(file, a, b):
        data = subprocess.check_output(['git', '-C', str(repo), 'show', PIN + ':' + BASE + file + '.lean'])
        return '\n'.join(data.decode().splitlines()[a-1:b])

    def fields(file, a, b, sep=' :'):
        return re.findall(r'^  (\w+)' + sep, lines(file, a, b), re.M)

    with (HERE / 'packets45-uses.csv').open(encoding='utf-8', newline='') as f:
        uses = list(csv.DictReader(f))
    with (HERE / 'blind44.csv').open(encoding='utf-8', newline='') as f:
        blind = {r['id']: r for r in csv.DictReader(f)}
    assert [r['id'] for r in uses] == ['B44-' + x for x in '078 081 085 119 120 121 123'.split()]
    for r in uses:
        original = blind[r['id']]
        assert r['target'] == HREF + original['target']
        expected = BASE + 'ShapeOf.lean#L24-L25' if r['id'] == 'B44-085' else original['consumer']
        assert r['consumer'] == HREF + expected

    slices = [(22, 43, 25, 26, 14), (44, 64, 26, 29, 16), (65, 90, 30, 30, 16)]
    all_fields = []
    for a, b, c, d, n in slices:
        declared = fields('Hyps', a, b)
        used = re.findall(r'\bh\.(\w+)', lines('ShapeOf', c, d))
        assert len(declared) == n and set(declared) <= set(used)
        all_fields.extend(declared)
    assert len(set(all_fields)) == 46
    assert set(re.findall(r'\bh\.(\w+)', lines('ShapeOf', 25, 30))) == set(all_fields)
    assert lines('ShapeOf', 25, 25).count('h.σ') == 6
    assert 'DefiniteSideCondition' in lines('ShapeOf', 24, 24)
    assert 'SelectionDefiniteRows DR' in lines('Hyps', 64, 64)
    cols = fields('SquareIntegrableColumnsTied', 28, 49)
    assert len(cols) == 20
    assert cols == fields('ServTIff', 23, 43, ' :=') == fields('DIVRecBridgeSel', 58, 79)
    rows = fields('CountsIrreducibilityConstants', 35, 44)
    assert len(rows) == 9
    assert rows == fields('IndefiniteRealisationChoice', 71, 80)
    assert rows == re.findall(r'\ba\.(\w+)', lines('ShapeOf', 29, 29))
    assert ', d⟩' in lines('ShapeOf', 29, 29)
    assert '.1.miStar' in lines('SelectionClosedOfWuDecay', 43, 43)
    print('7 references, 46 record fields, 6 selection projections, 20 column fields, 9 bounds and the definite conjunct')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('release', type=Path, help='local clone of the Lean release with the pinned commit')
    check(parser.parse_args().release)
