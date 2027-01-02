import math
exec(open('product.py').read().split("def eps(th,n)")[0].split("random.seed(12345)")[1])
def eps(th,n): return max(th.d_(i,tuple(n[j] if j==i else 2*n[j] for j in range(th.d))) for i in range(th.d))
for b in (3.0,10.0):
    th=Th(4,b,0,True); r=th.a.r[0]
    for m in (2,3,4,6,8,10,14):
        e=eps(th,(m,m,1,1)); 
        if e<1e-2: print("SU2 beta=%g m=%2d eps/(8 r^(2m^2))=%.6f sigma_bound=%.6f exact -log r=%.6f ; ratio %.4f ; eps(2n)/eps^2=%.3g"%(b,m,e/(8*r**(2*m*m)),math.log(1/(50*e))/(2*m*m),-math.log(r),math.log(1/(50*e))/(2*m*m)/(-math.log(r)),eps(th,(2*m,2*m,2,2))/e**2))
for b in (50,200,1000):
    # I_2/I_1 by ratio of asymptotics (continued fraction)
    x=b; f=0.0
    for n in range(4000,1,-1): f=1/(2*n/x+f)
    print("beta=%g  -log(I2/I1)*2beta/3 = %.5f"%(b,-math.log(f)*2*b/3))
