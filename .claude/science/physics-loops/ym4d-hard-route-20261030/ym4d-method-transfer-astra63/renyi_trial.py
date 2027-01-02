import math
from pilot_flow import g
w=lambda x: 1/(1+math.exp(x))
def theta(z,f):return 3*g(z*f)/(z*f*w(z*f))+4*w(z)/w(z*f)
for z in [6.80468,6.804687,6.804688,6.804689,6.80469,6.804691,6.804692,6.805,6.81]:
    f=.5678
    print('z',z,2*g(z/2)-g(z),theta(z,f)-1,theta(z,.5)-1)
for t in [6.80469,6.80469*.5678,6.80469/2]:
    print(t,math.exp(-t))
