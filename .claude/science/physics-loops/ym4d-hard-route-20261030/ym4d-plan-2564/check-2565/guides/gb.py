# G-B: exact enumeration. Group S3, two spatial sites joined by two links A (0->1), B (1->0), T=3 rows, all 6^6 temporal fields h.
# Integer class-function weights, so all comparisons are exact integers.
import itertools, numpy as np
P=list(itertools.permutations(range(3))); ix={p:i for i,p in enumerate(P)}
mul=np.array([[ix[tuple(a[b[k]] for k in range(3))] for b in P] for a in P])
inv=np.array([[j for j in range(6) if mul[i,j]==ix[(0,1,2)]][0] for i in range(6)])
fix=np.array([sum(p[k]==k for k in range(3)) for p in P])       # 3 identity, 1 transposition, 0 three-cycle
wt={3:5,1:2,0:1}; ws_={3:3,1:1,0:2}
wT=np.array([wt[f] for f in fix]); wS=np.array([ws_[f] for f in fix]); chi=fix-1
n=6; states=[(a,b) for a in range(n) for b in range(n)]
A=np.array([s[0] for s in states]); B=np.array([s[1] for s in states])
sp=wS[mul[A,B]]                      # spatial weight, gauge invariant
Finv=chi[mul[A,B]]                   # gauge invariant mark: character of the spatial loop
Fnon=(A==ix[(0,1,2)]).astype(int)    # not gauge invariant
# temporal weight for a row pair with temporal links h0 (site 0), h1 (site 1)
W=np.zeros((6,6,36,36),dtype=np.int64)
for h0 in range(6):
    for h1 in range(6):
        pa=mul[mul[mul[A[:,None],h1],inv[A][None,:]],inv[h0]]
        pb=mul[mul[mul[B[:,None],h0],inv[B][None,:]],inv[h1]]
        W[h0,h1]=wT[pa]*wT[pb]*sp[:,None]
badinv=0;diffnon=0;tot=0;nonconst=0
for h in itertools.product(range(6),repeat=6):
    M=[W[h[2*t],h[2*t+1]] for t in range(3)]
    M01=M[0]@M[1]; full=M01@M[2]
    Z=np.trace(full)
    # numerator with F at row 0,1,2
    num=lambda F:(int(np.sum(np.diag(full)*F)), int(np.sum(np.diag(M[1]@M[2]@M[0])*F)), int(np.sum(np.diag(M[2]@M01)*F)))
    a=num(Finv); b=num(Fnon); tot+=1
    badinv+= not(a[0]==a[1]==a[2]); diffnon+= not(b[0]==b[1]==b[2])
    nonconst+= not(h[0:2]==h[2:4]==h[4:6])
print('temporal fields',tot,'non-constant in t',nonconst,'| invariant mark: fields with unequal conditional means',badinv,'| non-invariant mark: unequal for',diffnon)
