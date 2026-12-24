# Small dense revised simplex in plain Python (GUIDE use only).
# maximize c.x  s.t. A_ub x <= b_ub (b_ub>=0), A_eq x = b_eq (b_eq>=0), x>=0. Columns are given as a list of column vectors.
import random
from operator import mul
def solve(cols_ub, cols_eq, cost, b_ub, b_eq, maxit=20000, tol=1e-9, seed=1):
    rnd=random.Random(seed); mu=len(b_ub); me=len(b_eq); m=mu+me; n=len(cost)
    b=[x+1e-9*(1+rnd.random()) for x in b_ub]+list(b_eq)
    cols=[tuple(cols_ub[j])+tuple(cols_eq[j]) for j in range(n)]
    basis=[('s',i) for i in range(mu)]+[('t',i) for i in range(mu,m)]
    Binv=[[1.0 if i==k else 0.0 for k in range(m)] for i in range(m)]
    xB=b[:]
    def phase(costf, allow_art):
        nonlocal xB
        it=0
        while it<maxit:
            it+=1
            cb=[costf(v) for v in basis]
            y=[0.0]*m
            for i in range(m):
                if cb[i]!=0.0:
                    ci=cb[i]; r=Binv[i]
                    y=[a+ci*q for a,q in zip(y,r)]
            best=tol; ent=None
            for j in range(n):
                rc=costf(('x',j))-sum(map(mul,y,cols[j]))
                if rc>best: best=rc; ent=('x',j)
            for i in range(mu):
                if -y[i]>best: best=-y[i]; ent=('s',i)
            if ent is None: return True,it
            if ent[0]=='x':
                col=cols[ent[1]]; dirn=[sum(map(mul,r,col)) for r in Binv]
            else:
                dirn=[r[ent[1]] for r in Binv]
            th=None; lv=-1
            for i in range(m):
                di=dirn[i]
                if basis[i][0]=='t' and not allow_art and abs(di)>1e-9: 
                    th=0.0; lv=i; break
                if di>1e-9:
                    q=xB[i]/di
                    if th is None or q<th-1e-13 or (q<=th+1e-13 and di>dirn[lv]): th=q; lv=i
            if lv<0: return False,it
            piv=dirn[lv]; rl=[q/piv for q in Binv[lv]]; Binv[lv]=rl
            for i in range(m):
                if i!=lv and dirn[i]!=0.0:
                    f=dirn[i]; Binv[i]=[a-f*q for a,q in zip(Binv[i],rl)]
            basis[lv]=ent
            if it%60==0: xB=[sum(map(mul,r,b)) for r in Binv]
            else:
                xB=[a-th*q for a,q in zip(xB,dirn)]; xB[lv]=th
            xB=[0.0 if -1e-11<a<0 else a for a in xB]
        return False,it
    ok,i1=phase(lambda v:-1.0 if v[0]=='t' else 0.0,True)
    inf=sum(xB[i] for i in range(m) if basis[i][0]=='t')
    if inf>1e-6: return 'infeasible',inf,None,None
    ok,i2=phase(lambda v: cost[v[1]] if v[0]=='x' else 0.0,False)
    xB=[sum(map(mul,r,b)) for r in Binv]
    sol={basis[i][1]:xB[i] for i in range(m) if basis[i][0]=='x' and xB[i]>1e-10}
    cb=[cost[v[1]] if v[0]=='x' else 0.0 for v in basis]
    y=[sum(cb[i]*Binv[i][k] for i in range(m)) for k in range(m)]
    return ('optimal' if ok else 'stopped'), sum(cost[j]*v for j,v in sol.items()), sol, y
if __name__=='__main__':
    # self-test: max x+y, x+2y<=4, 3x+y<=6 -> x=1.6,y=1.2 ; and one with an equality
    print(solve([(1,3),(2,1)],[(),()],[1,1],[4,6],[])[:3])
    print(solve([(1,),(1,)],[(1,),(-1,)],[2,1],[3],[1])[:3])
