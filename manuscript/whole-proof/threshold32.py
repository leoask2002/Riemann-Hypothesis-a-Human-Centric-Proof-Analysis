"""Check finite parameter versions and transport of cutoffs."""
from itertools import product


if __name__=='__main__':
    if not __debug__:
        raise ValueError('Enable assertions')
    tests=0
    for n in range(1,9):
        all_bits=(1<<n)-1
        for a,b in product(range(1<<n),repeat=2):
            common=(a&b).bit_count()
            assert common>=a.bit_count()+b.bit_count()-n
            if b==all_bits^a:
                assert common==0 and a.bit_count()+b.bit_count()==n
            if a&(1<<(n-1)) and b&(1<<(n-1)):
                assert common>0
            tests+=1
        tails=[all_bits^((1<<i)-1) for i in range(n)]
        for i,j in product(range(n),repeat=2):
            assert tails[i]&tails[j]==tails[max(i,j)]
        for m in range(1<<n):
            assert all(i>=k for k,i in enumerate(i for i in range(n) if m>>i&1))
    print(tests,'pairs of parameter sets')
