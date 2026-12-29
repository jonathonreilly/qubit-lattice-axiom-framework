"""RP278 exact checks. Run in this directory with Python 3."""
from fractions import Fraction as F
from itertools import product
from critic278 import root, tr, mm, power, heat, diagonal, massless


def root2n(x, n, up):
    for _ in range(n):
        x = root(x, up)
    return x


def path(K, lengths):
    # Distances in half time steps. Successive marks alternate.
    j = sum(lengths)
    I = range(len(K))
    R, Q = mm(K, tr(K)), mm(tr(K), K)
    assert R != Q and j % 2 == 0
    assert all(sum(row) == 1 for row in list(K)+tr(K))
    Z = heat(R, j)
    D = power(Q, j//2)
    p = [v/Z for v in diagonal(power(Q, j))]
    pairs = list(product(I, repeat=2))
    pi = {(a,b): D[a][b]**2/Z for a,b in pairs}
    h2 = {(a,b): pi[a,b]/p[a]/p[b] for a,b in pairs}
    A, L, laws = [], [], []
    for i,t in enumerate(lengths):
        def arc(s):
            m = mm(power(R, (s-1)//2), K)
            return m if i % 2 else tr(m)
        A.append(arc(t))
        L.append(arc(2*j-t))
        laws.append({(a,b): A[i][a][b]*L[i][a][b]/Z for a,b in pairs})
    omega, mu, marginal, output = {}, {}, dict.fromkeys(pairs,F(0)), dict.fromkeys(pairs,F(0))
    for x in product(I, repeat=5):
        a,b = x[0],x[-1]
        val = D[a][b]/Z
        m = p[a]
        for i,(c,d) in enumerate(zip(x,x[1:])):
            val *= A[i][c][d]
            m *= laws[i][c,d]/sum(laws[i][c,v] for v in I)
        omega[x], mu[x] = val,m
        marginal[a,b] += val
        output[a,b] += m
    assert marginal == pi and sum(output.values()) == 1
    for i in range(4):
        assert all(sum(v for x,v in omega.items() if x[i:i+2]==ab)==laws[i][ab] for ab in pairs)

    def moment(exponent,up,mode):
        if mode == "full":
            return sum(v*root2n((v/mu[x])**2/h2[x[0],x[-1]],exponent,up)
                       for x,v in omega.items())
        return sum(v*root2n((v/(output[a,b] if mode=="pair" else p[a]*p[b]))**2/h2[a,b],
                            exponent,up) for (a,b),v in pi.items())
    for n in [3,4]:
        lower = root2n(1/Z,n,True)/Z
        upper = root2n(1/Z,n,False)
        assert lower <= moment(n,False,"pair") <= moment(n,True,"pair")
        assert moment(n,True,"pair") < moment(n,False,"full")
        assert moment(n,True,"full") <= upper
        assert moment(n,False,"wrong") > 1
    return Z


if __name__ == "__main__":
    K = [[F(v,40) for v in row] for row in ((37,1,2),(2,35,3),(1,4,35))]
    for t in [(5,5,5,5),(5,7,7,5),(5,7,9,11)]:
        assert path(K,t) > 1
    massless()
    print("RP278 exact path, moment, wrong-law and even-shell controls passed")
