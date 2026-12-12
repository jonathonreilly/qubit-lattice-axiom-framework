import json, numpy as np
T=json.load(open("table1.json"))
H={tuple(map(int,k.split(","))):v[3] for k,v in T.items()}
g1=11/(3*np.pi**2)
Ds=sorted({k[0] for k in H}); ns=sorted({k[1] for k in H})
def Hinf(D):
    # extrapolate n -> infinity with a + b/n + c/n^2 from the three largest n >= 4D
    cand=[n for n in ns if (D,n) in H and n>=4*D]
    if len(cand)<3: return None,None
    n3=cand[-3:]
    M=np.array([[1,1/n,1/n**2] for n in n3]); y=np.array([H[(D,n)] for n in n3])
    a3=np.linalg.solve(M,y)[0]
    n2=cand[-2:]
    a2=(H[(D,n2[1])]*n2[1]-H[(D,n2[0])]*n2[0])/(n2[1]-n2[0])
    return a3,abs(a3-a2)
print("H1(D,n): rows D, selected n; last columns: n->inf extrapolation (3-point) and |3pt-2pt|")
sel=[8,16,24,32,48,64,96,128]
print("   D "+"".join("%10d"%n for n in sel)+"        inf      diff")
Hi={}
for D in Ds:
    a,e=Hinf(D)
    Hi[D]=(a,e)
    print("%4d "%D+"".join("%10.5f"%H[(D,n)] if (D,n) in H else "         ." for n in sel)+("  %9.5f %8.5f"%(a,e) if a is not None else ""))
print("\nlog-slope check: -(H1inf(2D)-H1inf(D))/log 2 against g1=%.6f"%g1)
for D in Ds:
    if 2*D in Hi and Hi[D][0] is not None and Hi[2*D][0] is not None:
        print("  D=%2d -> %2d : %.5f   ratio to g1 log2: %.4f"%(D,2*D,(Hi[D][0]-Hi[2*D][0])/np.log(2),(Hi[D][0]-Hi[2*D][0])/(g1*np.log(2))))
json.dump({str(D):Hi[D] for D in Ds},open("Hinf.json","w"))
print("\nGaussian decrement ratio Delta_G/(g1 log b) at n = 4bd, 8bd, 16bd and n -> inf")
for b in (2,3,4,6,8):
    for d in (1,2,3,4,5,6,8,10,12):
        D=b*d
        row=[]
        for m in (4,6,8,12,16):
            n=m*D
            if (d,n) in H and (D,n) in H: row.append("n=%dbd:%.4f"%(m,(H[(d,n)]-H[(D,n)])/(g1*np.log(b))))
        if D in Hi and Hi[D][0] is not None and Hi[d][0] is not None:
            row.append("inf:%.4f(+-%.4f)"%((Hi[d][0]-Hi[D][0])/(g1*np.log(b)),(Hi[d][1]+Hi[D][1])/(g1*np.log(b))))
        if row: print("  b=%d d=%2d  "%(b,d)+"  ".join(row))
