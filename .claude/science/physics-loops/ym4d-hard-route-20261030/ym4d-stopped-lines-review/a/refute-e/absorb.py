"""CCVI.2: discounted first-hit sums (1409) and free sums (1410) on the real graph (torus 6^4) for many absorbing sets.
Two versions: 'upper' = exactly the sum described in the text (interior hits of completed internal runs ignored),
'valid' = only trajectories that really avoid the absorbing set inside (discounts kept)."""
import sys,os,random
from fractions import Fraction as Fr
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from geom import *
N=6
def wrap(l): return (tuple(a%N for a in l[0]),l[1])
V=[(x,i) for x in product(range(N),repeat=4) for i in range(4) if colour(x,i) in SEL]
ix={l:n for n,l in enumerate(V)}
PAR=[];SQ=[]   # parallel neighbours; squares: list of two cyclic orders (e, a, opp, b)
nb={}
for l in V:
    A=arcs(l); par=[ix[wrap(a[1])] for a in A if a[3][0]=='P']
    d={}
    for a in A:
        if a[3][0]=='S': d.setdefault(tuple(c%N for c in a[3][1]),[]).append(ix[wrap(a[1])])
    PAR.append(par); nb[ix[l]]=d
for n in range(len(V)):
    s=[]
    for site,(a,b) in nb[n].items():
        o=[z for z in nb[a][site] if z!=n][0]
        assert o in nb[b][site]
        s.append((site,a,o,b))
    SQ.append(s)
# parallel lines: the continuation of a parallel step n->m is the other parallel neighbour of m
def other(n,m):
    q=[z for z in PAR[m] if z!=n]; assert len(q)==1; return q[0]
v=0.204;s=.74;rho=.687
A=.75734;Ba=.98523
l=Ba*(v+v**3)/(1-v**4);o=2*A*v*v/(1-v**4);r0=2*v**4/(1-v**4)
p,j=.3,.585;y=2*p+j;pf,jf=30.,58.
Ls=2*p+2*(2*(v+v*v+v**3)*y+2*v**4)
f0=2*v/(1-v);Lf=2*pf+2*f0*(1+2*pf+jf)
print('l,o,r0',l,o,r0,'L_*',Ls,'L_f',Lf,'2t0L*',2*(1+.8245**2/24)*Ls,'4t0Lf',4*(1+.8245**2/24)*Lf)
def solve(D,valid):
    nV=len(V)
    P={} # value for a parallel step n->m : index (n,k)
    pv=[[0.,0.] for _ in range(nV)]; sv=[[0.,0.] for _ in range(nV)]
    # sv[n][q]: entering square q at exterior vertex n
    sqi=[{SQ[n][q][0]:q for q in (0,1)} for n in range(nV)]
    for it in range(400):
        delta=0.
        npv=[[0.,0.] for _ in range(nV)]; nsv=[[0.,0.] for _ in range(nV)]
        for n in range(nV):
            for k in (0,1):
                m=PAR[n][k]
                if m in D: val=v
                else:
                    z=other(n,m); kk=PAR[m].index(z)
                    val=v*(pv[m][kk]+sv[m][0]+sv[m][1])
                npv[n][k]=val
            if n not in D:
                for q in (0,1):
                    site,a,op,b=SQ[n][q]
                    ina,inb,ino=a in D,b in D,op in D
                    def cont(z):
                        oq=1-sqi[z][site]
                        return pv[z][0]+pv[z][1]+sv[z][oq]
                    t=0.
                    # terminal hits, visible
                    for (f,g,h) in ((a,op,b),(b,op,a)):
                        if f in D: t+=v
                        elif g in D: t+=v*v
                        elif h in D: t+=v**3
                    if not valid:
                        for z in (a,b):
                            if z not in D: t+=l*cont(z)
                        if op not in D: t+=o*cont(op)
                        t+=r0*cont(n)
                    else:
                        # both directions free of D up to each exit
                        for (f,g,h) in ((a,op,b),(b,op,a)):
                            pass
                        fr={}
                        clear=not(ina or inb or ino)
                        if clear: t+=l*(cont(a)+cont(b))+o*cont(op)+r0*cont(n)
                        else:
                            # no laps possible; exits reached one way only are visible singles, both ways use discounts
                            if not ina: t+=min(v,l)*cont(a) if True else 0
                            if not inb: t+=min(v,l)*cont(b)
                            if not ino:
                                w=(0 if ina else 1)+(0 if inb else 1)
                                t+=(o*(1-v**4) if w==2 else w*v*v*A)*cont(op)
                            # three-step exits
                            if not ina and not ino and inb: pass
                    nsv[n][q]=t
        delta=max(abs(npv[n][k]-pv[n][k])+abs(nsv[n][k]-sv[n][k]) for n in range(nV) for k in (0,1))
        pv,sv=npv,nsv
        if delta<1e-12: break
    mp=max(max(z) for z in pv); ms=max(max(sv[n]) for n in range(nV) if n not in D)
    best=0.
    for n in D:
        t=pv[n][0]+pv[n][1]
        for q in (0,1):
            site,a,op,b=SQ[n][q]
            for (f,g,h) in ((a,op,b),(b,op,a)):
                w=v
                for z in (f,g,h):
                    if z in D: t+=w; break
                    oq=1-sqi[z][site]
                    t+=w*(pv[z][0]+pv[z][1]+sv[z][oq]); w*=v
                else: t+=w   # back at n after four steps
        best=max(best,t)
    return mp,ms,best,it
random.seed(5)
sets=[]
sets.append(('one link',{0}))
sets.append(('two far links',{0,len(V)//2+7}))
sq=SQ[0][0]; sets.append(('whole square',{0,sq[1],sq[2],sq[3]}))
sets.append(('opposite pair',{0,sq[2]})); sets.append(('adjacent pair',{0,sq[1]}))
sets.append(('links of a plaquette (2 selected)',{0,PAR[0][0]}))
box={ix[l] for l in V if all(c<2 for c in l[0])}; sets.append(('box 2^4',box))
shell={ix[l] for l in V if any(c==0 for c in l[0])}; sets.append(('walls',shell))
for f in (.01,.05,.15,.3,.5,.8,.95): sets.append(('random %.2f'%f,{n for n in range(len(V)) if random.random()<f} or {0}))
sets.append(('all but one',set(range(len(V)))-{3}))
print('%-34s %8s %10s %10s %10s it'%('absorbing set','size','max par','max square','max start'))
wp=ws=wl=0
for nm,D in sets:
    mp,ms,b,it=solve(D,False)
    wp=max(wp,mp);ws=max(ws,ms);wl=max(wl,b)
    print('%-34s %8d %10.6f %10.6f %10.6f %d'%(nm,len(D),mp,ms,b,it),flush=True)
print('allowances: p=%.3f j=%.3f L_*=%.6f ; worst found %.6f %.6f %.6f'%(p,j,Ls,wp,ws,wl))
assert wp<=p+1e-9 and ws<=j+1e-9 and wl<=Ls+1e-9
# free sums: spatially homogeneous linear system (same for every vertex): P=v(1+P+2S), S=f0+u0(2P+S)
u0=2*l+o+r0
import itertools
# solve 2x2
a11,a12,b1=1-v,-2*v,v; a21,a22,b2=-2*u0,1-u0,f0
det=a11*a22-a12*a21
Pp=(b1*a22-a12*b2)/det; Sp=(a11*b2-a21*b1)/det
print('free sums exact fixed point: P=%.4f (allow 30) S=%.4f (allow 58) L=%.4f (allow %.4f), determinant %.5f'%(Pp,Sp,2*Pp+2*f0*(1+2*Pp+Sp),Lf,det))
