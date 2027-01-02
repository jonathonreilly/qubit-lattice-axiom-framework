# Thresholds of the first line of (S) and of P (12); Haar constant alpha; two exact small examples (rationals).
import math
from fractions import Fraction as Fr
print('m  T_m  K_loose  K_sharp  cost/T_m at K=1 (loose, sharp)')
for m in range(3,11):
    T=1/(1-math.cos(math.pi/(m+1))); print(m,'%.4f %.4f %.4f   %.4f %.4f'%(T,(T-2)/5,(math.sqrt(6*T-2)-2)**2/18,7/T,(4+2*math.sqrt(2))/T))
# alpha: E b_i b_j = 4 eps_{ipq} eps_{jrs} E[A_p A_r] E[D_q D_s], E[A_p A_r] = delta/4 on the unit three-sphere
eps=lambda i,j,k:(i-j)*(j-k)*(k-i)//2
M=[[sum(Fr(4*eps(i,p,q)*eps(j,p,q),16) for p in range(3) for q in range(3)) for j in range(3)] for i in range(3)]
print('Haar average of b b^t:',[[str(x) for x in r] for r in M])
def solve(L,g):
    n=len(g); A=[r[:]+[x] for r,x in zip(L,g)]
    for i in range(n):
        p=next(r for r in range(i,n) if A[r][i]!=0); A[i],A[p]=A[p],A[i]
        A[i]=[x/A[i][i] for x in A[i]]
        for r in range(n):
            if r!=i and A[r][i]!=0: f=A[r][i]; A[r]=[a-f*b for a,b in zip(A[r],A[i])]
    return [A[i][n] for i in range(n)]
# example 1: rows 1,2, both pins, unit cells, L=[[2,-1],[-1,2]], load (1,1)
w=solve([[Fr(2),Fr(-1)],[Fr(-1),Fr(2)]],[Fr(1),Fr(1)]); E2=w[0]+w[1]; ratio=E2/(Fr(1,2)+Fr(1,2)); c=w[0]*w[1]
print('two rows: ratio',ratio,' charge',c,' E^2',E2,' H_* at K=3: 4*2/pi^2 = %.4f < h = %s'%(2*2*float(E2)/math.pi**2,c))
# example 2: Q(w)=sum_j (w_{j+1}-x_j w_j)^2, x_j=2 left of the middle pin, 1/2 right of it, m=3, cells of b rows, load at the middle pin
def form(b):
    N=4*b; x=[Fr(2) if j<2*b else Fr(1,2) for j in range(N)]; L=[[Fr(0)]*(N-1) for _ in range(N-1)]
    for j in range(N):
        if j>=1: L[j-1][j-1]+=x[j]**2
        if j+1<=N-1: L[j][j]+=1
        if j>=1 and j+1<=N-1: L[j-1][j]-=x[j]; L[j][j-1]-=x[j]
    return L
for b in range(1,7):
    L=form(b); s=2*b; n=4*b-1; g=[Fr(int(i+1==s)) for i in range(n)]; RU=solve(L,g)[s-1]
    idx=list(range(b,3*b-1)); RI=solve([[L[i][j] for j in idx] for i in idx],[g[i] for i in idx])[idx.index(s-1)]
    print('b=%d ratio %s = 4^b+1: %s   largest entry %s'%(b,RU/RI,RU/RI==4**b+1,max(abs(v) for r in L for v in r)))
