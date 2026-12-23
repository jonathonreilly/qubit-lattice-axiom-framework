# One-loop (Ricci) flow of the face model at beta_L = infinity, beta_M = beta_T = beta -> infinity.
# At longitudinal scales >> 1 the transverse plaquettes force U_xy = V_x V_y^{-1}; the target is
# G^V/G with the left-invariant metric Q = beta * (-Laplacian_T).  Colour is a spectator.
# Ric(u,u) = s^2 [ u.u - u.(Q o P)u + 1/2 (Qu).(P o P)(Qu) ],  P = pinv(Q), o = entrywise product.
# Normalisation: one isolated link (sheet) must give d beta/d log(l) = -1/pi  =>  dQ/dt = -(2/pi) R[Q].
import numpy as np
def lap(dim,L):
    k=2*np.pi*np.fft.fftfreq(L)
    s=2-2*np.cos(k)
    if dim==1: return s
    return s[:,None]+s[None,:]
def R(Qk):
    n=Qk.size
    Pk=np.zeros_like(Qk); m=Qk>1e-14*Qk.max(); m.flat[0]=False
    Pk[m]=1/Qk[m]
    Qx=np.fft.ifftn(Qk).real; Px=np.fft.ifftn(Pk).real
    return 1-np.fft.fftn(Qx*Px).real+0.5*Qk**2*np.fft.fftn(Px**2).real
def flow(dim,L,h=1e-3,tmax=12):
    k2=lap(dim,L); Q=k2.astype(float).copy(); mask=k2>0
    t=0; out=[]
    while t<tmax:
        def f(Q):
            r=-(2/np.pi)*R(Q); r.flat[0]=0; return r
        a=f(Q); b=f(Q+0.5*h*a); c=f(Q+0.5*h*b); d=f(Q+h*c)
        Qn=Q+h*(a+2*b+2*c+d)/6
        if (Qn[mask]<=1e-4*k2[mask]).any() or not np.isfinite(Qn).all(): break
        Q=Qn; t+=h
        if int(round(t/h))%int(round(0.25/h))==0:
            rat=Q[mask]/k2[mask]
            Qx=np.fft.ifftn(Q).real
            nn=-(Qx[1] if dim==1 else Qx[1,0])
            out.append((round(t,3),rat.min(),rat.max(),nn))
    return t,out,Q,k2
if __name__=="__main__":
    t,o,Q,k2=flow(1,16)
    print("1D chain (independent sheets): blow-up time",t,"expected pi =",np.pi); print(o[:3],o[-1])
    for L in (4,8,16,32):
        r=R(lap(2,L).astype(float)); k=lap(2,L)
        print("2D transverse L",L,"initial slope R/k2 at (pi,pi):",r[L//2,L//2]/k[L//2,L//2],"at (pi,0):",r[L//2,0]/k[L//2,0],"at kmin:",r[1,0]/k[1,0])
        t,o,Q,k2=flow(2,L)
        print("   blow-up time",t)
        for row in o[::2]: print("   t=%.2f  min Q/k2=%.4f  max Q/k2=%.4f  nn coupling=%.4f"%row)
        m=k2>0; rat=np.where(m,Q/np.where(m,k2,1),np.nan); idx=np.unravel_index(np.nanargmin(rat),rat.shape); print("   smallest ratio at k index",idx)
