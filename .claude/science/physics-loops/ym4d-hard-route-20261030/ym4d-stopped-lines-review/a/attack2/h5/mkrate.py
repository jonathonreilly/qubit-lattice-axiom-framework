# Own check of the price of the b-step (record/library/opus56-attempt.md, sect. 4): SU(2) Migdal-Kadanoff flow
#   exp(R_b f) = b^2-fold convolution power of exp(b^2 f),  f_0 = beta cos(theta).
# Count the (real valued) number of steps until the fundamental character ratio u falls to 1/2; slope in beta -> size exponent.
import math
Nq=1200
th=[math.pi*(i+0.5)/Nq for i in range(Nq)]
w=[2/math.pi*math.sin(t)**2*math.pi/Nq for t in th]      # Haar on conjugacy classes, total 1
def step(logf,b,J):
    p=[b*b*x for x in logf]; mx=max(p)
    g=[math.exp(x-mx) for x in p]
    # characters chi_n(theta)=sin(n th)/sin(th), n=1..J ; normalised coefficient u_n = int g chi_n / (n int g)
    gw=[g[i]*w[i]/math.sin(th[i]) for i in range(Nq)]
    c1=sum(g[i]*w[i] for i in range(Nq))
    u=[]
    for n in range(1,J+1):
        s=sum(gw[i]*math.sin(n*th[i]) for i in range(Nq))/(n*c1)
        u.append(s)
        if n>3 and abs(s)<1e-4: break
    un=[x**(b*b) if x>0 else 0.0 for x in u]
    out=[]
    for i in range(Nq):
        s=0.0; si=math.sin(th[i])
        for n,x in enumerate(un,1):
            if n*n*x<1e-17 and n>3: break
            s+=n*x*math.sin(n*th[i])/si
        out.append(s)
    return out,un[1]
def run(beta,b):
    f=[beta*math.cos(t) for t in th]
    prev=None
    for k in range(1,400):
        e,u=step(f,b,400)
        if min(e)<=0:      # truncated tail far from identity: clip (weights there are < 1e-15)
            m=max(e); e=[x if x>1e-300 else 1e-300 for x in e]
        f=[math.log(x) for x in e]
        if u<0.5:
            # interpolate in u
            return k-1+(math.log(prev)-math.log(0.5))/(math.log(prev)-math.log(u)) if prev else float(k)
        prev=u
for b in (2,3):
    r=[(be,run(be,b)) for be in (4.0,6.0,8.0,10.0)]
    print("b=",b," Delta_b exact weak-coupling",(b*b-1)/(3*b*b)," exponent log b/Delta_b = %.4f"%(math.log(b)*3*b*b/(b*b-1)))
    for (x,y),(x2,y2) in zip(r,r[1:]):
        print("   beta %4.1f -> %4.1f : steps %.3f -> %.3f ; slope*log b = %.4f"%(x,x2,y,y2,(y2-y)/(x2-x)*math.log(b)))
C0=3*math.pi**2/11
print("C_0 = 3 pi^2/11 = %.4f, 5/4 C_0 = %.4f, 3/2 C_0 = %.4f"%(C0,1.25*C0,1.5*C0))
for name,s in (("MK b=2",math.log(2)*4),("MK b=3",math.log(3)*27/8),("MK b=4",math.log(4)*48/15),("SHEET",math.pi)):
    print("%-7s exponent %.4f ratio %.4f needs D > %.4f"%(name,s,s/C0,4*(s/C0-1)))
