"""Guide only. Checker's own separating examples in the positive spin-two class (4) (atoms at masses m_j with weights c_j).
kappa(z)~8/z^6 at small z, so an atom contributes ~ c m^2 t^-6 before 1/m and decays after.
E1: x_j=log(1/m_j), x_{j+1}=1.5 x_j, takeover at T_j=L_j/m_j with L_j=4 x_j... weights fixed by c_{j+1} m_{j+1}^2 T_j^4 = 1.
E2: ruler heights L_j, takeover at T_j=L_j/m_j, m_{j+1}=2^-6/T_j, next atom weight chosen to equal the old one at T_j.
"""
from spectral import *
def Y(sp,i): return 10*(i/M)*LOG2+sp.f(i)
def J(m): return round(M*math.log2(m))
print("E1")
x=20.0; j=J(math.exp(-x)); lw=0.0
# weight variable: lw = log(c m^8) as in spectral.atom; contribution at small z: log(8)+lw-6log(z)
pts=[]; js=[]; xj=x
Tprev=None
logc_m2=0.0   # log(c m^2) such that c m^2 t^4 -> Y ~ 8*c*m^2 t^4
i0=None
for n in range(7):
    m=2.0**(J(math.exp(-xj))/M) if xj<700 else None
    jj=round(-M*xj/LOG2)
    lm=jj/M*LOG2                       # log m
    if n==0: lcm2=0.0                 # c m^2 =1
    else: lcm2=-4*lT                   # Y~8 at takeover time
    pts.append((jj,lcm2+6*lm)); js.append(jj)
    # peak height log Y ~ log(c/m^2)=lcm2-4lm ; choose L = that height
    L=lcm2-4*lm
    lT=math.log(max(L,2.0))-lm
    print("  atom",n,"log m=%.1f"%lm,"log c=%.1f"%(lcm2-2*lm),"peak log Y~%.1f"%(lcm2-4*lm),"log T=%.1f"%lT)
    xj*=1.5
sp=Spec("E1",pts,0.0)
lo=-js[0]; hi=-js[-1]
Ys=[(i,Y(sp,i)) for i in range(lo,hi)]
seg=[]
for a,b in zip(js[:-1],js[1:]):
    r=[(i,y) for i,y in Ys if -a<=i<=-b]
    ds=[sp.f(i)-sp.f(i+M) for i,_ in r]
    seg.append((min(y for _,y in r),max(ds)))
print("  per gap: min log Y, max d:",[("%.2f"%a,"%.1f"%b) for a,b in seg])
print("E2")
def ruler(n):
    k=0
    while n%2==0: n//=2; k+=1
    return k
theta=2.0**-6
jj=0; lw=0.0; pts=[]; hs=[]
NA=130
for n in range(1,NA+1):
    pts.append((jj,lw)); L=14.0*(1+ruler(n)); hs.append(L)
    iT=round(-jj+M*math.log2(L))        # takeover time index
    val=lw+lk(iT+jj)                     # old contribution at T
    j2=-iT-6*M                           # m_next = 2^-6/T
    lw=val-lk(iT+j2); jj=j2
sp=Spec("E2",pts,0.0)
i_end=-pts[-1][0]
dstar=10*LOG2
rows=[(i,sp.f(i)-sp.f(i+M)) for i in range(0,i_end-8*M)]
D=dict(rows)
wait=0; pk=[]
for i,d in rows:
    if i>i_end-60*M: break
    if dstar+1<=d<=dstar+3:
        n=1
        while D.get(i+n*M,0)<dstar+4: n+=1
        wait=max(wait,n)
print("  worst waiting time (doublings) from [d*+1,d*+3] to >=d*+4:",wait," number of doublings covered:",i_end/M)
for lvl in (16,32,48):
    last=None; gap=0
    for i,d in rows:
        if d>=lvl:
            if last is not None: gap=max(gap,(i-last)/M)
            last=i
    print("  level",lvl,"largest gap between readings above it: %.1f doublings"%gap)
print("  log Y start %.1f, end %.1f"%(Y(sp,0),Y(sp,i_end-8*M)), " min over second half %.1f"%min(Y(sp,i) for i in range(i_end//2,i_end-8*M)))
print("  first dyadic entry d>d*:",next((i/M,round(d,2)) for i,d in rows if d>dstar))
