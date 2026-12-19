import math
def r(b):
 q=b/12
 for i in (4,3,2,1):q=b/(2*(i+1)+b*q)
 return q
u=.8245/6;R=r(.8245)
print(R,u,R*u)
def B(k):return 1 if k==0 else (k+1)*R*u**(k-1)
a=[1]+[ (j+1)*r(.8)*(.8/6)**(j-1)*2*3**(j-1)/math.factorial(j+1) for j in range(1,60)]
def J(k,b):return (b(k-2)if k>=2 else 0)+(b(k)if k>0 else 0)+b(k+2)
def p1(t,k):
 return (a[k]+(1/(1-55*t/3)-1)*J(k,B)/55)/(1-t)/B(k)
def p2(t,k):
 return (a[k]+J(k,lambda x:a[x])*t/3+(math.exp(55*t/3)-1-55*t/3)*J(k,B)/55)*math.exp(t)/B(k)
def p3(t,k):
 return (a[k]+J(k,lambda x:a[x])*t/3+(1/(1-55*t/9)/2)*t**2/9*J(k,lambda x:J(x,B)))/(1-t)/B(k)
for t in (.008,.010,.011,.012,.013):
 print('t',t)
 for k in [1,2,3,4,5,6,8,12]:
  print(k,*(round(v,6) for v in [a[k]/B(k),J(k,B)/B(k),p1(t,k),p2(t,k),p3(t,k)]))
x=.204
z=x**4+(x+x**2+x**3)*1.185
print('per arc',z,z*4*(1+.8245**2/24))
print(math.log(4)+.68+.25+24*math.log(9/5)-12*math.log(1-.0064))
