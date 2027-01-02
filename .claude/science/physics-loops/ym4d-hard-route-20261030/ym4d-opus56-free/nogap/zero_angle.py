# Lowest complex zeros of SU(2) on L^4 (Denbleyker et al., arXiv:1112.2734, Fig. 3, read off the image) in the physical variable x = L a(beta) sqrt(sigma).
# In a world with one scale the zeros of Z(L^4;beta) sit at fixed complex values x_0: log x_0 = log(L a sqrt(sigma))(beta_zero).
import numpy as np, math
from PIL import Image
im=np.array(Image.open('scratch/fz2_page/p5.png').convert('RGB')).astype(int)
sub=im[262:478,764:1112]; red=(sub[:,:,0]>180)&(sub[:,:,1]<110)&(sub[:,:,2]<110)
ys,xs=np.nonzero(red); xs=xs+764; ys=ys+262
def val(px,py): return 2.16+(px-764.)/(1072.-764.)*.16, .16-(py-279.)/(477.-279.)*.12
pts=[]
for lo,hi in ((800,870),(1040,1080)):
    k=(xs>=lo)&(xs<hi); pts.append(val(np.median(xs[k]),np.median(ys[k])))
print('read off: 4^4 (%.3f, %.4f)   6^4 (%.3f, %.4f)'%(*pts[0],*pts[1]))
B=np.array([2.1768,2.2986,2.3714,2.427,2.452,2.509,2.60,2.65,2.70,2.75,2.80]); A=np.array([.5149,.36590,.28779,.23750,.21791,.17857,.13279,.11342,.09698,.08375,.07242])
C0=3*math.pi**2/11
# smooth fit: log(a sqrt sigma) = -C0 b + (51/121) log(b) + c + d/b + e/b^2 + f/b^3 (two-loop form plus corrections; only an interpolation)
t=B; X=np.stack([np.ones_like(t),(t-2.45),(t-2.45)**2,(t-2.45)**3,(t-2.45)**4],1); c=np.linalg.lstsq(X,np.log(A),rcond=None)[0]
f=lambda b: sum(c[k]*(b-2.45)**k for k in range(5)); df=lambda b: sum(k*c[k]*(b-2.45)**(k-1) for k in range(1,5))
print('fit residuals',np.round(X@c-np.log(A),4)); print('slope kappa at 2.2,2.31,2.4,2.5,2.6,2.7:',np.round([-df(b) for b in (2.2,2.31,2.4,2.5,2.6,2.7)],2))
W=[]
for L,(re,ie) in zip((4,6),pts):
    w=math.log(L)+f(complex(re,ie)); W.append(w); print('L=%d: |x_0| = %.3f, arg x_0 = %.3f rad   (kappa Im beta = %.3f)'%(L,math.exp(w.real),w.imag,-df(re)*ie))
w0=(W[0]+W[1])/2
print('prediction of a world with one scale (mean x_0 of L = 4, 6):')
for L in (4,6,8,10,12,16,20,24):
    b=complex(2.2+.12*math.log(L/4)/math.log(1.5),.13)
    for _ in range(60): b-=(math.log(L)+f(b)-w0)/df(b)
    ok='' if b.real<2.80 else ' (outside the table)'
    print('  L=%2d: zero at %.3f %+.4f i%s'%(L,b.real,b.imag,ok))
print('  L -> infinity: Im beta = |arg x_0|/C0 = %.3f'%(abs(w0.imag)/C0))
nu=math.log(pts[0][1]/pts[1][1])/math.log(1.5)
print('if the fall from L = 4 to 6 were the approach to a transition, Im ~ L^(-%.2f):'%nu,'  '.join('L=%d: %.3f'%(L,pts[1][1]*(6/L)**nu) for L in (8,12,16,24)))
