import math
from pilot_flow import g
w=lambda x: 1/(1+math.exp(x))
def theta(z,f):return 3*g(z*f)/(z*f*w(z*f))+4*w(z)/w(z*f)
def limit(f):
    z,h=0.,40.
    for _ in range(56):
        x=(h+z)/2.
        if theta(x,f)>1:z=x
        else:h=x
    return z,2*g(z/2)-g(z)
for f in [0.5,.51,.55,.56,.57,.57142857143,.58,.60,.61,.62,.63,.64,.65,.66,.67,.68,.7]:
    z,a=limit(f)
    print('f',f,z,a,theta(6.8,f))
print('best',max((limit(i*.0001)[1],i) for i in range(5000,8000)))
