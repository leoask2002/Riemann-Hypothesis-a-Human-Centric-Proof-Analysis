"""Review 35. Exact finite tests. Optional PDF checks use Poppler and local bytes."""
import argparse
import csv
from fractions import Fraction as Q
from hashlib import sha1, sha256
from math import factorial, isqrt
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parent
BOOK = {206: ('193', 'Exercise 19-1'), 220: ('208', '(20.3)'),
        221: ('209', '(20.4)', 'Lemma 20.7'), 226: ('214', 'Theorem 20.5', '(20.5)', 'Exercise 20-10')}
PAPER = {3: ('399', '2. Numerical'), 5: ('401', 'Lemma 3.2.1'),
         7: ('403', 'Lemma 3.3.2', '(3.3.5)'), 14: ('410', 'Lemma 4.1.1'),
         15: ('411', '(4.1.5)', '(4.1.6)'), 18: ('414', 'imprimitive'),
         19: ('415', '(4.3.1)', '4.3.1')}


def read(name):
    with (ROOT / ('analytic35-' + name + '.csv')).open(encoding='utf-8') as f:
        return list(csv.DictReader(f))


def receipts(cache):
    files = read('pdfs')
    assert len(files) == 2
    references = set()
    for rec, pins in zip(files, (BOOK, PAPER)):
        raw = rec['blob'].replace('github.com/', 'raw.githubusercontent.com/').replace('/blob/', '/')
        assert raw == rec['raw'] and raw.endswith('.pdf')
        pages = int(rec['pages'])
        for i in pins:
            assert 1 <= i <= pages
            references.add(rec['blob'] + '#page=' + str(i))
        if not cache:
            continue
        pdf = cache / sha256(raw.encode()).hexdigest()
        data = pdf.read_bytes()
        assert len(data) == int(rec['length']) and data.startswith(b'%PDF-')
        assert sha256(data).hexdigest() == rec['sha256']
        assert sha1(b'blob %d\0' % len(data) + data).hexdigest() == rec['git_blob']
        out = subprocess.check_output(['pdftotext', '-layout', '-enc', 'UTF-8', pdf, '-'])
        texts = out.decode().split('\f')
        assert len(texts) == pages + 1 and not texts[-1].strip()
        for i, need in pins.items():
            body = ' '.join(texts[i-1].split())
            assert all(x in body for x in need), (i, need)
    rows = read('uses')
    assert sorted(row['id'] for row in rows) == sorted('A03 A08 A19 A20 J04 J25 J-Aζ J-log'.split())
    for row in rows:
        assert row['assessment'] == 'C' and row['independent'] == 'unverified'
        assert all(row.values()) and row['date'] == '2026-10-13'
        assert row['version'] == '592d6cc2cc95991163613096c7a50154072b21e0'
        for field in ('step', 'application'):
            url = row[field]
            assert url in references and '/blob/' + row['version'] + '/' in url
        for field in ('target', 'consumer'):
            assert '40e56bab026552e089d7afcfeff08d2defb9c005/src/' in row[field] and '#L' in row[field]
    print('8 constituent records. ' + ('Verified 2 PDFs and 11 page markers.' if cache else 'PDF bytes skipped, use --cache DIR.'))


def exact_moments():
    # The coefficient of log(n)^j in the normalized kth moment,
    # after factoring out n^(-s). Compare an elementary integral of
    # two exponentials with multiplication of three Taylor series.
    cases = 0
    for s in map(Q, ('3/2', '2', '5/2', '4', '11/3')):
        for k in range(13):
            for j in range(k+1):
                r = k-j
                moment = ((s-1)**(-r-1) - s**(-r-1)) / factorial(j)
                product = sum(s**(-i-1) * (s-1)**(-r+i-1) for i in range(r+1)) / factorial(j)
                assert moment == product
                # Step function moments only retain the 1/s factor.
                step = s**(-r-1) / factorial(j)
                assert (s-1)*moment - (0 if r == 0 else ((s-1)**(-r)-s**(-r))/factorial(j)) == step
                cases += 1
    return cases


def finite_sums():
    # Finite signed stand-ins for the coefficients. Integrate each
    # complete affine piece, including the tail above the last n.
    count = 0
    for n_max in range(2, 35):
        a = {n: Q((n*n + 8*n) % 11 - 5, n % 3 + 1) for n in range(1, n_max+1)}
        B = Q(n_max % 5, 3)
        for s in range(2, 8):
            ramp = deficit = slope = level = 0
            for n, value in a.items():
                slope += value/n
                level += value
                def piece(z):
                    end = Q(0) if n == n_max else Q(1, (n+1)**z)
                    return (Q(1, n**z)-end)/z
                ramp += slope * piece(s-1) - level * piece(s)
                deficit += B * piece(s-1) - level * piece(s)
            series = sum(v / n**s for n, v in a.items())
            assert ramp == series / (s*(s-1))
            assert deficit == B/(s-1) - series/s
            count += 1
    return count


def real_characters():
    # Prime powers, using exact k and per-prime coefficients of log(p).
    # Compute each prime's coordinate both ways, also for a complex
    # character induced to modulus 15. No rounded logarithms.
    checks = 0
    for p in (2, 3, 5, 7, 11, 13, 17, 19):
        vals = {}
        n = p
        while n <= 4096:
            residue = n % 5
            re = (0, 1, 0, 0, -1)[residue] if n % 3 else 0
            im = (0, 0, 1, -1, 0)[residue] if n % 3 else 0
            vals[n] = (re, im)
            n *= p
        for x in range(1, 1025):
            def c(n):
                # Weight 1 principal and 3/2 times the real quartic character value.
                return 1 + Q(3, 2)*vals[n][0]
            def ramp(y):
                return sum(c(n)*max(Q(y,n)-1, 0) for n in vals)
            area = sum(c(n)*(Q(1, max(x,n))-Q(1, 2*x)) for n in vals if n <= 2*x)
            assert ramp(x)-ramp(2*x)/2 == -x*area
            checks += 1
    return checks


def controls():
    # Multiplication by s-1 cancels the negative real residue of the
    # log derivative at a principal pole. The new residue at 0<rho<1
    # reverses sign for the opposite deficit.
    for rho in (Q(1, 5), Q(1, 2), Q(2, 3)):
        for S in (Q(1), Q(5, 2)):
            old = -S/(rho*(rho-1))
            assert (1-rho)*old == S/rho > 0 > -S/rho
    # The printed sum in (4.1.6) includes |gamma|=H. N(t)-N(H) omits it.
    H = 1000
    heights = [H, H, 2*H, 3*H]
    for m in range(1, 6):
        f = lambda x: Q(1, x**(m+1))
        N = lambda x: sum(t <= x for t in heights)
        integral = sum((N(x)-N(H))*(f(x)-f(x+H)) for x in (H, 2*H)) + (N(3*H)-N(H))*f(3*H)
        assert sum(map(f, heights))-integral == 2*f(H)
    # w(t)=1_{t>=1}/t^2 has a finite moment at 1/2.
    # At 2 every dyadic block contributes log(2), no decay.
    assert 1/(Q(2)-Q(1,2)) == Q(2,3)
    assert all(Q(2**(m+1), 2**m) == 2 for m in range(10))
    # theta=1/2, delta=1/2. Exact integer mesh through a square start.
    for m in range(2, 29):
        x = m*m
        while x < m**3:
            d = min(isqrt(x), m**3 - x)
            assert 1 <= d and d*d <= x and x+d <= 2*x
            if x+d < m**3:
                assert (2*d)**2 >= x
            x += d
        assert x == m**3


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--cache', type=Path, help='Files named by SHA-256 of raw GitHub URL')
    args = p.parse_args()
    if not __debug__:
        raise SystemExit('Enable assertions.')
    receipts(args.cache)
    print(exact_moments(), 'moment coefficients,', finite_sums(), 'finite transform pairs,',
          real_characters(), 'prime-power dilation identities')
    controls()
    print('Passed residue, endpoint, convergence and mesh controls.')
