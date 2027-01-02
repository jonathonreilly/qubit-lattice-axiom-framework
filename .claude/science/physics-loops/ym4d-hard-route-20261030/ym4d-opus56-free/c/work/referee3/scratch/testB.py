import sys,random,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from nil import *
random.seed(5)
def c(): return complex(random.gauss(0,1),random.gauss(0,1))
# commutator check
def nm(A,B): return [[sum(A[i][k]*B[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
C=[[nm(J[1],J[2])[i][j]-nm(J[2],J[1])[i][j]-J[3][i][j] for j in range(3)] for i in range(3)]
print("[J1,J2]-J3 =",C)
worst2=worst4=worstsame=worst1=worst3=0
for trial in range(20):
    ks=[1,2,1,2]
    fx=[c() for _ in range(4)]; fy=[c() for _ in range(4)]
    Fx=mzero(); Fy=mzero()
    for i in range(4):
        Fx=madd(Fx,lift(eps(i,fx[i]),J[ks[i]])); Fy=madd(Fy,lift(eps(i,fy[i]),J[ks[i]]))
    dF=madd(Fy,mscal(-1,Fx))
    B=mlog(mmul(mmul(mexp(Fx),mexp(dF)),mexp(mscal(-1,Fy))))
    # first derivatives
    for i in range(4):
        worst1=max(worst1,max(abs(B[a][b][1<<i]) for a in range(3) for b in range(3)))
    # second derivative for directions with J1,J2 : S(f,g) J3
    for (i,j) in [(0,1),(0,3),(2,1),(2,3)]:   # J1 dir first, J2 dir second
        S=0.5*(fx[i]*fy[j]-fx[j]*fy[i])
        m=(1<<i)|(1<<j)
        worst2=max(worst2,max(abs(B[a][b][m]-S*J[3][a][b]) for a in range(3) for b in range(3)))
    for (i,j) in [(0,2),(1,3)]:
        m=(1<<i)|(1<<j)
        worstsame=max(worstsame,max(abs(B[a][b][m]) for a in range(3) for b in range(3)))
    worst4=max(worst4,max(abs(B[a][b][15]) for a in range(3) for b in range(3)))
    for m in (7,11,13,14):
        worst3=max(worst3,max(abs(B[a][b][m]) for a in range(3) for b in range(3)))
print("max |DB|",worst1," |D2B(J1,J2)-S J3|",worst2," |D2B same axis|",worstsame," |D4B|",worst4," (|D3B| for comparison, need not vanish:",worst3,")")
