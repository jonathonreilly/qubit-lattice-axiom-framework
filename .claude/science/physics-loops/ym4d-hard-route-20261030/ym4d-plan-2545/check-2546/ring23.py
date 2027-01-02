# (23): independent periodic modes E_i=1/i, i<=floor(P).  Guide + exact spot check of the column formulas.
from fractions import Fraction as Fr
import math
from gaussrow import inv, Ring
def exact_spot():
    for z,L in ((Fr(1,2),4),(Fr(5,6),5),(Fr(9,10),6)):
        R=Ring([[1+z*z]],[[z]],2*L)       # precision 1+z^2, -z
        V=lambda d:(z**d+z**(2*L-d))/(1-z**(2*L))
        ok=all(R.S[i][k]*(1-z*z)==V(abs(i-k)) for i in range(2*L) for k in range(2*L))
        ok2=True
        for j in range(0,L-1):
            S=R.S; a=(-j)%(2*L); s2=S[a][a]-S[a][L]**2/S[L][L]
            ok2&=s2==(V(0)-V(L-j)**2/V(0))/(1-z*z)
            # force variance computed directly from the two neighbours given (x_j,R)
            e=[Fr(0)]*(2*L); e[(a-1)%(2*L)]+=z; e[(a+1)%(2*L)]+=z; g=[x-y for x,y in zip(e,R.reg(e,[a,L]))]
            M=R.ip(g,g); D=2+z*z-1/s2; ok2&=(D==1+M)
        print('z=%s 2L=%d: covariance column exact %s ; sigma^2 and D=1+M from neighbour covariance exact %s'%(z,2*L,ok,ok2))
def ratio(P,a,t,T,rho,gam):
    L=round(P/2/a); n=int(T/a+1e-9); tau=round(t/2/a); num=den=0.; SY=[0.,0.]
    for i in range(1,int(P)+1):
        z=math.exp(-a/i); q=z**(2*L); V=lambda d:(z**d+z**(2*L-d))/(1-q); g2=gam(i)
        def pred(dn,df,dd):        # squared norm of regression on two rows with distances dn (near), df (far), dd between
            A,B,C=V(0),V(dd),V(0); cn,cf=V(dn),V(df); det=A*C-B*B; be=(cn*C-cf*B)/det; bf=(cf*A-cn*B)/det
            return be*cn+bf*cf, be
        for j in range(n):
            S,be=pred(tau+j,L-tau,L-j); s2=(V(0)-V(L-j)**2/V(0)); lam=(1-z*z)/((2+z*z-(1-z*z)/s2)*s2); den+=g2*S; num+=g2*be*be*s2*lam/(lam+rho*a)
        SY[0]+=g2*pred(tau+n,L-tau,L-n)[0]; SY[1]+=g2*pred(tau+n,L-n-tau,L)[0]
    return num/den,SY[0]/SY[1]
def rhs(t,T,rho,gam,Imax=4000):
    nu=de=0.
    for i in range(1,Imax+1):
        E=1./i; w=gam(i)*math.exp(-t*E)*(1-math.exp(-2*T*E))/(2*E); de+=w; nu+=w*2*E/(2*E+3*rho)
    return nu/de
if __name__=='__main__':
    exact_spot()
    gam=lambda i:1.0/i**2
    for t,T in ((2.,1.),(10.,1.),(10.,4.)):
        print('t=%g T=%g rho=1  right side of (23): %.5f'%(t,T,rhs(t,T,1.,gam)))
        for P,a in ((60,.1),(60,.05),(60,.025),(240,.05)):
            r,s=ratio(P,a,t,T,1.,gam); print('    P=%4d a=%.3f ratio %.5f   Sn/Yn %.5f   (right side cut at floor P: %.5f)'%(P,a,r,s,rhs(t,T,1.,gam,P)))
    print('right side of (23) at T=1, rho=1 as t grows:',', '.join('t=%g: %.4f'%(t,rhs(t,1.,1.,gam,200000)) for t in (1,10,100,1000)))
    g3=lambda i:1.0 if i<=3 else 0.
    print('three modes only (E=1,1/2,1/3): t=1: %.4f, t=100: %.4f, floor 2E/(2E+3)=%.4f'%(rhs(1,1,1.,g3),rhs(100,1,1.,g3),(2/3)/(2/3+3)))
