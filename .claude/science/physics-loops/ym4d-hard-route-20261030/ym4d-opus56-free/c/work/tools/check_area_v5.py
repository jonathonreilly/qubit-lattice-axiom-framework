# Replay of the parts of Appendix C that are new in version 9: (Ce), Step 1 and Step 2 of C.7 (c) for sides L that are not dyadic multiples, the constants of C.6 (b).
# Everything is done with logarithms (base e). Quantities are represented by upper bounds; the program uses only the rules of the lemmas.
import math
LOG=math.log
def ladd(*xs):
    m=max(xs)
    return m+LOG(sum(math.exp(x-m) for x in xs)) if m>-1e300 else m
checks=0; viol=0; worst={}
def chk(name,lhs,rhs):
    global checks,viol
    checks+=1
    if lhs>rhs+1e-12:
        viol+=1
        if viol<20: print("VIOLATION",name,lhs,rhs)
    r=lhs-rhs
    if name not in worst or r>worst[name]: worst[name]=r
for q in (0.5,0.49,0.3,0.1,1e-2,1e-5):
    lq=LOG(q)
    def lQ(p): return lq*2.0**p          # log q_p
    for d in (3,4):
        cf={1:0.6,2:0.6*2.006**2,3:0.6*4.04**2,4:0.6*8.2**2}
        for k in range(1,16):
            # C.3 for a_0=k (dyadic): x_{k-1}, x_m, y_m
            # eps numbers
            leps=lambda p: lQ(p)-LOG(50)
            xk1=leps(k-1); f=d-1
            xk=LOG(cf[f])+2*xk1
            chk("C3a",xk,LOG(0.004)+lQ(k))
            # (Ce): box [k,k;2k+2,2k+2]
            lQk=lq*2.0**(2*k-1)
            if k==1:
                chk("Ce",LOG(0.54*0.0041*16)+lQ(1),LOG(0.036)+lQk)
            else:
                g=LOG(2.7e-4)+lQk
                for step,pp in ((1,2*k),(2,2*k+1)):
                    y=LOG(3e-6)+lQ(pp-1)
                    if d==4: g=ladd(LOG(9)+g,LOG(5.006)+y)
                    else: g=ladd(LOG(3)+g,y)
                chk("Ce",g,LOG(0.036)+lQk)
            # Step 1, m=k
            di=LOG(0.004)+lQ(k); S0E=LOG(0.54)+leps(k)
            h={3:2.006,4:4.04}[d]
            d0=LOG(0.6)+2*(LOG(h)+leps(k-1)); S0=LOG(0.54)+d0
            xL=ladd(LOG(2)+di,LOG(2)+S0E,LOG(2)+S0)
            chk("xL_k",xL,LOG(0.035)+lQ(k)); chk("xL_k<=1/100",xL,LOG(0.01))
            xLm={k:LOG(0.035)+lQ(k)}
            for m in range(k,k+12):
                xLm[m+1]=LOG(cf[d-1])+2*xLm[m]
                chk("xL_m",xLm[m+1],LOG(0.035)+lQ(m+1))
            # y^L for m>=k+1
            yL={}
            for m in range(k+1,k+12):
                y={m-1:xLm[m-1]}
                for p in range(m-1,m+40):
                    if lQ(p+1)<-1e290: break
                    y[p+1]=LOG(cf[d-2])+2*y[p]
                    chk("yL",y[p+1],LOG(0.003 if p+1==m else 3e-5)+lQ(p+1))
                yL[m]=y
            # v = d_1(L,m;p,p)
            for m in range(k,k+11):
                v=xLm[m]; yy=yL[m+1]
                for p in range(m+1,m+36):
                    if p not in yy or p-1 not in yy: break
                    chk("v",v,LOG(0.036)+(p-m-1)*LOG(4)+lQ(m))
                    if d==4: v=ladd(LOG(4)+v,LOG(2*0.6)+2*yy[p-1],yy[p])
                    else: v=ladd(LOG(2)+v,yy[p])
            # Step 2 on a grid of L/2^k n_0 = 1+s
            for si in range(0,41):
                s=si/40.0
                if s==1.0: continue
                lX=lambda m: lq*2.0**(m-1)*2.0**k*(1+s)
                S0kk=0.54*0.0041*4.0**(k+1)*math.exp(max(lQ(k),-700))
                chk("S0<=0.009",S0kk,0.009)
                o=(1-s)*(LOG(0.036)+lq*2.0**(2*k-1))+s*(LOG(0.01)+lq*2.0**(2*k))+LOG(1+S0kk)
                chk("Cf start",o,LOG(0.037)+lX(k))
                for m in range(k+1,k+11):
                    d1=0.036*4.0**(k+1)*math.exp(max(lQ(m-1),-700))
                    chk("d1<=0.144",d1,0.144)
                    o1=2*(LOG(0.037)+lX(m-1))+d1
                    chk("o1",o1,LOG(0.0016)+lX(m))
                    # g=-log(1-2o)
                    oo=math.exp(max(o1,-700)); g=(LOG(-math.log1p(-2*oo)) if oo>1e-300 else o1+LOG(2.2))
                    pp=k+m+1
                    y=LOG(3e-5)+lQ(pp-1)
                    if d==4: g=ladd(LOG(9)+g,LOG(5.006)+y)
                    else: g=ladd(LOG(3)+g,y)
                    chk("Cf step",g,LOG(0.037)+lX(m))
# C.6 (b): constants
C={0:0.0}
for f in range(1,5):
    s=[1,2.006,4.04,8.2][:f]
    dbl=4*0.54*sum(s)*2   # sum over all k of u_k <= 2u
    C[f]=dbl+4*0.54+4*C[f-1]*(1.0)
    checks+=1
    if C[f]>25*(4**f-1): viol+=1; print("C6b",f,C[f])
# u(N°°) <= 4u for u <= 1/100
for i in range(1,2001):
    u=0.01*i/2000
    djM=u+0.3*u*u; SjM=0.54*djM; SjE=0.54*0.6*u*u
    v=2*(u+SjE)+2*SjM
    checks+=1
    if v>4*u: viol+=1; print("4u",u,v/u)
print("checks",checks,"violations",viol)
print("C.6 (b) constants",{f:round(C[f],1) for f in C},"allowed",{f:25*(4**f-1) for f in range(1,5)})
for n in sorted(worst): print("%-14s largest log(value/bound) = %.4f"%(n,worst[n]))
