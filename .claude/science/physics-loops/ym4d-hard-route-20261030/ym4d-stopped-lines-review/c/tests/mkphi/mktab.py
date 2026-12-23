# writes log weight tables of f_k = R_b^k Wilson(beta) on a uniform grid in c = cos(phi)
import sys, numpy as np
b=int(sys.argv[1]); k=int(sys.argv[2]); beta=float(sys.argv[3]); out=sys.argv[4]
NT=20000; NC=80
def ratios(x,n=NC):
    N=n+60+int(3*x**0.5*6)+int(2*x); v=np.zeros(N+2); v[N]=1e-280
    for j in range(N,0,-1):
        v[j-1]=v[j+1]+2*j/x*v[j]
        if v[j-1]>1e250: v*=1e-250
    return v[:n+1]/v[1]
n=np.arange(1,NC+1)
M=6000; x,w=np.polynomial.legendre.leggauss(M//4); ph=(x+1)*np.pi/2; wq=w*np.pi/2
def logw(r,phi):
    ch=np.where(np.abs(np.sin(phi))[:,None]>1e-9, np.sin(np.outer(phi,n))/np.where(np.abs(np.sin(phi))>1e-9,np.sin(phi),1)[:,None], np.where((phi<1)[:,None],n,n*(-1.0)**(n+1)))
    s=(ch*(n*r[1:])).sum(1); return np.log(np.maximum(s,1e-300)), s.min()
r=ratios(b*b*beta)**(b*b)
for _ in range(k-1):
    l,mn=logw(r,ph); l-=l.max(); e=np.exp(b*b*l)
    c=np.array([(wq*e*np.sin(j*ph)*np.sin(ph)).sum()/j for j in n]); c/=c[0]; c=np.maximum(c,0)
    r=np.zeros(NC+1); r[1:]=c**(b*b)
co=-1+2*np.arange(NT+1)/NT; l,mn=logw(r,np.arccos(np.clip(co,-1,1)))
if mn<=0: print("warning: nonpositive weight",mn,file=sys.stderr)
np.savetxt(out,l,fmt="%.12g"); print("u1/2=%.5f u1=%.5f"%(r[2],r[3]))
