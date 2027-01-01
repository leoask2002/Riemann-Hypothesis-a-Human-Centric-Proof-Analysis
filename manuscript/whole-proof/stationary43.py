"""Enumerate restriction patterns in small abelian 2-groups independently of CRT."""
from itertools import product
from collections import Counter


def group(spec):
    return list(product(*(range(n) for n in spec)))


def killed(a,t):
    return all((t*x)%n==0 for x,n in zip(a[0],a[1]))


def run():
    examples=Counter()
    for A,B in product([(2,),(4,),(2,2),(8,),(4,2),(2,2,2)],repeat=2):
        domain=group(A)
        target=group(B)
        basis=[[y for y in target if killed((y,B),n)] for n in A]
        for images in product(*basis):
            def ev(x):
                return tuple(sum(a*y[j] for a,y in zip(x,images))%n for j,n in enumerate(B))
            values={x:ev(x) for x in domain}
            image=set(values.values())
            if 2*len(image)!=len(domain):
                continue
            for z in target:
                # Restriction upstairs can be taken as the quotient by <z>.
                if not killed((z,B),2) or z in image:
                    continue
                examples['total']+=1
                assert len(domain)<=len(target)
                for t in [2,4,8]:
                    src=[x for x in domain if killed((x,A),t)]
                    dst=[y for y in target if killed((y,B),t)]
                    assert len(src)<=len(dst)
                if len(domain)==len(target):
                    examples['equal']+=1
                    sums={tuple((u+v)%n for u,v,n in zip(y,z,B)) for y in image}
                    assert image.isdisjoint(sums) and image|sums==set(target)
                    assert len(B)>1 or B==(2,)
                if A==(4,) and B==(2,2):
                    examples['no_embedding']+=1
                if len(B)==1 and B[0]>=4:
                    examples['strict_cyclic']+=1
                    assert len(domain)*2<=len(target)
    assert all(examples[k] for k in ('total','equal','no_embedding','strict_cyclic'))
    print(sorted(examples.items()))


if __name__=='__main__':
    if not __debug__:
        raise ValueError('Enable assertions')
    run()
