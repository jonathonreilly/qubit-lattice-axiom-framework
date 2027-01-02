import sympy as sp, itertools
from fractions import Fraction as Fr
# (3) exact check at N=3 with generic symbolic A,B
N=3
def E(i,j):
    M=sp.zeros(N); M[i,j]=1; return M
H=[]
for i in range(N): H.append(E(i,i))
for i in range(N):
    for j in range(i+1,N):
        H.append((E(i,j)+E(j,i))/sp.sqrt(2)); H.append((-sp.I*E(i,j)+sp.I*E(j,i))/sp.sqrt(2))
Xu=[sp.I*h/sp.sqrt(N) for h in H]
Xc=sp.I*sp.eye(N)/N
A=sp.Matrix(N,N,lambda i,j: sp.Symbol(f'a{i}{j}'))
B=sp.Matrix(N,N,lambda i,j: sp.Symbol(f'b{i}{j}'))
tau=lambda M: M.trace()/N
# metric check
ok=all(sp.simplify(-N*(Xu[a]*Xu[b]).trace()-(1 if a==b else 0))==0 for a in range(len(Xu)) for b in range(len(Xu)))
print('u(N) basis orthonormal', ok, 'central norm', sp.simplify(-N*(Xc*Xc).trace()))
S1=sum((X*A*X for X in Xu),sp.zeros(N))-Xc*A*Xc
print('(3a)', sp.simplify(S1-(-tau(A)*sp.eye(N)+A/N**2))==sp.zeros(N))
S2=sum(tau(X*A)*tau(X*B) for X in Xu)-tau(Xc*A)*tau(Xc*B)
print('(3b)', sp.simplify(sp.expand(S2-(tau(A)*tau(B)-tau(A*B))/N**2))==0)
V=sp.Matrix(N,N,lambda i,j: sp.Symbol(f'v{i}{j}')); V[N-1,N-1]=-sum(V[i,i] for i in range(N-1))
Xs=Xu  # su part: subtract central (commutator with central is zero anyway)
S3=sum((X*(X*V-V*X)-(X*V-V*X)*X for X in Xs),sp.zeros(N))
print('sum [X,[X,v]] = -2v on traceless', sp.simplify(S3+2*V)==sp.zeros(N))
# sum X^*X over su = (1-N^-2) I
S4=sum((X.H*X for X in Xu),sp.zeros(N))-Xc.H*Xc
print('sum X*X', sp.simplify(S4-(1-sp.Rational(1,N**2))*sp.eye(N))==sp.zeros(N))
