import numpy as np, math
def S(R):
    r=np.arange(-R,R+1); x,y,z=np.meshgrid(r,r,r,indexing='ij')
    q=(x*x+y*y+z*z).astype(float); m=((x%2!=0)|(y%2!=0))
    return (1/q[m]**2).sum()
for R in (30,60,90):
    s=S(R)
    # tail estimate: density 3/4 of int_{outside cube} d^3x/|x|^4 ; cube integral outside = c/R
    print(R,s,4/math.pi**2*s)
s1,s2=S(45),S(90); lim=s2+(s2-s1)   # 1/R extrapolation
print("extrapolated c_m",4/math.pi**2*lim,"T",-math.log(math.expm1(1/800)))
