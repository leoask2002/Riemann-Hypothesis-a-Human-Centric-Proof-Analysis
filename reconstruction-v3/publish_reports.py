"""Render readable result, residual inventory and baseline-to-current decision register."""
import json
from build_ledgers import HERE, BASE, read_rows


def notion(page):
    return '[workspace reference]' + page.replace('-', '')


def write(name, paragraphs):
    (HERE / name).write_text('\n\n'.join(paragraphs) + '\n', encoding='utf-8')


def main():
    reg = json.loads((HERE / 'notion-report-index.json').read_text(encoding='utf-8'))
    route = json.loads((HERE / 'route-evidence.json').read_text(encoding='utf-8'))
    tables = [read_rows(HERE / (k + '-v3.csv')) for k in ('operations', 'junctions')]
    score = json.loads((HERE / 'scoreboard.json').read_text(encoding='utf-8'))
    def doc(name, title):
        return '[' + title + '](' + notion(reg[name]) + ')'
    def src(node, title=None):
        h = route['headers'][str(node)]
        return '[' + (title or h['name']) + '](' + h['source'] + ')'
    ops, joins = score['operations'], score['junctions']
    deltas = [[r for r in rows if r['v2_decision']=='open' and r['v3_decision']=='derived'] for rows in tables]
    changed = [r for t in tables for r in t if r['v2_decision']=='open']
    rows = {r['id']:r for r in changed}
    result = [
        '# Historical reconstruction of the five exports',
        'All five public statements follow from one fixed-observable window bound by the audited analytic argument. The pre-release reconstruction still lacks a proof of that common bound. The new results locate the problem more precisely on both the arithmetic and geometric sides. [Five released declarations](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Main.lean#L4) · Frozen baseline (workspace edition)',
        '| Inventory | Before | Current |\n|---|---:|---:|\n'
        +f'| Operations derived at their stated inputs | 42 / 63 | **{ops["derived"]} / 63** |\n| Open operation records | 20 | **{ops["open"]}** |\n| Scope correction | 1 | 1 |\n'
        +f'| Junctions derived at their stated inputs | 23 / 34 | **{joins["derived"]} / 34** |\n| Open junction records | 11 | **{joins["open"]}** |\n| Untested listed junctions | 0 | 0 |\n| Conditional analytic endpoints | 5 / 5 | 5 / 5 |\n| End-to-end historical reconstructions | 0 / 5 | **0 / 5** |',
        'All 31 formerly open records were re-examined. Newly derived operations are '+', '.join(r['id'] for r in deltas[0])+'. Newly derived junctions are '+', '.join(r['id'] for r in deltas[1])+'. An open operation and an open junction can name the same missing deduction. The ledger preserves both references.',
        'The source audit identified and derived one additional operation, R06, for the complex change in the theta-period constant across ranks and characters. The expanded inventory has 64 operations with '+str(score['expanded_operations']['derived'])+' derived, '+str(score['expanded_operations']['open'])+' open, and one scope correction. '+doc('r06-adjacent.md','R06 derivation and both original consumers'),
        '## The estimate shared by all five statements',
        'Fix a primitive character ψ and its level. For each sufficiently small ε>0 the construction needs one family, constants and arbitrarily late intervals [Y,Y^(3/2)] on which the same weighted prime-power observable satisfies G(y)≤y^(1/2+9ε) for every y in the interval. The geometric index may vary with y. The character, weighting and observable must stay fixed. When testing a zero of real part β>1/2 choose ε before the family so that 1/2+9ε<β. The direct analytic test also identifies an integrated upper bound on the positive part that would suffice. The unconditional prime number theorem and character averages checked do not deliver it for that fixed character. '+doc('direct-window.md','Direct test at the analytic consumer'),
        '## Where the reconstruction advances',
        'The prime-pair construction supplies one pair satisfying the simultaneous local and short-character-sum conditions. Definite unitary descent and forward base change identify one automorphic realization at the required places. An alternate published Galois representation theorem supplies the restricted row without repeating every internal congruence in G06. The dyadic and critical odd parts of the obstruction now meet their arithmetic budgets. On the other sign an integral special-value formula gives a single all-prime integer at each field and weight. Its uniform height has yet to be bounded. '+doc('host-pairs.md','Simultaneous prime pair')+' · '+doc('galois-review.md','Descent and local compatibility')+' · '+doc('host-fitting.md','The unresolved regulator estimate'),
        'For each fixed character datum, both theta periods define nonzero maps through the same irreducible quotient. A strict square-integrability estimate and a multiplicity-one argument on an auxiliary unitary group give one comparison scalar for every matched test. G21 supplies the integrable representative, and G22 transports the scalar to the maps used by the square comparison. This closes G19 and J17. R06 computes how the scalar varies when the data change. '+doc('theta-discrete.md','Full proof of the period comparison')+' · '+doc('g19-multiplicity-review.md','Spectral review')+' · '+doc('r06-adjacent.md','Adjacent-rank normalization'),
        'A two-ideal Hilbert Eisenstein series supplies the normalized toric valuation at all coefficient primes. G27 reconstructs finite valuation detection and the complex cusp metric on the same component. These steps make the geometric requirement in G31 more precise. A signed lower bound of weaker leading coefficient suffices at the slope consumer, but its error must hold at the prescribed weight and uniformly over the later covers. '+doc('chain-r02-closure.md','All-prime toric valuation')+' · '+doc('g27-frame-review.md','G27 frame comparison')+' · '+doc('chain-covolume.md','G31 finite-weight estimate'),
        'G06 reduces the entire integer family of Satake powers to finitely many normalized powers at each tested place. G25 reduces separation on each finite span of the prescribed rows to positivity of its restricted Gram matrix. Existence of the simultaneous approximants and positivity for the prescribed rows remain to be proved. '+doc('g06-finite-powers.md','Finite Satake test')+' · '+doc('g25-ggp.md','Restricted Gram matrix'),
        '## What a reader can claim',
        f'For the five exports of the pinned release, {ops["derived"]} of 63 recorded operations and {joins["derived"]} of 34 recorded junctions have manuscript-level derivations at the audited inputs using pre-release techniques. One additional operation, the adjacent-rank theta-period ratio, also has a derivation. Conditional on a bound on one fixed weighted prime sum on arbitrarily late windows, the analytic reconstruction reaches all five public statements. A uniform opposite-sign arithmetic estimate, nonvanishing of the prescribed tests, and integral estimates on the same admissible family remain unresolved in the historical reconstruction. Consequently this audit establishes no unconditional historical reconstruction of any of the five exports. An open entry supplies no inference of novelty or mathematical error in the release.',
        'The original 58-card whole-operation inventory still records 34 techniques with at least two earlier uses, 14 with one, and 10 with earlier constituent techniques. A modern deduction from older ingredients can close a local inference even when no earlier work made the same combination. A comparison with an earlier paper establishes author credit only when the release or author documents it. The release credits Claude with suggesting the square-root chain length. Historical atlas (workspace edition)',
        'The pass began on 29 November 2026 at 21:14 Berlin time. Reviewers were members of the same AI research team. The replay checked pinned source bytes, declaration relationships, the frozen baseline, and the five export cones. The mathematical arguments received manuscript-level review. No independent human certification or fresh Lean compilation was obtained.'
    ]
    write('results.md', result)
    briefs = [
        ('G06', 'Simultaneous approximation on the original route', 'G06, J09', 'G05 supplies the restricted row directly; this obligation survives for the internal released construction.'),
        ('G14', 'Opposite-sign obstruction on the moving abelian fields', 'G08, G13, G14, J09, J12, J14, G17, J16', 'A single integer at fixed field and weight is now available. Its uniform logarithmic height would suffice at the aggregate length consumer.'),
        ('G19', 'Two period maps on the same globally nonsplit target', 'G19, J17, G25', 'The same local constituents and their normalized vacua are necessary data. Global proportionality on every matched test is a further assertion.'),
        ('G25', 'Nonvanishing and quantitative testing on the restricted grid', 'G25, J18, G49', 'The common pair can be selected after the precise weak nonvanishing and factorization tests are available. Finite-dimensional separation alone does not provide them.'),
        ('G49', 'Realization of the common rational period maps', 'G49, G17, J16, J18, J20', 'Seven-stage record assembly and transport are formal. Rationality of the periods and control of the inverse evaluation map on the realized object require new evidence.'),
        ('G31', 'Uniform integral geometry at the chain weight', 'G31, G49, G17, J16, J20', 'The prescribed rank, model toric denominator and scalar optimization survive. The finite-weight degree and translating-word height estimates still enter before choosing the scale and index.'),
        ('G17', 'Uniform closure on the family selected at each scale', 'G17, J16; depends on G13, G14, G25, G31 and G49', 'The logical specialization to the chosen index is proved. This row records the same-data requirement on the preceding mathematical inputs. It adds no separate prime-pair or chain-length conjecture.')
    ]
    frontier = ['# The remaining implications and their consumers',
        'The entries below group repeated uses of the same mathematics. They can overlap. The two downloadable tables keep every original operation and junction identifier. Decision tables and executable replay (workspace edition)']
    for key,title,related,context in briefs:
        r = rows[key]
        if r['v3_decision'] != 'open':
            continue
        a,b = route['operation_and_junction_anchors'][key][:2]
        docs = r['v3_report_files'].split(' | ')
        frontier += ['## '+title, context+' Affected records include '+related+'.', '**First unsupported implication.** '+r['v3_outstanding'],
                     '**Alternate route tested.** '+r['v3_alternate_route']+' '+doc(docs[0],'Mathematical derivation')+((' · '+doc(docs[1],'Companion calculation')) if len(docs)>1 else '')+' · '+src(a,'Pinned producer '+str(a))+' → '+src(b,'Pinned consumer '+str(b))]
    frontier += ['## Adjacent-rank comparison resolved',
        'The two consumers have now been checked with the character phases and ideal factors. Across ranks and twists the normalized ratio is fixed by a single pair of real polynomial vectors. This removes R06 from the frontier. Rational identification of the period columns and control of their inverse lattices on the chosen designs still enter G49 and G31. '+doc('r06-adjacent.md','R06 derivation')+' · '+doc('host-realization.md','Rational realization')]
    frontier += ['## From the bound to the five declarations',
        'At an eligible scale x, use the index supplied by geometry and apply the universal arithmetic assertion at precisely that index. The field, character, finite set and weighted observable then agree. An independently justified bound of this strength would feed the signed moment at the required derivative order. A pole produced by an off-line zero of the fixed family contradicts that moment estimate. Primitive conductor descent, dual-character reflection and the explicit ζ exceptions give the public endpoints. Baseline analytic derivation (workspace edition) · '+src(552487,'Bound on the selected observable')+' · '+src(519471,'Whole-window consumer')+' · '+src(514633,'Common half-plane conclusion'),
        'The five exact exports are '+', '.join(src(i,route['headers'][str(i)]['name']) for i in route['exports'])+'.']
    write('frontier.md', frontier)
    cross = ['# Decisions on the 31 reopened records',
        'Each entry preserves its original producer and consumer, the new derivation, the first remaining implication where applicable and the mathematical reports. The two CSV files also include the 66 retained records, with their complete earlier decisions and original source links.']
    for r in changed:
        key = r['id']
        refs = r['v3_report_files'].split(' | ')
        anchors = route['operation_and_junction_anchors'][key]
        cross += ['## '+key+' · '+r['name'], '**'+r['v3_decision'].capitalize()+' at the reviewed interface.** '+r['v3_derived_at_stated_inputs']]
        if r['v3_decision']=='open':
            cross += ['**Still required.** '+r['v3_outstanding']]
        cross += [' → '.join(src(i,str(i)) for i in anchors)+' · '+doc(refs[0],'Detailed derivation')+((' · '+doc(refs[-1],'Companion')) if len(refs)>1 else '')]
    cross += ['## Supplementary operation R06', 'The additional derived operation is recorded outside the 31 reopened records and the frozen denominator of 63. '+doc('r06-adjacent.md','Adjacent ranks, twists and the two original consumers')]
    write('residual-decisions.md', cross)


if __name__ == '__main__':
    main()
