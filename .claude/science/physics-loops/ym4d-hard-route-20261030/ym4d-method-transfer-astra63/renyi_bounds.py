import math
x=.0204
print('x',x, x**.875,-math.log(x), x**.75)
print('upper',3*(1+x/2)/3.89+4*(1+x)*.054)
for a in [.0331,.03311,.03312,.03313,.03314,.03315,.03316]:
    print(a,a**(8/7),2*(a-a*a),2*(a-a*a+a**3/3-a**4/4))
print('exp',math.exp(3.89),1/x)
for i in [8,10,12,14,16]:
    z=3.89
    s=sum(z**k/math.factorial(k) for k in range(i))
    print(i,s+(z**i/math.factorial(i))/(1-z/(i+1)))
