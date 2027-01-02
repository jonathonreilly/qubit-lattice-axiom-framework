# GUIDE ONLY. Exact rational test (fractions, Gaussian rationals) of the centered trace decomposition.
# T is diagonal (no loss: the statements are unitarily invariant); B is a random complex NON-diagonal matrix;
# eigenvalues are repeated on purpose. Checks, exactly:
#   (id) Z F = |x|^2 + A + L ;  (ii) A(g) <= rho^j A(g0) ;  (iii) L^2 <= S Z F4 ;  (iv) |x|^2 <= S L
# and the derived bound F <= rho^j R0 + (1+S) sqrt(theta F4) via its squared form.
from fractions import Fraction as Fr
import random
random.seed(2274)
def cm(a,b): return (a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0])
def cadd(a,b): return (a[0]+b[0], a[1]+b[1])
def cabs2(a): return a[0]*a[0]+a[1]*a[1]
fails = {"id":0,"ii":0,"iii":0,"iv":0,"one":0}; worst = {"iii":Fr(0),"iv":Fr(0)}
N = 600
for t in range(N):
    dim = random.randint(2,6)
    levels = [Fr(random.randint(1,19),20) for _ in range(random.randint(1,dim-1))]
    r = [Fr(1)] + [random.choice(levels) for _ in range(dim-1)]
    if random.random() < 0.2: r[-1] = Fr(0)
    w = random.randint(1,2); g0 = random.randint(1,3); j = random.randint(0,4); h0 = random.randint(1,3); hp = random.randint(1,3)
    g = g0+j; n = 4*w+2*g+h0+hp; gp = n-2*w-g
    Z = sum(x**n for x in r); S = Z-1
    rho = max(r[1:])
    BW = [[(Fr(random.randint(-5,5)),Fr(random.randint(-5,5))) for _ in range(dim)] for _ in range(dim)]
    tr = (Fr(0),Fr(0))
    for i in range(dim): tr = cadd(tr, (BW[i][i][0]*r[i]**(n-w), BW[i][i][1]*r[i]**(n-w)))
    M = (tr[0]/Z, tr[1]/Z)
    B = [[BW[k][i] if k!=i else (BW[i][i][0]-M[0]*r[i]**w, BW[i][i][1]-M[1]*r[i]**w) for i in range(dim)] for k in range(dim)]
    def qdiag(gg):  # q_i = sum_k r_k^gg |B_ki|^2
        return [sum(r[k]**gg*cabs2(B[k][i]) for k in range(dim)) for i in range(dim)]
    def Qmat(gg):   # Q_{ki} = sum_l conj(B_lk) r_l^gg B_li
        return [[ (lambda acc: acc)(sum_c([cm((B[l][k][0],-B[l][k][1]),(r[l]**gg*B[l][i][0], r[l]**gg*B[l][i][1])) for l in range(dim)])) for i in range(dim)] for k in range(dim)]
    def sum_c(lst):
        a=(Fr(0),Fr(0))
        for z in lst: a=cadd(a,z)
        return a
    q = qdiag(g); q0 = qdiag(g0)
    ZF = sum(r[i]**gp*q[i] for i in range(dim))
    ZR0 = sum(r[i]**(n-2*w-g0)*q0[i] for i in range(dim))
    x2 = cabs2(B[0][0])
    A = sum(r[k]**g*cabs2(B[k][0]) for k in range(1,dim)); A0 = sum(r[k]**g0*cabs2(B[k][0]) for k in range(1,dim))
    L = sum(r[i]**gp*q[i] for i in range(1,dim))
    Q = Qmat(g)
    ZF4 = sum(r[i]**hp*r[k]**h0*cabs2(Q[k][i]) for i in range(dim) for k in range(dim))
    if ZF != x2 + A + L: fails["id"]+=1
    if A > rho**j*A0: fails["ii"]+=1
    if L*L > S*ZF4: fails["iii"]+=1
    if x2 > S*L: fails["iv"]+=1
    if S*ZF4>0: worst["iii"]=max(worst["iii"], L*L/(S*ZF4))
    if S*L>0: worst["iv"]=max(worst["iv"], x2/(S*L))
    # (1): F - rho^j R0 <= (1+S) sqrt(theta F4)  <=>  lhs<=0 or lhs^2 <= (1+S)^2 * (S/Z) * (ZF4/Z)
    lhs = ZF/Z - rho**j*ZR0/Z
    if lhs > 0 and lhs*lhs > (1+S)**2*(S/Z)*(ZF4/Z): fails["one"]+=1
print("exact trials", N, "failures", fails)
print("worst L^2/(S Z F4) =", float(worst["iii"]), " worst |x|^2/(S L) =", float(worst["iv"]))
