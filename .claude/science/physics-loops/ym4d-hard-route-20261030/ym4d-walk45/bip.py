"""Bipartiteness of G on the side-2 quotient: if the quotient multigraph on (Z/2)^4 is
bipartite, G is bipartite on every torus with all periods even (pull the 2-colouring back)."""
import itertools
J={0:0,1:2,2:3,3:1}
def colour(z,i):
    c=i
    for j in range(4):
        if z[j]%2: c^=J[i^j]
    return c
def add(z,j,s=1):
    w=list(z); w[j]=(w[j]+s)%2; return tuple(w)
edges=[]
for z in itertools.product(range(2),repeat=4):
    for a in range(4):
        for b in range(a+1,4):
            sides=[(z,a),(add(z,a),b),(add(z,b),a),(z,b)]
            cols=[colour(*s) for s in sides]
            assert sorted(cols)==[0,1,2,3]
            s=[sides[k] for k in range(4) if cols[k]<2]
            edges.append(tuple(s))
col={}
adj={}
for u,v in edges:
    adj.setdefault(u,[]).append(v); adj.setdefault(v,[]).append(u)
ok=True
for s in adj:
    if s in col: continue
    col[s]=0; st=[s]
    while st:
        u=st.pop()
        for v in adj[u]:
            if v not in col: col[v]=1-col[u]; st.append(v)
            elif col[v]==col[u]: ok=False
print("nodes",len(adj),"edges",len(edges),"bipartite",ok)
