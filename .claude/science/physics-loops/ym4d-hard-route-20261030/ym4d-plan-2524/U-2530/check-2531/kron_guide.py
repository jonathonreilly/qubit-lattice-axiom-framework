#!/usr/bin/env python3
"""GUIDE only: exact-integer mirror of work/lean/Pair.lean at its three points (plus controls)."""
n = 4; N = 10; cI = 4; sI = 9
isA = lambda a: a < 4
isK = lambda a: 5 <= a < 9
odd = lambda a: a == cI or isK(a)
def sq(q): return sum(x*x for x in q)
def M(q, i, j): return (sq(q) if i == j else 0) - q[i]*q[j]
def T(q, a, k):
    if isA(a): return complex(0, 0) if k != cI else (0, q[a])
    if a == cI: return (0, 0)
    if isK(a): return (-M(q, a-5, k), 0) if isA(k) else (0, 0)
    return (0, -q[k-5]) if isK(k) else (0, 0)
def fix(x): return x if isinstance(x, tuple) else (0, 0)
def zmul(x, y): return (x[0]*y[0]-x[1]*y[1], x[0]*y[1]+x[1]*y[0])
def zadd(x, y): return (x[0]+y[0], x[1]+y[1])
def Jh(sign):
    def f(q, a, b):
        if isA(a) and isA(b): return (M(q, a, b), 0)
        if a == cI and isK(b): return (0, sign*sq(q)*q[b-5])
        if isK(a) and b == cI: return (0, sign*sq(q)*q[a-5])
        return (0, 0)
    return f
def Dh(sign):
    def f(q, a, b):
        if isA(a) and b == a+5: return (1, 0)
        if isA(b) and a == b+5: return (1, 0)
        if (a, b) in ((cI, sI), (sI, cI)): return (sign, 0)
        return (0, 0)
    return f
def LQ(L, q, a, b):
    mq = tuple(-x for x in q)
    s = (0, 0)
    for k in range(N): s = zadd(s, zmul(fix(T(q, a, k)), L(q, k, b)))
    t = (0, 0)
    for k in range(N): t = zadd(t, zmul(fix(T(mq, b, k)), L(q, a, k)))
    sg = (-1, 0) if odd(a) else (1, 0)
    return zadd(s, zmul(sg, t))
def idJQ(J, D, q):
    P = sq(q)
    return all(LQ(J, q, a, b) == zmul((-P*P, 0), D(q, a, b)) for a in range(N) for b in range(N))
def idDQ(D, q): return all(LQ(D, q, a, b) == (0, 0) for a in range(N) for b in range(N))
def idQQ(q):
    ok = True
    for a in range(N):
        for b in range(N):
            s = (0, 0)
            for j in range(N): s = zadd(s, zmul(fix(T(q, a, j)), fix(T(q, j, b))))
            ok &= (s == (0, 0))
    return ok
pts = {"ptA": tuple(1000**(6**k) for k in range(4)), "ptB": tuple(10007**(7**k) for k in range(4)), "ptC": (3, -5, 7, -11)}
for name, q in pts.items():
    print(name, "JQ", idJQ(Jh(1), Dh(-1), q), "DQ", idDQ(Dh(-1), q), "QQ", idQQ(q),
          "ctl ghost line JQ", idJQ(Jh(-1), Dh(-1), q), "ctl source sign DQ", idDQ(Dh(1), q))
