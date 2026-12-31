"""SL319. Exact finite transfers, rational outward bounds on every square root."""
from fractions import Fraction as F
from itertools import product
from math import isqrt

N = 10**48


def root(x, up=False):
    assert x >= 0
    a = isqrt(x.numerator * N**2 // x.denominator)
    y = F(a, N)
    assert y*y <= x < (y + F(1, N))**2
    return y + F(int(up and y*y < x), N)


def mat(n, f):
    return [[f(i, j) for j in range(n)] for i in range(n)]


def mul(A, B):
    return mat(len(A), lambda i,j: sum(a*B[k][j] for k,a in enumerate(A[i])))


def trace(A):
    return sum(A[i][i] for i in range(len(A)))


def fourth(A):
    B = mul(A, A)
    return trace(mul(B, B))


def pair(A, B):
    return sum(x*y for u,v in zip(A,B) for x,y in zip(u,v))


def neg(A, B):
    return mat(len(A), lambda i,j: A[i][j]-B[i][j])


def control():
    # Three levels: 1, 3/4, 1/4. Rare third state with rational unit amplitude.
    omega = (F(12,13)*F(3,5), F(12,13)*F(4,5), F(5,13))
    assert sum(x*x for x in omega) == 1
    R = mat(3, lambda i,j: omega[i]*omega[j]/4 + F(i==j,4)
            + F(1,2)*((omega[i]*omega[j]*F(13,12)**2) if i<2 and j<2
                      else F(i==j)))
    Q = mul(R, R)
    A = mul(Q, Q)
    # l=2, b=12, H=R^2.
    H = Q
    z = trace(Q)
    S = mul(A, H)
    Z = pair(S,S)
    assert Z == 1+F(3,4)**12+F(1,4)**12
    r = 3
    p = [Q[i][i]/z for i in range(3)]
    prob = err = first = second = globalHS = 0
    wrong = False
    for pins in product(range(3), repeat=r):
        mass = p[pins[0]]*p[pins[1]]*p[pins[2]]
        prob += mass
        K = [mat(3, lambda i,j: z*Q[i][t]*Q[t][j]/(r*Q[t][t])) for t in pins]
        B = mat(3, lambda i,j: sum(k[i][j] for k in K))
        L = [mat(3, lambda i,j: A[i][j]*k[i][j]/B[i][j]) for k in K]
        for i,j in product(range(3),repeat=2):
            assert sum(m[i][j] for m in L)==A[i][j]
            assert sum(abs(m[i][j]-k[i][j]) for m,k in zip(L,K))==abs(A[i][j]-B[i][j])
        # Use raw endpoint summation on one side, trace gluing on the other.
        true = mat(r, lambda i,j: sum(L[i][x][y]*H[y][v]*L[j][v][w]*H[w][x]
                                    for x,y,v,w in product(range(3), repeat=4)))
        gram2 = mat(r, lambda i,j: trace(mul(mul(K[i],H),mul(K[j],H))))
        assert sum(map(sum,true)) == Z
        wrong |= sum(map(sum,gram2)) != Z  # dropping posterior denominators
        delta = neg(A,B)
        d2 = pair(delta,delta)
        globalHS += mass*d2
        l1 = sum(abs(x) for row in neg(true,gram2) for x in row)
        assert l1 <= d2+2*root(d2*Z,True)
        E = mat(3, lambda i,j:A[i][j]+B[i][j]-2*root(A[i][j]*B[i][j]))
        f = trace(mul(mul(E,H),mul(A,H)))
        q = trace(mul(mul(E,H),mul(E,H)))
        first += mass*f
        second += mass*q
        distance = sum(true[i][j]+gram2[i][j]-2*root(true[i][j]*gram2[i][j])
                       for i,j in product(range(r), repeat=2))
        assert distance <= (2*root(f,True)+root(q,True))**2 + F(1,10**40)
        err += mass*(root(distance,True)+root(d2,True))**2
        # Monotone deletion of two rows and columns for the actual table.
        M = mat(r,lambda i,j:root(true[i][j]/Z))
        assert M[0][0]**4 <= fourth(M)
        # The deterministic validation formula with dyadic-free real normalization.
        weights = [z/(r*Q[t][t]) for t in pins]
        QAQ = mul(Q,mul(A,Q))
        residual = (pair(A,A)-2*sum(a*QAQ[t][t] for a,t in zip(weights,pins))
                    + sum(a*b*A[t][u]**2 for a,t in zip(weights,pins)
                          for b,u in zip(weights,pins)))
        assert residual == d2
    assert prob == 1 and wrong
    assert first <= z*z/r and second <= z*z/r and globalHS <= z*z/r
    assert err <= 16*z*z/r
    print("all 27 lists, both contractions, short residual and omitted denominator passed")


def signs():
    # Correct pin frequencies in a rational two-state positive transfer.
    # Rank-one factors then sum to the exact A. Both stationary masses are positive.
    for m in (20, 80):
        b = 8*m
        for slow in (True, False):
            lam = 1-F(1,m*m if slow else m)
            t = F(1,10**9)
            u = ((1-t*t)/(1+t*t),2*t/(1+t*t))
            def R(k):
                return mat(2,lambda i,j: lam**k*F(i==j)+(1-lam**k)*u[i]*u[j])
            Q = R(2)
            A = R(4)
            H = R(b//2-4)
            K = [mat(2,lambda i,j:Q[i][a]*Q[a][j]) for a in range(2)]
            assert all(sum(T[i][j] for T in K)==A[i][j] for i,j in product(range(2),repeat=2))
            P = mat(2,lambda i,j: trace(mul(mul(K[i],H),mul(K[j],H))))
            assert P == mat(2,lambda i,j:R(b//2)[i][j]**2)
            purity = fourth(R(b//2))/(1+lam**b)**2
            assert (purity < F(79,100)) == slow
            # A repeated pin makes every posterior uniform, independent of the state.
            iid = mat(3,lambda i,j:F(1,3))
            assert fourth(iid)==1 and purity<1
    # Six first nonzero real oscillators, using exp(pi) < 24.
    assert F(23,25)**6 < F(61,100)
    assert F(215,1000)/4 > F(1,20)
    assert F(215,1000)*F(7,3) > F(1,2)
    print("rare sign, gapped sign, false common label, oscillator and scale controls passed")


if __name__ == "__main__":
    control()
    signs()


def power_controls():
    # Top vector rotates and the signed second direction is not removed.
    # The first model has a nearly degenerate simple top.
    for rho in (F(9999,10000),F(3,5)):
        a = (F(3,5),F(4,5))
        t = F(1-rho)/10000
        c,s = (1-t*t)/(1+t*t), 2*t/(1+t*t)
        u = (a[0]*c-a[1]*s,a[0]*s+a[1]*c)
        def spectral(x, lam):
            return mat(2,lambda i,j: x[i]*x[j]*(1-lam)+lam*F(i==j))
        # The normalized table is Y/sqrt(1+rho^2), with positive entries.
        S = spectral(a,rho)
        # Restore the exact prescribed Hilbert-Schmidt normalization by
        # using a distinct rational Pythagorean rotation of (1,rho).
        b = t/8
        C,D = (1-b*b)/(1+b*b),2*b/(1+b*b)
        top,other = C+rho*D,rho*C-D
        Y = mat(2,lambda i,j:top*u[i]*u[j]+other*(F(i==j)-u[i]*u[j]))
        Z = pair(S,S)
        assert pair(Y,Y)==Z and top>1>other>0
        difference = neg(Y,S)
        e = root(pair(difference,difference),True)
        g = 1-rho
        assert e<g/100
        Delta = (5*e+e*root(Z,True)/(1-e))/g
        for k in (1,2,5,32):
            T = spectral(a,rho**k)
            X = spectral(u,(other/top)**k)
            E = neg(X,T)
            assert pair(E,E) <= Delta**2
            E0 = neg(mat(2,lambda i,j:top**k*X[i][j]),T)
            eps = (1+e)**k-1
            assert pair(E0,E0) <= eps**2
            # (8) on the exact vacuum complement.
            v = (-a[1],a[0])
            loss = 1-sum(sum(X[i][j]*v[j] for j in range(2))**2 for i in range(2))
            assert abs(loss/(1-rho**(2*k))-1) <= 4*e/g
            # (10) permits principal entry deletion in the numerator.
            kept = (Y[0][0]/top)**k
            ratio4 = kept**4/pair(X,X)**2
            purity = fourth(T)/pair(T,T)**2
            assert ratio4<=fourth(X)/pair(X,X)**2
            assert root(root(ratio4,True),True) <= root(root(purity))+2*min(eps,Delta)
            assert root(pair(X,X)) >= (1-Delta)*root(pair(T,T),True)
            assert root(pair(X,X),True) <= (1+Delta)*root(pair(T,T))
            assert purity < 1  # renormalizing after deletion yields 1
    print("rotating top, all-wait loss, powered comparisons and false deletion passed")


if __name__ == "__main__":
    power_controls()


def sparse_obstruction():
    # Uniform reset labels. Exactly the entry-count price in (12).
    for n in (3,7,11):
        for m in range(1,n+1):
            M = mat(n,lambda i,j:F((i<m) and (j<m),n))
            P = M
            for k in range(1,5):
                assert fourth(P)==F(m,n)**(4*k)
                assert F(m,n)**2==F(m*m,n*n)
                P=mul(P,M)
    for x in ((F(1),F(1)),(F(1),F(1,10)),(F(1),F(2,5),F(1,4))):
        h=sum(v*v for v in x)
        purity=sum(v**4 for v in x)/h**2
        for cut in range(1,len(x)+1):
            m=sum(v*v for v in x[:cut])/h
            a2=sum(x[:cut])**2/h
            bound=m**4-(a2-m*m)**2/2
            assert bound<=purity
            if len(x)==cut==2:
                assert bound==purity
    print("sparse deletion powers, diagonal trial and exact reset cost passed")


if __name__ == "__main__":
    sparse_obstruction()
