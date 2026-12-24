# refD: the displayed chain  sum_{x_i>1-delta/8} x_i^n <= sum_l exp(-n nu(l)) <= ...  with "sum_l" over ALL l in N^v versus restricted to nu(l)<delta/8
import math
def ive_ratio(L,y):
    M=int(max(L+60,2*math.sqrt(40*y)+L+60)); f=[0.0]*(M+2); f[M]=1e-300
    for n in range(M,0,-1):
        f[n-1]=f[n+1]+2*n/y*f[n]
        if f[n-1]>1e250:
            for j in range(n-1,M+2): f[j]*=1e-250
    return [f[l+1]/f[1] for l in range(L+1)]
eps=0.02; w=6; t=2.0; n=int(t/(eps*w)); delta=0.1; kap=0.0
for eps,w,t in [(0.05,5,4.0),(0.02,6,6.0),(0.01,7,8.0)]:
    n=round(t/(eps*w))
    for Lcut in (50,500,5000):
        c=ive_ratio(Lcut,1/eps); s=0; sr=0; rhs=sum(math.exp(-0.14*n*eps*w*l*(l+2)) for l in range(200))
        for l in range(Lcut+1):
            nu=1-c[l]**w; s+=math.exp(-n*nu)
            if nu<delta/8: sr+=math.exp(-n*nu)
        print("v=1 eps=%g w=%d n=%d: sum over l<=%d of e^{-n nu}=%.6g   restricted to nu<delta/8: %.6g   claimed upper bound %.6g"%(eps,w,n,Lcut,s,sr,rhs))
