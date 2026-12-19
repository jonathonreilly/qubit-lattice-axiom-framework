# Spot checks (guides only, floating point): sign-critical local identities of section 19.
import numpy as np
from scipy.linalg import expm, logm
rng = np.random.default_rng(7)
s1 = np.array([[0,1],[1,0]],dtype=complex); s2 = np.array([[0,-1j],[1j,0]]); s3 = np.array([[1,0],[0,-1]],dtype=complex)
a, b, c = -0.5j*s1, -0.5j*s2, -0.5j*s3
comm = lambda x,y: x@y-y@x
print("bracket check [a,b]-c, [b,c]-a, [c,a]-b:", np.abs(comm(a,b)-c).max(), np.abs(comm(b,c)-a).max(), np.abs(comm(c,a)-b).max())

# (195): B(F) = log(exp Fx exp(Fy-Fx) exp(-Fy)); second-order term and the (a,b,a,b) fourth-order coefficient.
def Bf(Fx,Fy):
    return logm(expm(Fx)@expm(Fy-Fx)@expm(-Fy))
x = rng.normal(size=4); y = rng.normal(size=4)   # endpoint values of four real profiles
axes = [a,b,a,b]
def Bt(t):
    Fx = sum(t[k]*x[k]*axes[k] for k in range(4)); Fy = sum(t[k]*y[k]*axes[k] for k in range(4))
    return Bf(Fx,Fy)
# second order: compare with (1/2)[Fx,Fy] at small t
t = 1e-3*np.array([1.0,0.7,-0.4,0.9])
Fx = sum(t[k]*x[k]*axes[k] for k in range(4)); Fy = sum(t[k]*y[k]*axes[k] for k in range(4))
print("second-order check |B - [Fx,Fy]/2| / |[Fx,Fy]/2| :", np.abs(Bt(t)-0.5*comm(Fx,Fy)).max()/np.abs(0.5*comm(Fx,Fy)).max())
# mixed fourth derivative d/dt1 d/dt2 d/dt3 d/dt4 at 0 by central differences (sum over sign patterns)
def mixed4(h):
    tot = np.zeros((2,2),dtype=complex)
    for sg in np.ndindex(2,2,2,2):
        sgn = np.array([1 if q else -1 for q in sg],dtype=float)
        tot += np.prod(sgn)*Bt(h*sgn)
    return tot/(2*h)**4
for h in (0.2,0.1,0.05):
    m4 = mixed4(h)
    print("h=%.2f  |mixed fourth coefficient of B with pattern a,b,a,b| = %.3e" % (h, np.abs(m4).max()))
# control: pattern a,b,a,c should NOT vanish in general
axes = [a,b,a,c]
print("control pattern a,b,a,c: %.3e" % np.abs(mixed4(0.05)).max())
axes = [a,b,a,b]

# (199): [d_ax d_by d_t - d_ay d_bx d_t] v(exp(ax a + bx b) exp(t c) exp(-ay a - by b)) = (a^2+b^2-c^2) v(1)
M = rng.normal(size=(2,2))+1j*rng.normal(size=(2,2)); N = rng.normal(size=(2,2))+1j*rng.normal(size=(2,2)); P = rng.normal(size=(2,2))+1j*rng.normal(size=(2,2))
def v(g):
    return np.real(np.trace(g@M)) + np.real(np.trace(g@N))**2 + np.sin(np.imag(np.trace(g@P)))
def w(ax,bx,ay,by,t):
    return v(expm(ax*a+bx*b)@expm(t*c)@expm(-ay*a-by*b))
def d3(f,h):
    tot=0.0
    for sg in np.ndindex(2,2,2):
        sgn=[1 if q else -1 for q in sg]
        tot += np.prod(sgn)*f(h*sgn[0],h*sgn[1],h*sgn[2])
    return tot/(2*h)**3
def d2axis(p,h):
    return (v(expm(h*p))-2*v(np.eye(2))+v(expm(-h*p)))/h**2
for h in (2e-2,1e-2):
    lhs = d3(lambda u1,u2,u3: w(u1,0,0,u2,u3),h) - d3(lambda u1,u2,u3: w(0,u2,u1,0,u3),h)
    rhs = d2axis(a,h)+d2axis(b,h)-d2axis(c,h)
    print("h=%.0e (199): lhs=%.6f rhs=(a^2+b^2-c^2)v=%.6f  diff=%.2e" % (h,lhs,rhs,abs(lhs-rhs)))
# enveloping-algebra identity acb - bca = c^2 - a^2 - b^2 in the defining rep
print("acb-bca-(c^2-a^2-b^2):", np.abs(a@c@b-b@c@a-(c@c-a@a-b@b)).max())

# Lemma 59: Lambda_l / log l
for l in (8,32,128,512):
    p1 = np.arange(1,l+1)
    tot=0.0
    for P1 in range(1,l+1):
        for P2 in range(-l,l+1):
            vv=max(abs(P1),abs(P2)); tot += vv**-3*np.sin(2*np.pi*P1/(16*l))
    print("l=%4d  Lambda_l=%.4f  Lambda_l/log l=%.4f" % (l, l*tot, l*tot/np.log(l)))
