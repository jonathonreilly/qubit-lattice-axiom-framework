# Check of the challenger's flow program against the known one-loop spectrum of two-gluon operators.
# With z = b01 b23 / bmix^2 = 1 + d, the O(4)-breaking part must fall like beta^(7/11) (gamma = +7/3 against -11/3 for tr F^2),
# and must not feed into the average at first order:  a' - b' = (9/11) b1,  a' + 2 b' = 0, i.e. a' = (6/11) b1, b' = -(3/11) b1.
import importlib.util,numpy as np
spec=importlib.util.spec_from_file_location("af","work/agents/challenge-c/anisoflow.py"); af=importlib.util.module_from_spec(spec); spec.loader.exec_module(af)
b1=11/(3*np.pi**2)
def ab(z,**k):
    A=np.sqrt(z); return -af.rate(af.bmat(A,A,1.),(0,1),**k).real, -af.rate(af.bmat(A,A,1.),(0,2),**k).real
print("isotropic",ab(1.0),"expected",b1)
e=0.02
p=ab(1+e);m=ab(1-e)
print("a' %.5f  expected %.5f     b' %.5f  expected %.5f"%((p[0]-m[0])/(2*e),6*b1/11,(p[1]-m[1])/(2*e),-3*b1/11))
