# harmonic measure of J in G' minus J (Theorem 6 (b)); finite differences, sparse direct solve, small grids
import numpy as np, math
import scipy.sparse as sp, scipy.sparse.linalg as sla
def solve(b0,b1,a,ap,w1,wp,beta,h,only_crosscut=None):
    x0=b0-a/2; xR=beta+a/2
    nx=int(round((xR-x0)/h)); H=max(w1/2,wp); ny=int(round(H/h))
    xs=x0+h*np.arange(nx+1); ys=h*np.arange(-ny,ny+1)
    XX,YY=np.meshgrid(xs,ys,indexing='ij'); eps=h*1e-6
    ins=((XX>x0+eps)&(XX<b1+2-eps)&(abs(YY)<w1/2-eps))|((XX>b1+1+eps)&(XX<xR-eps)&(abs(YY)<wp-eps))
    J=(abs(YY)<eps)&(XX>b0-ap-eps)&(XX<b0+eps)
    unk=ins&~J
    idx=-np.ones(XX.shape,int); idx[unk]=np.arange(unk.sum())
    I,Jj=np.nonzero(unk); k=idx[I,Jj]; n=len(k)
    rows=[k];cols=[k];vals=[4*np.ones(n)]; rhs=np.zeros(n)
    for di,dj in((1,0),(-1,0),(0,1),(0,-1)):
        ii=I+di;jj=Jj+dj
        q=idx[ii,jj]; m=q>=0
        rows.append(k[m]);cols.append(q[m]);vals.append(-np.ones(m.sum()))
        onJ=J[ii,jj]; rhs[k[onJ]]+=1
    A=sp.csr_matrix((np.concatenate(vals),(np.concatenate(rows),np.concatenate(cols))),shape=(n,n))
    u=np.zeros(XX.shape); u[unk]=sla.spsolve(A.tocsc(),rhs); u[J]=1
    return xs,ys,u
b0,b1,a,ap,w1,wp=1.0,1.4,0.4,0.1,0.3,0.4
lam=math.pi/(2*wp); h=0.025
print('lam=',lam,'(threshold 4.03757)')
v=None
for beta in (4.4,4.8,5.2,5.6,6.0,6.8,7.6):
    xs,ys,u=solve(b0,b1,a,ap,w1,wp,beta,h)
    i=int(round((beta-xs[0])/h)); j=len(ys)//2
    om=u[i,j]
    # cross-cut x=b1+2
    ic=int(round((b1+2-xs[0])/h)); c=np.cos(lam*ys); m=abs(ys)<wp-1e-9
    ratio=(u[ic][m]/c[m])
    low=math.exp(lam*(b1+2))*(1-math.exp(-lam*a))*math.exp(-lam*beta)
    print('beta=%.1f omega=%.4e omega*e^(lam beta)=%.4e  min,max of v/cos on cross-cut=%.3e %.3e  lower bound=%.3e ok=%s'%(beta,om,om*math.exp(lam*beta),ratio.min(),ratio.max(),low*ratio.min(),om>=low*ratio.min()*0.999))
print('case w1/2 > w-prime (re-entrant corner at the ends of the cross-cut):')
wp2=0.4;w12=1.2
xs,ys,u=solve(b0,b1,a,ap,w12,wp2,5.2,h)
ic=int(round((b1+2-xs[0])/h)); m=abs(ys)<wp2-1e-9
r=u[ic][m]/np.cos(math.pi/(2*wp2)*ys[m]); print(' min,max of v/cos =',r.min(),r.max())
