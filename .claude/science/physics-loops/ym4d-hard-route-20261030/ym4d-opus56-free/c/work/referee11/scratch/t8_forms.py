# Lemma 6.2 and (6.2): B=D^{1/2} P' D^{1/2} on L^2(Gr) x R^m ; compare eigenvalues above rho' with those of F
import random, math
random.seed(11)
def jacobi(A):
    n=len(A); A=[r[:] for r in A]; V=[[1.0 if i==j else 0.0 for j in range(n)] for i in range(n)]
    for sweep in range(60):
        off=sum(A[i][j]**2 for i in range(n) for j in range(i))
        if off<1e-26: break
        for p in range(n):
            for q in range(p+1,n):
                if abs(A[p][q])<1e-300: continue
                th=(A[q][q]-A[p][p])/(2*A[p][q]); t=(1 if th>=0 else -1)/(abs(th)+math.sqrt(th*th+1)); c=1/math.sqrt(t*t+1); s=t*c
                for k in range(n):
                    a,b=A[k][p],A[k][q]; A[k][p]=c*a-s*b; A[k][q]=s*a+c*b
                for k in range(n):
                    a,b=A[p][k],A[q][k]; A[p][k]=c*a-s*b; A[q][k]=s*a+c*b
                for k in range(n):
                    a,b=V[k][p],V[k][q]; V[k][p]=c*a-s*b; V[k][q]=s*a+c*b
    return [A[i][i] for i in range(n)],V
K=6; m=4   # group Z_6, fibre dimension 4
viol=0; tested=0; tight=0; maxgap=9
for trial in range(60):
    amp=10**random.uniform(-1.5,-0.3)
    Om=[]
    for g in range(K):
        v=[1.0]+[amp*random.gauss(0,1) for _ in range(m-1)]; n=math.sqrt(sum(t*t for t in v)); Om.append([t/n for t in v])
    rho=random.uniform(0.2,0.9); rhop=(1+rho)/2; th0=(1-rho)/2
    Lam=[random.uniform(0.9,1) for _ in range(K)]
    # symmetric positive definite probability on Z_6: conv square of symmetric
    q=[1.0,random.random()*0.5,random.random()*0.2,random.random()*0.1]; q=[q[0],q[1],q[2],q[3],q[2],q[1]]; s=sum(q); q=[t/s for t in q]
    p=[sum(q[(i-j)%K]*q[j] for j in range(K)) for i in range(K)]
    lp=random.choice([0,0.5,0.9]); p=[lp*(1 if i==0 else 0)+(1-lp)*p[i] for i in range(K)]
    # D^{1/2}(g) = sqrt(Lam) |Om><Om| + (DQ)^{1/2},  0<=DQ<=rho
    Dh=[]
    for g in range(K):
        # random psd on complement
        R=[[random.gauss(0,1) for _ in range(m)] for _ in range(m)]
        S=[[sum(R[i][k]*R[j][k] for k in range(m)) for j in range(m)] for i in range(m)]
        Q=[[(1 if i==j else 0)-Om[g][i]*Om[g][j] for j in range(m)] for i in range(m)]
        QS=[[sum(Q[i][k]*S[k][l]*Q[l][j] for k in range(m) for l in range(m)) for j in range(m)] for i in range(m)]
        ev,V=jacobi(QS); mx=max(ev); 
        sq=[[sum(V[i][k]*math.sqrt(max(ev[k],0)/mx*rho)*V[j][k] for k in range(m)) for j in range(m)] for i in range(m)]
        Dh.append([[sq[i][j]+math.sqrt(Lam[g])*Om[g][i]*Om[g][j] for j in range(m)] for i in range(m)])
    # B
    N=K*m; B=[[0.0]*N for _ in range(N)]
    for g in range(K):
        for h in range(K):
            pr=p[(g-h)%K]
            for i in range(m):
                for j in range(m):
                    B[g*m+i][h*m+j]=pr*sum(Dh[g][i][k]*Dh[h][k][j] for k in range(m))
    eB=sorted(jacobi(B)[0],reverse=True)
    Gam=[[sum(Om[g][i]*Om[(g+v)%K][i] for i in range(m)) for v in range(K)] for g in range(K)]
    if min(min(r) for r in Gam)<=0: continue
    dg=[sum(p[v]*(1-Gam[g][v]) for v in range(K)) for g in range(K)]
    near=random.choice([{0},{0,1,5},{0,1,2,4,5},set(range(6))])
    epsr=max(1-Gam[g][v] for g in range(K) for v in near); prho=sum(p[v] for v in range(K) if v not in near)
    w=0
    for g in range(K):
        av=[sum(p[v]*Om[(g+v)%K][i] for v in range(K)) for i in range(m)]; ip=sum(av[i]*Om[g][i] for i in range(m))
        w=max(w,math.sqrt(sum((av[i]-ip*Om[g][i])**2 for i in range(m))))
    eta=min(dg)-2*prho-2/th0*w*w; gam=1-epsr-8/th0*max(dg)
    if gam<0: continue
    P0=[[p[(g-h)%K] for h in range(K)] for g in range(K)]
    kap=jacobi(P0)[0]
    eF=sorted([1-eta-gam*(1-k) for k in kap],reverse=True)
    tested+=1
    for i,e in enumerate(eB):
        if e>rhop+1e-12:
            f=eF[i] if i<K else -1
            if e>f+1e-10: viol+=1
            maxgap=min(maxgap,f-e)
print("Lemma 6.2+(6.2): tested",tested," violations",viol," min(f_i-lambda_i(B)) =",maxgap)
