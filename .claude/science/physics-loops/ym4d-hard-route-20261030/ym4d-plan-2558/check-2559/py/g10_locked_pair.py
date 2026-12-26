"""G10 (exact rational arithmetic). Own comparator, outside the Wilson class, UNCHECKED: two spins per row, almost locked, flipping together.
U = D T D, D = diag(1,del,del,1), T = ((1-p)+pF)(1-k+kF_1)(1-k+kF_2), F flips both. Mark: spin 1 at row 1 (bounded by one).
E's full one-site statistic conditions on the other spin and on both neighbouring rows.
Fixed before the run: the comparator is of interest only if the transfer gap per unit time stays bounded below while I_h/H_h -> 0 as del -> 0."""
from fractions import Fraction as Fr
def mul(A,B): return [[sum(a*b for a,b in zip(r,c)) for c in zip(*B)] for r in A]
st=[(1,1),(1,-1),(-1,1),(-1,-1)]
def flip(y,w): return tuple(s*(-1 if i in w else 1) for i,s in enumerate(y))
def go(n,dl,L):
    p=Fr(1,2*n); k=Fr(1,4*n)          # joint flip rate 1/2, single flip rate 1/4 per unit time
    def lin(w,q): return [[(1-q)*(a==b)+q*(flip(a,w)==b) for b in st] for a in st]
    T=mul(mul(lin((0,1),p),lin((0,),k)),lin((1,),k)); D=[Fr(1),dl,dl,Fr(1)]
    U=[[D[i]*T[i][j]*D[j] for j in range(4)] for i in range(4)]
    pw=[[[Fr(int(i==j)) for j in range(4)] for i in range(4)]]
    for _ in range(2*L): pw.append(mul(pw[-1],U))
    Z=sum(pw[2*L][i][i] for i in range(4)); R=range(4); X=[Fr(s[0]) for s in st]
    def f(j): return [[sum(pw[1+j][x][y]*X[y]*pw[L-1][y][r] for y in R)/pw[L+j][x][r] for r in R] for x in R]
    def S(j): g=f(j); return sum(pw[L+j][x][r]*pw[L-j][r][x]*g[x][r]**2 for x in R for r in R)/Z
    def I(j):     # j>=1, sum over the two sites of E Var(f_j | everything else)
        g=f(j); tot=Fr(0)
        for site in (0,1):
            mate=[st.index(flip(y,(site,))) for y in st]
            for a in R:                      # row -j-1
                for c in R:                  # row -j+1
                    for r in R:
                        for x in R:
                            if x<mate[x]:
                                w1=U[a][x]*U[x][c]; w2=U[a][mate[x]]*U[mate[x]][c]
                                out=pw[L+j-1][c][r]*pw[L-j-1][r][a]
                                tot+=out*w1*w2/(w1+w2)*(g[x][r]-g[mate[x]][r])**2/Z
        return tot
    H=Fr(1,n)*sum(S(j) for j in range(n,2*n)); Ih=sum(I(j) for j in range(n,2*n))
    return float(Ih/H), float(S(2*n)/S(n))
for n in (4,8):
    for dl in (Fr(1),Fr(1,4),Fr(1,16),Fr(1,64)):
        r,s=go(n,dl,4*n); print('steps per unit time %d  del %-5s  I_h/H_h (h=1) %.6f   S one window later / S %.4f'%(n,dl,r,s))
