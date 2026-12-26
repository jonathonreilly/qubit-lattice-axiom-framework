import math
from ward2 import d2
def C(h):
    t=0.0
    for i,j in ((1,2),(1,3),(2,3)):
        t+=(d2(j,j,i,i,h)-d2(j,i,i,j,h)-d2(i,j,j,i,h)+d2(i,i,j,j,h))
    return t
a,b,c=C(4e-3),C(2e-3),C(1e-3)
print("W4 h=4e-3,2e-3,1e-3:",*("%.6f"%x for x in (a,b,c)),"error ratios %.3f %.3f"%((a-72)/(b-72),(b-72)/(c-72)),"Richardson %.7f"%((4*c-b)/3))
