"""Render the decision records and pinned sources for the versioned Notion edition."""
import json
from replay_reconstruction import HERE, ROOT, PIN, rows

def get(filename):
    return json.loads((HERE/filename).read_text(encoding='utf-8'))

def source(node):
    url='https://github.com/leanprover-community/riemann-hypothesis/blob/'+PIN+'/src/'+node['file']+'#L'+str(node['line'])
    return '['+node['name']+' · '+str(node['id'])+']('+url+')'

def save(name, sections):
    (HERE/(name+'.md')).write_text('\n\n'.join(sections)+'\n',encoding='utf-8')

evidence={r['id']:r for r in get('operation-evidence.json')}
notes=get('geometric-decisions.json')
supplements = {
    "geometry-hosts": [
        ("G02–G03", "42726b72ec8781479b68e3e913104f25", "The ray-class calculation supplies the uniform prime norms. The congruence-pair test isolates the weighted estimates still needed for the chosen pair."),
        ("G07 and R05", "42726b72ec8781dab43ccb7c05d55a97", "The two original G07 lines reuse G05’s local compatibility. The residual matrix span has its own producer, historical source and identifier R05."),
        ("G09 to G10", "42726b72ec878113897cce72b1cc5e7d", "The tower-rank bound enters the odd-prime and dyadic obstruction budgets."),
    ],
    "geometry-arithmetic": [
        ("G11 to G12", "42726b72ec87812cb321d34022365778", "The finite exceptional set leads to a whole interval and a proof of the required scale change."),
        ("G13 to G14", "42726b72ec87819e94f9f319fe12fdb8", "The exceptional coefficient primes and their complement enter the same weighted budget."),
        ("G16 and G34", "42726b72ec8781f48ddfdb9a3d277274", "The host-density calculation carries the sphere size through removal of zero and verifies the bound on the native finite set."),
        ("G15 to G17", "42726b72ec8781de9232f3519e329291", "The shared-window derivation specializes the uniform arithmetic bound at the member supplied by geometry."),
    ],
    "geometry-periods": [
        ("G20 to G21", "42726b72ec878193bd09e664caa54dc5", "The choice of a decaying representative preserves the tested functionals on the coinvariant class."),
        ("G20 to G22", "42726b72ec8781adb11ed81926805e3e", "The local matching relation, its two kernels and the equivariant scalar require separate checks."),
        ("G23 and G24", "42726b72ec8781a89d9ce9097ab27cf3", "The specialization tests distinguish the normalized theta integral from the meromorphic Eisenstein family."),
        ("G26 and G27", "42726b72ec87818d89d0ca036f4c0171", "The two calculations trace the Chow-height normalization and the injection into small sections."),
    ],
    "geometry-estimates": [
        ("G30 and G35 to G31", "42726b72ec87816a8e17d67072af3607", "The chain calculation tracks the gain, rank limits and the four normalized errors to the exponent in the final estimate."),
        ("G34", "42726b72ec8781f48ddfdb9a3d277274", "The quotient gives exactly 4o survivor characters before the retained set is subtracted. The weighted bound is inherited on that same host."),
        ("G32 and G34 to G17", "42726b72ec8781de9232f3519e329291", "The family and witness trace explains why the pointwise arithmetic input and geometric estimate concern the same character sum."),
    ],
}
for start,end,name in [(0,8,'geometry-hosts'),(8,14,'geometry-arithmetic'),(14,21,'geometry-periods'),(21,29,'geometry-estimates')]:
    sections=['Each heading tests the operation at the proof interface described on the frozen card. A derived operation can have upstream dependencies elsewhere in the ledger. An open row states which mathematical input still lacks a historical derivation.']
    for k,status,passage,bridge,limit in notes[start:end]:
        x=evidence[k]; w=x['witnesses']; reg=x['register']
        orig='earlier constituents' if x['frozen']=='0' else x['frozen']+' whole-operation use(s)'
        decision={'closed':'Derived at the stated interface','open':'Historical derivation open','scope':'Scope correction to the frozen label'}[status]
        sections.extend(['## '+k+' · '+x['operation'], '**'+decision+'.** '+bridge,
            source(x['producer'])+' → '+source(x['consumer'])+'. The direct graph reference is identified here alongside the wider mathematical step.',
            '**Historical test.** '+passage+' '+limit,
            'The frozen comparison records '+orig+'. '+reg['attribution_detail']+' [Primary comparison]('+w[0]['url']+') · [Second comparison]('+w[1]['url']+') · <mention url="'+x['card']+'">Frozen card</mention>'])
        if k=='G09': sections.append('[Iwasawa, 1970 ICM, pp. 391–394](https://www.mathunion.org/fileadmin/ICM/Proceedings/ICM1970.1/ICM1970.1.ocr.pdf) · [Iwasawa, 1973](https://annals.math.princeton.edu/1973/98-2/p04)')
        if k=='G30': sections.append('[Bost, 2001, Propositions 4.5–4.6, slope inequalities for filtered evaluation maps](https://numdam.org/item/10.1007/s10240-001-8191-3.pdf)')
    sections.append("## Detailed derivations")
    for label, page_id, description in supplements[name]:
        sections.append(f'{label}. {description} <mention url="[workspace reference]"></mention>')
    save(name,sections)

junctions={r['junction']:r for r in get('junction-routes.json')}
original={r['obligation']:r for r in rows(ROOT/'proof-comprehension-v3/checks/obligations.tsv','\t')}
all_j=get('junction-decisions.json')
assert set(junctions)==set(original)=={r[0] for r in all_j}
for k,(a,b) in enumerate([(0,9),(9,18),(18,27)],1):
    sections=['Each pair of links is printed in the frozen catalogue order. Every arrow in a reported path runs from a prerequisite to a declaration that uses it, in its type or its body. A right-to-left path therefore starts at the second link. Two locations in one declaration give a path of length zero. Where neither declaration depends on the other, the mathematical test traces their data to a common application.']
    for name,status,test in all_j[a:b]:
        j=junctions[name]; o=original[name]
        f=j['forward']['ids']; rev=j['reverse']['ids']
        if f==rev and len(f)==1: relationship='Both anchors lie in the same declaration.'
        elif f: relationship='Left to right, '+str(len(f)-1)+' edge(s). Path '+', '.join(map(str,f))+'.'
        elif rev:relationship='Right to left, '+str(len(rev)-1)+' edge(s). Path '+', '.join(map(str,rev))+'.'
        else:relationship='No directed path between the two printed anchors in either direction. The fit must be established at their common application or through their separate predicates.'
        label='Join derived at the stated inputs' if status=='closed' else 'Join tested, mathematical input open'
        sections.extend(['## '+name, '**'+label+'.** '+test, o['incoming']+' '+o['outgoing'],relationship+' '+source(j['left'])+' · '+source(j['right'])])
    save('junctions-'+str(k),sections)
