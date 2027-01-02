# Exact linear algebra for candidate W6 (run 2453, build.md 55794-56195).
# Question: is there a combination sum c_i * identity_i whose quadratic form is pointwise nonnegative
# (for every centred measure mu and all vectors) and positive on something?
# Pairings are treated as independent.  Necessary conditions used (each is elementary, see report):
#  (n1) large x: no diagonal of size x^2 exists for the tilded vectors, so <Xt,D X>, <U,D Ut>, <U,F Xt> must cancel;
#  (n2) then no diagonal for tilded vectors is left at all, so every coupling to a tilded vector must cancel;
#  (n3) then, if no diagonal |U|^2 (D_U) is left, every coupling to U must cancel.
from fractions import Fraction as Fr
names="P G B K L N DX DU DG FG Lt Kt Nt p1 q1 q2 f R T XtDX XtAXt XtBUt XtFU UDUt".split()
ix={n:i for i,n in enumerate(names)}
def v(**k):
    r=[Fr(0)]*len(names)
    for a,b in k.items(): r[ix[a]]=Fr(b)
    return r
F=Fr
ids={
 '3626':v(N=1,B=-1,L=1),
 '3627':v(P=F(2,3),G=1,L=-2,K=1),
 '3659':v(DU=2,DX=F(-1,3),q1=-2,p1=F(1,3),G=-1,K=1,B=1,L=-1),
 '3663':v(f=4,R=-6,T=-6,q2=2,G=3,K=-3),
 '3665':v(DG=3,FG=-3,UDUt=-6,XtFU=7,Lt=3,Kt=-3,XtBUt=-1,XtAXt=1,XtDX=-1),
 '3670a':v(DX=1,XtDX=1,p1=-1,XtAXt=-1),
 '3670b':v(f=1,XtFU=1,q2=-1,XtBUt=-1),
 '3672':v(DG=2,DU=2,DX=1,Kt=2,q1=2,p1=1,L=3,G=-2,B=-1),
 '3676':v(T=-6,f=-1,q2=1,Lt=F(3,2),Nt=F(-3,2),FG=F(-3,2)),
 '3677a':v(FG=F(3,2),Lt=F(3,2),N=F(3,2),K=F(3,2),Nt=F(1,2),f=3,R=2,q2=1,B=F(-3,2),L=-2,G=-1),
 '3677b':v(FG=F(1,2),Lt=F(1,2),Nt=F(3,2),T=2,f=1,q2=1,L=-1),
}
keys=list(ids)
def nullspace(rows,n):
    M=[r[:] for r in rows]; piv=[]; r=0
    for c in range(n):
        p=next((i for i in range(r,len(M)) if M[i][c]!=0),None)
        if p is None: continue
        M[r],M[p]=M[p],M[r]
        q=M[r][c]; M[r]=[x/q for x in M[r]]
        for i in range(len(M)):
            if i!=r and M[i][c]!=0:
                q=M[i][c]; M[i]=[a-q*b for a,b in zip(M[i],M[r])]
        piv.append(c); r+=1
        if r==len(M): break
    free=[c for c in range(n) if c not in piv]; out=[]
    for f in free:
        s=[Fr(0)]*n; s[f]=Fr(1)
        for i,c in enumerate(piv): s[c]=-M[i][f]
        out.append(s)
    return out
def rows(cols): return [[ids[k][ix[c]] for k in keys] for c in cols]
def show(ns):
    for s in ns:
        tot=[sum(s[i]*ids[k][j] for i,k in enumerate(keys)) for j in range(len(names))]
        print('  coeffs',{k:str(s[i]) for i,k in enumerate(keys) if s[i]!=0},'\n   form',{names[j]:str(t) for j,t in enumerate(tot) if t!=0})
n1=['XtDX','UDUt','XtFU']
ns=nullspace(rows(n1),len(keys)); print('after n1 dimension',len(ns))
tot=[max(abs(sum(s[i]*ids[k][ix['XtAXt']] for i,k in enumerate(keys))) for s in ns)]; print('largest |Xt|^2 diagonal left (must be 0):',tot)
n2=n1+['Lt','Kt','Nt','p1','q1','q2','R','T','XtAXt','XtBUt']
ns=nullspace(rows(n2),len(keys)); print('after n2 dimension',len(ns)); show(ns)
n3=n2+['L','N','f']
print('D_U left after n2?',any(sum(s[i]*ids[k][ix['DU']] for i,k in enumerate(keys))!=0 for s in ns))
ns=nullspace(rows(n3),len(keys)); print('after n3 dimension',len(ns)); show(ns)
