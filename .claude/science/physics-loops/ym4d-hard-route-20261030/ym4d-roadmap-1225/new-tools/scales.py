# exploratory rounding only
import math
a,q=.0802,.00701
for k in range(1,4):
 def ceil(v):return math.ceil(v*1e5)/1e5
 Q=q/(1-q)
 d=ceil(Q+Q**2/2)
 a=ceil((1+a)**2/(1-q)-1)
 m=2**k
 b=d+(a-d)/m
 A=b*b+(1.5**k-1)*((a-d)/m)**2
 y=ceil((1-b-math.sqrt((1-b)**2-2*A))/2)
 q=2*y
 print('a',a,'d',d,'b',b,'A',A,'y',y,'q',q,'q/',q/(1-q))
