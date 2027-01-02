# small finite-group toolkit (S3 and Q8), pure python
import itertools, math, random
class Grp:
    def __init__(s,name):
        s.name=name
        if name=="S3":
            els=list(itertools.permutations(range(3)))
            els.sort(key=lambda p:(p!=(0,1,2),p))
            mul=lambda a,b: tuple(a[b[i]] for i in range(3))
            fix=lambda p: sum(p[i]==i for i in range(3))
            s.halftr=[(fix(p)-1)/2 for p in els]           # character of the 2-dim irrep /2
            par=lambda p: 1 if fix(p) in(0,3) else -1
            s.chars=[(1,[1]*6),(1,[par(p) for p in els]),(2,[fix(p)-1 for p in els])]
        else:
            # Q8: (sign, unit) unit in 1,i,j,k
            t={('1',x):(1,x) for x in '1ijk'}; t.update({(x,'1'):(1,x) for x in '1ijk'})
            for a,b,c in ('ijk','jki','kij'): t[(a,b)]=(1,c); t[(b,a)]=(-1,c)
            for a in 'ijk': t[(a,a)]=(-1,'1')
            els=[(sg,u) for u in '1ijk' for sg in (1,-1)]
            mul=lambda a,b: (a[0]*b[0]*t[(a[1],b[1])][0],t[(a[1],b[1])][1])
            s.halftr=[e[0] if e[1]=='1' else 0 for e in els]
            s.chars=[(1,[1]*8)]
            for keep in 'ijk': s.chars.append((1,[1 if e[1] in('1',keep) else -1 for e in els]))
            s.chars.append((2,[2*h for h in s.halftr]))
        s.els=els; s.q=len(els); ix={e:i for i,e in enumerate(els)}
        s.m=[[ix[mul(a,b)] for b in els] for a in els]
        s.inv=[row.index(0) for row in s.m]
        assert s.els and all(s.m[0][i]==i for i in range(s.q))
    def w(s,b): return [math.exp(-b*(1-h)) for h in s.halftr]
    def hat(s,f): return [sum(f[g]*ch[g] for g in range(s.q))/s.q/d for d,ch in s.chars]
    def fromhat(s,c): return [sum(d*c[i]*ch[g] for i,(d,ch) in enumerate(s.chars)) for g in range(s.q)]
    def power(s,f,a): return s.fromhat([max(x,0.0)**a for x in s.hat(f)])   # convolution power (a may be 1/2)
    def ker(s,f): return [[f[s.m[a][s.inv[b]]]/s.q for b in range(s.q)] for a in range(s.q)]  # Haar weight included
def conv(vec,k,pos,q):   # apply kernel k on digit pos (digit pos has stride q^pos)
    st=q**pos; N=len(vec); out=[0.0]*N; R=range(q)
    for base in range(0,N,st*q):
        for lo in range(base,base+st):
            vals=[vec[lo+st*d] for d in R]
            for d in R:
                kd=k[d]; x=0.0
                for e in R: x+=kd[e]*vals[e]
                out[lo+st*d]=x
    return out
def jacobi(A,tol=1e-13,vecs=False):
    n=len(A); A=[r[:] for r in A]; V=[[float(i==j) for j in range(n)] for i in range(n)] if vecs else None
    fro=math.sqrt(sum(x*x for r in A for x in r))+1e-300
    for sweep in range(60):
        off=math.sqrt(sum(A[i][j]**2 for i in range(n) for j in range(n) if i!=j))
        if off<tol*fro: break
        for p in range(n-1):
            for q in range(p+1,n):
                apq=A[p][q]
                if abs(apq)<1e-18*fro: continue
                th=(A[q][q]-A[p][p])/(2*apq); t=(1 if th>=0 else -1)/(abs(th)+math.sqrt(th*th+1)); c=1/math.sqrt(t*t+1); s=t*c
                Ap=A[p];Aq=A[q]
                A[p]=[c*x-s*y for x,y in zip(Ap,Aq)]; A[q]=[s*x+c*y for x,y in zip(Ap,Aq)]
                for r in A:
                    x=r[p];y=r[q]; r[p]=c*x-s*y; r[q]=s*x+c*y
                if vecs:
                    for r in V:
                        x=r[p];y=r[q]; r[p]=c*x-s*y; r[q]=s*x+c*y
    ev=[(A[i][i],i) for i in range(n)]; ev.sort(reverse=True)
    if vecs: return [e for e,_ in ev],[[V[r][i] for r in range(n)] for _,i in ev]
    return [e for e,_ in ev]
