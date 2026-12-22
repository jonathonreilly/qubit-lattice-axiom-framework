"""Select rational witnesses. Endpoint.lean checks the comparisons."""
from ast import literal_eval
from fractions import Fraction as F
from pathlib import Path
import math
import os
import sys

HERE = Path(__file__).resolve().parent
for var in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","VECLIB_MAXIMUM_THREADS"):
    os.environ[var] = "1"
sys.path.insert(0,str(HERE.parent/"ym4d-walk45-lean"))
from generate import graph


def pending_caps():
    rules = graph()[3]
    old = {}
    cur = {(0,0):1}
    ans = []
    for n in range(1,10):
        nxt = {}
        for (v,j),mass in cur.items():
            for rev,dx,*_ in rules[6*v:6*v+6]:
                p = (rev//6,(j+dx)%257)
                nxt[p] = nxt.get(p,0)+mass
        for p,val in old.items():
            nxt[p] -= (6 if n==2 else 5)*val
        old,cur = cur,nxt
        ans.append(max(cur.values()))
    return ans


def tables(folder):
    lines = (folder/"Tables.lean").read_text().splitlines()
    data = [literal_eval(s.partition("#")[2]) for s in lines if s.startswith("def counts")]
    def comb(a,b,idx):
        return [0]+[4*p[idx]+2*q[idx] for p,q in zip(data[a],data[b])]
    og,zg,mg = comb(0,1,0),comb(2,3,0),comb(2,3,1)
    get = lambda name: list(map(int,(folder/f"{name}.counts").read_text().split()))[::2]
    def merge(a,b):
        return [min(x,b[i]) if i<len(b) else x for i,x in enumerate(a)]
    def cyclic_lower(kind, j):
        flat = 4 if j % (4 if kind=="M" else 2)==0 else 0
        six = (168 if kind=="O" or j%6==0 else 24) if j%3==0 else 0
        return flat+six

    def without_tails(kind):
        return [val - 4*sum(5**(i-j-1)*cyclic_lower(kind,j) for j in range(2,i))
                for i,val in enumerate(get(kind))]
    ordinary = merge(without_tails("O"),og)
    return ordinary,merge(merge(without_tails("M"),zg),ordinary),merge(without_tails("C"),ordinary),mg


def coeffs(rows):
    def wind(i):
        return 240*8**(2*i)*F(4,25)**26 if 2*i>=26 else 0
    results = []
    for row in rows[:3]:
        d = [6*5**r + 16*sum((r-i)*5**(r-i-1)*row[i] for i in range(2,r)) + 5*wind(r)
             for r in range(len(row)+1)]
        f = [min(row[i]+wind(i),d[i]) for i in range(len(row))]
        results.append((f,d))
    return results


def price(x,depths,coeff,peaks,numeric=F):
    n = numeric
    w = 25*x*x
    t = 1-n(21)/1000/(n(137)/100+n(1000)/313)
    T = sum(w**j for j in range(5))+w**5/(1-w*t*t)
    def at(row,l):
        f,d=coeff[row]
        return 2*(sum(f[i]*x**(2*i) for i in range(2,l))+d[l]*x**(2*l)*T)
    ro,rm,rc=depths
    U = at(0,ro)-48*x**6
    Z = at(1,rm)
    C = min(U,at(2,rc)-48*x**6)
    tail = coeff[1][1][rm]*x**(2*rm)*T
    H = 4*(sum(peaks[i]*x**(2*i) for i in range(4,11))+
           sum(coeff[1][1][i]*x**(2*i) for i in range(11,rm))+tail)
    # Prescribed residue for an intermediate walk. At each length we can
    # also forget the residue. The cube is removed only from the ordinary cap.
    def prescribed(i):
        raw = coeff[0][0][i] - (24 if i==3 else 0)
        return min(raw,coeff[2][1][i])
    J = min(U,2*(sum(prescribed(i)*x**(2*i) for i in range(2,rc))+
                 coeff[2][1][rc]*x**(2*rc)*T))
    if 2*U>=1:
        return None
    P = Z+(H+32*x**6)*U/(1-2*U) + (4*x**4-32*x**6)*(C+2*U*J/(1-2*U))
    return P,U,Z,H,C,J,T


def main():
    folder = Path(sys.argv[1])
    print("pending caps",pending_caps(),flush=True)
    rows=tables(folder)
    c=coeffs(rows)
    approx=[(list(map(float,f)),list(map(float,d))) for f,d in c]
    best=(-1,None)
    for k in range(198500,200700):
        x=k/1000000
        # The ordinary, neutral and residue caps are independently valid.
        # Keep the small search inexpensive by trying separated depth choices.
        for dep in ((26,24,17),(27,24,20),(28,24,23),(29,24,24),(28,24,19)):
            v=price(x,dep,approx,rows[3],float)
            if v is None:
                continue
            gam=x*math.exp(-3.1809*(v[0]+x**14))
            if gam>best[0]:
                best=(gam,(k,dep))
    _,(k,dep)=best
    # Refine the best coarse fugacity without changing its half-depths.
    def objective(j):
        x=j/10**9
        v=price(x,dep,approx,rows[3],float)
        return x*math.exp(-3.1809*(v[0]+x**14))
    k=max(range(1000*k-1000,1000*k+1001),key=objective)
    x=F(k,10**9)
    v=price(x,dep,c,rows[3])
    p,u,z,hh,co,j,t=v
    cn=math.ceil((p+x**14)*10**12)+1
    charge=F(cn,10**12)
    y=F(31809,10000)*charge
    exp_lo=1-y+y*y/2-y**3/6
    def bessel(b):
        u=b/12
        for k in (4,3,2,1):
            u=b/(2*(k+1)+b*u)
        return u
    lo,hi=800053000,850000000
    while hi-lo>1:
        mid=(hi+lo)//2
        if bessel(F(mid,10**9))<x*exp_lo:
            lo=mid
        else:
            hi=mid
    print("witness",lo,k,cn,dep)
    print("P,U,Z,H,C,J,T",*[float(a) for a in v])
    print("budget and fugacity margins",float(charge-p-x**14),
          float(x*exp_lo-bessel(F(lo,10**9))))


if __name__=="__main__":
    main()
