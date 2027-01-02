import math
def cost(z,x):
    p=math.exp(-x)
    q=math.exp(-z)
    return 3*(math.log1p(p)+x*(q/(1+q)))/(x*(p/(1+p)-q/(1+q)))
def root(r):
   lo=0;hi=250
   for _ in range(58):
      z=(lo+hi)/2
      if cost(z,z/r)>1:lo=z
      else:hi=z
   z=hi
   x=z/r
   q=math.exp(-z);p=math.exp(-x)
   D=math.log1p(p)-math.log1p(q)/r
   return z,x,p,math.expm1(D), D
for r in (1.0625,1.125,1.25,1.3333,1.4,1.5,1.6,1.75,2,2.5,3,4,5,8):
    print(r,root(r))
print('min z',min((root(i/1000),i) for i in range(1050,3000)))
