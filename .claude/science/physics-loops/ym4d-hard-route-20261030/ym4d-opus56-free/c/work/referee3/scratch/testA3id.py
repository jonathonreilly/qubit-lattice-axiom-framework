import math,itertools,time
from testFK import gl,I0,comps
from testPin import Zang,E3,etaweights
from mc_annulus import sim
xs,ws=gl(12)
for beta in (0.8,3.0):
    b=[beta,0.5*beta,0.8*beta]
    num=den=clu=0.0
    for i in itertools.product(range(12),repeat=3):
        mm=[xs[k] for k in i]; w=ws[i[0]]*ws[i[1]]*ws[i[2]]
        a=Zang([be*math.sqrt((1-mm[x]**2)*(1-mm[y]**2)) for (x,y),be in zip(E3,b)],16)
        for t in itertools.product((1,-1),repeat=3):
            W=w*a/8*math.exp(sum(be*mm[x]*mm[y]*t[x]*t[y] for (x,y),be in zip(E3,b)))
            den+=W; num+=W*mm[0]*mm[1]*t[0]*t[1]
        for eta,c,k,q in etaweights(mm,b):
            if c[0]==c[1]: clu+=w*a*q*2**k/8*mm[0]*mm[1]
    print("(A.3) beta=%.1f: <s0^1 s1^1>=%.12f  E[m0 m1 1{0<->1}]=%.12f"%(beta,num/den,clu/den))
t0=time.time()
for beta in (0.15,0.3):
    pc,_,n=sim(2,beta,0.0,60000,200)
    K=12; vals=[0.0]+[sim(2,beta,math.pi*k/K,8000,100,False)[1] for k in range(1,K)]+[0.0]
    S=sum((1 if k in (0,K) else (4 if k%2 else 2))*v for k,v in enumerate(vals))*math.pi/K/3
    print("(A.5) full annulus N=2 beta=%.2f: P(crossing)=%.4f +- %.4f ; 1-Z(pi)/Z(0)=%.4f (%.0fs)"%(beta,pc,2*math.sqrt(pc*(1-pc)/n),1-math.exp(S),time.time()-t0),flush=True)
