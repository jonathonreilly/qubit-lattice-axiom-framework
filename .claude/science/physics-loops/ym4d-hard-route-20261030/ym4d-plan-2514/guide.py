"""Diagnostic only. Midpoint rule in u=log t. No Wilson bound."""
from math import exp, fsum
def matrix(d, x):
    # unit trace projector and complementary STF projector on 3 diagonals
    return [[d/9 + x/2*(int(i==j)-1/3) for i in range(3)] for j in range(3)]
def sample(end, name):
    m=4096
    vals=[]
    for j in range(m):
        t=exp(end*(j+0.5)/m)
        d,x={'radiation':(0,1),'scalar':(1,0),'massive':(0,exp(-t)),'mixed':(1,2)}[name]
        a=matrix(d/t**5, x/t**5)
        z=t**5*fsum(map(fsum,a))
        k=t**5*a[0][1]
        vals.append((z,k,k+z,x,abs(x-((2/3)*z-6*k))))
    return [fsum(col)/m for col in zip(*vals)]
prev=float('inf')
print('logT profile D K K+D X abs_err_mean')
for end in (4,8,16):
    for name in ('radiation','scalar','massive','mixed'):
        z,k,b,x,e=sample(end,name)
        print(end, name, *('%.9g'%v for v in (z,k,b,x,e)))
        assert e<1e-9
        if name=='radiation': assert abs(z)<1e-9 and k<0
        if name=='scalar': assert abs(z-1)<1e-9 and k>0
        if name=='massive':
            assert 0<abs(k)<prev
            prev=abs(k)
        if name=='mixed': assert k<0<b
print('guide criteria satisfied')
