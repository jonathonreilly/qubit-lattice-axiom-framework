# Check of the identity behind Lemma A.4 (Appendix A) by quadrature on S^2 x S^2:
#   R(Q,Qbar) = sum_ij R(S_ij,conj S_ij) - sum_ij D^4 W(u_i J1, ubar_i J2, ubar_j J1, u_j J2)
# Graph: free vertices 0,1; prescribed spins at 2,3. Also the pieces of the lower bound are printed.
import math, random, itertools
random.seed(5)
def leg(n):
    xs=[];ws=[]
    for i in range(n):
        x=math.cos(math.pi*(i+0.75)/(n+0.5))
        for _ in range(100):
            p0,p1=1.0,x
            for k in range(2,n+1): p0,p1=p1,((2*k-1)*x*p1-(k-1)*p0)/k
            dp=n*(x*p1-p0)/(x*x-1); dx=p1/dp; x-=dx
            if abs(dx)<1e-15: break
        xs.append(x);ws.append(2/((1-x*x)*dp*dp))
    return xs,ws
nz,nf=9,18
xs,ws=leg(nz)
pts=[((math.sqrt(1-z*z)*math.cos(2*math.pi*j/nf),math.sqrt(1-z*z)*math.sin(2*math.pi*j/nf),z),w/2/nf) for z,w in zip(xs,ws) for j in range(nf)]
E=[(0,1),(0,2),(1,3),(2,1),(0,3)]
b=[0.9,0.5,0.8,0.4,0.3]
def unit():
    v=[random.gauss(0,1) for _ in range(3)]; s=math.sqrt(sum(a*a for a in v)); return tuple(a/s for a in v)
pin={2:unit(),3:unit()}
J={1:((0,0,0),(0,0,-1),(0,1,0)),2:((0,0,1),(0,0,0),(-1,0,0)),3:((0,-1,0),(1,0,0),(0,0,0))}
mv=lambda M,v: tuple(sum(M[i][k]*v[k] for k in range(3)) for i in range(3))
fam=[{0:complex(random.gauss(0,1),random.gauss(0,1)),1:complex(random.gauss(0,1),random.gauss(0,1)),2:0,3:0} for _ in range(2)]
conj=lambda f:{k:complex(v).conjugate() for k,v in f.items()}
d=lambda f:[f[y]-f[x] for x,y in E]
S=lambda f,g:[0.5*(f[x]*g[y]-g[x]*f[y]) for x,y in E]
# collect all needed expectations as functions of the spin configuration
gens=[(1,2,1,2)]
def tables(sp):
    # j_e(g1..gk) for all needed tuples of generators
    out={}
    for tup in need:
        vals=[]
        for e,(x,y) in enumerate(E):
            t=0.0;c=0
            for perm in set(itertools.permutations(tup)):
                v=sp[y]
                for g in reversed(perm): v=mv(J[g],v)
                t+=sum(a*b_ for a,b_ in zip(sp[x],v)); c+=1
            vals.append(b[e]*t/c)
        out[tup]=vals
    return out
need=[(1,),(2,),(3,),(1,1),(1,2),(2,2),(3,3),(1,1,2),(1,2,2),(1,1,2,2)]
key=lambda *g: tuple(sorted(g))
Hf=lambda tb,args: sum(tb[key(*[g for _,g in args])][e]*math.prod([v[e] for v,_ in args]) for e in range(len(E)))
def parts(s):
    if not s: yield []; return
    a,rest=s[0],s[1:]
    for r in range(len(rest)+1):
        for c in itertools.combinations(rest,r):
            left=[x for x in rest if x not in c]
            for p in parts(left): yield [[a,*c]]+p
P4=list(parts([0,1,2,3])); assert len(P4)==15
Zs=0.0; D4=0.0; R1=0.0; R2=0.0; sq=0.0
n=len(fam); u=[d(f) for f in fam]; ub=[d(conj(f)) for f in fam]
Q=[sum(S(f,conj(f))[e] for f in fam) for e in range(len(E))]
Qb=[complex(q).conjugate() for q in Q]
Sij=[[S(fam[i],fam[j]) for j in range(n)] for i in range(n)]
def Rloc(tb,h,k): return -(Hf(tb,[(h,3),(k,3)])+Hf(tb,[(h,3)])*Hf(tb,[(k,3)]))
for s0,w0 in pts:
    for s1,w1 in pts:
        sp={0:s0,1:s1,**pin}
        en=sum(b[e]*sum(a*c for a,c in zip(sp[x],sp[y])) for e,(x,y) in enumerate(E))
        w=w0*w1*math.exp(en); Zs+=w
        tb=tables(sp)
        R1+=w*Rloc(tb,Q,Qb)
        for i in range(n):
            for j in range(n):
                R2+=w*Rloc(tb,Sij[i][j],[complex(q).conjugate() for q in Sij[i][j]])
                A=[(u[i],1),(ub[i],2),(ub[j],1),(u[j],2)]
                D4+=w*sum(math.prod([Hf(tb,[A[k] for k in bl]) for bl in p]) for p in P4)
        t=sum(Hf(tb,[(u[i],1)])*Hf(tb,[(ub[i],2)])+Hf(tb,[(u[i],1),(ub[i],2)]) for i in range(n))
        sq+=w*abs(t)**2
print("R(Q,Qbar)          =",R1/Zs)
print("sum R(Sij,Sij^*)-D4=",(R2-D4)/Zs)
print("difference         =",abs(R1-R2+D4)/Zs)
T=[[sum(u[i][e]*u[i][l].conjugate() for i in range(n)) for l in range(len(E))] for e in range(len(E))]
HS=sum(abs(x)**2 for r in T for x in r); beta=max(b); K=6*beta**2+4*beta**1.5+beta
print("sum D4 =",D4/Zs," square part =",sq/Zs," lower bound -K|T|^2 =",-K*HS, "ok" if (D4/Zs).real>=-K*HS else "VIOLATED")
