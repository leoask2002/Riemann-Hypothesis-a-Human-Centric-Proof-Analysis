"""Exact arithmetic certificate for scalar46.md. Run with python -B scalar46.py."""
from decimal import Decimal, localcontext
from fractions import Fraction as F
from math import isqrt

BOUND = 4096


def polynomial(y, d):
    # d^20 times 28^3 t^17 (t^3 - F(t)), t=y/d
    return 28**3 * (y**20 - 8*y**17*d**3 - 4*(d**17 + y**5*d**12 + y**4*d**13)*d**3) - 4*y**16*d**4


def enclose(digits):
    # Decimal Newton iteration only suggests endpoints. Verify by integer signs.
    d = 10**digits
    with localcontext() as ctx:
        ctx.prec = digits + 30
        z = Decimal(2)
        for _ in range(digits.bit_length()+2):
            g = z**3-8-4/z**17-4/z**12-4/z**13-4/(28**3*z)
            h = 3*z**2+68/z**18+48/z**13+52/z**14+4/(28**3*z**2)
            z -= g/h
        y = int(z*d)
    assert polynomial(y,d)<0<polynomial(y+1,d)
    assert 200013*d<10**5*y<10**5*(y+1)<200100*d
    # Intervals for t_*^(-8) and (2 t_*)^(-1), common denominator d.
    al = d**9//(y+1)**8
    ah = d**9//y**8+1
    bl = d**2//(2*(y+1))
    bh = d**2//(2*y)+1
    assert 0<al<ah and 0<bl<bh
    return al,ah,bl,bh,d


def exclude(bound):
    max_n = 10**bound
    al,ah,bl,bh,d = enclose(2*bound+50)
    # Use either rational endpoint to generate candidate consecutive fractions.
    a,b = al,d
    p0,q0,p1,q1 = 0,1,1,0
    previous, checked, attempted, active, greatest = 0,0,0,0,0
    while b:
        c, rem = divmod(a,b)
        p,q = c*p1+p0, c*q1+q0
        assert q>q1 and abs(q1*p-q*p1)==1
        el,eh = q*al-p*d,q*ah-p*d
        assert el>0 or eh<0
        sign = 1 if el>0 else -1
        assert previous*sign <= 0
        previous = sign
        checked += 1
        if q>2*max_n:
            break
        # If n=kq, then k^2 q |q alpha - p| < 1/200.
        kmax = min(max_n//q, isqrt(d//(200*q*min(abs(el),abs(eh)))))
        kmin = max(1,(400+q-1)//q)
        if kmax>=kmin:
            active += 1
            greatest = max(greatest, kmax)
        for k in range(kmin,kmax+1):
            n = k*q
            r = n*bl % d
            # dist(n beta,Z) >= dist(n bl/d,Z) - n (bh-bl)/d.
            assert 8*n*(min(r,d-r)-n*(bh-bl)) > d
            attempted += 1
        p0,q0,p1,q1 = p1,q1,p,q
        a,b = b,rem
    assert q>2*max_n
    print("Exponent, consecutive fractions, active fractions, multiples tested, largest multiplier",
          bound, checked, active, attempted, greatest)



def original(B=10**15):
    d = 10**60
    x,y = 2*d,3*d
    while y-x>1:
        z=(x+y)//2
        if z**3 < 26*d**3:x=z
        else:y=z
    assert x**3<26*d**3<y**3
    l,h = F(x,d), F(y,d)
    al,ah = l/26**3,h/26**3
    bl,bh = l**2/52,h**2/52
    verify_constants(l,h,B)
    a,b = al.numerator,al.denominator
    p0,q0,p1,q1 = 0,1,1,0
    previous, checked, attempted, filt, final = 0,0,0,0,0
    while b:
        c, rem = divmod(a,b)
        p,q = c*p1+p0, c*q1+q0
        assert q>q1 and abs(q1*p-q*p1)==1
        el,eh=q*al-p,q*ah-p
        assert el>0 or eh<0
        sign = 1 if el>0 else -1
        assert previous*sign <= 0
        previous = sign
        checked += 1
        # q1 <= n < q
        if q>5900 and q1>0:
            for v in range(-31,32):
                for u in range(-((v*q-max(q1,5900))//q1), (min(B,q-1)-v*q)//q1+1):
                    n=u*q1+v*q
                    a2=u*p1+v*p
                    attempted += 1
                    assert max(q1,5900)<=n<=min(B,q-1)
                    if a2<=0 or abs(a2*al.denominator-n*al.numerator)*n>31*al.denominator:continue
                    filt+=1
                    T=n*bl.numerator//bl.denominator
                    # |nT-beta*n| < 4000/n, n>=5900
                    for nT in (T,T+1):
                        b0=F(n,2*nT)
                        r=F(n,a2)
                        if (b0-F(1,n*n))**8<r<(b0+F(1,n*n))**8:
                            final+=1
        if q>B:break
        p0,q0,p1,q1 = p1,q1,p,q
        a,b = b,rem
    assert q>B and final==0
    print("Original certificates",checked,attempted,filt,final)

def verify_constants(l,h,B):
    def base(t):
        return 8+4/t**17+4/t**12+4/t**13
    def sharp(t):
        return base(t)+4/(134**3*t)
    s,t = F('1.732'),F('2.962')
    def H(z):
        return base(z)+4/z**13*(1/s+1/s**3)
    assert s*s<3 and t<l<h<3 and 3*h**8<134**2
    assert F('8.000012307385137') < sharp(h) < sharp(l) < F('8.000012307385139')
    assert H(F(3)) < sharp(h) and H(t)<F('8.000015')
    M=F('0.999')
    assert H(t)-F(63,8)*(1-M)<8 and H(t)-8*M*(1-M)<8
    assert M*s*t**4>133 and M*t**8>5900
    assert F(4,134**3*3) > F(4*3**5,5900**3)+4/(5900*t**7)
    assert 536/t**5<F('2.4') and F('2.4')/(8*M)<F('0.31')
    assert F(48,3**13)+F(52,3**14)>F('2.4')/60000
    assert 8*60000/t**9<30 and 60000/(2*t**2)<4000
    assert F('0.31')/M < 1
    assert h<F('2.963') and h*h*(1+2/M)<27
    assert 3*26**3*30+52*4000 < 1800000
    assert 27*1800000**2<B
    assert B**2*(h-l)/26**3<1 and F(4000,5900)+B*(h*h-l*l)/52<1
    # Modified cutoff approximation constants from Review 19.
    assert F(8)*F('.3')/2**9<F(1,200)
    assert F('.45')/(1-F('.45')/400**2)/2**8 < F(1,200)
    assert F('.3')/8<F(1,8) and F('.45')/(1-F('.45')/400**2)/4<F(1,8)
    for z in [h,h+F(1,10**12)]:
        s = 134/z**4
        n = 10**35
        nt = -(-n//(2*z))
        n2 = -(-n//z**8)
        result = witness(z,s,n,nt,n2,134,0)
        assert 0<sharp(l)-result<F(1,10**15)


def witness(t,s,n,nt,n2,m,C):
    # b=1, k at upper endpoint. C a nonnegative integer for exact testing.
    x=s*s
    k=F(n*n)*s/t**8
    P=t**(8*C)
    aE=2*x
    assert x>=3 and t>1 and C>=0 and n>0 and t**3>=26
    assert 0<=aE<=2*x and n/(2*t)<=nt and 1/t**8<=F(n2,n)<=1
    assert s/t**8 <= m <= s*t**4 and x*m<=k==n*n*s/t**8
    err=P*(nt*aE*(1+m*m/k)+m*(2*n*m*t**8+n2*k*t**8/(n*(n/t**8))))
    Q=nt*m
    d=F(n2,n)
    G=4*s*t**8+2*(err+F(2*Q)/x)/(Q*d)
    assert Q*(d/2)*(G-4*s*t**8)==err+F(2*Q)/x
    return G/(P*s*t**21)


def asymptotic():
    count = 0
    for q in (1,2,53):
        for C in (0,1,2):
            for u in (4,6,10,20):
                t = F(u)
                s=t**(4*q)
                n=int(s*t**6)
                m=int(s*t**4)
                R=witness(t,s,n,int(n/(2*t)),int(s/t**2),m,C)
                assert R==8+4/t**17+4/t**12+4/(s*t**13)+4*(1+1/s**3)/t**(13+8*C)
                assert R>8+4/t**12
                count+=1
    print("Exact simultaneous extremizers",count)


if __name__=="__main__":
    if not __debug__:
        raise ValueError("Enable assertions")
    original()
    asymptotic()
    exclude(BOUND)
