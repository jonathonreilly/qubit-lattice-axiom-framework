import re,sys
from math import exp,sqrt,log
sys.path.insert(0,sys.argv[1]) if len(sys.argv)>1 else None
exec(open(sys.argv[1]+"/slicequad.py").read().split("if __name__")[0])
def I(n,x):
    t=1.0
    for k in range(1,n+1): t*=x/2/k
    s=t
    for k in range(1,200):
        t*=(x/2)**2/(k*(k+n)); s+=t
    return s
r1=lambda x:I(2,x)/I(1,x)
D={}
for l in open(sys.argv[1]+"/slice.out"):
    m=re.match(r"mode=(\d) b=([\d.]+) .*E=([\d.]+) ([\d.e+-]+)",l)
    if m: D.setdefault((int(m[1]),m[2]),(float(m[3]),float(m[4])))
def integ(n,a,b,f):
    s=e=0
    for x,w in gl(n,a,b):
        v,d=f("%.10f"%x,x); s+=w*v; e+=(w*d)**2
    return s,sqrt(e)
y=integ(8,0,1.7,lambda k,x:(D[0,k][0]-81*r1(x),D[0,k][1]))
print("log Y3 = %.4f +- %.4f  Y3 = %.4f  (bounds 2.9 and 5.2)"%(y[0],y[1],exp(y[0])))
h=integ(6,0,.85,lambda k,x:(D[1,k][0]-2*D[0,k][0],sqrt(D[1,k][1]**2+4*D[0,k][1]**2)))
print("log H0 = %.4f +- %.4f  H0 = %.4f  (bounds 2.31 and 2.62)"%(h[0],h[1],exp(h[0])))
g=integ(6,0,.85,lambda k,x:(D[2,k][0]-4*D[0,k][0],sqrt(D[2,k][1]**2+16*D[0,k][1]**2)))
print("log sum H^2 = %.4f +- %.4f  sum H^2 = %.3f  (bounds 71.7 and 110)"%(g[0],g[1],exp(g[0])))
for x,w in gl(8,0,1.7): k="%.10f"%x; print("  beta %.4f E0-81r1 = %.5f +- %.5f"%(x,D[0,k][0]-81*r1(x),D[0,k][1]))
