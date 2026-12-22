"""Exact checks for part w2h, section 0 and W2.1. Integer arithmetic only, standard library only.
S = even exterior algebra of C^5. Complexified vector X = sum_i (z_i d_i + w_i d_i^+), with w = conj(z) on real vectors, |X|^2 = sum z_i w_i."""
AUDIT_TIMEOUT_SEC = 120
import itertools
n=5; D=1<<n; even=[a for a in range(D) if bin(a).count('1')%2==0]; ix={a:i for i,a in enumerate(even)}
def cre(i):
    M=[[0]*D for _ in range(D)]
    for a in range(D):
        if not a>>i&1: M[a|1<<i][a]=(-1)**bin(a&((1<<i)-1)).count('1')
    return M
def mul(A,B):
    Bt=list(zip(*B)); return [[sum(x*y for x,y in zip(r,c) if x and y) for c in Bt] for r in A]
def T(A): return [list(r) for r in zip(*A)]
def lin(*t):
    R=[[0]*len(t[0][1][0]) for _ in t[0][1]]
    for c,A in t:
        for i,r in enumerate(A):
            for j,x in enumerate(r): R[i][j]+=c*x
    return R
def ev(A): return [[A[a][b] for b in even] for a in even]
def zero(A): return all(x==0 for r in A for x in r)
c=[cre(i) for i in range(n)]; d=[T(x) for x in c]
B=[[int(i==j) for j in range(D)] for i in range(D)]
for i in range(n): B=mul(B,lin((1,c[i]),(1,d[i])))
# Raw bilinear forms: transpose(d_i)=d_i^+, and B intertwines the vector operators with their transposes up to sign.
Nz=[ev(mul(B,d[i])) for i in range(n)]; Nw=[ev(mul(B,c[i])) for i in range(n)]
Nall=Nz+Nw; res={}
sg=[]
for M in Nall: sg.append(M==T(M))
res['N symmetric']=all(sg)
# On real vectors N(X)^dagger = sum conj: (N_z[i])^T goes with w_i, (N_w[i])^T with z_i. Clifford: N(X)^+N(Y)+N(Y)^+N(X)=2X.Y,
# X.Y = (1/2) sum (z_i w'_i + w_i z'_i). Polarized over the complex basis: dag(z_i)=T(Nw... ) checked below.
I=[[int(i==j) for j in range(16)] for i in range(16)]
def dag(k): return T(Nall[k])          # adjoint of basis element k: coefficient conj(z_i)=w_i  (integer matrices)
# conj(coef of k) belongs to basis partner k^=(k+5)%10. N(X)^+N(Y) = sum_{k,l} conj(x_k) y_l dag(k) N_l, conj(x_k)=x_{k^}.
ok=True
for k in range(10):
    for l in range(10):
        # coefficient of x_{k^} y_l in N(X)^+N(Y)+N(Y)^+N(X): dag(k)N_l + dag(l^)N_{k^}
        lh=(l+5)%10; kh=(k+5)%10
        L=lin((1,mul(dag(k),Nall[l])),(1,mul(dag(lh),Nall[kh])))
        ok&= L==[[int(k==l)*x for x in r] for r in I]
res['Clifford relation (2X.Y = sum z w\' + w z\')']=ok
# so(10,C) generators: d_i d_j, d_i^+ d_j^+, d_i^+ d_j - delta/2 (use twice it for i=j to stay integral)
gam=d+c; gens=[]
for a,b in itertools.combinations(range(10),2):
    gens.append((lin((1,mul(gam[a],gam[b])),(-1,mul(gam[b],gam[a]))),a,b))   # 2 * spin generator; [g, gam_v] is a vector
def anti(a,b): return int((a+5)%10==b)
ok=True
for g,a,b in gens:
    gE=ev(g)
    for v in range(10):
        # [g,gam_v] = 4( {gam_b,gam_v}/... ) : with {gam_a,gam_b}=anti: [ab-ba, v] = 2(a{b,v} - {a,v}b)
        rhs=lin((2*anti(b,v),Nall[a]),(-2*anti(a,v),Nall[b]))
        lhs=lin((-1,mul(T(gE),Nall[v])),(-1,mul(Nall[v],gE)))
        ok&= lhs==rhs
res['N covariant under so(10)']=ok
def nullity(gs,p=1000003):
    prs=[(i,j) for i in range(16) for j in range(i,16)]; pi={q:k for k,q in enumerate(prs)}; piv={}
    for g in gs:
        for i in range(16):
            for j in range(i,16):
                row={}
                for k in range(16):
                    if g[k][i]: q=pi[(min(k,j),max(k,j))]; row[q]=row.get(q,0)+g[k][i]
                    if g[k][j]: q=pi[(min(i,k),max(i,k))]; row[q]=row.get(q,0)+g[k][j]
                row={q:x%p for q,x in row.items() if x%p}
                while row:
                    q=min(row)
                    if q not in piv:
                        inv=pow(row[q],p-2,p); piv[q]={a:x*inv%p for a,x in row.items()}; break
                    f=row[q]
                    for a,x in piv[q].items():
                        y=(row.get(a,0)-f*x)%p
                        if y: row[a]=y
                        else: row.pop(a,None)
    return len(prs)-len(piv)
G=[ev(g) for g,_,_ in gens]
Uj=[ev(g) for g,a,b in gens if (a<5)!=(b<5)]                       # u(5)
def degree(a): return bin(a).count('1')
su5=[]
for g,a,b in gens:
    if (a<5)!=(b<5):
        if b!=a+5: su5.append(ev(g))
        elif a<4: su5.append(lin((1,ev(g)),(-1,ev([x for x,p,q in gens if p==a+1 and q==a+6][0]))))
res['dim Sym^2(16)^Spin(10)']=nullity(G); res['dim Sym^2(16)^U(5)']=nullity(Uj); res['dim Sym^2(16)^SU(5) (control, expect 1)']=nullity(su5)
print('charges of 1,10,5bar under 5-2k:',sorted({5-2*degree(a) for a in even}))
for k,v in res.items(): print(k,':',v)
want=[True,True,True,0,0,1]
if list(res.values())!=want: raise SystemExit('FAIL: expected '+str(want))
