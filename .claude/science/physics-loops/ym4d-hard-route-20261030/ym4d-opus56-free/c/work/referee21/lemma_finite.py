# Exact test of the lemma in entry (p) of section 18 on finite sets of plaquettes, d = 3 and d = 4.
# Everything in exact rational arithmetic (Fraction). For a finite set Lam the proof of the lemma works word for word with
#   M_Lam = max over q in Lam of <s_q>_{Lam without q}
# (all sets that occur in the proof are subsets of Lam), so the inequality G_Lam(v) <= u M/(1+u M), v = u (1+u M)^(-(4d-7)),
# has to hold with this small M. For every step of the proof the program compares both sides:
#   (1) Z_Lam = sum over closed X of u^|X|                                  (against a sum over all sign configurations)
#   (2) share of the X containing p = u<s_p>/(1+u<s_p>), <.> without p      (against a sum over sign configurations)
#   (3) share = sum over C of u^|C| Z(Lam - N(C))/Z(Lam)                    (exact identity)
#   (4) |N(C)| <= (4d-7)|C|
#   (5) Z(Lam - N(C))/Z(Lam) >= (1+uM)^(-|N(C)|)
#   (6) G_Lam(v) <= u M/(1+u M)
#   (7) M_Lam is the maximum over all subsets as well (Griffiths II), on random subsets
# usage: python3 -I lemma_finite.py
import itertools, random, sys
from fractions import Fraction as F

def box_plaquettes(n):
    d=len(n); out=[]
    for x in itertools.product(*[range(k) for k in n]):
        for a in range(d):
            for b in range(a+1,d):
                if x[a]+1<n[a] and x[b]+1<n[b]:
                    def sh(y,m): 
                        y=list(y); y[m]+=1; return tuple(y)
                    out.append(((x,a,b),((x,a),(sh(x,a),b),(sh(x,b),a),(x,b))))
    return out

def cycle_space(pl):
    """basis (bit masks over plaquettes) of the sets in which every link lies in an even number of plaquettes"""
    links={}
    for i,(_,ls) in enumerate(pl):
        for l in ls: links[l]=links.get(l,0)|(1<<i)
    rows=list(links.values()); npl=len(pl)
    piv={}                                   # row reduce the incidence matrix (links x plaquettes)
    for r in rows:
        for c,pr in piv.items():
            if r>>c&1: r^=pr
        if r:
            c=r.bit_length()-1
            for k in list(piv):
                if piv[k]>>c&1: piv[k]^=r
            piv[c]=r
    free=[c for c in range(npl) if c not in piv]
    basis=[]
    for f in free:
        v=1<<f
        for c,pr in piv.items():
            if pr>>f&1: v|=1<<c
        basis.append(v)
    return links,basis

def all_cycles(basis):
    cyc=[0]
    for b in basis: cyc+= [c^b for c in cyc]
    return cyc

def analyse(name,pl,us,d,check_steps=True,brute=False,rng=random.Random(5)):
    npl=len(pl); links,basis=cycle_space(pl); cyc=all_cycles(basis)
    for b in basis:
        for m in links.values(): assert bin(b&m).count('1')%2==0
    nb=[0]*npl                               # neighbours through a common link, including the plaquette itself
    for m in links.values():
        for i in range(npl):
            if m>>i&1: nb[i]|=m
    def comp(X,p):
        c=1<<p; front=c
        while front:
            i=front.bit_length()-1; front^=1<<i
            new=nb[i]&X&~c; c|=new; front|=new
        return c
    size=[bin(c).count('1') for c in cyc]
    expo=4*d-7; worst=F(0); worst_info=None; nC=set(); worstN=F(0)
    comps=[None]*npl
    for p in range(npl):
        dct={}
        for X in cyc:
            if X>>p&1: dct[comp(X,p)]=1
        comps[p]=list(dct)
    allC=set(c for lst in comps for c in lst)
    NC={}
    for C in allC:
        N=0
        for i in range(npl):
            if C>>i&1: N|=nb[i]
        NC[C]=N; r=F(bin(N).count('1'),bin(C).count('1'))
        assert r<=expo; worstN=max(worstN,r)                                             # (4)
    for u in us:
        pw=[u**k for k in range(npl+1)]
        wt=[pw[s] for s in size]; Z=sum(wt)
        S=[F(0)]*npl
        for X,w in zip(cyc,wt):
            for p in range(npl):
                if X>>p&1: S[p]+=w
        E=[S[p]/(Z-S[p])/u for p in range(npl)]       # <s_p> in the theory without p, from the expansion
        assert all(0<=e<=1 for e in E)
        M=max(E)
        if brute:                                                                         # (1), (2)
            L=sorted(links); idx={l:i for i,l in enumerate(L)}
            pm=[0]*npl
            for i,(_,ls) in enumerate(pl):
                for l in ls: pm[i]^=1<<idx[l]
            Zb=F(0); num=[F(0)]*npl; den=[F(0)]*npl
            for g in range(1<<len(L)):
                sg=[1-2*(bin(g&m).count('1')&1) for m in pm]
                w=F(1)
                for t in sg: w*=1+u*t
                Zb+=w
                for p in range(npl):
                    wp=w/(1+u*sg[p]); num[p]+=wp*sg[p]; den[p]+=wp
            assert Zb/(1<<len(L))==Z
            assert all(num[p]/den[p]==E[p] for p in range(npl))
        if check_steps:                                                                   # (3), (5)
            ZN={}
            for C in allC:
                N=NC[C]; z=F(0)
                for X,w in zip(cyc,wt):
                    if X&N==0: z+=w
                ZN[C]=z/Z
                assert ZN[C]>=(1+u*M)**(-bin(N).count('1'))
            for p in range(npl):
                assert sum(pw[bin(C).count('1')]*ZN[C] for C in comps[p])==S[p]/Z
                assert S[p]/Z==u*E[p]/(1+u*E[p])
        v=u/(1+u*M)**expo; bound=u*M/(1+u*M)
        for p in range(npl):                                                              # (6)
            G=sum(v**bin(C).count('1') for C in comps[p])
            assert G<=bound, (name,u,p,float(G),float(bound))
            if G/bound>worst: worst=G/bound; worst_info=(float(u),p,float(M),float(v),float(G),float(bound))
        # (7) random subsets: <s_q> without q in a subset is never above M
        for _ in range(3):
            keep=0
            for i in range(npl):
                if rng.random()<0.8: keep|=1<<i
            zz=F(0); ss=[F(0)]*npl
            for X,w in zip(cyc,wt):
                if X&~keep==0:
                    zz+=w
                    for p in range(npl):
                        if X>>p&1: ss[p]+=w
            assert all(ss[p]/(zz-ss[p])/u<=E[p] for p in range(npl) if zz!=ss[p])
    print(f"{name:26s} plaquettes {npl:3d} closed sets 2^{len(basis):<2d} connected closed sets {len(allC):5d} "
          f"max |N(C)|/|C| {float(worstN):.3f} (limit {expo})  largest G/bound {float(worst):.4f} at u={worst_info[0]:.2f}, "
          f"M={worst_info[2]:.5f}, v={worst_info[3]:.4f}, G={worst_info[4]:.3e}, bound={worst_info[5]:.3e}",flush=True)

us=[F(k,20) for k in (1,2,4,5,6,7,8,10,12,14,16,18,19)]
analyse("d=3 cube 2x2x2",box_plaquettes((2,2,2)),us,3,brute=True)
analyse("d=3 box 2x2x3",box_plaquettes((2,2,3)),[F(3,10),F(7,10)],3,check_steps=True)
analyse("d=3 box 2x3x3",box_plaquettes((2,3,3)),us,3)
analyse("d=3 box 3x3x3",box_plaquettes((3,3,3)),us,3)
analyse("d=4 cell 2x2x2x2",box_plaquettes((2,2,2,2)),us,4)
analyse("d=4 box 2x2x2x3",box_plaquettes((2,2,2,3)),[F(k,20) for k in (2,4,6,8,10,14,18)],4,check_steps=False)
rng=random.Random(11)
for t in range(12):
    pl=box_plaquettes((2,2,2,3)) if t%2 else box_plaquettes((3,3,3))
    keep=[q for q in pl if rng.random()<0.93]
    analyse(f"random subset {t} d={4 if t%2 else 3}",keep,[F(1,5),F(3,10),F(3,5),F(9,10)],4 if t%2 else 3,check_steps=(len(keep)<60 and t%2==0))
print("all assertions passed")
