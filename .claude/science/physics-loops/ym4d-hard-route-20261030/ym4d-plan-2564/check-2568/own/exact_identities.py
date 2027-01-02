# Exact tests (prime field, formal power series in beta) of the frame identities used by INPUT.
# Links are unit quaternions; X_{l,a} f = d/ds f(exp(s E_a) U_l).  Haar moments on S^3 are exact rationals mod p.
# Weight exp(-beta v), v = - sum of neighbour dot products - sum of (fixed quaternion).link   (temporal gauge, staples frozen).
import random, itertools, sys, time
P=(1<<61)-1
random.seed(2568)
inv=lambda a: pow(a%P,P-2,P)
class Poly:
    __slots__=('d',)
    def __init__(s,d=None): s.d=d or {}
    def __add__(s,o):
        if not isinstance(o,Poly): o=const(o)
        r=dict(s.d)
        for k,c in o.d.items():
            x=(r.get(k,0)+c)%P
            if x: r[k]=x
            else: r.pop(k,None)
        return Poly(r)
    __radd__=__add__
    def __neg__(s): return Poly({k:(P-c)%P for k,c in s.d.items()})
    def __sub__(s,o): return s+(-o if isinstance(o,Poly) else -o)
    def __rsub__(s,o): return (-s)+o
    def __mul__(s,o):
        if not isinstance(o,Poly):
            o%=P
            return Poly({k:c*o%P for k,c in s.d.items()} if o else {})
        r={}
        a,b=(s.d,o.d) if len(s.d)<=len(o.d) else (o.d,s.d)
        for k1,c1 in a.items():
            for k2,c2 in b.items():
                k=tuple(map(int.__add__,k1,k2)); r[k]=(r.get(k,0)+c1*c2)%P
        return Poly({k:c for k,c in r.items() if c})
    __rmul__=__mul__
NL=3; NV=4*NL
zero=(0,)*NV
def const(c): return Poly({zero:c%P} if c%P else {})
def var(i):
    e=[0]*NV; e[i]=1; return Poly({tuple(e):1})
x=[var(i) for i in range(NV)]
def diff(f,i):
    r={}
    for k,c in f.d.items():
        if k[i]:
            e=list(k); e[i]-=1; r[tuple(e)]=c*k[i]%P
    return Poly(r)
def EU(l,a):                      # components of E_a U_l, E_1=i, E_2=j, E_3=k acting on the left
    u=x[4*l:4*l+4]
    return {1:[-u[1],u[0],-u[3],u[2]],2:[-u[2],u[3],u[0],-u[1]],3:[-u[3],-u[2],u[1],u[0]]}[a]
def X(l,a,f):
    e=EU(l,a); r=Poly()
    for m in range(4): r=r+e[m]*diff(f,4*l+m)
    return r
def dot(p,q):
    r=Poly()
    for a,b in zip(p,q): r=r+a*b
    return r
U=lambda l:x[4*l:4*l+4]
# potential: V = beta*v ; rows 0-1-2 are consecutive; every link also feels a frozen random staple
S=[[const(random.randrange(-3,4)) for _ in range(4)] for _ in range(NL)]
v=Poly()
for l in range(NL-1): v=v-dot(U(l),U(l+1))
for l in range(NL): v=v-dot(U(l),S[l])
dfact=[1,1]
for n in range(2,60): dfact.append(dfact[-2]*n)
fact=[1]
for n in range(1,60): fact.append(fact[-1]*n)
def haar(f):
    tot=0
    for k,c in f.d.items():
        if any(e&1 for e in k): continue
        for l in range(NL):
            ks=k[4*l:4*l+4]; n=sum(ks)//2
            num=1
            for e in ks: num=num*(dfact[e-1] if e else 1)
            c=c*num%P*inv(pow(2,n)*fact[n+1])%P
        tot=(tot+c)%P
    return tot
ORD=3
mv=[const(1)]
for n in range(ORD): mv.append(mv[-1]*(-v))
def integ(series):                # series: {power of beta: Poly}; returns coefficients of beta^n, n<=ORD, of int P e^{-beta v}
    out=[]
    for n in range(ORD+1):
        t=0
        for k,p in series.items():
            if k<=n: t=(t+haar(p*mv[n-k])*inv(fact[n-k]))%P
        out.append(t)
    return out
# "Series in beta" arithmetic for integrands
def sadd(*ss):
    r={}
    for s in ss:
        for k,p in s.items(): r[k]=r.get(k,Poly())+p
    return r
def smul(s,q):
    r={}
    if isinstance(q,Poly): q={0:q}
    for k,p in s.items():
        for j,w in q.items(): r[k+j]=r.get(k+j,Poly())+p*w
    return r
sneg=lambda s:{k:-p for k,p in s.items()}
sX=lambda l,a,s:{k:X(l,a,p) for k,p in s.items()}
def Xs(l,a,s):                    # adjoint of X for the weight: -X + (X V)
    return sadd(sneg(sX(l,a,s)),smul(s,{1:X(l,a,v)}))
def rnd(deg,terms,links):
    r=Poly()
    for _ in range(terms):
        m=const(random.randrange(1,P))
        for _ in range(random.randrange(0,deg+1)): m=m*x[4*random.choice(links)+random.randrange(4)]
        r=r+m
    return r
eps={(1,2,3):1,(2,3,1):1,(3,1,2):1,(3,2,1):-1,(2,1,3):-1,(1,3,2):-1}
res=[]
def report(name,ok): res.append(ok); print(('PASS ' if ok else 'FAIL ')+name); sys.stdout.flush()
# --- structure constants
f=rnd(3,6,[0,1])
c=X(0,1,X(0,2,f))-X(0,2,X(0,1,f))
report('[X1,X2] = -2 X3 on one link', not (c+2*X(0,3,f)).d)
idx=[(l,a) for l in range(NL) for a in (1,2,3)]
def delta(w):  # w: dict (l,a)->Poly
    return sadd(*[Xs(l,a,{0:w[(l,a)]}) for (l,a) in idx])
def dform(w):
    out={}
    for i,j in itertools.combinations(idx,2):
        t=X(*i,w[j])-X(*j,w[i])
        if i[0]==j[0]:            # minus w([X_i,X_j])
            for c3 in (1,2,3):
                s=eps.get((i[1],j[1],c3),0)
                if s: t=t+2*s*w[(i[0],c3)]
        out[(i,j)]=t
    return out
def form_beta_Q(w,e):             # beta*Q(w,e) integrand = delta w delta e + dw.de
    dw,de=dform(w),dform(e); s=smul(delta(w),delta(e))
    t=Poly()
    for k in dw: t=t+dw[k]*de[k]
    return sadd(s,{0:t})
def betaH(g): return sadd(*[Xs(l,a,{0:X(l,a,g)}) for (l,a) in idx])
def betaL_block(row_out,row_in,e):  # beta*(L_{out,in} e)_k, explicit frame formula derived in check.md A.1
    out={}
    for k in (1,2,3):
        s={}
        if row_out==row_in:
            l=row_in
            s=sadd(betaH(e[k]),{0:4*e[k]})
            for i in (1,2,3):
                s=sadd(s,{1:X(l,k,X(l,i,v))*e[i]})
                for j in (1,2,3):
                    t=eps.get((i,j,k),0)
                    if t: s=sadd(s,{0:2*t*X(l,i,e[j])},{1:-2*t*(X(l,i,v)*e[j])})
        else:
            for i in (1,2,3): s=sadd(s,{1:X(row_out,k,X(row_in,i,v))*e[i]})
        out[k]=s
    return out
t0=time.time()
# T1: full bilinear form against the explicit operator, all three rows
w={i:rnd(2,2,[0,1,2]) for i in idx}; e={i:rnd(2,2,[0,1,2]) for i in idx}
rhs={}
for ro in range(NL):
    for ri in range(NL):
        blk=betaL_block(ro,ri,{a:e[(ri,a)] for a in (1,2,3)})
        for k in (1,2,3): rhs=sadd(rhs,smul(blk[k],w[(ro,k)]))
d=integ(sadd(form_beta_Q(w,e),sneg(rhs)))
report('Bochner block formula for beta*L (orders 0..%d) %s'%(ORD,d), not any(d))
# T1b: control with the sign of the first-order term flipped must fail
def bad():
    r={}
    for ro in range(NL):
        for ri in range(NL):
            blk=betaL_block(ro,ri,{a:e[(ri,a)] for a in (1,2,3)})
            for k in (1,2,3): r=sadd(r,smul(blk[k],w[(ro,k)]))
            if ro==ri:
                for k in (1,2,3):
                    for i in (1,2,3):
                        for j in (1,2,3):
                            t=eps.get((i,j,k),0)
                            if t: r=sadd(r,{0:-4*t*X(ro,i,e[(ri,j)])*w[(ro,k)]})
    return integ(sadd(form_beta_Q(w,e),sneg(r)))
report('control: flipped first-order sign is detected', any(bad()))
# off-row block is -A : beta X_{Y,a}X_{U,b} v = -beta (E_aY).(E_bU)
ok=all(not (X(0,a,X(1,b,v))+dot(EU(0,a),EU(1,b))).d for a in (1,2,3) for b in (1,2,3))
ok&=all(not X(0,a,X(2,b,v)).d for a in (1,2,3) for b in (1,2,3))
report('L_pt = -A for neighbours, 0 for rows two apart', ok)
# (2) with |Y|^2,|U|^2 kept
A=[[dot(EU(0,a),EU(1,b)) for b in (1,2,3)] for a in (1,2,3)]
cc=[dot(U(0),EU(1,b)) for b in (1,2,3)]
n0,n1=dot(U(0),U(0)),dot(U(1),U(1))
ok=True
for b in range(3):
    for b2 in range(3):
        t=cc[b]*cc[b2]
        for a in range(3): t=t+A[a][b]*A[a][b2]
        ok&=not (t-(n0*n1 if b==b2 else Poly())).d
report('A^tA + cc^t = |Y|^2|U|^2 1', ok)
report('X_{Y,1} A_{1b} = -c_b', all(not (X(0,1,A[0][b])+cc[b]).d for b in range(3)))
# T2: identity (3); row p=link 0 (Y), row t=link 1 (U); fields may read link 2 as well
u=[rnd(2,2,[0,1,2]) for _ in range(3)]; vv=[rnd(2,2,[0,1,2]) for _ in range(3)]; F=[rnd(1,2,[0,1,2]) for _ in range(3)]
q=Poly()
for b in range(3): q=q+cc[b]*F[b]
Au=[dot(A[a],u) for a in range(3)]; AF=[dot(A[a],F) for a in range(3)]
lhs=dot(u,F)*const(1)
# on the sphere |Y|=|U|=1; Haar integration already restricts there
r={0:dot(Au,AF)}
r=sadd(r,smul(sneg(Xs(0,1,{0:q})),Au[0]))
for b in range(3): r=sadd(r,smul(Xs(1,b+1,{0:A[0][b]*q}),vv[0]))
for b in range(3): r=sadd(r,{0:(X(0,1,u[b])-X(1,b+1,vv[0]))*A[0][b]*q})
d=integ(sadd({0:lhs},sneg(r)))
report('identity (3) %s'%d, not any(d))
# T3: identity (4); rows s=0,p=1,t=2
G={k:rnd(2,2,[0,1,2]) for k in (1,2,3)}
eta={i:(G[i[1]] if i[0]==1 else Poly()) for i in idx}
Apt=[[dot(EU(1,a),EU(2,b)) for b in (1,2,3)] for a in (1,2,3)]
ut=[w[(2,b)] for b in (1,2,3)]
lhs={1:dot([dot(Apt[a],ut) for a in range(3)],[G[k] for k in (1,2,3)])}
r=sneg(form_beta_Q(w,eta))
b1=betaL_block(1,1,G); b0=betaL_block(0,1,G)
for k in (1,2,3): r=sadd(r,smul(b1[k],w[(1,k)]),smul(b0[k],w[(0,k)]))
d=integ(sadd(lhs,sneg(r)))
report('identity (4), multiplied by beta %s'%d, not any(d))
# T4: the vector-field identity behind (20)
a0=dot(U(0),U(1)); uu=dot(u,u)
r={}
for a in (1,2,3):
    r=sadd(r,smul({1:X(0,a,v)},a0*X(0,a,a0)*uu),{0:-2*a0*X(0,a,a0)*dot(u,[X(0,a,t) for t in u])})
d=integ(sadd({0:(const(1)-4*a0*a0)*uu},sneg(r)))
report('identity behind (20) %s'%d, not any(d))
report('sum_a (X_a a0)^2 = |Y|^2|U|^2 - a0^2 and sum_a X_a^2 a0 = -3 a0',
  not (sum((X(0,a,a0)*X(0,a,a0) for a in (1,2,3)),Poly())-n0*n1+a0*a0).d and not (sum((X(0,a,X(0,a,a0)) for a in (1,2,3)),Poly())+3*a0).d)
# T5, T6: score square and [D,D*]
g=u[0]; Xv=X(0,1,v)
d=integ({2:Xv*Xv*g*g,1:-(X(0,1,Xv)*g*g)-2*Xv*g*X(0,1,g)})
report('score identity %s'%d, not any(d))
s=Xs(0,1,{0:g}); d=integ(sadd(smul(s,s),{0:-(X(0,1,g)*X(0,1,g)),1:-(X(0,1,Xv)*g*g)}))
report('|X* q|^2 = |X q|^2 + (X^2 V) q^2 %s'%d, not any(d))
# T7: commutator (8), an operator identity on polynomials
ok=True; g=rnd(3,5,[0,1,2])
for (l,a) in idx:
    c0=betaH(X(l,a,g)); c1=sX(l,a,betaH(g)); lhsc=sadd(c0,sneg(c1))
    r={1:Poly()}
    for (m,b) in idx:
        r[1]=r[1]-X(l,a,X(m,b,v))*X(m,b,g)
        if m==l: r[1]=r[1]+X(m,b,v)*(X(m,b,X(l,a,g))-X(l,a,X(m,b,g)))
    dd=sadd(lhsc,sneg(r)); ok&=all(not p.d for p in dd.values())
report('commutator (8): [H,D_i] = sum_l( -D_iD_lV D_l + D_lV [D_l,D_i] )', ok)
print('all passed:',all(res),' tests',len(res),' seconds %.1f'%(time.time()-t0))
