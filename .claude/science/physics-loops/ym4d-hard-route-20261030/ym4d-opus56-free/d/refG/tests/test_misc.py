import math
# 1. Step 3 as worded: disjoint closed balls of non-integer radius can give ADJACENT open sets {|u-k|<r}. r = D/8 with D = 17.
r=17/8; k1=(0,0); k2=(5,0)
box=[(x,y) for x in range(-4,10) for y in range(-5,6)]
sup=lambda a,b:max(abs(a[0]-b[0]),abs(a[1]-b[1]))
B1={u for u in box if sup(u,k1)<=r}; B2={u for u in box if sup(u,k2)<=r}
O1={u for u in box if sup(u,k1)<r}; O2={u for u in box if sup(u,k2)<r}
adj=[(u,v) for u in O1 for v in O2 if abs(u[0]-v[0])+abs(u[1]-v[1])==1]
print("r1=r2=17/8, |k1-k2|=5: closed balls disjoint:",not(B1&B2),"; r1+r2=%.2f < 5; adjacent pairs between the open sets: %d, e.g. %s"%(2*r,len(adj),sorted(adj)[0]))
# in Step 4: |ki-kj|-ri-rj > (5/8)|ki-kj| >= (5/8)*17
print("Step 4 separation: >= (5/8)*17 = %.3f"%(5/8*17))
# 2. best possible twist bound from the plane-wave family with weights r^-a in dimension D: ||T||^2/lam^2 versus trivial bound ||h||^2 ~ N^(D-2)
def ratio(D,a,N):
    lam=sum(r**(D-1)*r**(1-2*a) for r in range(1,N+1)); T2=N**(2*D-4)*sum(r**(D-1)*r**(4-4*a) for r in range(1,N+1)); return T2/lam**2
for D in (2,3):
    for N in (16,256,4096):
        best=min((ratio(D,a/100.0,N),a/100.0) for a in range(50,301,5))
        print("D=%d N=%5d best a=%.2f  min ||T||^2/lam^2 = %.4g   trivial ||h||^2 ~ N^(D-2) = %d"%(D,N,best[1],best[0],N**(D-2)))
