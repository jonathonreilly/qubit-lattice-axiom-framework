# Lemma 4.1: moments under p^{(n)} computed from characters; density p^{(n)}(theta)=sum_j (2j+1) r_j^n chi_j
import math
def quad(beta,npts=6000):
    # Haar: (1/pi) sin^2(th/2) dth on [0,2pi]
    h=2*math.pi/npts
    th=[i*h for i in range(npts+1)]
    w=[(math.sin(t/2)**2)/math.pi*h*(0.5 if i in (0,npts) else 1) for i,t in enumerate(th)]
    d=[math.exp(-beta*(1-math.cos(t/2))) for t in th]
    Z=sum(a*b for a,b in zip(w,d))
    return th,w,[x/Z for x in d]
def chi(m,t): # m=2j, chi_j = sin((m+1)t/2)/sin(t/2)
    s=math.sin(t/2)
    if abs(s)<1e-12:
        return (m+1)*(1 if t<1 else (-1)**m)
    return math.sin((m+1)*t/2)/s
for beta in (10,40,160,640):
    th,w,p=quad(beta)
    M=lambda f: sum(a*b*f(t) for a,b,t in zip(w,p,th))
    vp=M(lambda t:t*t); m4=M(lambda t:t**4); m6=M(lambda t:t**6)
    r=[M(lambda t,m=m: chi(m,t))/(m+1) for m in range(0,60)]
    ok_b=all(1-r[m]<= (m/2)*(m/2+1)*vp/6+1e-9 for m in range(60))
    ok_c=all(r[m]<=r[1]**m+1e-9 for m in range(60)) and r[1]<=math.exp(-1.4/beta)
    x=1-r[1]; y=1-r[2]; phi2=M(lambda t:(1-math.cos(t/2))**2)
    print("beta",beta,"varpi*beta %.4f m4*b^2 %.3f m6*b^3 %.2f"%(vp*beta,m4*beta**2,m6*beta**3),"(b)",ok_b,"(c)",ok_c,"z identity",abs(phi2-(2*x-.75*y))<1e-9)
    for n in (1,4,max(1,int(beta/4)),int(beta),int(4*beta)):
        # moments of p^{(n)}: expand theta^2, theta^4 in characters by quadrature against Haar
        a2=0;a4=0
        for m in range(60):
            c=(m+1)*r[m]**n
            if abs(c)<1e-14: continue
            a2+=c*sum(wi*chi(m,t)*t*t for wi,t in zip(w,th)); a4+=c*sum(wi*chi(m,t)*t**4 for wi,t in zip(w,th))
        print("   n=%d: (n*varpi - m2(n))/(n^2/b^2)=%.4f   m2(n)*b/n=%.4f   m4(n)*b^2/n^2=%.4f"%(n,(n*vp-a2)/(n*n/beta**2),a2*beta/n,a4*beta**2/n**2))
