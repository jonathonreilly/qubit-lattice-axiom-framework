"""G11. (14) and (2) end to end on a small reflection positive space-time spin law (guide, float64).
Row = ring of 4 spins, colors = parity (d = 2, two sites per color, conditionally independent given everything else), random positive couplings
and fields, circle of 2L rows, mark = random function of row 1. The one-site conditional laws are those of the WHOLE space-time law:
they depend on the two row neighbours and on the same site in both neighbouring rows.
Fixed before the run (tolerance 1e-11 relative to S_0): FAIL if for some j the nonempty components of one color exceed ||f_j - f_{j+1}||^2,
if I_j != sum k q, J_j != sum k(k-1) q, if I^2 > U (I+J), or if (2) fails with the instance's own lambda and M on a window."""
import numpy as np
rng=np.random.default_rng(255911); S=16
bits=((np.arange(S)[:,None]>>np.arange(4))&1)*2-1
worst=-1; tight=0; tight2=0; bad=0; tests=0; maxdeg=0
for inst in range(24):
    L=int(rng.integers(5,9)); Js=rng.uniform(0,1.2,4); h=rng.uniform(-.5,.5,4); Jt=rng.uniform(.1,1.3,4)
    E=(Js*bits*np.roll(bits,-1,axis=1)).sum(1)+bits@h; v=np.exp(E/2)
    K=np.ones((S,S))
    for i in range(4): K=K*np.exp(Jt[i]*np.multiply.outer(bits[:,i],bits[:,i]))
    U=v[:,None]*K*v[None,:]; U/=np.linalg.norm(U,2)
    pw=[np.eye(S)]
    for _ in range(2*L): pw.append(pw[-1]@U)
    Z=np.trace(pw[2*L]); X=rng.normal(size=S)*(bits[:,0] if inst%2 else 1)
    f=[ (pw[1+j]*X[None,:])@pw[L-1]/pw[L+j] for j in range(0,L-1)]
    Sj=[(pw[L+j]*pw[L-j].T*f[j]**2).sum()/Z for j in range(0,L-1)]
    Is=[];Js_=[];Us=[]
    for j in range(1,L-2):
        # axes: a = row -j-1, x = row -j, c = row -j+1, r = row L
        W=np.einsum('ax,xc,cr,ra->axcr',U,U,pw[L+j-1],pw[L-j-1])/Z
        F=np.broadcast_to(f[j][None,:,None,:],W.shape)
        def P(i,G):
            fl=np.arange(S)^(1<<i); w2=W[:,fl]; return (W*G+w2*G[:,fl])/(W+w2)
        loss=Sj[j]-Sj[j+1]; Ij=Jj=Uj=0
        for col in ((0,2),(1,3)):
            i,l=col; Pi=P(i,F); Pl=P(l,F); Pil=P(i,Pl); q1=(W*(Pl-Pil)**2).sum()+(W*(Pi-P(l,Pi))**2).sum()
            D2=F-Pi-Pl+Pil; q2=(W*D2**2).sum(); u=q1+q2
            I=(W*(F-Pi)**2).sum()+(W*(F-Pl)**2).sum(); J=2*(W*D2**2).sum()
            tests+=1; t=1e-11*Sj[0]
            if abs(I-(q1+2*q2))>t or abs(J-2*q2)>t or u>loss+t or I*I>u*(I+J)+t*Sj[0]: bad+=1; print('FAIL',inst,j,col,u,loss)
            tight=max(tight,u/loss); Ij+=I;Jj+=J;Uj+=u; maxdeg=max(maxdeg,q2/(q1+1e-300))
        tight2=max(tight2,Uj/(2*loss)); Is.append(Ij);Js_.append(Jj);Us.append(Uj)
    n=len(Is); H=sum(Sj[1:1+n]); lam=sum(Is)/H; M=sum(Js_)/sum(Is)
    rhs=Sj[1]/(1+n*lam/(2*(1+M))); worst=max(worst,Sj[1+n]/rhs); bad+=Sj[1+n]>rhs*(1+1e-10)
print('color-row tests',tests,'violations',bad)
print('largest (nonempty components of one color)/loss %.4f; largest U/(d loss) %.4f; largest pair share q2/q1 %.3f; largest S_end/bound(2) %.4f'%(tight,tight2,maxdeg,worst))
