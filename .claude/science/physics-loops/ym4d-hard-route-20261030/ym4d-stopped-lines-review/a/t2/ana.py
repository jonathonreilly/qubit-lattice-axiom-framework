import re,math,sys
def load(fn):
    d={}
    try: L=open(fn).read().split('\n')
    except Exception: return d
    for l in L:
        m=re.match(r'N=(\d+) mode=(\d+) beta=([\d.]+) s=([\d.]+) beff=([\d.]+) mean=([-\d.]+) err=([\d.]+)',l)
        if m:
            N,mode=int(m[1]),int(m[2]); d[(N,mode,float(m[3]),float(m[4]))]=(float(m[6]),float(m[7]))
    return d
def trap(xs,ys,es):
    v=0;e2=0;w=[0]*len(xs)
    for i in range(len(xs)-1):
        h=xs[i+1]-xs[i]; w[i]+=h/2; w[i+1]+=h/2
    return sum(a*b for a,b in zip(w,ys)), math.sqrt(sum((a*b)**2 for a,b in zip(w,es)))
def simp(xs,ys,es):
    n=len(xs)-1; h=(xs[-1]-xs[0])/n
    w=[h/3*(1 if i in(0,n) else (4 if i%2 else 2)) for i in range(n+1)]
    return sum(a*b for a,b in zip(w,ys)), math.sqrt(sum((a*b)**2 for a,b in zip(w,es)))
v=load('val.log')
bs=sorted({k[2] for k in v if k[1]==0})
ys=[v[(4,0,b,1.0)][0]-v[(8,0,b,1.0)][0] for b in bs]; es=[math.hypot(v[(4,0,b,1.0)][1],v[(8,0,b,1.0)][1]) for b in bs]
t,e=trap(bs,ys,es); print('VAL Wilson side4 b=2.5: %.2f(%.2f)  note 52.15(2.29)'%(96*256*t,96*256*e))
ss=sorted({k[3] for k in v if k[1]==2})
ys=[v[(2,2,2.5,s)][0]-v[(4,2,2.5,s)][0] for s in ss]; es=[math.hypot(v[(2,2,2.5,s)][1],v[(4,2,2.5,s)][1]) for s in ss]
if len(ss)==9:
    t,e=simp(ss,ys,es); print('VAL map side2 b=2.5: %.2f(%.2f)  note 72.36(0.68)'%(96*16*t,96*16*e))
    t,e=simp(ss[::2],ys[::2],es[::2]); print('   coarse Simpson (5 nodes): %.2f'%(96*16*t))
w=load('w6.log'); m=load('m2.log')
bs=sorted({k[2] for k in w if (6,0,k[2],1.0) in w and (12,0,k[2],1.0) in w})
c=96*6**4; left={}
ys=[];es=[]
for i,b in enumerate(bs):
    a,ea=w[(6,0,b,1.0)]; q,eq=w[(12,0,b,1.0)]
    ys.append(a-q); es.append(math.hypot(ea,eq))
    if i: left[b]=tuple(c*x for x in trap(bs[:i+1],ys,es))
    print('W b=%.2f dP=%.6f(%.6f) left=%s'%(b,ys[-1],es[-1],('%.2f(%.2f)'%left[b]) if i else '0'))
for b in sorted({k[2] for k in m}):
    ss=sorted({k[3] for k in m if k[2]==b and (2,3,b,k[3]) in m and (4,3,b,k[3]) in m})
    if len(ss)<9: continue
    ys=[m[(2,3,b,s)][0]-m[(4,3,b,s)][0] for s in ss]; es=[math.hypot(m[(2,3,b,s)][1],m[(4,3,b,s)][1]) for s in ss]
    t,e=simp(ss,ys,es); t2,_=simp(ss[::2],ys[::2],es[::2])
    r=(96*16*t,96*16*e)
    l=left.get(b)
    print('M b=%.2f right=%.2f(%.2f) [5 nodes %.2f]  left=%s  left-right in s.e.=%s'%(b,r[0],r[1],96*16*t2,l and '%.2f(%.2f)'%l, l and '%.1f'%((l[0]-r[0])/math.hypot(l[1],r[1]))))
