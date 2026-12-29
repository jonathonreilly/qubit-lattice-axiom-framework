"""CE264. Exact checks of the two closures, swaps, parity and controls."""
from fractions import Fraction as F
from itertools import product
from math import prod


def check_arcs():
    # Two link factors. An integral positive transfer formed as a Gram matrix.
    states = list(product(range(2), repeat=2))
    features = ((2,1,1), (1,1,2), (1,3,1), (3,1,4))
    K = { (x,y): sum(a*b for a,b in zip(f,g))
          for x,f in zip(states,features) for y,g in zip(states,features) }
    T = {(x,y): sum(K[x,z]*K[z,y] for z in states) for x,y in K}
    Q = sum(T[x,x] for x in states)
    P = F(sum(z*z for z in T.values()), Q*Q)

    def swap(x, y, mask):
        return tuple(y[i] if mask >> i & 1 else x[i] for i in range(2))

    A = []
    for mask in range(4):
        partial = sum(T[x,swap(x,y,mask)]*T[y,swap(y,x,mask)] for x,y in T)
        raw = joined = 0
        for u,v,x,y in product(states, repeat=4):
            base = K[u,x]*K[v,y]
            a,b = swap(x,y,mask),swap(y,x,mask)
            raw += base*K[a,u]*K[b,v]
            joined += base*K[b,u]*K[a,v]
        assert raw == partial
        assert F(joined,Q*Q) == F(sum(T[x,swap(x,y,3^mask)] *
            T[y,swap(y,x,3^mask)] for x,y in T),Q*Q)
        A.append(F(raw,Q*Q))
    assert A[0] == 1 and A[3] == P and 0 < P < 1
    assert A[1] != A[2]  # complementary moments need not agree
    assert A[2] != A[1]*P  # no exact ratio theorem for arbitrary kernels
    signs = {(u,v):(1+A[1]*u+A[2]*v+P*u*v)/4
             for u,v in product((-1,1), repeat=2)}
    assert min(signs.values()) >= 0 and sum(signs.values()) == 1
    assert sum(w*u*v for (u,v),w in signs.items()) == P
    # Squared complement inequality of section 5 without irrational arithmetic.
    x,y = A[1:3]
    z = (x-y)**2/(1-P)**2 - x - y
    assert z <= 0 or z*z <= 4*x*y
    print("two-link moments", A)


def check_words():
    # Mixture of a coherent constant-string state and its dephasing.
    N,D = 5,23
    for t in [F(0), F(1,2), F(9999,10000), F(1)]:
        P = t*t + (1-t*t)/D
        masks = [F(1)] + [F(1,D)]*(2**N-2) + [P]
        probs = {}
        for word in product((-1,1),repeat=N):
            probs[word] = sum(p*prod(v for i,v in enumerate(word) if j>>i&1)
                              for j,p in enumerate(masks))/2**N
        assert sum(probs.values())==1 and min(probs.values())>=0
        assert sum(prod(z)*p for z,p in probs.items())==P
        assert all(p*2**N == 1-P for z,p in probs.items() if prod(z)<0)
        marginal = [sum(p for z,p in probs.items() if z[:-1]==y)
                    for y in product((-1,1),repeat=N-1)]
        if not t:
            first = marginal
        assert first == marginal


def check_charges():
    assert F(101,100)*F(31,32)<1
    assert F(101,100)*(F(1,2)+F(5,32))<1
    assert 1 + 4*F(1,2)**2 == 2 < 3
    assert F(1,100) - 2*F(1,500) > F(1,200)
    # Same hidden static factor. The wrong assignment puts it in S.
    assert F(1,2)<F(41,50)<2
    assert F(101,200) != (F(11,20))**2  # shared score 1 or 1/10


if __name__ == "__main__":
    check_arcs()
    check_words()
    check_charges()
    print("conditional sign and arc controls passed")
