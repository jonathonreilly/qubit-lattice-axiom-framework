# Prop. B.3 (ii)-(iv): Whitney family.  k_e = h_e - (1/s) sum_q [phi+ phi+ - phi- phi-]  (only squares with side >=8)
# checks: |k_e| <= C s^-1 min(1,d_e^-2), sum k_e^2 <= C/s, sum |k_e| d_e <= C(1+log s), k_e=0 on edges touching the boundary,
# sum_q a_q^2 (1+log j_q) <= C lambda, #squares of side j <= C s/j
import math, sys, time
def bump(t):
    if t<=0: return 0.0
    if t>=1: return 1.0
    a=math.exp(-1/t); b=math.exp(-1/(1-t)); return a/(a+b)
def eta(t): return .5*bump((t-.2)/.2) if t<=.5 else 1-.5*bump(((1-t)-.2)/.2)
def deta(t,h=1e-5): return (eta(t+h)-eta(t-h))/(2*h)
# profile f = theta_beta with beta=(0,1,1,-1): f = sum beta_X eta eta
be={(0,0):0.0,(1,0):1.0,(0,1):1.0,(1,1):-1.0}
def f(z): 
    a,b=eta(z[0]),eta(z[1]); return be[0,0]*(1-a)*(1-b)+be[1,0]*a*(1-b)+be[0,1]*(1-a)*b+be[1,1]*a*b
def df(m,z):
    a,b=eta(z[0]),eta(z[1])
    if m==0: return deta(z[0])*((be[1,0]-be[0,0])*(1-b)+(be[1,1]-be[0,1])*b)
    return deta(z[1])*((be[0,1]-be[0,0])*(1-a)+(be[1,1]-be[1,0])*a)
def whitney(s):
    out=[]
    def dist(x,y,j): return min(x,y,s-x-j,s-y-j)
    def rec(x,y,j):
        if dist(x,y,j)>=math.sqrt(2)*j: out.append((x,y,j)); return
        if j<=1: return             # smaller squares are never used
        h=j//2
        for a in (0,1):
            for b in (0,1): rec(x+a*h,y+b*h,h)
    rec(0,0,s); return out
def prof(t,c,j,inner,outer):   # 1 for |t-c|<=inner*j/2, 0 for >= outer*j/2
    u=abs(t-c)/(j/2); return 1-bump((u-inner)/(outer-inner))
for s in (32,64,128,256,512):
    t0=time.time()
    sq=whitney(s); lam=math.log(s)
    num={}
    for q in sq: num[q[2]]=num.get(q[2],0)+1
    # partition of unity from all squares (including the unused ones with side <8; near the boundary a strip is missing, irrelevant for used ones)
    den={}; vals={}
    for q in sq:
        x0,y0,j=q; cx,cy=x0+j/2,y0+j/2; R=int(j*9/16)+1
        loc={}
        for x in range(max(1,int(cx-R)),min(s-1,int(cx+R)+1)+1):
            px=prof(x,cx,j,1,9/8)
            if px==0: continue
            for y in range(max(1,int(cy-R)),min(s-1,int(cy+R)+1)+1):
                p=px*prof(y,cy,j,1,9/8)
                if p>0: loc[x,y]=p; den[x,y]=den.get((x,y),0)+p
        vals[q]=loc
    acc=[{},{}]
    for q in sq:
        x0,y0,j=q
        if j<8: continue
        cx,cy=x0+j/2,y0+j/2; R=int(j*5/8)+1; loc=vals[q]
        ph={}
        for x in range(int(cx-R)-1,int(cx+R)+2):
            for y in range(int(cy-R)-1,int(cy+R)+2):
                c=prof(x,cx,j,9/8,5/4)*prof(y,cy,j,9/8,5/4)
                if c>0:
                    th=loc.get((x,y),0)
                    if th: th/=den[x,y]
                    z=(x/s,y/s)
                    ph[x,y]=tuple(( .5*(c+th*df(m,z)), .5*(c-th*df(m,z)) ) for m in (0,1))
        for (x,y),v in ph.items():
            for m,(xx,yy) in ((0,(x+1,y)),(1,(x,y+1))):
                w=ph.get((xx,yy))
                if w: acc[m][x,y]=acc[m].get((x,y),0)+(v[m][0]*w[m][0]-v[m][1]*w[m][1])/s
    C1=0;S2=0;S3=0;edge0=0;hn=0
    fv={}
    for m in (0,1):
        for x in range(s):
            for y in range(s):
                if m==0:
                    if y==0: continue
                    e=(x+1,y); zc=(x+.5,y); touch=(x==0 or x+1==s)
                else:
                    if x==0: continue
                    e=(x,y+1); zc=(x,y+.5); touch=(y==0 or y+1==s)
                a=fv.get((x,y)); 
                if a is None: a=fv[x,y]=f((x/s,y/s))
                b=fv.get(e)
                if b is None: b=fv[e]=f((e[0]/s,e[1]/s))
                h=b-a; k=h-acc[m].get((x,y),0.0); hn+=h*h
                d=min(zc[0],zc[1],s-zc[0],s-zc[1])
                if touch: edge0=max(edge0,abs(k))
                C1=max(C1,abs(k)*s*max(1,d*d)); S2+=k*k; S3+=abs(k)*d
    aq=0
    for (x,y,j) in sq:
        if j<8: continue
        lq=j*sum(sum(max(abs(p1),abs(p2))**-3*math.sin(2*math.pi*p1/(16*j)) for p2 in range(-j,j+1)) for p1 in range(1,j+1)) if (j,) not in num else num[(j,)]
        num[(j,)]=lq
        aq+=(lam*j/(lq*s))**2*(1+math.log(j))
    print('s=%4d |h|^2=%.2f  sup|k|s max(1,d^2)=%7.1f (max d^2=%d)  s*sum k^2=%7.2f  sum|k|d/(1+log s)=%6.2f  max|k| on boundary edges=%.1e  sum_q a_q^2(1+log j)/lambda=%.2f  #sq*j/s: %s  (%.0fs)'%(s,hn,C1,s*s/4,s*S2,S3/(1+lam),edge0,aq/lam,{j:n*j/s for j,n in sorted((k,v) for k,v in num.items() if isinstance(k,int))},time.time()-t0))
