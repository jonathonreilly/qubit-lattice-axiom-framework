# Lemma 3.6 (d=4 face model, non-abelian group S3): torus x: 1 column, t: 2 sites, M_3=1, M_2=2; twist v at y=0 on the bond t=0->1.
# brute force over the 8 spins U_2(t,y2),U_3(t,y2)  versus  Tr(E_v^* E_v) with the single kernel L_v of the text
from fg import *
G=Grp("S3"); q=6; m=G.m; inv=G.inv; R=range(q)
bM,bT=0.9,1.7
w=G.w(bM); wT=G.w(bT)
M=lambda *a: __import__('functools').reduce(lambda x,y:m[x][y],a)
pairs=list(itertools.product(R,repeat=2))
def bondL(v,vr,U):   # bond energy weights for a spin pair U=(U(0),U(1)): 0->1 twisted (left v, right vr), 1->0 plain
    return w[M(v,U[1],inv[vr],inv[U[0]])]*w[M(U[0],inv[U[1]])]
def brute(v):
    # layers y2=0,1 (M_2=2, -1==1), y3 single. site y=0 is layer 0. links: U2(0): left end y=0 -> left twist v ; U2(1): right end is layer 0 -> right twist v
    # U3(0): left and right end are both y=0 (M_3=1) ; U3(1): none
    tot=0.0
    b20={U:bondL(v,0,U) for U in pairs}; b21={U:bondL(0,v,U) for U in pairs}; b30={U:bondL(v,v,U) for U in pairs}; b31={U:bondL(0,0,U) for U in pairs}
    # U_23(t,y2)=U2(y2) U3(y2+1) U2(y2)^{-1} U3(y2)^{-1}   (y3+1=y3)
    pl=[[[wT[M(a,b,inv[a],inv[c])] for c in R] for b in R] for a in R]
    for A in pairs:            # U2(.,0)
        for B in pairs:        # U2(.,1)
            f=b20[A]*b21[B]
            for C in pairs:    # U3(.,0)
                f2=f*b30[C]
                for D in pairs: # U3(.,1)
                    tot+=f2*b31[D]*pl[A[0]][D[0]][C[0]]*pl[A[1]][D[1]][C[1]]*pl[B[0]][C[0]][D[0]]*pl[B[1]][C[1]][D[1]]
    return tot/q**8
def E(v):
    L=[[0.0]*36 for _ in pairs]
    b={U:bondL(v,0,U) for U in pairs}
    for i,C in enumerate(pairs):        # Phi (layer 0)
        for j,D in enumerate(pairs):    # Phi'
            s=0.0
            for A in pairs: s+=b[A]*wT[M(A[0],D[0],inv[A[0]],inv[C[0]])]*wT[M(A[1],D[1],inv[A[1]],inv[C[1]])]
            L[i][j]=math.sqrt(bondL(v,v,C)*bondL(0,0,D))*s/36
    return L
base=None
for v in (0,1,4):
    Ev=E(v); tr=sum(x*x for r in Ev for x in r)/36**2
    Z=brute(v); base=base or Z
    print("v=%d: brute force Z[v]=%.12g  Tr E_v*E_v=%.12g  rel.diff %.1e ; Z[v]/Z[1]=%.6f <=1: %s"%(v,Z,tr,abs(Z-tr)/Z,Z/base,Z<=base*(1+1e-13)),flush=True)
E1=E(0); print("E_1 symmetric (=T_2):",max(abs(E1[i][j]-E1[j][i]) for i in range(36) for j in range(36))<1e-14)
# group integrals of 6.5:  int int chi_j(c g c^-1 g^-1) = 1/(2j+1)
print("int chi(cgc^-1g^-1):",[sum(ch[M(c,g,inv[c],inv[g])] for c in R for g in R)/36 for d,ch in G.chars],"expected 1/d:",[1/d for d,_ in G.chars])
