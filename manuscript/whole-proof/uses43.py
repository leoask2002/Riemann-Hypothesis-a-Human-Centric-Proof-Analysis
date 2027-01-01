"""Review the 69 blank consumers by domain. Produce only scoped links."""
from pathlib import Path
import csv, sys, re, hashlib
from collections import Counter
from single32 import R, read, save

GH='https://github.com/'
RH=GH+'leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/'
STUDY=GH+'leoask2002/Riemann-Hypothesis-a-Human-Centric-Proof-Analysis/blob/b06ff6a84ac0d7c5124739227238281e86ac42fe/'
BOOK=STUDY+'proof-comprehension-v3/'
CH=BOOK+'chapters/'
SOL=BOOK+'review/solutions.md'
FILES={str(i+1):CH+f'0{i+1}-{name}.md' for i,name in enumerate(
    ['one-zero','analytic-windows','arithmetic-window','geometric-comparison',
     'five-conclusions','reconstruct'])}
FILES.update(s=SOL,r=BOOK+'review/reading-and-benchmarks.md',
             t=BOOK+'figures/change-a-condition.html')
LB=RH+'Development/AbelianVarietyTheory/BlockTheory/AbelianSchemeLaw/GroupHomPullback.lean'
AN=RH+'GroundTheory/HeightsAndTheta/Heights/AnalyticLimit/'
OUTSIDE={
 'C01':(LB+'#L91-L96',LB+'#L141-L170','Expand the transition units twice on the triple overlap and once for the composite. Combine signed powers using the original cocycle.'),
 'C02':(LB+'#L22-L24',LB+'#L91-L96','Apply restriction after pullback to every unit in the signed product at line 96.'),
 'C11':(AN+'C2ConvergenceHypothesesNonempty.lean#L20-L29 '+AN+'Assembly.lean#L30-L30',
        AN+'OfListTailLog.lean#L38-L38 '+AN+'PPropertyF.lean#L81-L131',
        'Supply the glued formula to the convergence proof. Choose the active set at line 87, replace inactive arguments at 109–111 and apply the formula at 131.')}
# Addresses in the printed exercise, response, or reading instruction.
READINGS={
 'H01':('s:20-20','The solution to case two builds two incompatible suppliers, testing the proposed joint condition.'),
 'H02':('s:10-11','Use the same derivative order in the lower and upper comparisons of the forward account.'),
 'H06':('4:89-95','Return to the actual four costs. The term x/m and the increasing m charge now use the allowed exponent interval.'),
 'H07':('s:13-13 s:24-24','Use the distinction between induced and primitive and test the exceptional zeta zero separately.'),
 'H08':('r:31-31','Remove the full window and identify the failed integral control in the handoff exercise.'),
 'H09':('s:21-21','Recompute surviving and discarded characters in a different cyclic group.'),
 'H10':('r:33-33','The transition exercise demands the same host and prime data across two estimates.'),
 'H13':('s:5-5 s:9-9','The proposed zero fixes epsilon before using the restored exponent in the window.'),
 'H14':('s:22-22','Compare the two powers explicitly in the rescaled case with exponent 399.'),
 'L01':('1:22-26','Choose epsilon for a proposed zero, then test the numerical ceiling against that zero.'),
 'L02':('6:18-18 s:24-24','The second reflection example asks the reader to supply the changed point and character before the answer.'),
 'L04':('s:19-19 s:22-22','The key resolves two altered conditions by numerical comparison. No participant outcome is recorded.'),
 'L06':('s:19-24','The key works through six variants separately. No measured comparison effect follows.'),
 'L15':('s:24-26','The response explains why cancellation is valid and the rubric gives a point for the warrant.'),
 'L17':('s:19-19 s:26-26','The separate answer supplies a quantitative check of the predicted threshold. No confidence score is collected.'),
 'L21':('s:19-24','The later mixed cases revisit the exponent and conductor calculations in the solution key.'),
 'L23':('6:13-13 s:19-19','An exponent demonstration is followed by a request to repair a new inequality.'),
 'L27':('s:9-9','The four normalized errors in the chapter supply the exponent used in the forward account. This tracks content only.'),
 'L29':('6:16-16 s:22-22','The textual scale comparison is tested with a new value of z. No accessibility outcome follows.'),
 'L34':('6:7-18','The closed-book prompt implements reconstruction across chapter boundaries. It does not impose a measurable delay.'),
 'L35':('s:26-26','The rubric separately scores the compressed account and the six detailed cases.'),
 'V02':('2:21-21 3:42-42','Both readings after the diagrams explain which choices can still vary at the next quantifier.'),
 'V05':('4:18-20','Read the first B-side arrow, then test the failure of scalar transport under unequal scalings.'),
 'V06':('4:80-82','Use the two outgoing branches of the subgroup test on two concrete subgroups.'),
 'V07':('5:20-24','Interpret the descent and reflection arrows and track the changed modulus and point.'),
 'V08':('5:43-45','Use the output diagram to distinguish two zeta formulations and the need for a separate argument outside the strip.'),
 'V10':('1:26-26','Read off the four markers and describe which one moves when epsilon decreases.'),
 'V13':('4:63-65','Read the higher of the two lines and then restore the displacement in the actual rank interval.'),
 'V16':('t:10-22','The exercise opens the controls whose handlers recompute three consequences after each change.')}
def run(out,lean):
    out.mkdir(exist_ok=True,parents=True)
    old=[r for r in read('whole38') if not r['consumer']]
    anchor={r['id']:r for r in read('anchors36')}
    assert len(old)==len({r['id'] for r in old})==69
    hashes={}
    def certify(url):
        path=url.split('#L')[0]
        a,b=map(int,url.split('#L')[1].split('-L'))
        if path.startswith(RH):
            data=(lean/'src'/path[len(RH):]).read_bytes()
        else:
            assert path.startswith(BOOK)
            data=(R.parents[2]/path[len(STUDY):]).read_bytes()
        lines=data.splitlines()
        assert 1<=a<=b<=len(lines),url
        part=b'\n'.join(lines[a-1:b])
        assert part.strip()
        hashes[url]=hashlib.sha256(data).hexdigest(),hashlib.sha256(part).hexdigest()
    items=[]
    for r in old:
        k=r['id']
        prior=anchor[k]
        assert r['population']=='wider' and prior['application']==r['application']
        target=consumer=''
        why=prior['limit']
        if k in OUTSIDE:
            scope='release outside five'
            target,consumer,why=OUTSIDE[k]
            assert prior['status']=='outside five'
        elif k in READINGS:
            scope={'L':'exercise or exposition','H':'reconstruction','V':'figure or control'}[k[0]]
            target=prior['project_location']
            refs,why=READINGS[k]
            consumer=' '.join(FILES[t[0]]+'#L'+t[2:].replace('-','-L') for t in refs.split())
        elif k[0] in 'AG':
            scope='discovery account'
        elif k[0]=='M':
            scope='variant'
        else:
            scope='study unresolved'
        for url in (target+' '+consumer).split():
            certify(url)
        items.append([k,r['slot'],r['application'],scope,prior['project_status'],target,consumer,why])
    assert len(READINGS)==29 and sum(bool(x[6]) for x in items)==32
    save(out,'consumers43','id slot application domain prior_status target consumer reading',items)
    save(out,'consumer-pins43','url file_sha256 span_sha256',[[u,*v] for u,v in sorted(hashes.items())])
    print('Original blanks by domain',Counter(r[3] for r in items),len(hashes),'distinct spans')


if __name__=='__main__':
    if not __debug__:
        raise ValueError('Enable assertions')
    run(*map(Path,sys.argv[1:]))
