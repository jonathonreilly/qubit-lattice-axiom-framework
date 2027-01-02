# second grid: the integrand is a narrow bump near beta = 2, so resolve [0.8,4.2] with 22 Gauss-Legendre nodes, [0,0.8] with 3
import numpy as np, sys
def gl(a,b,n):
    x,w=np.polynomial.legendre.leggauss(n); return a+(x+1)/2*(b-a),w/2*(b-a)
def nodes():
    b1,w1=gl(0,.8,3); b2,w2=gl(.8,4.2,22); return np.r_[b1,b2],np.r_[w1,w2]
if __name__=="__main__":
    for b in nodes()[0]: print("%.10f %d"%(b,int(sys.argv[1])))
