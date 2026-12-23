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
