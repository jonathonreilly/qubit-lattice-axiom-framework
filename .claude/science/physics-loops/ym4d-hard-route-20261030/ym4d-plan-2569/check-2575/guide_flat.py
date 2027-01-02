# Guide only. The flat perturbation (27): value on different contour lines, and size as t->0.
# closed form G(z) = (15 pi/8) Gamma(z) Gamma(z+3).  Control: the same with only simple zeros must depend on the line.
import cmath,math
g=7;co=[0.99999999999980993,676.5203681218851,-1259.1392167224028,771.32342877765313,-176.61502916214059,12.507343278686905,-0.13857109526572012,9.9843695780195716e-6,1.5056327351493116e-7]
def gam(z):
    if z.real<0.5: return cmath.pi/(cmath.sin(cmath.pi*z)*gam(1-z))
    z-=1; x=co[0]
    for i in range(1,g+2): x+=co[i]/(z+i)
    t=z+g+0.5
    return cmath.sqrt(2*cmath.pi)*t**(z+0.5)*cmath.exp(-t)*x
def sinc(z): return cmath.sin(cmath.pi*z)/(cmath.pi*z)
def Phi(t,sig,zeros=2):
    s=0; N=2400; Y=12.0; h=2*Y/N
    for i in range(N+1):
        z=complex(sig,-Y+i*h); w=2-z
        s+=cmath.exp(-2*z*math.log(t))*gam(z)*gam(z+3)*cmath.exp(w*w)*sinc(w)**zeros/w
    return (t**4/3*15*math.pi/8*s*h/(2*math.pi)).real
A=15*math.pi
for t in (0.5,0.3,0.2,0.1,0.05):
    v=[Phi(t,x) for x in (0.6,-1.5,-3.5,-5.5)]
    c=[Phi(t,x,1) for x in (0.6,-1.5,-3.5,-5.5)]
    print(f"t={t}: double zeros {['%.6e'%q for q in v]}   simple zeros {['%.6e'%q for q in c]}")
for t in (3.0,10.0,100.0): print(f"t={t}: Phi/A = {Phi(t,0.6 if t<2 else 1.4)/A:.10f}")
prev=None
for t in (0.4,0.2,0.1,0.05,0.025):
    sig=min(1.4,1.4+1.2*math.log(t)/1.0) ; v=min((abs(Phi(t,s)),s) for s in (sig,sig-0.5,sig-1.5))
    x=Phi(t,v[1]); 
    if prev: print(f"local power of Phi between t={prev[0]} and {t}: {math.log(abs(prev[1]/x))/math.log(prev[0]/t):.2f}")
    prev=(t,x)
