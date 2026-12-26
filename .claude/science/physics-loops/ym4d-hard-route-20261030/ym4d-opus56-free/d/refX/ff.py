# independent check of (B.23): FF(t) with the p3-integral in closed form, trapezoid in p4 (pure python)
import sys, math, cmath
P=[(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)]
AL={'i':(0,.5),'j':(.5,0),'k':(.5,.5)}
def FF(s,ts,M,cut=24.0):
    out={t:0.0 for t in ts}; parts={t:{} for t in ts}
    for a,(a1,a2) in AL.items():
        acc={t:[[0j]*6 for _ in P] for t in ts}
        for n1 in range(2*s):
            q1=math.pi/s*(n1+a1); d1=cmath.exp(1j*q1)-1; e1=abs(d1)**2
            for n2 in range(2*s):
                q2=math.pi/s*(n2+a2); d2=cmath.exp(1j*q2)-1; e2=abs(d2)**2
                if math.acosh(1+(e1+e2)/2)*ts[0]>cut: continue
                for n4 in range(M):
                    q4=2*math.pi*n4/M; d4=cmath.exp(1j*q4)-1
                    E=e1+e2+abs(d4)**2; om=math.acosh(1+E/2)
                    if om*ts[0]>cut: continue
                    x=math.exp(om)
                    D=(d1,d2,x-1,d4); Db=(d1.conjugate(),d2.conjugate(),1/x-1,d4.conjugate())
                    w=[math.exp(-om*t)/(2*math.sinh(om))/((2*s)**2*M) for t in ts]
                    for i,(m,v) in enumerate(P):
                        for j,(r,c) in enumerate(P):
                            g=0
                            if v==c: g+=D[m]*Db[r]
                            if v==r: g-=D[m]*Db[c]
                            if m==c: g-=D[v]*Db[r]
                            if m==r: g+=D[v]*Db[c]
                            if g!=0:
                                for k,t in enumerate(ts): acc[t][i][j]+=g*w[k]
        for t in ts:
            p=2*sum(abs(z)**2 for row in acc[t] for z in row); out[t]+=p; parts[t][a]=p
    return out,parts
if __name__=='__main__':
    s=int(sys.argv[1]); ts=[s,2*s,4*s]
    o,p=FF(s,ts,24*s)
    for t in ts:
        T=t/s
        print(s,T,"FF=%.5e"%o[t],"FF*s^8*T*exp(pi T)=%.4f"%(o[t]*s**8*T*math.exp(math.pi*T)),{a:"%.3f"%(x/o[t]) for a,x in p[t].items()},flush=True)
