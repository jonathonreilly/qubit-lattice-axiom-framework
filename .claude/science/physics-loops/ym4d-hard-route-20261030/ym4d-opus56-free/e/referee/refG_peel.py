# peel faces with a private link from the patterns: what remains carries the whole integral
def load(f): return [(int(a),int(b)) for a,b in (l.split() for l in open(f) if l.strip())]
def nb(v,i,m=1):
    c=[v%3,v//3%3,v//9]; c[i]=(c[i]+m)%3; return c[0]+3*c[1]+9*c[2]
def bd(k,v):
    i,j=[t for t in range(3) if t!=k]
    return (3*v+i,3*nb(v,i)+j,3*nb(v,j)+i,3*v+j)
for f in ("refG_patB.txt","refG_patA.txt"):
    A=load(f); go=True
    while go:
        go=False; deg={}
        for p in A:
            for l in bd(*p): deg[l]=deg.get(l,0)+1
        for p in A:
            if any(deg[l]==1 for l in bd(*p)): A.remove(p); go=True; break
    cubes=[v for v in range(27) if all((k,v) in A and (k,nb(v,k)) in A for k in range(3))]
    d={}
    for p in A:
        for l in bd(*p): d[l]=d.get(l,0)+1
    print(f,"after peeling",len(A),"faces remain; full unit cubes at",cubes,"; links used by",sorted(set(d.values())),"faces")
