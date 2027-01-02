# equal free energies for L=24,32,48: cold branch for b>=1.11 interpolated in 1/L^2 (quadratic through L=8,12,16), direct data for b<=1.055
import re
from math import *
exec(open("freeen.py").read().split("data={}")[0].split("import sys,glob,re")[1])
D={}
import glob
for fn in sorted(glob.glob("res*.txt")):
    for l in open(fn):
        m=re.match(r"L (\d+) b (\S+) (hot|cold) .* e (\S+) \+- (\S+)",l)
        if m and float(m[5])<4e-4: D.setdefault((m[3],round(float(m[2]),5)),{}).setdefault(int(m[1]),float(m[4]))
def ext(zs,es,z0):
    s=0
    for i,zi in enumerate(zs):
        w=1
        for j,zj in enumerate(zs):
            if j!=i: w*=(z0-zj)/(zi-zj)
        s+=w*es[i]
    return s
base={0.0:0.0}
for b in (0.1,0.2,0.3,0.4,0.5,0.6,0.7,0.8,0.85,0.9): base[b]=D[("hot",b)].get(16,D[("hot",b)].get(12))
base[0.95]=D[("hot",0.95)][16]; base[0.98]=D[("hot",0.98)][16]
for L in (24,32,48):
    N=L*L; hot=dict(base)
    for (s,b),d in D.items():
        if s=="hot" and 1.0<b<=1.0525:
            for M in (L,32,24,16):
                if M in d and d[M]<0.49: hot[b]=d[M]; break
    up={}
    for b in (20,10,5,3.33333,2.5,2,1.66667,1.42857,1.25,1.17647,1.11111):
        d=D[("cold",b)]; up[b]=ext([1/64,1/144,1/256],[d[8],d[12],d[16]],1/N)
    for (s,b),d in D.items():
        if s=="cold" and 1.02<b<=1.056 and L in d and d[L]>0.5: up[b]=d[L]
    bl=sorted(hot); fl=spline(bl,[hot[b] for b in bl])
    P=sorted((1/b,(e-1+0.375*(1-1/N)**2/b)*b*b) for b,e in up.items())
    f0=P[0][1]-(P[1][1]-P[0][1])*P[0][0]/(P[1][0]-P[0][0]); fF=spline([0.0]+[p[0] for p in P],[f0]+[p[1] for p in P])
    ec=lambda b:1-0.375*(1-1/N)**2/b+fF(1/b)/b/b
    def DD(b): return lnZas(L,b)/N**2-4*integ(fF,0,1/b)-4*integ(fl,0,b)
    print("L",L,"direct cold points",[b for b in sorted(up) if b<1.06],"hot up to",bl[-1])
    print("   "," ".join("D(%.4f)=%+.5f"%(b,DD(b)) for b in (1.02,1.03,1.035,1.04,1.045,1.05,1.0525)))
    a,c=1.0,1.07
    if DD(a)*DD(c)<0:
        for _ in range(40):
            m=(a+c)/2
            if DD(a)*DD(m)<=0:c=m
            else:a=m
        print("   b_c(%d)=%.4f e_hot %.4f e_cold %.4f jump %.4f"%(L,a,fl(a),ec(a),ec(a)-fl(a)))
