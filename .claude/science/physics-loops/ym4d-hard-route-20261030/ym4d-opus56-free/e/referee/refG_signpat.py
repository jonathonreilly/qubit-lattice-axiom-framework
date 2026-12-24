# Is the printed pairing of (1965) violated for a sign pattern that really occurs in (1973)?
# active set A = {p : eps^{dp}=+1}.  It is a dual 1-cycle with odd winding in all three directions (each cube has an even number of
# active faces, each plane an odd number).  To leading order t^6: log Z = N6 t^6 (N6 = unit cubes with all six faces active),
# printed right side = n3 t^6 (n3 = sites z with three active orientations v = z+e_i+e_j), corrected side = (number of (corner,octant) triples)/8 t^6.
import random, itertools
random.seed(5)
def S(a): return (a[0]%3,a[1]%3,a[2]%3)
E=((1,0,0),(0,1,0),(0,0,1))
def add(a,b,m=1): return S(tuple(x+m*y for x,y in zip(a,b)))
sites=list(itertools.product(range(3),repeat=3))
# plaquette with normal k at base v separates cube C(v) and C(v-e_k): dual link (k,v)
def line(k,c): return {(k,add(c,E[k],m)) for m in range(3)}
def loop(c,i,j): # dual square with cubes c, c+e_i, c+e_i+e_j, c+e_j
    return {(i,add(c,E[i])),(j,add(add(c,E[i]),E[j])),(i,add(add(c,E[i]),E[j])),(j,add(c,E[j]))}
def stats(A):
    N6=sum(all((k,c) in A and (k,add(c,E[k])) in A for k in range(3)) for c in sites)
    n3=0
    for z in sites:
        ok=True
        for k in range(3):
            i,j=(k+1)%3,(k+2)%3
            if (k,add(add(z,E[i]),E[j])) not in A: ok=False;break
        n3+=ok
    return N6,n3
def isdual(A):
    for c in sites:
        if sum(((k,c) in A)+((k,add(c,E[k])) in A) for k in range(3))%2: return False
    for k in range(3):
        for h in range(3):
            if sum(1 for (kk,v) in A if kk==k and v[k]==h)%2==0: return False
    return True
best=None; found=0; tot=0
for t in range(200000):
    A=set()
    for k in range(3): A^=line(k,random.choice(sites))
    for _ in range(random.randint(1,6)):
        i,j=random.sample(range(3),2); A^=loop(random.choice(sites),i,j)
    N6,n3=stats(A); tot+=1
    if N6>n3:
        found+=1; key=(len(A))
        if best is None or key<best[0]: best=(key,N6,n3,sorted(A)); assert isdual(A)
print("random dual cycles",tot,"with N6>n3 (printed inequality fails for small t):",found)
print("smallest example: active faces",best[0],"N6",best[1],"n3",best[2]); print(best[3])
