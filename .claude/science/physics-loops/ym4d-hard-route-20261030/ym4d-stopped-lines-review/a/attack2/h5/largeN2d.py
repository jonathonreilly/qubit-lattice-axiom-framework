# 2D O(N) model at N = infinity (asymptotically free, mass gap known): exact saddle point on n x n tori.
# per N:  log Z(n;b) = (V/2) b s - (1/2) sum_p log(phat^2 + s) + const*V ,  gap equation  b = (1/V) sum_p 1/(phat^2+s).
# (b = beta/N).  Box number B(M;a) = 4 log Z(M) - log Z(2M).
# "Exact endpoint": the bare coupling b_n is chosen so that a renormalised coupling at the reference period M0 is the same for all spacings.
# Renormalised coupling used here: z0 = sqrt(s(n0)) * n0 at period M0 (n0 = M0/a) held fixed.
import math
def lam(n): return [4*math.sin(math.pi*k/n)**2 for k in range(n)]
def modes(n):
    v=[]
    for k in range(n//2+1):
        v.append((4*math.sin(math.pi*k/n)**2, 1 if (k==0 or (n%2==0 and k==n//2)) else 2))
    return v
def sums(n,s,want_log=True):
    v=modes(n); g=0.0; L=0.0
    log=math.log
    for i,(x,w) in enumerate(v):
        for j in range(i,len(v)):
            y,u=v[j]; m=w*u*(1 if i==j else 2)
            q=x+y+s
            g+=m/q
            if want_log: L+=m*log(q)
    return g/(n*n), L
def solve(n,b):
    # find s with g(s)=b ; g decreasing.  Newton in log s
    lo=1e-12; hi=1e3
    ls=math.log(1.0/(n*n))
    a,c=math.log(1e-14),math.log(1e4)
    for it in range(200):
        s=math.exp(ls); g,_=sums(n,s,False)
        if g>b: a=ls
        else: c=ls
        # derivative
        v=modes(n); d=0.0
        for i,(x,w) in enumerate(v):
            for j in range(i,len(v)):
                y,u=v[j]; m=w*u*(1 if i==j else 2); d+=m/(x+y+s)**2
        d/=n*n
        step=(g-b)/(d*s)
        new=ls+step
        if not (a<new<c): new=0.5*(a+c)
        if abs(new-ls)<1e-15: ls=new; break
        ls=new
    return math.exp(ls)
def logZ(n,b):
    s=solve(n,b); _,L=sums(n,s)
    return 0.5*n*n*b*s-0.5*L, s
if __name__=="__main__":
    for z0 in (1.2,):
        # reference period M0 = 1; boxes M = 1,2,4 (times M0)
        for mult in (1,2,4):
            print("z0 =",z0," box M = %d M0"%mult)
            prev=pd=None
            for n0 in (4,8,16,32,64,128):
                if n0*mult*2>512: break
                b,_=sums(n0,(z0/n0)**2,False)   # gap equation at period M0 defines the bare coupling
                n=n0*mult
                A,s1=logZ(n,b); B,s2=logZ(2*n,b)
                D=4*A-B
                line="a=1/%d b=%.6f  M/a=%d  z(M)=%.6f z(2M)=%.6f  D=%.12f"%(n0,b,n,math.sqrt(s1)*n,math.sqrt(s2)*2*n,D)
                if prev is not None:
                    diff=D-prev
                    line+="  diff %.4e"%diff
                    if pd is not None: line+="  ratio %.4f"%(pd/diff)
                    pd=diff
                prev=D
                print(line)
