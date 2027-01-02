import math
# scalar recursion of the modified Step 1 (p=k+m+2, P=30 eps, q=50 eps=5P/3), text's own constants for d_1 and y
def run(eps,K=40):
    q=50*eps;P=30*eps;lq=math.log2(q)
    def Q(p): return 2.0**max(lq*2.0**p,-1000)
    v2=0.6*(4.04*eps)**2; y1=v2; y2=2.42*y1*y1; v3=4*v2+1.2*y1*y1+y2; v4=4*v3+1.2*y2*y2+2.42*y2*y2
    a={(1,1):0.54*v4/P**2}
    for s in range(3,2*K):
        for k in range(1,s//2+1):
            m=s-k
            if m<k: continue
            mp=m-1; ap=a[(min(k,mp),max(k,mp))]
            d=(0.0041 if mp>=k else 0.0201)*2.0**(2*(k+1))*Q(mp)
            y=0.001*2.0**max(2.0**(k+m)*lq-2.0**(k+m-1)*math.log2(P),-1000)
            o=math.exp(d)*ap*ap; a[(k,m)]=0.5*(9*2.02*o+5.006*y)
    return a[(1,1)],max(a.values()),a[(1,2)],a[(2,2)],a[(2,3)],a[(3,3)]
for e in (0.01,0.007,0.002,1e-4,1e-7): print(e,["%.4f"%x for x in run(e)])
