# Test: at fixed shape and S -> infinity, c_1(N/2)/T(N/2) = 4 b0 log S + const(shape) ?  4 b0 = 4*22/(48 pi^2) = .18575
# T = tree level value of V^2 beta^2 (<E;E>+<B;B>) at N/2 (slope_c1.py). Data: c_1 at N/2 from tw2_scan.txt, tw2p runs.
import re, math, glob
from slope_c1 import T
d={}
for f in ('tw2_scan.txt','slope_c1.txt','slope_c1b.txt','tw2_7.txt','tw2x_5.txt'):
    for l in open(f):
        if l.startswith('# C'): break
        m=re.match(r'(\d+)x(\d+)x(\d+)x(\d+)\s+t=([\d.]+):.*?c1 = ([+\-\d.e]+)',l)
        if m:
            N,a,b,c=map(int,m.groups()[:4])
            if a==b==c and N%2==1 and abs(float(m[5])-N/2)<1e-9: d[(N,a)]=float(m[6])
print('4 b0 =',4*22/(48*math.pi**2))
for (N,S),v in sorted(d.items(), key=lambda z:(z[0][0]/z[0][1],z[0][1])):
    t=T(N,S); print('N=%2d S=%d N/S=%.3f  c1=%.6g  T=%.6g  c1/T=%.5f'%(N,S,N/S,v,t,v/t))
