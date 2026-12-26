import math,sys
sys.setrecursionlimit(10000)
def Z(N,t,cut=16.0):
    # irreps of SU(N): partitions l1>=...>=l_{N-1}>=0 ; C2/N -> weight exp(-t*C2/N), C2 = (sum l_i(l_i+N+1-2i) - n^2/N)/2
    # enumerate as (highest weight) = pair (R, Sbar): use Dynkin labels with branch and bound: C2 is increasing in every label
    A=[[min(i,j)*(N-max(i,j))/N for j in range(1,N)] for i in range(1,N)]
    tot=0.0
    def rec(i,m):
        nonlocal tot
        if i==N-1:
            tot+=math.exp(-t*c2(m)/N); return
        k=0
        while True:
            m[i]=k
            if t*c2(m)/N>cut: break
            rec(i+1,m); k+=1
        m[i]=0
    def c2(m):
        s=0.0
        nz=[i for i,x in enumerate(m) if x]
        for i in nz:
            for j in range(N-1): s+=m[i]*A[i][j]*(m[j]+2)
        return s/2
    rec(0,[0]*(N-1)); return tot
def f(N,t): return 4*math.log(Z(N,t))-math.log(Z(N,4*t))
for N in (2,3,4,5,6,8,10):
    lo,hi=4.,24.
    for _ in range(9):
        mid=(lo+hi)/2
        if f(N,mid)<=.01: hi=mid
        else: lo=mid
    print("N=%d  seed area t=%.2f (C2(fund)/N=%.3f)"%(N,hi,(N*N-1)/(2*N*N)),flush=True)
