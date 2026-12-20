"""CA107x. Rational checks of the shared row, six staples and Gaussian wave."""
from fractions import Fraction as F
from math import sqrt, log


def product(A, B):
    return [[sum(x*y for x, y in zip(row, col)) for col in zip(*B)]
            for row in A]


def act(A, f):
    return [sum(x*y for x, y in zip(row, f)) for row in A]


def dot(f, g):
    return sum(x*y for x, y in zip(f, g))


def sub(f, g):
    return [x-y for x, y in zip(f, g)]


def anchors():
    n = 4
    P = [[F(x, 40) for x in row] for row in
         [[34, 1, 2, 3], [1, 32, 4, 3], [2, 4, 32, 2], [3, 3, 2, 32]]]
    powers = [P]
    for _ in range(3):
        powers.append(product(P, powers[-1]))
    f = [F(x) for x in (3, -3, 1, -1)]
    g = [F(x) for x in (4, 2, -3, -3)]
    U = 4
    H = act(powers[U-1], f)
    kernels = []
    lags = [1, 4, 2]
    for u, cycle in zip(lags, [[0, 1, 2], [0, 2, 3], [2, 1, 3]]):
        Q = powers[u-1]
        joint = []
        # Conditional circulation at fixed Z, with positive diagonal.
        for row in Q:
            xy = [[F(row[x] if x == y else 0) for y in range(n)]
                  for x in range(n)]
            rate = min(row[x] for x in cycle) / 2
            for x, y in zip(cycle, cycle[1:] + cycle[:1]):
                xy[x][x] -= rate
                xy[x][y] += rate
            assert [sum(r) for r in xy] == row
            assert [sum(c) for c in zip(*xy)] == row
            joint.append(xy)
        K = [[sum(J[x][y] for J in joint) for y in range(n)]
             for x in range(n)]
        kernels.append(K)
        h = act(powers[U-u-1], f) if u != U else f
        assert act(Q, h) == H
        Kg = act(K, g)
        # Inner products here use counting measure on the four states.
        rhs = sum(joint[z][x][y]*(h[z]-H[x])*(g[y]-Kg[x])
                  for x in range(n) for y in range(n) for z in range(n))
        assert dot(H, sub(g, Kg)) == rhs
        assert rhs**2 <= (dot(h,h)-dot(H,H))*(dot(g,g)-dot(Kg,Kg))
    A, B, C = kernels
    assert product(A,B) != product(B,A)
    T = product(product(A,B),C)
    d = dot(f, sub(f, act(P,f)))
    D = dot(f, sub(f, act(T,f)))
    DH = dot(H, sub(H, act(T,H)))
    assert DH <= 4*d*sum(lags) and D <= 11*d*sum(lags)
    print("three noncommuting posterior circulations, anchor identities exact",
          "D/d =", float(D/d))


def staple():
    # Six unit quaternions can be realized around a single link with
    # disjoint opposite links. Test the deterministic map in section 1.
    staples = [[F(int(j == i)) for j in range(4)] for i in (0,1,2,3,1,1)]
    H = [sum(col) for col in zip(*staples)]
    x = [F(a,7) for a in (2, 3, -6, 0)]
    R = [[2*H[i]*H[j]/dot(H,H) - (i == j) for j in range(4)]
         for i in range(4)]
    y = act(R,x)
    assert act(R,y) == x and y != x
    assert dot(x,x) == dot(y,y) == 1 and dot(x,H) == dot(y,H)
    assert product(R,R) == [[int(i == j) for j in range(4)] for i in range(4)]
    print("six-staple reflection is orthogonal and preserves score", dot(x,H))


def wave(lam, q, k):
    """Direct covariance versus square-root resolvent by differentiation."""
    a = 2*lam/(1+lam**2)
    v = (1-lam**2)/(1+lam**2)
    c = (1+q)*a/2
    b = -1-q*q + (1+q)**2*v*v
    # [w^i](1+b*w+q^2*w^2)^(-1/2)
    coef = [F(1)]
    for i in range(1,(k+1)//2):
        coef.append(-((2*i-1)*b*coef[-1]
                      + (2*i-2)*q*q*(coef[-2] if i > 1 else 0))/(2*i))
    prev = cur = [lam**i for i in range(k+1)]
    for t in range(1,k+1):
        new = [c*(cur[abs(i-1)]+cur[i+1])-q*prev[i]
               for i in range(k+1-t)]
        prev, cur = cur, new
        if t % 2:
            assert 1-cur[0] == (1+q)*v*sum(coef[:(t+1)//2])
    return cur[0]


def erasure(M, p):
    law = [(1-p)/M]*M+[p]
    P0 = [[(1-p if x == y else 0) if y < M else p
           for y in range(M+1)] for x in range(M)]+[law]
    P = [[(1-p*p)*v+p*p*w for v,w in zip(row,law)] for row in P0]
    f = [1]*(M//2)+[-1]*(M//2)+[0]
    assert act(P,f) == [(1-p*p)*(1-p)*x for x in f]
    err = F(0)
    for x,row in enumerate(P):
        for i,a in enumerate(row):
            assert a > 0 and a*law[x] == P[i][x]*law[i]
            for h,b in enumerate(row):
                visible = {i,h} - {M}
                pred = f[next(iter(visible))] if len(visible)==1 else 0
                err += law[x]*a*b*(pred != f[x])
    assert 0 < err <= 11*p*p+p/M
    return err


def directed_tree():
    # Complete a truncated free tree to permutations, testing the decoding
    # at one good root. This does not test the probabilistic existence claim.
    from itertools import product as sequences
    letters = [-2,-1,1,2]
    def step(word,a):
        return word[:-1] if word and word[-1] == -a else word+(a,)
    nodes = {()}
    for _ in range(4):
        nodes |= {step(w,a) for w in nodes for a in letters}
    permutations = {}
    for a in (1,2):
        S = {w:step(w,a) for w in nodes if step(w,a) in nodes}
        assert len(set(S.values())) == len(S)
        S.update(zip(sorted(nodes-set(S)),sorted(nodes-set(S.values()))))
        assert set(S) == set(S.values()) == nodes
        permutations[a] = S
        permutations[-a] = {v:k for k,v in S.items()}
    def endpoint(word):
        x = ()
        for a in word:
            x = permutations[a][x]
        return x
    decoded = {endpoint(w):w for w in nodes}
    assert len(decoded) == len(nodes)
    def sign_at_two(w):
        return (-1)**sum(abs(a)==1 for a in w[:2])
    exceptions = 0
    for w in sequences(letters,repeat=4):
        if any(a == -b for a,b in zip(w,w[1:])):
            exceptions += 1
        else:
            assert sign_at_two(decoded[endpoint(w)]) == sign_at_two(w)
    assert F(exceptions,4**4) <= F(3,4)
    print("reduced words decoded at one root", len(nodes),
          "immediate inversions in length four", exceptions, "of", 4**4)


def exponents():
    for j in (128,1024,8192):
        d, k = j**8,j*j
        log_factor = log(2*d)
        # Worst case L=j for spectral failure, L=1 for tree collision.
        log_fail = 12*j*log_factor+log(k)+k*log(F(j*j*k*k,d))
        assert log_fail < 0
        B, N = 2*(2*d)**4, (2*d)**12
        assert 2*j**8*B*B < N-B
        L = int(sqrt(j))
        log_heat = log(2)+12*L*log_factor+j*log(2/(j*j))
        print("j =", j, "log spectral failure upper %.1f" % log_fail,
              "log heat remainder upper at L=floor(sqrt(j)), t=1 %.1f" % log_heat)


if __name__ == "__main__":
    anchors()
    staple()
    for lam in (F(4,5), F(50,51), F(255,256)):
        for q in (F(0), F(2,3), F(31,32), F(1)):
            wave(lam, q, 31)
    print("wave/resolvent agreement at 192 odd depths and parameters")
    for q in (F(0), F(2,3), F(31,32), F(1)):
        lam, k = F(1023,1024), 63
        u = wave(lam,q,k)
        H = min(k,sqrt(k/float(1-q))) if q < 1 else k
        ratio = float(1-u)/(-log(float(lam))*H)
        assert 0 < u < 1 and .25 < ratio < 4
        print("q =", q, "loss / (m H) = %.6f" % ratio,
              "loss after 7 runs = %.6f" % float(1-u**7))
    for M in (4,8,16,32):
        print("M =", M, "erasure predictor failure times M^2 = %.6f" %
              float(M*M*erasure(M,F(1,M))))
    directed_tree()
    exponents()
