# character coefficients a_j of w(c) = exp(-beta[(1-c)+(4r/3)(1-c^2)]), c = cos(phi), chi_j = sin((2j+1)phi)/sin(phi); 60 digits. GUIDE
import mpmath as mp
mp.mp.dps=60
def coef(beta,r,nmax):
    out=[]
    M=400  # trapezoid rule is exponentially accurate for periodic analytic integrands
    ph=[mp.pi*(k)/M for k in range(M+1)]
    w=[mp.e**(-beta*((1-mp.cos(p))+mp.mpf(4)*r/3*(1-mp.cos(p)**2))) for p in ph]
    for n in range(1,nmax+1):
        s=sum(w[k]*mp.sin(ph[k])*mp.sin(n*ph[k]) for k in range(1,M))*2/M
        out.append(s)
    return out
for beta,r in ((2,-.25),(6,-.25),(12,-.25),(30,-.25),(30,-.1),(30,0)):
    a=coef(mp.mpf(beta),mp.mpf(r),60); neg=[n-1 for n,x in enumerate(a,1) if x<0]
    print('beta',beta,'r',r,'first negative 2j =',neg[:6], ' a there / a_0 =',mp.nstr(a[neg[0]]/a[0],5) if neg else '-')
