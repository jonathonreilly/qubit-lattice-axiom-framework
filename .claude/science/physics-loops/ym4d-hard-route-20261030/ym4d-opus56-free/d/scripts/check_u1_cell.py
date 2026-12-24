# U(1) check of note (2): one transverse site x0, everything else frozen, cell of N heights and 2l-1 free columns.
# Weight exp( (1/eps) sum cos(12-plaquettes) + beta sum over 4 neighbours, heights, columns of cos(A_1(x0) - A_1(x') + frozen) ).
# Gaussian (small-angle) version: V = sum over heights of A_1 at column 0. Exact conditional variance of the angle, compared with the bound.
# In the Gaussian version Var(theta) = <1, H^{-1} 1>, H = (1/eps) (-Delta in u_2, Dirichlet at +-l) + 4 beta for each height; heights decouple when A_2 is frozen too.
import math
def var_angle(N,l,eps,beta,nb=4):
    # solve ((2/eps)+nb*beta) x_j - (1/eps)(x_{j-1}+x_{j+1}) = delta_{j0} on j=-(l-1)..(l-1)
    n=2*l-1; d=[2/eps+nb*beta]*n; e=-1/eps; b=[0.]*n; b[l-1]=1.
    c=[0.]*n; g=[0.]*n
    c[0]=e/d[0]; g[0]=b[0]/d[0]
    for i in range(1,n):
        m=d[i]-e*c[i-1]; c[i]=e/m; g[i]=(b[i]-e*g[i-1])/m
    x=[0.]*n; x[-1]=g[-1]
    for i in range(n-2,-1,-1): x[i]=g[i]-c[i]*x[i+1]
    return N*x[l-1]          # independent heights
for eps in (1e-2,1e-4,1e-6):
    beta=2.0
    for (N,l) in ((int(20/eps**0.5),int(1/eps**0.5)),(int(200/eps**0.5),int(1/eps**0.5))):
        v=var_angle(N,l,eps,beta)
        cost=2/(eps*N*l)+4*beta*2*l/(3*N)      # quadratic cost of the profile (1-|u_2|/l)/N per unit angle^2
        print("eps=%g N=%d l=%d  variance of the angle %.2f   1/cost %.2f   |E e^{i theta}| <= %.2e"%(eps,N,l,v,1/cost,math.exp(-v/2)))
