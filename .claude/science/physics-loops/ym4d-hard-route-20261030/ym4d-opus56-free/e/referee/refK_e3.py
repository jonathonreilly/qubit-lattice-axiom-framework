"""Referee K: (E3) with 1/18 by the method of 4.4 on finer grids; exact check."""
import os, importlib.util, math
from fractions import Fraction as F
here=os.path.dirname(os.path.abspath(__file__))
spec=importlib.util.spec_from_file_location("refK_growth_exact",os.path.join(here,"refK_growth_exact.py"))
m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
s=0.0286
print("loss at s=0.0286: %.7f, 1/18=%.7f"%(2*math.log1p(s)-math.log1p(s*s),1/18))
S=F(286,10000)
# exact: (1+s)^2/(1+s^2) > e^{1/18}
print("exact (1+s)^2 > e^{1/18}(1+s^2):",(1+S)**2>m.exp_upper(F(1,18))*(1+S*S))
r3=m.parse("3,6 4,6 5,8 6,10 8,13 11,17 14,22 18,28 23,36 29,45 37,56 46,69 56,83 68,99 82,116 97,135 114,156 132,177 162,200")
r4=m.parse("4,8 5,8 6,10 8,13 11,17 14,22 18,28 23,36 30,46 38,58 47,72 59,88 73,107 89,128 107,151 127,176 148,202 183,230")
m.run("start (3,6)",r3,'0.0286','0.067',verbose=False)
m.run("start (4,8)",r4,'0.0286','0.053',verbose=False)
for s in (0.0275,0.024):
    print("s=%.4f corresponds to the (E3) loss %.5f = 1/%.2f"%(s,2*math.log1p(s)-math.log1p(s*s),1/(2*math.log1p(s)-math.log1p(s*s))))
print("s from (E3) with 0.064: solve"); 
lo,hi=0,1
for _ in range(100):
    c=(lo+hi)/2
    if 2*math.log1p(c)-math.log1p(c*c)<0.064: lo=c
    else: hi=c
print("   s = %.5f"%lo)
