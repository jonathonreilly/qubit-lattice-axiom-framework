# G5 resolved: same test with the largest coefficient factored out, so that nothing underflows; two quadratures of the event integral.
import numpy as np
def run(split):
    bad=0; worst=-1e9; rows=[]
    J=np.arange(0,160)
    for beta in (1.0,4.0,16.0,64.0):
        for h in (0.3,0.7,1.2):
            p0=2*np.arcsin(h/2)
            def coef(a,b,nq):
                x,wq=np.polynomial.legendre.leggauss(nq); p=a+(x+1)*(b-a)/2; w=wq*(b-a)/2*(2/np.pi)*np.sin(p)**2*np.exp(beta*(np.cos(p)-np.cos(a)))
                return w@(np.sin(np.outer(p,J+1))/np.sin(p)[:,None]/(J+1)), beta*(np.cos(a)-1)
            ce,le=coef(p0,np.pi,split); ci,li=coef(0,p0,split)       # event part and its complement, each smooth
            for N in (2,4,6):
                V=N*N; c=ce*np.exp(le)+ci*np.exp(li); Z=np.sum((c/c[0])**V)
                lone=np.log(np.sum((c/c[0])**(V-1)*(ce/ce[0]))/Z)+np.log(ce[0])+le-np.log(c[0])
                lall=(np.log(np.sum((ce/ce[0])**V)/Z))/V+np.log(ce[0])+le-np.log(c[0])
                c0=(2/np.pi)*(0.5-np.sin(2)/4); lex=-2*np.log(c0)+3*np.log(beta)+8-beta*h*h/2
                bad+= not (lone<=lall+1e-12 and lone<=lex); worst=max(worst,lone-lall); rows.append((beta,N,h,lone,lall))
    return bad,worst,rows
for q in (400,1200):
    bad,worst,rows=run(q); print("quadrature %d: 36 cases, violations %d, largest log(one)-log(root) = %.3e"%(q,bad,worst))
for r in rows:
    if r[0]==64.0 and r[1]==6: print("  beta=%g N=%d h=%g: log P(one)=%.5f  log root(all)=%.5f"%r)
