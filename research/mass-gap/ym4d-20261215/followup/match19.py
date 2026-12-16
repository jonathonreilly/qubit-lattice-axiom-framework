"""Finite tests for M19: exact two-state transfer and frequency-budget algebra."""
from fractions import Fraction as Q
from math import cos, pi


def mm(A, B):
    return [[sum(a*b for a,b in zip(row,col)) for col in zip(*B)] for row in A]


def tr(A):
    return sum(A[i][i] for i in range(len(A)))


def trans(A):
    return list(map(list, zip(*A)))


I=[[Q(1),Q(0)],[Q(0),Q(1)]]
# Rational orthonormal eigenbasis, positive ground-state vector.
U=[[Q(3,5),Q(-4,5)],[Q(4,5),Q(3,5)]]
for rho in [Q(1,20),Q(1,2),Q(99,100),Q(0)]:
    def power(t):
        return mm(mm(U,[[Q(1),Q(0)],[Q(0),rho**t]]),trans(U))
    D=16
    M=tr(power(D))
    q=[power(D)[i][i] for i in range(2)]
    for A in [[[Q(1),Q(2)],[Q(2),Q(-3)]],[[Q(1,10),Q(-1)],[Q(-1),Q(1,3)]]]:
        for lag in range(1,D//2+1):
            num=mm(mm(power(D-lag),A),power(lag-1))
            actual=sum(num[i][i]**2/q[i] for i in range(2))/M
            upper=tr(mm(mm(mm(power(D-2*lag),A),power(2*lag-2)),trans(A)))/M
            assert 0<=actual<=upper
print('M19.3 exact normalized one-slice prediction: 64 transfer/mark/lag cases.')

# Exact cosine terms at pi/2. A positive decay/return kernel, including
# r=0 (0^0=1) and r=1, must pay a common positive frequency deficit.
D=24
for r in [Q(0), Q(1,3), Q(3,4),Q(99,100),Q(1)]:
    C={j:(r**(j-1)+r**(D-j-1))/2 for j in range(1,D)}
    assert all(C[j]>=C[j+1] for j in range(1,D//2))
    deficit=sum(C[j]*(1-[1,0,-1,0][j%4]) for j in range(1,D))
    # one good lag per interval of length four pays for all later lags
    for l in range(5,D//2+1):
        good=[j for j in range(1,l+1) if j%4!=0]
        assert len(good)*C[l]<=deficit
    # Test common consecutive time frequencies by numerical geometric sum.
    freqs=range(3,11)
    for j in range(6,D//2+1):
        avg=sum(cos(2*pi*j*m/D) for m in freqs)/len(freqs)
        assert abs(avg)<=.500000001
    avgdef=sum(sum(float(C[j])*(1-cos(2*pi*j*m/D)) for j in range(1,D)) for m in freqs)/len(freqs)
    assert float(sum(C[j] for j in range(6,D//2+1)))<=2*avgdef+1.e-10
print('M19.2 exact pointwise budget and consecutive-frequency tail check (5 ratios).')

# Exponents with delta=lambda^(-1/12), B~sqrt(lambda).
assert -Q(1,2)+4*Q(1,12)==-Q(1,6)
assert -2*Q(1,12)==-Q(1,6)
assert 4*Q(1,12)+(4-8)*(Q(1,2)-Q(1,12)) < -Q(1,6)
for eta,b in [(Q(0),Q(1,5)),(Q(1,16),Q(1,8)),(Q(1,14),Q(1,10))]:
    assert 2*eta-Q(1,6)<0 and 2*eta-Q(1,2)+2*b<0
# Massless control point Wick square at buffer t: n^-8 times a constant.
# Engineering rescaling by n^4 per point survives; merely stronger-than-CL
# rescaling by n^2*lambda^eta can vanish. Exact scaling exponents.
n=64; lam=Q(16); Z=lam**2  # deliberately larger than admitted power
C=Q(3,2*n**8)
assert n**8*C==Q(3,2)
assert n**4*Z*C < Q(1,1000)
# Finite constant mode: covariance c/D^4 is tiny, its zero Fourier sum c.
c=Q(7,3); vol=D**4
assert vol*(c/vol)==c
print('M19 cutoff/window exponents and massless/constant-mode controls.')
