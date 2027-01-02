# Guide: explicit size of "eventually" in (7W). l = log beta, m = largest power of 2 <= (1+l)^2.
import math
cH=8/(3*math.pi**3); LcH=abs(math.log(cH))
def loss(l,m,K,B,lostc):
    eta=4*m*math.exp(-0.4*l)
    if eta>1/32: return None
    pbad=math.pi**2*m**4*(48+4*LcH+6*l+2*B)*math.exp(-l/5)/2
    if pbad>0.5 or 48*m**8*math.exp(-l/5)>0.5: return None
    eb=12000*64*m**3*math.exp(-l/5)+8*eta**2+400*K*16*m**2*math.exp(-0.3*l)
    E=2*eb+2*math.log(2)/m**4+(96/m)*math.log(1+1536*m**6)+(4/m)*(12+1.5*l+LcH)
    t=math.sqrt(2*E/(17*K*K)); assert t<=1
    return 2*lostc*B/m+K*math.sqrt(1224/m)+K*math.sqrt(34*E), E
M1=3/math.sqrt(7)/(4-1/7)**2.5; s=225/1387; M2=3*math.sqrt(s)/(4-s)**2.5
thr=6.28/3300
print('M(1/sqrt7)=%.5f  M(improved)=%.5f  thr=%.5f'%(M1,M2,thr))
for lab,K,B,lc in [('2273 constants K=3,B=1,16m^3',3,1,16),('sharp K=1.02,B=1/e,4m^3',1.02,math.exp(-1),4)]:
  for marg,mlab in [(M1-thr,'kappa>=1/sqrt7'),(M2-thr,'kappa^2>=225/1387')]:
    l=50.0
    while True:
        m=2**int(math.floor(2*math.log2(1+l)))
        r=loss(l,m,K,B,lc)
        if r and r[0]<marg: break
        l*=1.05
    print(lab,mlab,'first l=log beta ~ %.3g, m=2^%d, loss=%.4f margin=%.4f E=%.2e'%(l,int(math.log2(m)),r[0],marg,r[1]))
