# homogeneous pin U_i = exp(i sigma_i a): 1D lattice path; 3 temporal terms 1-cos(da), 3 planes 2 sin^4 a
import math
def minim(K,a0,end,its=200000):
    a=[a0*(1-t/K) if end is not None else a0*(1-0.8*t/K) for t in range(K+1)]
    if end is not None: a[K]=end
    w=[0]+[1]*(K-1)+([0] if end is not None else [0.5])
    def E(a): return sum(3*(1-math.cos(a[t+1]-a[t])) for t in range(K))+sum(6*w[t]*math.sin(a[t])**4 for t in range(K+1))
    last=E(a)
    for it in range(its):
        for t in range(1,K+1):
            if t==K and end is not None: continue
            # Newton step on a_t
            for _ in range(2):
                g=3*math.sin(a[t]-a[t-1])+(3*math.sin(a[t]-a[t+1]) if t<K else 0)+24*w[t]*math.sin(a[t])**3*math.cos(a[t])
                h=3*math.cos(a[t]-a[t-1])+(3*math.cos(a[t]-a[t+1]) if t<K else 0)+24*w[t]*(3*math.sin(a[t])**2*math.cos(a[t])**2-math.sin(a[t])**4)
                a[t]-=g/h if h>0.1 else 0.1*g
        if it%200==199:
            e=E(a)
            if last-e<1e-15: break
            last=e
    return E(a),a
for L in (8,12,16,20,24,32,48,64,128):
    for al in (0.8,):
        s1,a1=minim(L//2,al,0.0); s2,a2=minim(L//4,al,None)
        print(L,al,"homogeneous Delta = %.3f"%(2*L**3*(s1-s2)),"L*a(mid) = %.3f"%(L*a2[-1]))
print("continuum value 6 q^4 with q = K(1/sqrt2) = %.4f"%(6*1.8540746773**4))
