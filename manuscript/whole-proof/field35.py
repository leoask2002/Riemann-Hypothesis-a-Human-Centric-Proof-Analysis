"""Exact square comparisons for the layer selector in field35.md. No floats."""


def layer(ell,i):
    return ell**i,(ell**(i//2)-1)*(ell**((i+1)//2)-1)


def cost(ell,r,k,i):
    q=ell**2
    B,g=layer(ell,i)
    return r*(k-r)+(r*(r-1)//2)*((k+q-2)//(q-1))+(r*(r+1)//2)*g


def accepts(ell,r,k,i):
    B=ell**i
    L=cost(ell,r,k,i)
    # L <= B (sqrt(ell)-1)
    ok=(L+B)**2<=ell*B*B
    # Independent check at the worst residual size
    n=B*(ell-1)-L
    assert ok==(n>=0 and ell*L**2<=n**2)
    return ok


def capacity(ell,r,i):
    if not accepts(ell,r,2*r,i):
        return 2*r-1
    lo,hi=2*r,4*r
    while accepts(ell,r,hi,i):
        lo,hi=hi,2*hi
    while hi-lo>1:
        m=(lo+hi)//2
        if accepts(ell,r,m,i):
            lo=m
        else:
            hi=m
    return lo


def check():
    intervals=cases=transitions=improved=0
    # Includes both sides of the threshold, exact equality and irrational sqrt(ell).
    for ell in [2,3,4,5,7,9,13,16,17,23,25,49,64,81,121,128,256,257,1024,4096,65536]:
        q=ell**2
        for r in range(1,10):
            c=r*(r+1)//2
            old=2*r-1
            for i in range(1,12):
                B,g=layer(ell,i)
                top=capacity(ell,r,i)
                assert not accepts(ell,r,top+1,i)
                if top>=2*r:
                    assert accepts(ell,r,top,i)
                if (c+1)**2<=ell:
                    assert top>=old
                    if top>old:
                        assert not any(accepts(ell,r,old+1,j) for j in range(1,i))
                        transitions+=1
                if ell==(c+1)**2:
                    assert (c*B+B)**2==ell*B*B
                    assert c*(B-g)==c*(ell**(i//2)+ell**((i+1)//2)-1)
                intervals+=1
                old=top
            if ell<(4*r*r)**2:
                continue
            for k in list(range(2*r,503))+[a+t for a in (q-1,r*ell,r*q,ell**9) for t in (-1,0,1)]:
                i=1
                while not accepts(ell,r,k,i):
                    i+=1
                j=1
                while ell**j*r<k:
                    j+=1
                b=1
                while 16*r*r*k*k>ell*(ell**b)**2:
                    b+=1
                assert i<=b<=j and accepts(ell,r,k,b) and accepts(ell,r,k,j)
                assert cost(ell,r,k,i)<=cost(ell,r,k,j)
                assert cost(ell,r,k,i)==min(cost(ell,r,k,t) for t in range(1,j+2) if accepts(ell,r,k,t))
                if i<j:
                    improved+=1
                cases+=1
    # Sharp equality at the cap. Next rank size needs another field.
    assert capacity(16,1,1)==49 and cost(16,1,49,1)==48
    assert accepts(16,1,50,2)
    print(intervals,'capacity intervals,',transitions,'nonempty transitions,',
          cases,'selector tests,',improved,'strictly earlier choices')


if __name__=='__main__':
    if not __debug__:
        raise ValueError('Enable assertions')
    check()
