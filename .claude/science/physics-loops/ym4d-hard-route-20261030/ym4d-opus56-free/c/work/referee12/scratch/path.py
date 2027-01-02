# replay of C.3/C.4 along the text's own route; everything stored as (value/q-power) to avoid cancellation
import math
def E(z): return math.exp(max(-700.0,z))
viol=[];chk=0
def need(c,msg):
    global chk; chk+=1
    if not c: viol.append(msg)
for q in (0.5,0.49,0.35,0.2,0.05,1e-3,1e-6):
    lq=math.log(q); Q=lambda p: 2.0**p*lq      # log q_p
    for d in (3,4):
        for k in range(1,41):
            # (a) lx = log(x_m/q_m)
            f=d-1; cf={2:2.42,3:10.0}[f]
            lx={k-1:math.log(0.02)}
            for m in range(k-1,90):
                need(lx[m]+Q(m)<=math.log(0.01)+1e-12,('x hyp',q,d,k,m)); lx[m+1]=math.log(cf)+2*lx[m]
            for m in range(k,90): need(lx[m]<=math.log(0.004)+1e-12,('C3a',q,d,k,m))
            ly={}
            for m in range(k,60):
                f2=d-2; c2={1:0.6,2:2.42}[f2]; y={m-1:lx[m-1]}
                for p in range(m-1,m+45):
                    need(y[p]+Q(p)<=math.log(0.01)+1e-12,('y hyp',q,d,k,m,p)); y[p+1]=math.log(c2)+2*y[p]
                for p in range(m,m+45): need(y[p]<=math.log(0.001)+1e-12,('C3b',q,d,k,m,p))
                ly[m]=y
            for m in range(max(1,k-1),45):
                y=ly[m+1]; w=E(lx[m])      # w = v_p/(4^(p-m-1) q_m)
                for p in range(m+1,m+44):
                    need(w<=(0.0041 if m>=k else 0.0201)*(1+1e-12),('C3c',q,d,k,m,p))
                    j=p-m-1; r=lambda s: E(s-Q(m)-j*math.log(4))
                    if d==4: w=w+ (2*0.6*r(2*(y[p-1]+Q(p-1)))+r(y[p]+Q(p)))/4
                    else: w=w/2+r(y[p]+Q(p))/4
            # C.4 step for m>=k, k+m>=3 (uses the claim for (k,m-1)); start (1,1)
            for m in range(k,41):
                t=2.0**(k+m-1)*lq
                if k==1 and m==1: need(math.log(0.54*0.0041*4)<=math.log(0.01),'start'); continue
                mp=m-1;p=k+m
                need(mp>=max(1,k-1) and p>=mp+1 and p-mp-1==k and mp>=1,('idx',k,m))
                d1=(0.0041 if mp>=k else 0.0201)*E(k*math.log(4)+Q(mp)); need(d1<=0.1,('d1',q,k,m,d1))
                lo=2*math.log(0.01)+d1; need(lo<=math.log(1.2e-4),('o',k,m))
                g=2.2*E(lo); need(E(lo+t)<=0.08,('o<=.08',k,m)); need(p-1>=m,('p-1>=m',k,m))
                yy=E(ly[m][p-1]) if p-1 in ly.get(m,{}) else 0.0
                tot=9*g+5.006*max(yy,0.001) if d==4 else 3*g+max(yy,0.001)
                need(tot<=0.01,('C4',q,d,k,m,tot))
print('checks',chk,'violations',len(viol),viol[:3])
