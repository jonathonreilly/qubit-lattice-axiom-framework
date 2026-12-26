# Attempt to BREAK the theorem of port1796.txt inside the family "free photons, stress P(-Box)T, P(0)=1":
# maximise dZ(1) = Z'(1)-Z(1) = -1/2 sum_j 2^{-j-1} log r(2^j) over the zeros of P (real positive), greedy start + coordinate ascent.
# The theorem says: bounded by a constant for every degree.  For comparison the weights 3*4^{-j-1}.
import math,sys
def inner(m,b):
    q=math.sqrt(max(b*b-m*m,0.0)); m2=m*m
    if q<0.05*b:
        u=b-m; return (2*m)**2.5*u**3.5/3.5*(1+u/(2*m)*2.5*3.5/4.5)
    return b*q**5/6-5*m2*b*q**3/24+5*m2*m2*b*q/16-5*m2**3/16*math.log((b+q)/m)
J=11; h=0.03; lo=math.log(0.03)
M=int((J*math.log(2)-lo)/h)+1; G=[math.exp(lo+(i+.5)*h) for i in range(M)]
W=[]
for j in range(J+1):
    b=2.0**j; w=[m**4*inner(m,b) if m<b else 0.0 for m in G]; T=sum(w); W.append([(i,x/T) for i,x in enumerate(w) if x>0])
def dZ(L,n,q):
    tot=0.0; lr=0.0
    E=[2*x for x in L]
    for j in range(J+1):
        w=W[j]; mx=max(E[i] for i,_ in w); lr=mx+math.log(sum(x*math.exp(E[i]-mx) for i,x in w if E[i]-mx>-60))
        if j<J: tot+=(1-q)*q**j*lr
    tot+=q**J*lr+4*n*math.log(2)*q**J*q/(1-q)      # shells j>=J, r grows like b^{4n}
    return -.5*tot
pos=[10**(e/20.0) for e in range(-20,61)]          # sqrt(sigma) from 0.1 to 1000
pos=[p for p in pos if p<2.0**J/8]
Lg=[[math.log(abs(1-m*m/(p*p))+1e-12) for m in G] for p in pos]
def run(q,ns):
    Z=[]; L=[0.0]*M; cur=0.0
    out=[]
    for n in range(1,max(ns)+1):
        best=max((dZ([a+b for a,b in zip(L,Lg[k])],n,q),k) for k in range(len(pos)))
        Z.append(best[1]); L=[a+b for a,b in zip(L,Lg[best[1]])]; cur=best[0]
        if n in ns:
            for sweep in range(3):
                old=cur
                for i in range(n):
                    k0=Z[i]; R=[a-b for a,b in zip(L,Lg[k0])]
                    c=[k for k in range(max(0,k0-4),min(len(pos),k0+5))]
                    v,k=max((dZ([a+b for a,b in zip(R,Lg[k])],n,q),k) for k in c)
                    if v>=cur-1e-12: Z[i]=k; L=[a+b for a,b in zip(R,Lg[k])]; cur=v
                if cur-old<1e-4: break
            zs=sorted(pos[k] for k in Z)
            out.append((n,cur)); print("q=%.2f degree %3d: max dZ = %+.4f   zeros sqrt(sigma)/v from %.2f to %.2f"%(q,n,cur,zs[0],zs[-1])); sys.stdout.flush()
    return out
if __name__=="__main__":
    run(.5,[1,2,3,4,6,8,12,16,24])
    run(.25,[1,2,3,4,6,8,12,16,24])
