# Tests of Theorem E's chain on exactly solvable, permutation-symmetric 4D models with a positive transfer operator
# in every direction:
#  free massive lattice scalar: F(n;y) = - sum_k log(2 sinh(n w_k/2)), 2cosh w = 2+m^2+sum 4 sin^2(pi k_i/y_i)
#  independent binary planes:   F = sum over planes (ab) of x_c x_d log(1+tau^{x_a x_b})   (tau in (0,1))
#  volume-law excited weights:  F = log(1+ M*y^{x1x2x3x4})
import math,random,itertools
from functools import lru_cache
@lru_cache(None)
def eps(y,m2):
    d={}
    s=[[4*math.sin(math.pi*k/n)**2 for k in range(n)] for n in y]
    for a in s[0]:
        for b in s[1]:
            for c in s[2]:
                v=round(m2+a+b+c,13); d[v]=d.get(v,0)+1
    return [(math.acosh(1+v/2),g) for v,g in d.items()]
def logs_free(n,y,m2):      # log(1+s(n;y))
    return -sum(g*math.log1p(-math.exp(-n*w)) for w,g in eps(tuple(sorted(y)),m2))
def E0_free(y,m2): return -0.5*sum(g*w for w,g in eps(tuple(sorted(y)),m2))
def F_free(x,m2): return x[0]*E0_free(x[1:],m2)+logs_free(x[0],x[1:],m2)
def planes(x,tau):
    t=0
    for a,b in itertools.combinations(range(4),2):
        c,d=[i for i in range(4) if i not in (a,b)]
        t+=x[c]*x[d]*math.log1p(tau**(x[a]*x[b]))
    return t
def vol(x,M,y): return math.log1p(M*y**(x[0]*x[1]*x[2]*x[3]))
def h(s): return 1.5*math.log1p(s)-math.log1p(s**1.5)
def sig(z):
    lo,hi=0.0,1.0
    for _ in range(100):
        mid=(lo+hi)/2
        if h(mid)<z: lo=mid
        else: hi=mid
    return hi
def chain(F,u):
    t,L,Lp=2*u,3*u,6*u
    d=[1.5*F((t,)+y)-F((L,)+y) for y in ((L,L,L),(Lp,L,L),(Lp,Lp,L),(Lp,Lp,Lp))]
    l=d[0]; b=l; bs=[b]
    for _ in range(3):
        b=2*b+2*math.log1p(sig(b)**1.5); bs.append(b)
    new=1.5*F((2*t,)+(Lp,)*3)-F((Lp,)*4)
    newb=1.5*math.log1p(sig(b)**2)
    return l,d,bs,new,newb
if __name__=="__main__":
    # symmetry check of the free field
    x=(4,6,5,7); vals=[F_free(p,0.7) for p in set(itertools.permutations(x))]
    print("free field: spread of F over permutations of the sides: %.2e"%(max(vals)-min(vals)))
    random.seed(5); worst=0; n=0; used=0
    for u in (2,3,4):
        for trial in range(60):
            m2=random.uniform(0.3,8.0)/u**1.0; tau=math.exp(-random.uniform(0.5,3.0)*6/(6*u*u)); M=random.randint(1,50); y=math.exp(-random.uniform(2,12)/(2*u*27*u**3))
            w=[random.random()<0.7,random.random()<0.7,random.random()<0.5]
            if not any(w): w[0]=True
            F=lambda x:(F_free(x,m2) if w[0] else 0)+(planes(x,tau) if w[1] else 0)+(vol(x,M,y) if w[2] else 0)
            l,d,bs,new,newb=chain(F,u); n+=1
            if bs[3]<0.34 and l>1e-9:
                used+=1
                for a,b in zip(d,bs): assert a<=b*(1+1e-9)+1e-10,(u,m2,tau,a,b)
                assert new<=newb+1e-10
                assert min(d)>-1e-10
                worst=max(worst,new/newb)
    print("random models:",n,"with the chain applicable:",used,"no violation; largest (true new loss)/(bound)=%.3f"%worst)
    # near-threshold free field: loss about 1/130
    for u in (2,3,4):
        lo,hi=0.01,20.0
        for _ in range(60):
            mid=(lo+hi)/2
            if chain(lambda x:F_free(x,mid),u)[0]>1/130: lo=mid
            else: hi=mid
        l,d,bs,new,newb=chain(lambda x:F_free(x,hi),u)
        w0=min(w for w,g in eps((3*u,)*3,hi))
        print("free field u=%d at loss 1/130: mass*3u=%.2f, true losses"%(u,w0*3*u),["%.5f"%v for v in d],"bounds",["%.5f"%v for v in bs],"new loss %.2e (bound %.2e)"%(new,newb))
