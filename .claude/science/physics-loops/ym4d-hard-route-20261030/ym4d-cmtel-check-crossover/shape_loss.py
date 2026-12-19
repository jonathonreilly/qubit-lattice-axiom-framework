"""GUIDE (floating point): one-step projected loss B(f) - B(f^m)/m for
f = exp(y cos t + w cos 2t), versus the hand formula
loss = (1-1/m)(1/3 - 20*beta), beta = (y+16w)/(24(y+4w)), B ~ y+4w.
Also heat kernel K_B (exact Fourier multipliers), and the Wilson 2nd step."""
import mpmath as mp
mp.mp.dps=40
def c_of(logf):
    num=mp.quad(lambda t: mp.e**(logf(t))*mp.cos(t)*mp.sin(t)**2,[0,0.05,0.2,mp.pi],maxdegree=10)
    den=mp.quad(lambda t: mp.e**(logf(t))*mp.sin(t)**2,[0,0.05,0.2,mp.pi],maxdegree=10)
    return num/den
def B_of(logf): return -mp.mpf(3)/(2*mp.log(c_of(logf)))
def loss(logf,m):
    return B_of(logf)-B_of(lambda t: m*logf(t))/m
for (y,w) in [(400,0),(400,-50),(800,-100),(400,50),(1600,-200)]:
    B=y+4*w; beta=mp.mpf(y+16*w)/(24*(y+4*w))
    for m in (4,):
        lf=lambda t,y=y,w=w: y*(mp.cos(t)-1)+w*(mp.cos(2*t)-1)
        print(f"y={y} w={w} B~{B} beta={float(beta):+.5f} m={m} loss={float(loss(lf,m)):.6f} formula={float((1-mp.mpf(1)/m)*(mp.mpf(1)/3-20*beta)):.6f}")
# heat kernel: radial density via characters sum_j j sin(j t)/sin t * exp(-(j^2-1)/(2B))
def hk_logf(B,J=4000):
    def lf(t):
        s=mp.fsum(j*mp.sin(j*t)*mp.e**(-(j*j-1)/(2*B)) for j in range(1,J))
        return mp.log(s/mp.sin(t)) if s>0 else mp.mpf(-1e6)
    return lf
