# all planes: charged part from my wave program (extrapolated in the regulator mass) + neutral part (exact lattice integral), SU(2) and SU(3)
import sys,numpy as np,time,importlib.util
from scipy.special import ive
sys.path.insert(0,'work/tests/path')
from planes_core import shift,planes
t0=time.time(); pi=np.pi
def share01(u):   # int (w0 k0^2 + w1 k1^2)/K = 2 w0 int k0^2/K
    w=np.array([np.exp(u/2)]*2+[np.exp(-u/2)]*2)
    y=np.linspace(-25,30,11001); t=np.exp(y); h=y[1]-y[0]
    def g(n,s):
        z=2*s; o=np.empty_like(z); b=z>1e4; o[~b]=ive(n,z[~b]); m=4*n*n; r=1/(8*z[b]); o[b]=(1-(m-1)*r+(m-1)*(m-9)*r*r/2)/np.sqrt(2*pi*z[b]); return o
    f=2*w[0]*(g(0,w[0]*t)-g(1,w[0]*t))*g(0,w[1]*t)*g(0,w[2]*t)*g(0,w[3]*t)
    return 2*h*(f*t).sum()
print("share of the (01) plane at u=0 (must be 0.5): %.6f"%share01(0.0))
ex=float(sys.argv[2]); ms=[float(x) for x in sys.argv[3].split(',')]
for u in [float(x) for x in sys.argv[1].split(',')]:
    R={n:[] for n in planes}
    for m in ms:
        b=shift(0.0,m,(2,0),ex)
        for n,pl in planes.items(): R[n].append(shift(u,m,pl,ex)-b)
    # extrapolation: fit c + a m^2 + d m^2 log m on the last three masses
    A=np.array([[1,m*m,m*m*np.log(m)] for m in ms[-3:]])
    P={n:np.linalg.solve(A,np.array(R[n][-3:]))[0] for n in planes}
    I01=share01(u); I23=1-I01
    n01=I01*np.exp(-u)-0.5; n23=I23*np.exp(u)-0.5; nm=0.0
    line="u %.2f charged: 01 %.4f 23 %.4f 02 %.4f 20 %.4f"%(u,P['01'],P['23'],P['02'],P['20'])
    pm=(P['02']+P['20'])/2
    for N in (2,3):
        c=[N/2*P['01']-0.5*(N-2/N)*n01, N/2*P['23']-0.5*(N-2/N)*n23, N/2*pm]
        s=(c[0]+c[1]+4*c[2])/6
        lam=-u/4-s*6*pi**2/(11*N)
        line+=" | SU(%d) c01 %.4f c23 %.4f cm %.4f  log m_par(u)/m_par(0) = %.4f"%(N,c[0],c[1],c[2],lam)
    print(line+"  time %.0f"%(time.time()-t0),flush=True)
