"""Finite diagnostics for OA62. Python 3, assertions enabled, no simulation."""

from fractions import Fraction as F
from itertools import combinations, product, accumulate
from math import ceil, exp, isqrt, log, log1p, acosh, tanh, sqrt


def area(poly):
    return abs(sum(x*u-t*y for (x,t),(y,u) in zip(poly,poly[1:]+poly[:1])))//2


def check_cuts(H, m, p):
    # Use actual prescription, independently stretch the two axes.
    q, P, N = isqrt(H), ceil(log(H)**2), m*p
    h, n, B = H-q, H*N, H*m
    axis = []
    for seed in (5, 13):
        widths = []
        for i in range(N//2):
            l = (seed*i+3) % (2*q+1) - q
            widths += [H+l,H-l]
        axis.append(list(accumulate([0]+widths)))
    X,T = axis

    def grow(z, levels):
        k, off = divmod(z, h)
        turns, i = divmod(k, N)
        return turns*n + levels[i] + off*(levels[i+1]-levels[i])//h

    def stretch(point):
        x,t = point
        return grow(x,X),grow(t,T)

    def on_band(x,t):
        # Planar unit square indexed by its lower left point in the cover.
        return x//h - t//h in (0,1)

    def endpoint(k,u):
        i = k//2
        return (i*h+u,(i+1)*h) if k%2 else (i*h,i*h+u)

    def other(v):
        x,t = v
        return x+h,t-h

    def moves(k):
        a,b = (0,1) if k%2 else (1,0)
        return [a]+[b,a]*(h-2)+[b,b,a]

    prev, planar, wall, profiles, used = None, 0, 0, [], set()
    for j in range(2*N*P+1):
        k,r = divmod(j,P)
        u = (2*r+1)*h//(2*P)
        l = endpoint(k,u)
        x,t = l
        path = [l]
        for step in moves(k):
            x += step
            t -= 1-step
            path.append((x,t))
        assert path[-1] == other(l)
        if j < 2*N*P:
            for i,(x,t) in enumerate(path):
                count = sum(on_band(x-dx,t-dt) for dx,dt in product(range(2),repeat=2))
                assert count == (2 if i in (0,len(path)-1) else 4)
                xx,tt = stretch((x,t))
                key = (xx%n,tt%B)
                assert key not in used
                used.add(key)
        path = list(map(stretch,path))
        if prev:
            mid = [] if r else [endpoint(k,0)]
            right = [stretch(other(c)) for c in mid]
            left = [stretch(c) for c in mid]
            poly = prev + right + path[::-1] + left
            A = area(poly)
            W = sum(sum(path[u])-sum(prev[u]) for u in (0,-1))
            assert A>0 and W>0
            planar += A
            wall += W
            profiles.append(2*A+H*W)
        prev = path
    exact = sum((T[i+1]-T[i])*(grow((i+2)*h,X)-X[i]) for i in range(N))
    assert planar == exact and wall == 4*n
    assert sum(profiles) == 2*exact+4*n*H
    print(f"H={H} winding={p} disks={len(profiles)} planar area={planar} "
          f"shell area={sum(profiles)} strip range=[{min(profiles)},{max(profiles)}]")


def moving_width():
    # Two walls start at the same sum level. One moves north then east,
    # the other east then north, so the transverse width doubles on each run.
    H = 16**3
    D, P = 24*H, 8
    assert P**4 == H

    def position(s, wall):
        j,u = divmod(s,2*H)
        x = j*H + (H+min(H,u) if wall else max(0,u-H))
        return x,s-x

    def width(s):
        return position(s,1)[0]-position(s,0)[0]

    prev = None
    summed = 0
    levels = []
    for i in range(24*P+1):
        s = i*(H//P)
        if s%H == 0:
            s += 3
        levels.append(s)
        L,R = position(s,0),position(s,1)
        x,t = L
        path = [(x,t)]
        first_e = s%(2*H)<H
        for j in range(2*width(s)):
            if (j%2==0)==first_e:
                x += 1
            else:
                t -= 1
            if j+1<2*width(s):
                assert position(x+t,0)[0]<x<position(x+t,1)[0]
            path.append((x,t))
        assert path[-1] == R
        if prev:
            before,old = levels[-2],prev
            corners = list(range((before//H+1)*H,s,H))
            poly = (old + [position(k,1) for k in corners] + path[::-1]
                    + [position(k,0) for k in corners[::-1]])
            legs = [before]+corners+[s]
            # Compare digital area with the integral between the true levels.
            exact2 = sum((v-u)*(width(u)+width(v)) for u,v in zip(legs,legs[1:]))
            digital2 = 2*area(poly)
            assert abs(exact2-digital2)<=8*H
            summed += digital2
        prev = path
    assert summed == 3*D*H
    print(f"variable walls cut count={len(levels)-1} planar area={summed//2} "
          f"width range=[{width(0)},{width(H)}]")


def small_shells():
    # Recover the actual width labels from the filled lower planar boundary.
    H,N = 4,12
    seen = set()
    for letters in product(range(isqrt(H)+1),repeat=N//2):
        widths = [k for v in letters for k in (H+v,H-v)]
        columns = [frozenset((i,(i-1)%N)) for i,w in enumerate(widths) for _ in range(w)]
        steps = tuple(i for i,j in enumerate(columns) if columns[i-1]!=j)
        assert [b-a for a,b in zip(steps,steps[1:]+(H*N,))] == widths
        assert steps not in seen
        seen.add(steps)
    assert len(seen) == 3**6
    # The dual annuli and disks meet three at each rim.
    K = 8
    closed = 0
    for rings in product(range(2),repeat=K):
        valid = [disks for disks in product(range(2),repeat=K)
                 if all((rings[i-1]+rings[i]+disks[i])%2==0 for i in range(K))]
        assert len(valid)==1
        assert sum(valid[0]) == 2*sum(rings[i]>rings[i-1] for i in range(K))
        if not any(valid[0]) and any(rings):
            closed += 1
    assert closed == 1
    print(f"width recovery={len(seen)} closed nonempty cap-free annulus choices={closed}")


def mul(A,B):
    return [[sum(x*y for x,y in zip(r,c)) for c in zip(*B)] for r in A]


def tr(A):
    return sum(row[i] for i,row in enumerate(A))


def ext(A):
    pairs = list(combinations(range(len(A)),2))
    return [[A[i][u]*A[j][v]-A[i][v]*A[j][u] for u,v in pairs] for i,j in pairs]


def matrix(a,d,e):
    # A finite character truncation of the heat analogue of (5).
    p = lambda j:F(7,8)**(j*j-1)
    return [[p(j)**(d//2)*p(l)**(e//2)*
             sum(b*p(b)**a for b in range(abs(j-l)+1,j+l,2))
             for l in range(1,5)] for j in range(1,5)]


def trace_check():
    factors = [matrix(1,4,2),matrix(2,2,4),matrix(1,4,4)]
    assert mul(*factors[:2]) != mul(*factors[1::-1])
    Q = mul(mul(*factors[:2]),factors[2])
    D = mul(mul(ext(factors[0]),ext(factors[1])),ext(factors[2]))
    assert D==ext(Q)
    z = 2*tr(D)/tr(Q)**2
    assert 0<z<1 and 1-z==tr(mul(Q,Q))/tr(Q)**2
    print(f"rational noncommuting trace identity, truncated 2nd exterior fraction={float(z):.10g}")


def controls():
    assert (3-sqrt(8))**2 > .029
    for H in (10**6,10**18,10**48):
        P=ceil(log(H)**2)
        print(f"H=10^{round(log(H)/log(10))} limiting cut cost exponent per column="
              f"{4*P*acosh(1+1/P)/log(H):.6f}")
    for B in (16,256,4096):
        def bit(x):
            return 2*log1p(exp(-x))-log1p(exp(-2*x))
        w=log(B)
        # a_lat*B=log B, n=B^2. The hidden bit mass cancels.
        print(f"B={B} gapped bit={bit(w):.8g} collapsing bit={bit(1/B):.8g} "
              f"oscillator spacing 1/n={-log(tanh(1/(2*B))):.8g} "
              f"hidden normalized increment={exp(-1/B):.8g}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    check_cuts(256,12,1)
    check_cuts(196,12,3)
    moving_width()
    small_shells()
    trace_check()
    controls()
