# infinite-volume estimate of the cold branch: e(b,L) at common b for L=8,12,16 fitted by e+ c1/L^2 + c2/L^4; then free energies with N->infinity
import re
from math import *
exec(open("freeen.py").read().split("data={}")[0].split("import sys,glob,re")[1])
D={}
for fn in ("resG.txt","resI.txt","resD.txt","resE.txt","resF.txt","resJ.txt","resB.txt"):
    for l in open(fn):
        m=re.match(r"L (\d+) b (\S+) (hot|cold) .* e (\S+) \+- (\S+)",l)
        if m and float(m[5])<6e-4: D.setdefault((m[3],round(float(m[2]),5)),{}).setdefault(int(m[1]),float(m[4]))
def ext(zs,es):   # Lagrange to z=0
    s=0
    for i,zi in enumerate(zs):
        w=1
        for j,zj in enumerate(zs):
            if j!=i: w*=zj/(zj-zi)
        s+=w*es[i]
    return s
print("cold branch: b, e(8), e(12), e(16), linear 1/L^2 from 12,16, quadratic from 8,12,16")
pts=[]
for b in (20,10,5,3.33333,2.5,2,1.66667,1.42857,1.25,1.17647,1.11111,1.05263):
    d=D[("cold",b)]; z=[1/64,1/144,1/256]; e=[d[8],d[12],d[16]]
    l=ext(z[1:],e[1:]); q=ext(z,e); pts.append((b,l,q)); print("  %.5f  %.6f %.6f %.6f   %.6f  %.6f   slope(8-12) %.3f slope(12-16) %.3f"%(b,*e,l,q,(e[0]-e[1])/(z[0]-z[1]),(e[1]-e[2])/(z[1]-z[2])))
G=0.915965594177219
def fas(b): return 4*b-log(2*pi*pi)+1.5*log(2*pi/b)-3*4*G/pi
hot={0.0:0.0}
for b in (0.1,0.2,0.3,0.4,0.5,0.6,0.7,0.8,0.85,0.9): hot[b]=D[("hot",b)].get(16,D[("hot",b)].get(12))
hot[0.95]=D[("hot",0.95)][16]; hot[0.98]=D[("hot",0.98)][16]
for b in (1.01,1.02,1.03,1.04): hot[b]=D[("hot",b)].get(32,D[("hot",b)].get(24))
bl=sorted(hot); fl=spline(bl,[hot[b] for b in bl])
c104=D[("cold",1.04)]; z=[1/256,1/576,1/1024]; q104=ext(z,[c104[16],c104[24],c104[32]]); l104=ext(z[1:],[c104[24],c104[32]])
print("cold b=1.04: L=16,24,32:",c104[16],c104[24],c104[32]," linear(24,32) %.5f quadratic %.5f"%(l104,q104))
for name,k,e104 in (("linear",1,l104),("quadratic",2,q104)):
    P=sorted([(1/p[0],(p[k]-1+0.375/p[0])*p[0]**2) for p in pts]+[(1/1.04,(e104-1+0.375/1.04)*1.04**2)])
    f0=P[0][1]-(P[1][1]-P[0][1])*P[0][0]/(P[1][0]-P[0][0]); fF=spline([0.0]+[p[0] for p in P],[f0]+[p[1] for p in P])
    def DD(b): return fas(b)-4*integ(fF,0,1/b)-4*integ(fl,0,b)
    for b in (1.02,1.03,1.04,1.05,1.06): print(name," b %.3f D %.5f"%(b,DD(b)),end=";")
    a,c=1.0,1.10
    for _ in range(40):
        m=(a+c)/2
        if DD(a)*DD(m)<=0:c=m
        else:a=m
    print("\n  ",name,"extrapolation: b_c(infinity) = %.4f, e_hot %.4f e_cold %.4f"%(a,fl(a),1-0.375/a+fF(1/a)/a/a))
