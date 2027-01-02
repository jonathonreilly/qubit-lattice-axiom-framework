import re,sys
from math import exp,log,sqrt
P=sys.argv[1]+"/"
def rd(f):
    out=[]
    try:
        for l in open(P+f):
            m=re.match(r"T=(\d) L=\d+ bt=([\d.]+) bs=([\d.]+) sweeps=(\d+)x16 xt=([-\d.naie+]+) ([-\d.naie+]+) xs=([-\d.naie+]+) ([-\d.naie+]+) planted=(\d)",l)
            if m: out.append(dict(T=int(m[1]),bt=float(m[2]),bs=float(m[3]),xt=float(m[5]),dt=float(m[6]),xs=float(m[7]),ds=float(m[8]),pl=int(m[9])))
    except FileNotFoundError: pass
    return out
A=rd("runA.out")+rd("runB.out")+rd("runB2.out")+rd("runD.out"); Vr=rd("runV.out"); C=rd("runC.out")
N=[(0.46166644,0.269308),(0.68686955,0.180384),(0.81838977,0.080716)]
def get(L,T,bt,bs,pl=0):
    # weighted mean of all runs at this point (the third node was measured several times, see PREREG.md)
    m=[r for r in L if r["T"]==T and abs(r["bt"]-bt)<1e-7 and abs(r["bs"]-bs)<1e-7 and r["pl"]==pl]
    if not m: return None
    w=[1/r["dt"]**2 for r in m]; r=dict(m[0]); r["xt"]=sum(a*b["xt"] for a,b in zip(w,m))/sum(w); r["dt"]=sum(w)**-.5; r["n"]=len(m)
    if len(m)>1: print("   T=%d bt=%.6f: %d runs"%(T,bt,len(m)),["%.9f+-%.1e"%(q["xt"],q["dt"]) for q in m],"mean %.9f+-%.1e"%(r["xt"],r["dt"]))
    return r
def d(r): return 2*log(1+r)-log(1+r*r)
def inv(F):
    lo,hi=0.0,0.5
    for _ in range(100):
        m=(lo+hi)/2
        if d(m)<F: lo=m
        else: hi=m
    return lo
def combine(name,vals):
    if any(v is None for v in vals): print(name,"incomplete"); return
    F=sum(c*v[0] for (s,c),v in zip(N,vals)); e=sqrt(sum((c*v[1])**2 for (s,c),v in zip(N,vals)))
    # weighted fit a s^5 + b s^7, integrated exactly
    S=[[0,0],[0,0]];b=[0,0]
    for (s,c),v in zip(N,vals):
        f=(s**5,s**7); w=1/v[1]**2
        for i in (0,1):
            b[i]+=w*f[i]*v[0]
            for j in (0,1): S[i][j]+=w*f[i]*f[j]
    det=S[0][0]*S[1][1]-S[0][1]**2; a0=(b[0]*S[1][1]-b[1]*S[0][1])/det; a1=(S[0][0]*b[1]-S[0][1]*b[0])/det
    X=0.85; F2=a0*X**6/6+a1*X**8/8
    chi=sum(((v[0]-a0*s**5-a1*s**7)/v[1])**2 for (s,c),v in zip(N,vals))
    print("%s: values %s"%(name,["%.6f+-%.6f"%v for v in vals])); print("   3-node %.6f +- %.6f ; fit s^5,s^7: %.6f (chi2 %.2f, 1 dof); quadrature error taken %.6f"%(F,e,F2,chi,abs(F-F2)))
    return F,sqrt(e*e+(F-F2)**2)
vals=[]
for s,c in N:
    a,b=get(A,2,s,.85),get(A,4,s,.85); vals.append((324*(a["xt"]-b["xt"]),324*sqrt(a["dt"]**2+b["dt"]**2)) if a and b else None)
r=combine("path 1, dF/ds",vals)
if r:
    F,s=r; print("F = %.6f +- %.6f ; bound of (2008): 0.016194 ; distance %.1f sigma"%(F,s,(0.016194-F)/s)); print("S(2;3^3) between %.6f and %.6f (+- %.6f); bound 0.00813"%(exp(F/2)-1,inv(F),s/2))
vals=[]
for s,c in N:
    a,b=get(C,2,s,s),get(C,4,s,s); vals.append((648*((a["xt"]+a["xs"])/2-(b["xt"]+b["xs"])/2),324*sqrt(a["dt"]**2+a["ds"]**2+b["dt"]**2+b["ds"]**2)) if a and b else None)
r=combine("path 2, dF/dbeta",vals)
if r: print("F = %.6f +- %.6f"%r)
vals=[]
for s,c in N:
    a,b=get(A,2,s,.85),get(Vr,2,s,.85,1); vals.append((162*a["xt"]-324*b["xt"],sqrt((162*a["dt"])**2+(324*b["dt"])**2)) if a and b else None)
r=combine("variance, d log(1+V)/ds",vals)
if r: print("V = Var(K)/M^2 = %.6f +- %.6f ; bound of (2012): 0.00813 ; distance %.1f sigma"%(exp(r[0])-1,r[1],(log(1.00813)-r[0])/r[1]))
a,b=get(A,2,.81838977,0.0),get(A,4,.81838977,0.0)
if a and b:
    print("bs=0: 324 (x2-x4) = %.6f +- %.6f"%(324*(a["xt"]-b["xt"]),324*sqrt(a["dt"]**2+b["dt"]**2)))
    def I(n,x):
        t=1.0
        for k in range(1,n+1): t*=x/2/k
        s=t
        for k in range(1,60): t*=(x/2)**2/(k*(k+n)); s+=t
        return s
    # circuits by length (3,4,5 exact; 6,7,8 from the closed nonbacktracking walks, an upper estimate)
    cnt={3:27,4:81,5:324,6:1148,7:5508,8:26366}
    def FF(s):
        u=I(2,s)/I(1,s); S=lambda t:sum(n*u**(l*t) for l,n in cnt.items()); return 2*log(1+S(2))-log(1+S(4))
    x=.81838977; h=1e-5; print("      exact (blocks up to length 8): %.6f"%((FF(x+h)-FF(x-h))/(2*h)))
