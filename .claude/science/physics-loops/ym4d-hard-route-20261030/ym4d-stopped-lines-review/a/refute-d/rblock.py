# Test for run 2453 (build.md 55294-56195): the exterior vectors L=6S, T do not depend on the resolution Q.
# Step 1 ("R block"): put S=T=0 in a fibre, i.e. Xt=-X, Ut=-U, and ask for constants c with
#   sum c_i * (relation i)  >= 0  as a quadratic form in (X,U+,U-,G+,G-) for every transverse position y.
# Odd harmonics are centred (J1 -> J1-x/2), which is forced by the mean-zero property of mu.
import math,random,sys
def J(n,x):
    # integral formula with trapezoid rule (spectrally accurate for periodic integrands); fine for x<~200 with N points
    if x<1e-3:
        return (x/2)**n/math.factorial(n)*(1-(x/2)**2/(n+1)+(x/2)**4/(2*(n+1)*(n+2)))
    N=int(40+2.2*x); s=0.0
    for k in range(N):
        t=2*math.pi*(k+.5)/N; s+=math.cos(n*t-x*math.sin(t))
    return s/N
def mult(x):
    if x<0.05:
        A=x*x/4-x**4/64+x**6/2304; D=x**4/64-x**6/2304
        b=x*x/8-x**4/96+x**6/3072; F=x**4/96-x**6/3072
        c=-x**3/16+x**5/384; e=-(x**3/48-x**5/768); V=-(x**4/384-x**6/7680)
    else:
        j0,j1,j2,j3,j4=[J(n,x) for n in range(5)]
        A=1-j0; D=x*x/4-A; b=j2; F=x*x/8-j2; c=j1-x/2; e=-j3; V=-j4
    return A,D,b,F,c,e,V
names=['3626','3627','3659','3663','3665','3672','3676','3677a','3677b']
# form on S=T=0 in terms of P G B K L N DX DU DG FG Q f R0 T0
RB={
'3626':dict(N=1,B=-1,L=1),
'3627':dict(P=2/3,G=1,L=-2,K=1),
'3659':dict(DU=2,DX=-1/3,Q=2,P=-1/3,G=-1,K=1,B=1,L=-1),
'3663':dict(f=4,R0=6,T0=6,Q=-2,G=3,K=-3),
'3665':dict(DG=3,FG=-3,DU=6,f=-7,L=-3,K=3,Q=-1,P=1,DX=1),
'3672':dict(DG=2,DU=2,DX=1,K=-2,Q=-2,P=-1,L=3,G=-2,B=-1),
'3676':dict(T0=6,f=-1,Q=-1,L=-1.5,N=1.5,FG=-1.5),
'3677a':dict(FG=1.5,L=-3.5,N=1,K=1.5,f=3,R0=-2,Q=-1,B=-1.5,G=-1),
'3677b':dict(FG=.5,L=-1.5,N=-1.5,T0=-2,f=1,Q=-1)}
r2=1/math.sqrt(2)
def mats(x):
    A,D,b,F,c,e,V=mult(x); out=[]
    for n in names:
        q=RB[n].get
        g=lambda k:q(k,0.0)
        XX=g('P')*A+g('DX')*D
        uu=.5*(g('DU')*D+g('R0')*A+g('T0')*V); ua=.5*(g('DU')*D+g('R0')*A-g('T0')*V)
        gs=.5*(g('G')*A+g('DG')*D+g('B')*b+g('FG')*F); ga=.5*(g('G')*A+g('DG')*D-g('B')*b-g('FG')*F)
        Xu=.5*r2*(g('Q')*b+g('f')*F)
        Xg=.5*r2*g('K')*c
        ug=.25*(g('L')*c+g('N')*e); uga=.25*(g('L')*c-g('N')*e)
        out.append((XX,uu,gs,Xu,Xg,ug,ua,ga,uga))
    return out
def eig3(m):
    # smallest eigenpair of symmetric 3x3 by Jacobi
    a=[[m[0],m[3],m[4]],[m[3],m[1],m[5]],[m[4],m[5],m[2]]]; v=[[1.,0,0],[0,1.,0],[0,0,1.]]
    for _ in range(12):
        off=0
        for p,q in ((0,1),(0,2),(1,2)):
            if abs(a[p][q])<1e-300: continue
            off+=abs(a[p][q])
            th=(a[q][q]-a[p][p])/(2*a[p][q]); t=(1 if th>=0 else -1)/(abs(th)+math.sqrt(th*th+1)); co=1/math.sqrt(t*t+1); s=t*co
            for k in range(3):
                akp,akq=a[k][p],a[k][q]; a[k][p]=co*akp-s*akq; a[k][q]=s*akp+co*akq
            for k in range(3):
                apk,aqk=a[p][k],a[q][k]; a[p][k]=co*apk-s*aqk; a[q][k]=s*apk+co*aqk
            for k in range(3):
                vkp,vkq=v[k][p],v[k][q]; v[k][p]=co*vkp-s*vkq; v[k][q]=s*vkp+co*vkq
        if off<1e-15*(abs(a[0][0])+abs(a[1][1])+abs(a[2][2])+1e-300): break
    i=min(range(3),key=lambda i:a[i][i]); return a[i][i],[v[k][i] for k in range(3)]
def eig2(p,q,o):
    m=(p+q)/2; d=math.hypot((p-q)/2,o); l=m-d
    if abs(o)<1e-300: v=(1.,0.) if p<=q else (0.,1.)
    else:
        v=(o,l-p); n=math.hypot(*v); v=(v[0]/n,v[1]/n)
    return l,v
def scale(x): return x**4/(1+x*x)      # comparison weight, of the size of D for all x
if __name__=='__main__':
    grid=[10**(-1.5+4.0*i/160) for i in range(161)]
    pre=[]
    for x in grid:
        w=1/scale(x); pre.append([[t*w for t in m] for m in mats(x)])
    n=len(names)
    def worst(c):
        best=(1e300,None)
        for i,ms in enumerate(pre):
            m=[sum(c[k]*ms[k][j] for k in range(n)) for j in range(9)]
            l,v=eig3(m[:6])
            if l<best[0]:
                a,b_,g_=v
                gr=[ms[k][0]*a*a+ms[k][1]*b_*b_+ms[k][2]*g_*g_+2*(ms[k][3]*a*b_+ms[k][4]*a*g_+ms[k][5]*b_*g_) for k in range(n)]
                best=(l,gr,i,'s')
            l,v=eig2(m[6],m[7],m[8])
            if l<best[0]:
                gr=[ms[k][6]*v[0]**2+ms[k][7]*v[1]**2+2*ms[k][8]*v[0]*v[1] for k in range(n)]
                best=(l,gr,i,'a')
        return best
    # ellipsoid method for max of a concave function on the unit ball, with c['3627']>=0
    c=[0.0]*n; P=[[1.0 if i==j else 0.0 for j in range(n)] for i in range(n)]; bestv=-1e300; bc=None
    for it in range(6000):
        nc=math.sqrt(sum(t*t for t in c))
        if nc>1: g=[-t/nc for t in c]; val=None
        elif c[1]<0: g=[0.0]*n; g[1]=1.0; val=None
        else:
            w=worst(c); val=w[0]; g=w[1]
            if val>bestv: bestv=val; bc=c[:]; bi=w[2:]
        Pg=[sum(P[i][j]*g[j] for j in range(n)) for i in range(n)]; gPg=sum(g[i]*Pg[i] for i in range(n))
        if gPg<=1e-30: break
        s=math.sqrt(gPg)
        depth=0 if val is None else (val-bestv)/s   # <=0 ; deep cut uses best value
        al=-depth if val is not None else 0.0
        if al>=1: break
        Pg=[t/s for t in Pg]
        c=[c[i]+(1+n*al)/(n+1)*Pg[i] for i in range(n)]
        f1=n*n/(n*n-1.0)*(1-al*al); f2=2*(1+n*al)/((n+1)*(1+al))
        P=[[f1*(P[i][j]-f2*Pg[i]*Pg[j]) for j in range(n)] for i in range(n)]
        if it%500==0: print(it,'best',bestv,flush=True)
    print('best min eigenvalue (weighted) on the unit ball:',bestv,'at',bi,'x=%.4g'%grid[bi[0]])
    print({names[i]:round(bc[i],5) for i in range(n)})
