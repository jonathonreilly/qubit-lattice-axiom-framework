# Free scalar field in 4D: box number D(M;a) = 16 log Z(M) - log Z(2M) at fixed physical M, m.
# log Z = -(1/2) sum_p log(phat^2 + (m a)^2).  Pure python; symmetry reduction p->-p and permutations.
import math, sys
from collections import Counter
def vals(n):
    # distinct values of 4 sin^2(pi k/n), with multiplicity
    out=[]
    for k in range(n//2+1):
        mult = 1 if (k==0 or (n%2==0 and k==n//2)) else 2
        out.append((4*math.sin(math.pi*k/n)**2, mult))
    return out
def S(n, mu2, skip0=False):
    v=vals(n); L=len(v)
    tot=0.0; comp=0.0
    fact={1:1,2:2,3:6,4:24}
    log=math.log
    for i in range(L):
        xi,wi=v[i]
        for j in range(i,L):
            xj,wj=v[j]
            for k in range(j,L):
                xk,wk=v[k]
                s3=xi+xj+xk+mu2; w3=wi*wj*wk
                sub=0.0
                for l in range(k,L):
                    xl,wl=v[l]
                    # number of permutations of (i,j,k,l)
                    if i==j:
                        if j==k:
                            m = 1 if k==l else 4
                        else:
                            m = 6 if k==l else 12
                    else:
                        if j==k:
                            m = 4 if k==l else 12
                        else:
                            m = 12 if k==l else 24
                    a=s3+xl
                    if a<=0.0:
                        continue
                    sub+=m*wl*log(a)
                y=w3*sub-comp; t=tot+y; comp=(t-tot)-y; tot=t
    return tot
def D(n, mM):
    mu2=(mM/n)**2
    return -0.5*(16*S(n,mu2)-S(2*n,mu2))
if __name__=="__main__":
    for mM in (0.5,2.0,6.0):
        prev=None; pd=None
        print("m*M =",mM)
        for n in (4,8,16,32,64):
            d=D(n,mM)
            if prev is None: print(n, "%.12f"%d)
            else:
                diff=d-prev
                print(n,"%.12f"%d,"diff to n/2: %.4e"%diff, "" if pd is None else "ratio %.4f"%(pd/diff))
                pd=diff
            prev=d
    print("massless, zero mode dropped; G(n)=-(1/2)(16S(n)-S(2n)) + 15 log n")
    prev=None;pd=None
    for n in (4,8,16,32,64):
        g=-0.5*(16*S(n,0.0)-S(2*n,0.0))+15*math.log(n)
        if prev is None: print(n,"%.12f"%g)
        else:
            diff=g-prev; print(n,"%.12f"%g,"diff %.4e"%diff,"" if pd is None else "ratio %.4f"%(pd/diff)); pd=diff
        prev=g
