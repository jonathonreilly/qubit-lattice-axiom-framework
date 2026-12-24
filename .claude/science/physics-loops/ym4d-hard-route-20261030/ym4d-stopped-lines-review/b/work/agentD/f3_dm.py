# F3: domain monotonicity on the cell "one face + its four caps" in the even-site majorant.
# weight = prod_caps d r^5 * d_k r_k * M^2, M = singlet multiplicity of all labels on the seam.
# M^2 = double class integral, so Z_J = E_{U,V} prod_j K_{a_j}(U,V), K_a = sum_n d_n r_n^a chi_n(U) chi_n(V).
import os
for o in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS","VECLIB_MAXIMUM_THREADS"): os.environ[o]="1"
import numpy as np, itertools, math
def bessel(n,x):
    s=0.0;k=0;t=(x/2)**n/math.factorial(n)
    while True:
        s+=t;k+=1;t*=(x/2)**2/(k*(n+k))
        if t<1e-20*s: return s
NQ=160
th,w=np.polynomial.legendre.leggauss(NQ); th=(th+1)*math.pi/2; w=w*math.pi/2*(2/math.pi)*np.sin(th)**2
def chi(n): return np.sin((n+1)*th)/np.sin(th)
def test(b,nmax=30):
    I1=bessel(1,b); r=[bessel(n+1,b)/I1 for n in range(nmax+1)]
    C=np.array([chi(n) for n in range(nmax+1)])
    def K(a):
        c=np.array([(n+1)*r[n]**a for n in range(nmax+1)])
        return (C*c[:,None]).T@C
    KF,KC=K(1),K(5); W=np.outer(w,w)
    Z={}
    for f in (0,1):
        for c in range(5):
            Z[f,c]=float((W*KF**f*KC**c).sum())
    worst=(9,None)
    for f in (0,1):
        for c in range(5):
            J=(f,c)
            for i in ('F','C'):
                if (i=='F' and f==0) or (i=='C' and c==0): continue
                for j in ('F','C'):
                    if (j=='F' and (f==1)) or (j=='C' and c==4): continue
                    Ji=(f-(i=='F'),c-(i=='C')); Jj=(f+(j=='F'),c+(j=='C'))
                    Jij=(Ji[0]+(j=='F'),Ji[1]+(j=='C'))
                    q=Z[Jj]*Z[Ji]/(Z[J]*Z[Jij])-1
                    if q<worst[0]: worst=(q,(J,i,j))
    return worst,KF.min(),KC.min()
for b in (0.3,0.7,1,1.5,2,2.5,3,4,5,6,8,10,14):
    print(b,test(b))
