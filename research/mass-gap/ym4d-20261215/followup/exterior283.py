"""EX283. Determinants from unprojected gradients and a finite clipping control."""
from math import comb
import sympy as sy


def twisted_square(time, Q):
    # Four oriented edges round the square. First three on the tree.
    # Coordinates per row: one spatial chord then rooted temporal potentials.
    D = sy.zeros(5*3*time, 4*3*time)
    for t in range(time):
        A = sy.eye(3) if t+1 < time else Q
        for c in range(3):
            # Spatial face, then mixed faces.
            D[15*t+c,12*t+c] = 1
            for i in range(4):
                j = (i+1) % 4
                row = 15*t+3*(i+1)+c
                if i:
                    D[row,12*t+3*i+c] -= 1
                if j:
                    D[row,12*t+3*j+c] += 1
                if i == 3:
                    D[row,12*t+c] += 1
                    for d in range(3):
                        D[row,12*((t+1) % time)+d] -= A[c,d]
    precision = D.T * D
    det = precision.det(method="domain-ge")
    # Transverse curl eigenvalue 4. exp(w) + exp(-w) = 6.
    r = 3 - 2*sy.sqrt(2)
    expected = r**(-3*time) * (sy.eye(3)-r**time * Q).det()**2
    assert sy.simplify(det - expected) == 0
    assert sy.simplify(det - r**(-3*time)) != 0
    # Deleting the closing mixed faces loses three rooted potentials.
    bad = D[:-12,:]
    assert (bad.T*bad).det(method="domain-ge") == 0
    return det


def check_twists():
    I = sy.eye(3)
    quarter = sy.Matrix([[0,-1,0],[1,0,0],[0,0,1]])
    half = sy.diag(-1,-1,1)
    for t in (2,3,4):
        ids, q, h = (twisted_square(t, Q) for Q in (I,quarter,half))
        assert 0 < ids < q < h
        print("time and determinants", t, ids, q, h)


def check_clipping():
    # n independent bits. Each transfer has diagonal 3/4 and off-diagonal 1/4.
    # The score is 3^k / 2^n for k equal coordinates on uniform rows.
    n = 1024
    kept = range((7*n+9)//10, 8*n//10+1)
    mass = sum(comb(n,k)*3**k for k in kept)
    sq_mass = sum(comb(n,k)*9**k for k in kept)
    # Each omitted row sum is the same, hence equals the norm on the positive top.
    assert 0 < 4**n-mass < 4**n//1000
    # The unfiltered trace is (1+1/4)^n by diagonalizing the one-bit transfer.
    assert 2**n * 10**n * 4**n == 5**n * 16**n
    assert 0 < sq_mass < 10**n//10**10
    # Retaining the band typical under entry squares instead destroys top survival.
    shifted = range((86*n+99)//100, 94*n//100+1)
    assert sum(comb(n,k)*3**k for k in shifted) < 4**n//1000
    assert sum(comb(n,k)*9**k for k in shifted) > 999*10**n//1000


def check_repetition():
    # Positive transfer and a symmetric deletion with one negative eigenvalue.
    A = sy.Matrix([[5,3,2],[3,5,2],[2,2,6]]) / 10
    L = A.copy()
    L[1,1] = 0
    E = A-L
    assert A.is_positive_definite and L.det() < 0
    for d in (1,2,4):
        square = A**d * E**2 * A**d
        major = A**d * E * A**(d+1)
        assert all(x >= 0 for x in major-square)
        k = 2*d+1
        expansion = sum((A**i*E*L**(k-1-i) for i in range(k)), sy.zeros(3))
        assert expansion == A**k-L**k
        assert all(x >= 0 for x in expansion)
        assert expansion.trace() <= k*(E*A**(k-1)).trace()
        assert expansion != k*A**d*E*A**d


if __name__ == "__main__":
    check_twists()
    check_clipping()
    check_repetition()
    print("twisted gradient and clipping controls passed")



def unequal_and_proposals():
    T = sy.Matrix([[5,3,2],[3,5,2],[2,2,6]])/10
    lengths = (2,1,3)
    M = sum(lengths)
    out = sy.eye(3)
    charge = 0
    for i,k in enumerate(lengths):
        A = T**k
        L = A.copy()
        L[i,i] = 0
        out *= L
        charge += ((A-L)*T**(M-k)).trace()
    assert out != out.T
    assert 0 < (T**M-out).trace() <= charge
    assert all(x >= 0 for x in T**M-out)
    # Independent marginal proposal, first success at a truncated density.
    pair = T.multiply_elementwise(T**(M-1))/(T**M).trace()
    nu = pair*sy.ones(3,1)
    assert sum(nu) == 1
    K = sy.Rational(6,5)
    for i in range(3):
        desired = [pair[i,j]/nu[i] for j in range(3)]
        clipped = [min(x,K*nu[j]) for j,x in enumerate(desired)]
        retained = sum(clipped)
        assert 0 < retained < 1
        success = retained/K
        first = [sum((1-success)**j*x/K for j in range(4)) for x in clipped]
        assert sum(first) == 1-(1-success)**4
        assert sum(first) != success  # four uses of the same trial fail
        assert [x/sum(first) for x in first] == [x/retained for x in clipped]
        assert sum(abs(a-b/retained) for a,b in zip(desired,clipped))/2 <= 1-retained

if __name__ == "__main__":
    unequal_and_proposals()
    print("unequal blocks and truncated proposal controls passed")
