# Domain monotonicity (DM) of the even-site gas of rows 2122/2127/2140(B) on m disks glued along one square.
# Weight of labels (n_1..n_m): prod d_n r_n^{a_j} * N(n_1..n_m)^2, N = number of SU(2) singlets, r_n = I_{n+1}(b)/I_1(b).
# In 4D a face lies in four cubes, so the cell is: the face itself (area 1) and four caps (area 5).
# Test, for every J, i in J, j not in J:  Z(J+j) Z(J-i) >= Z(J) Z(J-i+j).
import math, itertools, sys, signal; signal.alarm(100)
def bes(n,x):
    s=0.0; t=(x/2)**n/math.factorial(n); k=0
    while True:
        s+=t; k+=1; t*= (x/2)**2/(k*(k+n))
        if t<1e-18*s: return s
def mult_table(L):
    # singlet multiplicity through repeated Clebsch-Gordan; cache on sorted tuples
    from functools import lru_cache
    @lru_cache(None)
    def dec(t):
        if not t: return ((0,1),)
        d={}
        for (k,c) in dec(t[:-1]):
            n=t[-1]
            for q in range(abs(k-n),k+n+1,2): d[q]=d.get(q,0)+c
        return tuple(sorted(d.items()))
    def N(t):
        t=tuple(sorted(x for x in t if x))
        return dict(dec(t)).get(0,0)
    return N
N=mult_table(0)
def Z(areas,b,cut):
    r=lambda n: bes(n+1,b)/bes(1,b)
    tot=0.0
    rng=[range(cut[a]+1) for a in areas]
    w=[[ (n+1)*r(n)**a for n in range(cut[a]+1)] for a in areas]
    for t in itertools.product(*rng):
        if sum(t)%2: continue
        p=1.0
        for x,ww in zip(t,w): p*=ww[x]
        if p<1e-16: continue
        k=N(t)
        if k: tot+=p*k*k
    return tot
def run(disks,b,cut):
    memo={}
    def z(J):
        key=tuple(sorted(disks[x] for x in J))
        if key not in memo: memo[key]=Z(key,b,cut)
        return memo[key]
    worst=(9,None); allm=range(len(disks))
    for m in range(1,len(disks)):
        for J in itertools.combinations(allm,m):
            for i in J:
                for j in allm:
                    if j in J: continue
                    Ji=tuple(x for x in J if x!=i)
                    lhs=z(J+(j,))*z(Ji); rhs=z(J)*z(Ji+(j,))
                    rel=(lhs-rhs)/rhs
                    if rel<worst[0]: worst=(rel,(tuple(disks[x] for x in Ji),disks[i],disks[j]))
    return worst
if __name__=="__main__":
    for b in (0.7,1.0,1.85,2.5,3.0,4.0,6.0):
        cut={1:10 if b>2 else 8, 5:6 if b<=2 else 7}
        print("beta=%.2f r1=%.4f  worst relative gain %.3e at (rest,i,j)=%s"%((b,bes(2,b)/bes(1,b))+run((1,5,5,5,5),b,cut)),flush=True)
