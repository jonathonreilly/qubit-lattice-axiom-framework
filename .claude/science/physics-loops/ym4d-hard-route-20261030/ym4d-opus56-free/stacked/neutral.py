# Theorem K (idea): plaquette couplings beta*exp(eps*O_P), O_P = sum_{links of P} phi phi' - kappa*sum_{corners} phi^2, phi = massive free field, C = (-Lap+m2)^{-1} on Z^4.
# S(t) = sum_{P in E(t), Q in B(0)} Cov(O_P,O_Q) by Wick; sign of the leading term of Cov(E(t),B(0)) = (beta eps/4)^2 S(t).
import numpy as np, itertools, sys
def props(m2,tmax,n=48):
    p=2*np.pi*(np.arange(n)+.5)/n                      # midpoint rule, converges exponentially
    s=4*np.sin(p/2)**2; S=s[:,None,None]+s[None,:,None]+s[None,None,:]; w=2*np.arcsinh(np.sqrt(m2+S)/2); C={}
    cs={a:np.cos(a*p) for a in range(3)}
    for t in range(tmax+2):
        f=np.exp(-w*t)/(2*np.sinh(w))
        for a in itertools.combinations_with_replacement(range(3),3):
            C[(t,)+a]=np.einsum('ijk,i,j,k->',f,cs[a[0]],cs[a[1]],cs[a[2]])/n**3
    return lambda x: C[(abs(x[0]),)+tuple(sorted(abs(v) for v in x[1:]))]
e=np.eye(4,dtype=int)
def plaq(x,m,n):                                       # quadratic form of O_P: list (coef, y, z); returns function of kappa
    x=np.array(x); c=[x,x+e[m],x+e[m]+e[n],x+e[n]]
    links=[(c[i],c[(i+1)%4]) for i in range(4)]; return links,c
def S(C,t,kap):
    tot=np.zeros(3)                                    # coefficients of 1, kappa, kappa^2
    for i in (1,2,3):
        L1,c1=plaq((t,0,0,0),0,i)
        for j,k in ((1,2),(1,3),(2,3)):
            L2,c2=plaq((0,0,0,0),j,k)
            for a,b in L1:
                for u,v in L2: tot[0]+=C(a-u)*C(b-v)+C(a-v)*C(b-u)
                for u in c2: tot[1]-=2*C(a-u)*C(b-u)
            for a in c1:
                for u,v in L2: tot[1]-=2*C(a-u)*C(a-v)
                for u in c2: tot[2]+=2*C(a-u)**2
    return tot
if __name__=='__main__':
    for m2 in (.5,1,2,4,8):
        C=props(m2,12); q=np.exp(-2*np.arcsinh(np.sqrt(m2)/2)); k1=(1+q)**2/(2*(1+q*q)); print('m2=%g q=%.4f window for t->infinity: kappa in (%.4f,1)'%(m2,q,k1))
        for t in range(0,9):
            a0,a1,a2=S(C,t,0); disc=a1*a1-4*a2*a0; n=C((t,0,0,0))**2
            r=((-a1-np.sqrt(disc))/(2*a2),(-a1+np.sqrt(disc))/(2*a2)) if disc>0 else None; km=-a1/(2*a2)
            print('  t=%d  S<0 for kappa in'%t,None if r is None else '(%.4f,%.4f)'%r,'  minimum over kappa: S/C(t)^2 = %.4f at kappa=%.4f'%((a0+a1*km+a2*km*km)/n,km))
