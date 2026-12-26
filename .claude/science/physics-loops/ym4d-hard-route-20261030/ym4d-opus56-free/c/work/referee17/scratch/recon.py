# reconstruction of the constants of C.3, C.4, (Ce) by the recursions 1.2(c),1.3,C.1(c),C.1(d),C.2 ; number of free transverse directions tr=0 (reduced d=3), 1 (d=3, reduced d=4), 2 (d=4)
from math import exp
ser=0.064
def run(tr):
    hs=[1,2.006,4.04,8.2]; c=[None,0.6,2.42,10]
    # C.3(a): directions other than 0: 1+tr of them
    xk1=0.02; xk=0.6*(hs[tr]*0.02)**2; r={}
    x=xk; xs=max(xk, c[1+tr]*xk**2)
    r['x_{k-1}']=xk1; r['x_m']=xs
    if tr:
        ym1=0.02; ym=c[tr]*0.02**2; y1=c[tr]*ym**2
        r['y_{m-1}'],r['y_m'],r['y_{p>m}']=ym1,ym,y1
        # C.3(c): v_{p+1}<= 2^tr v_p + inc q_p
        inc = (2*0.6*0.02**2+0.001) if tr==2 else 0.6*0.02**2   # tr=1: d_2(k,m+1;p) <=0.6 y_{p-1}^2
        g1=0.004+ser*inc; g2=0.02+ser*inc; r['C.3c m>=k'],r['C.3c m=k-1']=g1,g2
    else: ym=y1=0; g1,g2=0.004,0.02
    F=4 if tr else 1
    # C.4 base [1,1;p], p=1..3 : o<=S_0<=0.54 d_0
    base=max(0.54*0.6*(hs[tr+1]*0.02)**2 if tr else 0.54*0.6*0.02**2, 0.54*0.0041*F) 
    r['C.4 base']=base
    # (i): o <= (0.01)^2 exp(d1), d1<= 0.0201*4^{k} q_{m-1}, 4^{k-1}q_{k-1}<=1
    d1=0.0201*F if tr else 0.02
    oi=1e-4*exp(max(d1,0.0041)); r['C.4 (i)']=oi
    gi=2.2*oi
    fac=3**tr; ycoef={0:0,1:1,2:5.006}[tr]
    r['C.4 (ii)']=fac*gi+ycoef*max(0.001,3e-6)
    r['Ce k=1']=0.54*0.0041*(16 if tr else 1); r['Ce k>=2']=fac*(fac*gi+ycoef*3e-6)+ycoef*3e-6
    # Theorem 6(b) twist
    return r
lim={'x_{k-1}':0.02,'x_m':0.004,'y_{m-1}':0.02,'y_m':0.001,'y_{p>m}':3e-6,'C.3c m>=k':0.0041,'C.3c m=k-1':0.0201,'C.4 base':0.01,'C.4 (i)':0.01,'C.4 (ii)':0.01,'Ce k=1':0.036,'Ce k>=2':0.036}
for tr,name in ((2,'d=4'),(1,'d=3 or reduced d=4'),(0,'reduced d=3 (two directions)')):
    print(name)
    for k,v in run(tr).items(): print("   %-12s %.6g <= %.6g  %s"%(k,v,lim[k],"ok" if v<=lim[k]*(1+1e-12) else "FAIL"))
print("max 4^k q_k:",max(4**k*2.0**(-2**k) for k in range(0,9)))
