# Lemma 3.2 and Lemma 3.5 for the group S3, d=3, Y=Z_2, a=3 (n=3, circle 2a=6): explicit constants 1-3s, 4s, 17s
from fg import *
import operator
G=Grp("S3"); q=6; m=G.m; inv=G.inv; R=range(q); H=G.halftr
def run(beta):
    w=G.w(beta); wn=sum(w)/q; w=[x/wn for x in w]; lw=[math.log(x) for x in w]
    kh=G.ker(G.power(w,.5)); k1=G.ker(w)
    def diag(nn,g,gp):   # e^{-V_h}: bond 0->1 twisted
        out=[]
        for s in range(q**nn):
            d=[]; x=s
            for _ in range(nn): d.append(x%q); x//=q
            v=lw[m[m[g][d[1%nn]]][m[inv[gp]][inv[d[0]]]]]
            for t in range(1,nn): v+=lw[m[d[(t+1)%nn]][inv[d[t]]]]
            out.append(math.exp(v))
        return out
    def apply(v,dg,nn,k):
        for i in range(nn): v=conv(v,k,i,q)
        v=[a*b for a,b in zip(v,dg)]
        for i in range(nn): v=conv(v,k,i,q)
        return v
    def top(dg,nn,it,v=None):
        v=v or [1.0]*q**nn; l=0
        for _ in range(it):
            u=apply(v,dg,nn,kh); l=math.sqrt(sum(a*a for a in u)/sum(a*a for a in v)); nrm=math.sqrt(sum(a*a for a in u)); v=[a/nrm for a in u]
        return l,v
    a=3
    D3={(g,gp):diag(3,g,gp) for g in R for gp in R}
    l3,o3=top(D3[0,0],3,60)
    # traces W(L,3)=Tr t_3^L via matrix
    st=q**3; dig=[(s%q,(s//q)%q,s//36) for s in range(st)]
    K=[[k1[x[0]][y[0]]*k1[x[1]][y[1]]*k1[x[2]][y[2]] for y in dig] for x in dig]
    def trace3(h):   # Tr t_{3,h}^3 and ^6 ; symmetric form e^{-V/2}K e^{-V/2}
        s=[math.sqrt(x) for x in D3[h]]; T=[[s[i]*K[i][j]*s[j] for j in range(st)] for i in range(st)]
        T2=[[sum(map(operator.mul,T[i],T[j])) for j in range(i+1)] for i in range(st)]
        for i in range(st): T2[i]+= [T2[j][i] for j in range(i+1,st)]
        t3=sum(sum(map(operator.mul,T2[i],T[i])) for i in range(st))
        T3=[[sum(map(operator.mul,T2[i],T[j])) for j in range(i+1)] for i in range(st)]
        t6=sum(T3[i][j]**2*(2 if j<i else 1) for i in range(st) for j in range(i+1))
        return t3,t6
    w33,w63=trace3((0,0))
    d6=diag(6,0,0); l6,o6=top(d6,6,14)
    S33=w33/l3**3-1; S63=w63/l3**6-1; S36=w63/l6**3-1
    Yv=lambda s:(1+s)**2-1
    s=max(Yv(S33),Yv(S63),Yv(S36))        # S_Y(6;6)<=S_Y(3;6)^2
    om={}; lh={}
    for g in R:
        for gp in R:
            l,v=top(D3[g,gp],3,60,o3); u=v
            for i in range(3): u=conv(u,kh,i,q)
            assert min(u)>0 or max(u)<0
            om[g,gp]=v if u[0]>0 else [-x for x in v]; lh[g,gp]=l
    ov=lambda x,y: sum(map(operator.mul,om[x],om[y]))
    # G(v) from the circle of 6 sites, rotation on 3 consecutive sites
    def rot(v,left):
        out=0.0
        for s6 in range(q**6):
            t=s6; x=0; st_=1
            for i in range(6):
                d=t%q; t//=q
                if i<3: d=m[inv[v]][d] if left else m[d][v]
                x+=d*st_; st_*=q
            out+=o6[s6]*o6[x]
        return out
    print("beta=%g: s=%.3e, lambda_0(h)/lambda in [%.6f,1] (sheet), Lemma 3.2 lower bound (1-3s)^(1/3)=%.6f"%(beta,s,min(lh.values())/l3,max(0,1-3*s)**(1/3)))
    low=min((lh[g,gp]*lh[gp,g]/l3**2)**3 for g in R for gp in R); print("   min (l_0(h)/l)^a = %.6f >= 1-3s = %.6f : %s"%(low,1-3*s,low>=1-3*s))
    for v,name in ((1,"class of 1"),(4,"class of 4")):
        Gv=rot(v,True)*rot(v,False)
        vals=[(ov((g,gp),(m[v][g],gp))*ov((gp,g),(gp,m[v][g])))**2 for g in R for gp in R]
        dev=max(abs(x-Gv) for x in vals)
        print("   v=%d (1/2 chi=%.1f): G(v)=%.6f, overlap^2 over all 36 twists in [%.6f,%.6f], max dev %.2e = %.2f s  (claimed <=17 s) %s"%(v,H[v],Gv,min(vals),max(vals),dev,dev/s,dev<=17*s))
for b in (0.3,0.6,0.9): run(b)
