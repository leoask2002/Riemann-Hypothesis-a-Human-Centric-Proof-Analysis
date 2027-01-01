"""Compare counts, global shares and outgoing shares on all small matrices."""
from fractions import Fraction as F
from itertools import product


def rows(t):
    return tuple(F(v,x+y) if x+y else None
                 for x,y in (t[:2],t[2:]) for v in (x,y))


def trans(t):
    a,b,c,d=t
    return a,c,b,d


def test():
    cases=diff=0
    for t in product(range(5),repeat=4):
        out=rows(t)
        if sum(t):
            g=tuple(F(c,sum(t)) for c in t)
            assert sum(g)==1 and rows(g)==out
            assert trans(g)==tuple(F(c,sum(t)) for c in trans(t))
        for i in (0,2):
            r=out[i:i+2]
            assert (sum(r)==1 if sum(t[i:i+2]) else r==(None,None))
        cases+=1
        diff+=rows(trans(t))!=trans(out)
    assert rows((3,1,1,0))==(F(3,4),F(1,4),1,0)
    assert rows((3,1,1,0))!=trans(rows((3,1,1,0)))
    assert trans((3,2,1,0))!=(3,2,1,0)
    print(cases,'flows,',diff,'noncommuting row shares')


if __name__=='__main__':
    if not __debug__:
        raise ValueError('Enable assertions')
    test()
