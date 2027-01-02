import numpy as np, math
d={2:1.139994326,3:0.904246534,4:0.751314461,5:0.679986084,6:0.647370146,8:0.625622308,10:0.621772270,12:0.622708577}
c=17/(3*math.pi**4); print('expected slope 17/(3 pi^4) =',c)
def fit(ss,cols):
    M=np.array([[f(s) for f in cols] for s in ss]); y=np.array([d[s] for s in ss]); r,res,_,_=np.linalg.lstsq(M,y,rcond=None); return r,abs(M@r-y).max()
one=lambda s:1.; lg=math.log; i1=lambda s:1/s; i2=lambda s:1/s**2; i3=lambda s:1/s**3; l1=lambda s:math.log(s)/s; l2=lambda s:math.log(s)/s**2
for name,cols in (('log,1,1/s2',(lg,one,i2)),('log,1,1/s,1/s2',(lg,one,i1,i2)),('log,1,1/s,log/s',(lg,one,i1,l1)),('log,1,1/s2,log/s2',(lg,one,i2,l2)),('log,1,1/s2,1/s3',(lg,one,i2,i3))):
    for ss in ((8,10,12),(6,8,10,12),(5,6,8,10,12),(4,5,6,8,10,12)):
        if len(ss)<len(cols): continue
        r,e=fit(ss,cols); print('%-20s'%name,ss,' '.join('%.4f'%v for v in r),' max resid %.1e'%e)
print('subtracted: -F2 - c log s:',{s:round(v-c*math.log(s),5) for s,v in d.items()})
