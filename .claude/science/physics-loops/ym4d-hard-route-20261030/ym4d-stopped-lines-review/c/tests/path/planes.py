# one-loop shifts of the coupling for ALL kinds of planes, with my wave program (oneloop.py), and the average over the six planes,
# which is what sets the Lambda parameter (the part of the shift that is not O(4)-symmetric dies out along the flow).
import sys,numpy as np,time
sys.path.insert(0,'work/tests/path')
from oneloop import run
def even(x): n=int(np.ceil(x)); return n+n%2
def shift(u,m,plane,ex):
    g=np.array([np.exp(u/2),np.exp(u/2),np.exp(-u/2),np.exp(-u/2)])
    Np=even(ex/m*np.exp(u/4)); Nt=even(max(ex/m*np.exp(-u/4),8))
    mu0,rho=plane
    p=0.1*m/np.sqrt(g[rho])
    a=run(u,m,Np,Nt,p,mu0,rho); z=run(u,m,Np,Nt,0.0,mu0,rho)
    return 16*(a-z)/(2*np.sin(p/2))**2/(g[mu0]*g[rho])
planes={'01':(1,0),'23':(3,2),'02':(2,0),'20':(0,2)}
ex=float(sys.argv[2]); ms=[float(x) for x in sys.argv[1].split(',')]; us=[float(x) for x in sys.argv[3].split(',')]
K=3*np.pi**2/11; t=time.time()
base={m:shift(0.0,m,(2,0),ex) for m in ms}
print("iso",base,"time %.0f"%(time.time()-t),flush=True)
for u in us:
    out={}
    for n,pl in planes.items():
        r=[shift(u,m,pl,ex)-base[m] for m in ms]
        m1,m2=ms[-2],ms[-1]
        out[n]=(r[-1]*m1**2-r[-2]*m2**2)/(m1**2-m2**2)
    av=(out['01']+out['23']+2*out['02']+2*out['20'])/6
    # my convention: ln(xi/a_par) - 2.692 beta = 2.692*c with c measured at a mass that is isotropic in the scaled units, so add u/4
    print("u %.2f  c01 %.5f c23 %.5f c02 %.5f c20 %.5f  average %.5f | mixed only: %.4f   average: %.4f  (without and with +u/4: %.4f)  time %.0f"%(
        u,out['01'],out['23'],out['02'],out['20'],av,K*out['02'],K*av,K*av+u/4,time.time()-t),flush=True)
