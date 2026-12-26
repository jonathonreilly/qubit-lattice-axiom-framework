import math,itertools
def spec(N,cut=60):
    A=[[min(i,j)*(N-max(i,j))/N for j in range(1,N)] for i in range(1,N)]
    out=[]
    def c2(m): return sum(m[i]*A[i][j]*(m[j]+2) for i in range(N-1) for j in range(N-1))/2/N
    def rec(i,m):
        if i==N-1: out.append(c2(m));return
        k=0
        while True:
            m[i]=k
            if c2(m)>cut/4: break
            rec(i+1,m);k+=1
        m[i]=0
    rec(0,[0]*(N-1));return sorted(out)
bad=0;n=0
for N in (2,3,4,5):
    s=spec(N)
    for t in [4+0.5*i for i in range(40)]:
        Z=lambda u:sum(math.exp(-u*c) for c in s)
        F=4*math.log(Z(t))-math.log(Z(4*t)); r=math.exp(-t*s[1]); n+=1
        if F<2*math.log(1+r)-1e-12: bad+=1
        if t in(8,16): print("N=%d t=%g F=%.6f  2log(1+r)=%.6f"%(N,t,F,2*math.log(1+r)))
print("cases",n,"violations",bad)
