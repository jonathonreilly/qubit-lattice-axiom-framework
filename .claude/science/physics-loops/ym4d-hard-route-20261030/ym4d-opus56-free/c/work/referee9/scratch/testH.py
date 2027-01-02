# Test H: P(S winds) for independent cells with probability p=1/32 against the bound (N/6)4^{-m} of step (4), and the refined direction-0 version (N/6)4^{-N_0}.
from fractions import Fraction as F
def wind(S,N0,N1):
    # offsets by breadth first search on the torus (equivalent to the search on the covering)
    off={}; w=w0=False
    for k in S:
        if k in off: continue
        off[k]=(0,0); st=[k]
        while st:
            a=st.pop()
            for dx in (-1,0,1):
                for dy in (-1,0,1):
                    if dx==dy==0: continue
                    X,Y=a[0]+dx,a[1]+dy; b=(X%N0,Y%N1)
                    if b not in S: continue
                    o=(off[a][0]+X//N0,off[a][1]+Y//N1)
                    if b not in off: off[b]=o; st.append(b)
                    elif off[b]!=o:
                        w=True
                        if off[b][0]!=o[0]: w0=True
    return w,w0
for N0,N1 in [(2,2),(2,4),(4,2),(2,6),(6,2),(4,4)]:
    cells=[(i,j) for i in range(N0) for j in range(N1)]; n=len(cells); cnt=[0]*(n+1); cnt0=[0]*(n+1)
    for m in range(1<<n):
        S={cells[i] for i in range(n) if m>>i&1}; w,w0=wind(S,N0,N1)
        cnt[len(S)]+=w; cnt0[len(S)]+=w0
    p=F(1,32); P=sum(c*p**k*(1-p)**(n-k) for k,c in enumerate(cnt)); P0=sum(c*p**k*(1-p)**(n-k) for k,c in enumerate(cnt0))
    B=F(n,6)/4**min(N0,N1); B0=F(n,6)/4**N0
    print((N0,N1),'P(winds)=%.4e bound %.4e ok=%s | P(winds in direction 0)=%.4e bound %.4e ok=%s | winding sets by size'%(P,B,P<=B,P0,B0,P0<=B0),cnt[:7])
