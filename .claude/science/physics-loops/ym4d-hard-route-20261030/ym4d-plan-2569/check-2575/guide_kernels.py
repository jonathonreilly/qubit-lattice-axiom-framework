# Guide only (floating point). Independent data path for INPUT section 2:
#   I1 = pi a K1(2a), I3 = (3 pi/2) a^2 K2(2a), I5 = (15 pi/4) a^3 K3(2a), a = sqrt(u)
#   int_x^oo I5 du = (15 pi/4) x^2 K4(2 sqrt x),  Mellin of I5 = (15 pi/8) Gamma(z) Gamma(z+3)
# compared with direct quadrature of the defining q-integrals.
import math
def quad(f,a,b,n=4000):           # composite Gauss-Legendre 5 point
    xs=[0.0,0.5384693101056831,-0.5384693101056831,0.9061798459386640,-0.9061798459386640]
    ws=[0.5688888888888889,0.4786286704993665,0.4786286704993665,0.2369268850561891,0.2369268850561891]
    h=(b-a)/n; s=0.0
    for i in range(n):
        c=a+(i+0.5)*h
        for x,w in zip(xs,ws): s+=w*f(c+0.5*h*x)
    return s*h/2
def K(nu,z):                        # K_nu(z)=int_0^oo e^{-z cosh t} cosh(nu t) dt
    tmax=math.acosh(1+60.0/z)+ 1.0
    return quad(lambda t: math.exp(-z*math.cosh(t))*math.cosh(nu*t),0,tmax,600)
def Iq(j,u):                        # defining integral, q = sqrt(u)+y^2 to remove the endpoint root
    r=math.sqrt(u)
    f=lambda y: ((y*y)*(2*r+y*y))**(j/2)*math.exp(-2*(r+y*y))*2*y
    return 2*math.pi*quad(f,0,7.0,1200)
bad=0.0
for u in (1e-3,0.05,0.7,3.0,11.0):
    a=math.sqrt(u)
    c={1:math.pi*a*K(1,2*a),3:1.5*math.pi*a*a*K(2,2*a),5:15*math.pi/4*a**3*K(3,2*a)}
    d={j:Iq(j,u) for j in (1,3,5)}
    e=max(abs(c[j]/d[j]-1) for j in d)
    ode=abs(4*c[5]-20*c[3]-15*u*c[1])/(4*c[5])
    bad=max(bad,e,ode)
    print(f"u={u:7.3f}  closed/quadrature-1 max {e:.1e}   4I-20I3-15uI1 rel {ode:.1e}")
Phi=lambda x: 15*math.pi/4*x*x*K(4,2*math.sqrt(x))
for x in (0.01,0.5,2.0):
    q=quad(lambda y: Iq(5,math.exp(y))*math.exp(y),math.log(x),math.log(200.0),120)
    print(f"x={x:5.2f}  tail integral quadrature {q:.10f} closed {Phi(x):.10f}")
print("Phi(0) should be 45 pi/4 =",45*math.pi/4," Phi(1e-6) =",Phi(1e-6))
g=lambda z: quad(lambda y: Iq(5,math.exp(y))*math.exp(z*y),-30.0,math.log(400.0),160)
for z in (1.0,1.5,2.0,2.7):
    G=15*math.pi/8*math.gamma(z)*math.gamma(z+3)
    print(f"z={z}: Mellin quadrature {g(z):.8f} closed {G:.8f}")
print("A = (1/3) G(2) =",15*math.pi/8*math.gamma(2)*math.gamma(5)/3,"  15 pi =",15*math.pi)
print("max relative discrepancy",bad)
