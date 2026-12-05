"""Outward dyadic intervals for the discrete momentum sums.

A double-precision solve only proposes witnesses. The checks after quantization
use integer CSR products, exact dot products and rational error propagation.
"""
import argparse
from fractions import Fraction as F
from itertools import product
from math import factorial, isqrt
import sys
from time import monotonic

import numpy as np
from scipy.linalg import solve
from scipy.sparse import csr_matrix

from stencil import DEN, build

RADIX = 2**18
PHASE = RADIX**2
WITNESS = 2**44
LIMIT = 2**62
SLOTS = ('S', 'A', 'D', 'E', 'C', 'N', 'S1', 'S2')
DIV = (1, 3, 9, 54, 81, 81, 1, 2)


def atan_interval(v):
    s = sum(F((-1)**j, (2*j+1)*v**(2*j+1)) for j in range(30))
    return s, s + F(1, 61*v**61)


def phase_table(period):
    """Each returned component differs from the exact root by at most 1/PHASE."""
    if period <= 0:
        raise ValueError("need a positive period")
    a, b = atan_interval(5)
    c, d = atan_interval(239)
    pl, pu = 16*a - 4*d, 16*b - 4*c
    out = []
    for j in range(period):
        quadrant = (8*j+period)//(2*period)
        r = F(2*j,period) - F(quadrant,2)
        x = r*(pu+pl)/2
        assert abs(x) < 1
        co = sum((-1)**h*x**(2*h)/factorial(2*h) for h in range(11))
        si = sum((-1)**h*x**(2*h+1)/factorial(2*h+1) for h in range(11))
        err = abs(r)*(pu-pl)/2 + F(1, factorial(21))
        assert PHASE*err < F(1,2)
        co, si = round(PHASE*co), round(PHASE*si)
        for _ in range(quadrant % 4):
            co, si = -si, co
        out.append((co,si))
    return np.array(out, dtype=np.int64)


def maxabs(a):
    return int(np.max(np.abs(a), initial=0))


def l1s(abs_values):
    row = int(np.max(np.asarray(abs_values.sum(axis=1)), initial=0))
    col = int(np.max(np.asarray(abs_values.sum(axis=0)), initial=0))
    return max(row,col)


class Laurent:
    def __init__(self):
        self.n, st, self.length = build()
        displacements = []
        indices = []
        vals = []
        for (t, i, j), v in st.items():
            s, a, d, e, c, n = v
            displacements.append(t)
            indices.append(i*self.n+j)
            vals.append((s, a, d, -e, c, n, t[0]*s, -t[0]**2*s))
        self.shift = np.array(displacements, dtype=np.int64)
        self.val = np.array(vals, dtype=np.int64).T
        self.flat, self.index = np.unique(indices, return_inverse=True)
        self.row, self.col = self.flat//self.n, self.flat%self.n
        self.err = {}
        self.op = {}
        for name, col, den in zip(SLOTS, self.val, DIV):
            div = DEN*den
            # Each phase component has 1 unit error. Each nonzero entry has
            # a final downward rounding by less than one additional unit.
            abscol = [0]*len(self.flat)
            for i, c in zip(self.index, col):
                abscol[i] += abs(int(c))
            assert max(abscol)*PHASE < LIMIT
            raw = csr_matrix((abscol, (self.row,self.col)), shape=(self.n,self.n))
            counts = raw.sign()
            self.err[name] = F(2*(l1s(raw)+div*l1s(counts)), div*PHASE)
            self.op[name] = F(l1s(raw),div)

    def symbols(self, point, phases):
        vals = phases[(self.shift @ point) % len(phases)]
        re, im = vals.T
        ans = {}
        for slot, v, den in zip(SLOTS,self.val,DIV):
            c = np.zeros(len(self.flat),dtype=np.int64)
            s = np.zeros_like(c)
            r, h = (-im,re) if slot in ('D','S1') else (re,im)
            np.add.at(c,self.index,v*r)
            np.add.at(s,self.index,v*h)
            c //= DEN*den
            s //= DEN*den
            def sparse(t):
                a = csr_matrix((t,(self.row,self.col)),shape=(self.n,self.n))
                a.eliminate_zeros()
                return a
            ans[slot] = sparse(c),sparse(s)
        return ans


def adj(m):
    return m[0].T.tocsr(), -m[1].T.tocsr()


def limbs(z):
    return [z % RADIX, (z//RADIX) % RADIX, z//PHASE]


def rounded_product(m, b):
    """Floor each component of exact dyadic m @ b to units of 1/WITNESS."""
    u, v = m
    br, bi = b
    rowsum = int(np.max(np.asarray((abs(u)+abs(v)).sum(axis=1)),initial=0))
    r = np.zeros_like(br[0])
    i = np.zeros_like(r)
    for x,y in zip(br,bi):
        cap = rowsum*max(maxabs(x),maxabs(y))
        assert cap + max(maxabs(r),maxabs(i)) < LIMIT
        r = u @ x - v @ y + r
        i = v @ x + u @ y + i
        if x is not br[-1]:
            r //= RADIX
            i //= RADIX
    return r,i


def int_dot(x,y):
    """Exact sum of signed int64 products, with no int64 accumulator overflow."""
    base = 2**20
    if max(maxabs(x), maxabs(y)) >= 2**59:
        raise ArithmeticError("dot operand exceeds the three-limb bound")
    assert x.size*base*base < LIMIT
    xx = (x%base, (x//base)%base, x//(base*base))
    yy = (y%base, (y//base)%base, y//(base*base))
    return sum((base**(j+k))*int(np.sum(a*b,dtype=np.int64))
               for j,a in enumerate(xx) for k,b in enumerate(yy))


def prod_trace(a,b):
    return F(int_dot(a[0],b[0].T)-int_dot(a[1],b[1].T), WITNESS**2)


def frob(a):
    squared = int_dot(a[0],a[0]) + int_dot(a[1],a[1])
    return F(isqrt(squared)+1,WITNESS)


def witness(x):
    # The proposal is arbitrary. Check the integer range after rounding.
    def one(y):
        t = np.rint(WITNESS*y)
        if not np.isfinite(t).all() or np.max(abs(t)) >= 2**58:
            raise ArithmeticError("unusable inverse proposal")
        return t.astype(np.int64)
    return one(x.real), one(x.imag)


def prove_node(symbol, point, phases):
    ms = symbol.symbols(point,phases)
    sz = symbol.n
    def proposal_matrix(key):
        a,b = ms[key]
        return (a.toarray().astype(float)+1j*b.toarray()) / PHASE
    x = solve(proposal_matrix('S'),np.eye(sz),assume_a='gen',check_finite=False)
    s1,s2 = proposal_matrix('S1'),proposal_matrix('S2')
    x1 = -x @ s1 @ x
    x2 = -x @ (s1 @ x1 + s2 @ x)
    b = [witness(h) for h in (x,x1,x2)]
    bs = [(limbs(z[0]),limbs(z[1])) for z in b]
    bn = [frob(z) for z in b]
    # ||rounding||_F < 2 n/WITNESS in each sparse product.
    unit = F(2*sz,WITNESS)
    residual = []
    for j in range(3):
        parts = [rounded_product(ms[key],bs[j-h]) for h,key in
                 enumerate(('S','S1','S2')[:j+1])]
        assert sum(max(maxabs(r),maxabs(i)) for r,i in parts)+WITNESS < LIMIT
        er,ei = (sum(v) for v in zip(*parts))
        if j == 0:
            er.flat[::sz+1] -= WITNESS
        radius = frob((er,ei)) + (j+1)*unit
        radius += sum(symbol.err[key]*bn[j-h] for h,key in
                      enumerate(('S','S1','S2')[:j+1]))
        residual.append(radius)
    e0,e1,e2 = residual
    if e0 >= 1:
        raise ArithmeticError("inverse residual does not contract")
    # X = B (I+E)^-1 as a power series through degree two.
    u = 1/(1-e0)
    xerr = [bn[0]*e0*u,
            bn[1]*e0*u + bn[0]*e1*u*u,
            bn[2]*e0*u + bn[1]*e1*u*u + bn[0]*(e2*u*u+e1*e1*u**3)]
    def get(key,j,star=False):
        matrix = adj(ms[key]) if star else ms[key]
        value = rounded_product(matrix,bs[j])
        delta = unit + symbol.err[key]*bn[j] + symbol.op[key]*xerr[j]
        return value,delta,frob(value)
    charged = F(-2*symbol.length,DEN*81)
    error = F()
    # tr[M X0 N* Xj]. The duplicated terms are conjugate in the exact trace.
    for j,key,other,weight in [(2,'A','A',1),(1,'D','A',2),
                               (0,'D','D',1),(0,'E','A',2)]:
        a,da,na = get(key,0)
        bprod,db,nb = get(other,j,True)
        charged += weight*prod_trace(a,bprod)
        error += weight*(na*db+nb*da+da*db)
    # tr(C X), tr(N X). The diagonal's absolute error is <= sqrt(n)||err||_F.
    trace_factor = isqrt(sz)+1
    def linear(key):
        a,da,_ = get(key,0)
        # Python integer sum for the diagonal.
        return F(sum(map(int,a[0].diagonal())),WITNESS),trace_factor*da
    cv,ce = linear('C')
    nv,ne = linear('N')
    charged -= cv
    error += ce
    neutral = -nv/2-F(symbol.length,DEN*81)
    return charged,error,neutral,ne/2


def outward(q, denominator, lower):
    x = q*denominator
    return (x.numerator//x.denominator if lower else -((-x.numerator)//x.denominator))


def main():
    if sys.flags.optimize:
        raise SystemExit("Run with Python assertions enabled for the integer checks.")
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('size',type=int)
    p.add_argument('--full',action='store_true')
    p.add_argument('--point',nargs=4,type=int,help='odd midpoint indices modulo 2N')
    args = p.parse_args()
    size = args.size
    if not 2 <= size <= 4096 or size%2:
        p.error("the grid size must be even and between 2 and 4096")
    st = Laurent()
    roots = phase_table(2*size)
    extent = size if args.full else size//2
    nodes = product(range(1,2*extent,2), repeat=4)
    if args.point is not None:
        if any(j%2 == 0 for j in args.point):
            p.error("midpoint indices must be odd")
        nodes = [args.point]
    totals = [0]*4
    den = 10**8
    count = 0
    start = monotonic()
    for point in nodes:
        ch,ce,ne,en = prove_node(st,np.array(point),roots)
        for k,q in enumerate((ch-ce,ch+ce,ne-en,ne+en)):
            totals[k] += outward(q,den,k%2==0)
        count += 1
    print(f"N={size} full={args.full} nodes={count} point={args.point}")
    print("integer endpoint sums (charged low, high; neutral low, high):",*totals)
    print("common divisor:",count*den)
    print("charged:",F(totals[0],count*den),F(totals[1],count*den))
    print("neutral:",F(totals[2],count*den),F(totals[3],count*den))
    print(f"seconds: {monotonic()-start:.2f}",flush=True)


if __name__ == '__main__':
    main()
