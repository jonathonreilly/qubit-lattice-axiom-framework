import sys, math
sys.argv=[sys.argv[0]]+sys.argv[1:]
src=open(sys.argv[1]).read().split("for beta in (0.6,1.0):")[0]
exec(src)
d=1e-3
for beta in (0.3,0.45,0.6):
    u=ive(1,beta)/ive(0,beta)
    print("beta",beta," leading strong coupling value 2u^4 =",round(2*u**4,8))
    for n in (2,4,6):
        M=3 if n<=4 else 2
        R=Ring(n,beta,M)
        al=[]
        for th in (0.0,2.0):
            a,_=R.ground(th); b,_=R.ground(th+d); al.append(2*(1-ov(a,b).real)/d**2)
        om,_=R.ground(0.0); I=n//2; v=0.01
        g=sum(abs(c)**2*(1-math.cos(v*sum(m[:I]))) for c,m in zip(om,R.conf))/v**2
        print("   ring",n,"dim",len(R.conf)," alpha(h=0),alpha(h=2) =",[round(x,8) for x in al],"  (1-G)/v^2 on this ring =",round(g,8))
