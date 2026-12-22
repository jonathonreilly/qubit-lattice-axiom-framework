# Own side argument N2 (UNCHECKED): with q=E[Q|X_n, far row], far row at L (S), L-n (Y, diametric to X_n), L-2n (U):
#   Y^2 <= S*U.  Exact rational test on reflection symmetric Gaussian rows; also a reflection-breaking control.
from fractions import Fraction as Fr
import random
from gaussrow import Ring
rng=random.Random(77)
def test(sym,trials):
    worst=None; bad=0; cnt=0
    for t in range(trials):
        N=rng.choice([1,2]); L=6; 
        C=[[Fr(rng.randint(-3,3),4) for _ in range(N)] for _ in range(N)]
        if sym: C=[[ (C[a][b]+C[b][a])/2 for b in range(N)] for a in range(N)]
        Lam=[[Fr(0)]*N for _ in range(N)]
        for a in range(N): Lam[a][a]=sum(abs(C[a][b])+abs(C[b][a]) for b in range(N))+Fr(1,rng.choice([5,50,500]))
        R=Ring(Lam,C,2*L); q=[Fr(0)]*(N*2*L)
        for a in range(N): q[1*N+a]=Fr(rng.randint(-3,3)); q[2*N+a]=Fr(rng.randint(-2,2))
        if not any(q): continue
        n=1; nr=lambda far: (lambda g:R.ip(g,g))(R.reg(q,[-n,far])); S,Y,U=nr(L),nr(L-n),nr(L-2*n)
        cnt+=1; assert S<=Y<=U; 
        if Y*Y>S*U: bad+=1
    return cnt,bad
if __name__=='__main__':
    print('reflection symmetric couplings: tests %d, violations of Y^2<=S U: %d'%test(True,60))
    print('without reflection symmetry:    tests %d, violations of Y^2<=S U: %d (the proof needs the symmetry)'%test(False,60))
