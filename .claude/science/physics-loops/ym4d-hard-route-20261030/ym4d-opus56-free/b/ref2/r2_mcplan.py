# nodes: t=beta/(beta+3), Gauss-Legendre with 22 nodes on beta in (0,60); then two extra points for the 1/beta tail
import numpy as np, sys
b0=3.0; bmax=60.0; tm=bmax/(bmax+b0); x,w=np.polynomial.legendre.leggauss(22); t=(x+1)/2*tm; w=w/2*tm
beta=b0*t/(1-t); W=w*b0/(1-t)**2
def nodes(): return beta,W
if __name__=="__main__":
    scale=float(sys.argv[1])
    for b,c in zip(beta,W):
        sd=3.0 if b<5 else 12.0/b      # rough std of S per sqrt(36 sites)
        n=scale*min(1.0,max(0.08,(c*sd)/2.2)); print("%.10f %d"%(b,int(n)))
