"""Check exponents and the two different transverse restrictions."""
from fractions import Fraction as Q


def counts(s):
    full = sum(Q(1,1+max(abs(i),abs(j))) for i in range(-s,s+1)
               for j in range(-s,s+1))
    assert full <= 1+8*s
    a = 1
    while a <= s:
        line = sum(Q(1,1+abs(j)) for j in range(-s,s+1))
        assert a*(2*s//a+1)*line <= 3*s*(3+2*s.bit_length())
        a *= 2


if __name__ == "__main__":
    D, L = Q(3,2), 2
    alpha = D-L
    x3 = [2-D, 2+D-2*L, 2+4*alpha, 2+alpha-D, 2+alpha+D-2*L,
          2+alpha-L,2+D-2*L,2+2*D-3*L]
    x2 = [1, 3-L, 2+2*alpha, 3+D-2*L]
    assert max(x3) <= Q(1,2) and max(x2) <= 1
    assert 4 > 2+D and 4-L > 1
    for s in (1,2,4,8,16,32,64):
        counts(s)
    print("fourth moment costs",max(x3),max(x2),"and transverse counts passed")
