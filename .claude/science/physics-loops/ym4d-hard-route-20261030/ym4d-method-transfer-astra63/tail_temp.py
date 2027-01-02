from taxis_guide import A,poly
from math import exp,sqrt
q=.04261;u=.2064
def ev(k,v):
    h=k-v
    C=1.307
    y=C*q
    f=1.00011**(27-v)*1.00171**v*1.008**h
    wc=4.01*(27*y**3+81*y**4+324*y**5+1148*y**6+5508*y**7+26366*y**8+108405*y**9+81*5**8*y**10/10/(1-5*y))
    b=6*v-2*k
    z=(y-2*y**2)*(A[v]-k)+b*(2.5*y**2)/(1-5*y)
    te=wc+C*z
    return (4/3)**h*(f*exp(te))**2,te,wc
val=0
for k in range(12,32,2):
    (w,e,t),v=max((ev(k,v),v) for v in range(1,min(k,27)+1) if A[v]>=k)
    v1=w*poly[k]*q**k;val+=v1
    print('temp',k,'W',round(w,3),'v',v,'e',round(e,3),'tau',round(t,6),'sum',v1,'total',val)
def zc(x):
    p=lambda i:1-i*x+5*x*x
    return 1/((1-x*x)**108*p(6)**2*p(3)**12*p(0)**24*p(-3)**16)
y=1.307*q
H=1.307*(y-2*y*y+5*y*y/(1-5*y))
print('H',H)
for x in [.15,.16,.17,.18]:
 print('tail bound',x,zc(x),[(n,3000*(1.14*q/x)**n*zc(x)) for n in [20,22,24,26]])
print('sum budget',(((1.0228*sqrt(.0085)-.00069)**2-(.003317+.000219+.000312+.000892))/7.9)**2-144*10**(-9))
