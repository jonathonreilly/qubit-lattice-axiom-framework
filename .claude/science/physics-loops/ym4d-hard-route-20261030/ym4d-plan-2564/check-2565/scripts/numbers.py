# Arithmetic for the tables of check.md (guide only; exact comparisons are in Check2565.lean).
import math
print('m | T=1/(1-cos) | K< (2+5K) | K< (12) | K< (N1, unchecked) | D_m < 1/(m(1-cos)) | massless centre pin | neck K >= (T-1)/3')
for m in range(3,13):
    c=1-math.cos(math.pi/(m+1)); T=1/c
    k5=(T-2)/5
    # K+(1+sqrt(2K))^2 = T  -> with x=sqrt K: 3x^2+2 sqrt2 x+1-T=0
    x=(-2*math.sqrt(2)+math.sqrt(8-12*(1-T)))/6; k12=x*x
    n1=T*(T-1)/(3*T-1)
    i=(m+1)//2
    print('%2d | %8.4f | %7.4f | %7.4f | %7.4f | %7.4f | %6.3f | %7.4f'%(m,T,k5,k12,n1,1/(m*c),2*i*(m+1-i)/(m+1),(T-1)/3))
kap=11/(3*math.pi**2)
print('kappa %.5f  1/kappa %.5f  12pi^2/11 %.4f  2pi^2 %.4f  (6+8/3)/kappa %.4f  power of J in beta: exp(-%.4f beta)'%(kap,1/kap,12*math.pi**2/11,2*math.pi**2,(6+8/3)/kap,(4/3)/kap))
print('coefficient (2/3)(3/8) = %.4f'%(2/3*3/8))
# McGlynn-Mawhinney 1406.4551 Table 3, periodic lattices: a [fm], tau_tunn [MDU], D/a^2 [1/MDU]
data=[(0.2000,20,1,0.090,0.012),(0.1600,56,3,0.1018,0.0073),(0.1326,185,20,0.1085,0.0097),(0.1143,561,59,0.1080,0.0056),(0.1000,2350,389,0.1155,0.0029)]
print('a[fm]  r^2/(D tau) at r = 1 fm   relative error')
pts=[]
for a,t,dt,d,dd in data:
    q=1/(d*a*a*t); e=math.hypot(dt/t,dd/d); pts.append((math.log(a),math.log(q),1/e**2)); print('%.4f  %.3f  %.0f%%'%(a,q,100*e))
W=sum(p[2] for p in pts); mx=sum(p[0]*p[2] for p in pts)/W; my=sum(p[1]*p[2] for p in pts)/W
print('weighted log-log slope %.2f (semiclassical b-6 = 5 for SU(3), 4/3 for SU(2))'%(sum(p[2]*(p[0]-mx)*(p[1]-my) for p in pts)/sum(p[2]*(p[0]-mx)**2 for p in pts)))
sl=sum(p[2]*(p[0]-mx)*(p[1]-my) for p in pts)/sum(p[2]*(p[0]-mx)**2 for p in pts)
chi=sum(p[2]*(p[1]-my-sl*(p[0]-mx))**2 for p in pts)
print('chi^2 of the pure power fit %.1f for %d degrees of freedom'%(chi,len(pts)-2))
print('local slopes '+' '.join('%.1f'%((pts[i][1]-pts[i+1][1])/(pts[i][0]-pts[i+1][0])) for i in range(len(pts)-1)))
