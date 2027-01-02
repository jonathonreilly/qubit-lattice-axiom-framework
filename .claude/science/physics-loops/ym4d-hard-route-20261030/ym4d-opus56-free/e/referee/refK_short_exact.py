import os,importlib.util,re,math
from fractions import Fraction as F
here=os.path.dirname(os.path.abspath(__file__))
spec=importlib.util.spec_from_file_location("refK_growth_exact",os.path.join(here,"refK_growth_exact.py"))
m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
R=[('0.0081','0.177',"2,3 2,4 3,5 4,6 5,8 6,10 8,12 11,16 14,21 19,27 26,36 36,48 52,66 79,95 130,146"),
('0.0086','0.041',"2,3 2,4 3,5 4,6 5,8 7,11 10,15 14,21 19,29 27,40 40,57 64,87 99,147"),
('0.024','0.059',"1,2 2,3 2,4 3,5 4,6 5,8 7,11 10,15 14,21 20,30 31,44 52,70 90,126"),
('0.0275','0.044',"2,4 3,5 4,6 5,8 7,11 10,15 14,21 19,29 27,40 41,58 66,89 104,150"),
('0.092','0.073',"1,3 2,3 2,4 3,5 4,6 5,8 7,11 10,15 14,21 20,29 30,42 49,65 84,113"),
('0.165','0.063',"1,4 2,4 3,5 4,6 5,8 7,11 10,15 13,20 18,27 26,38 39,55 63,83 104,137")]
def up3(v):
    e=math.floor(math.log10(v)); q=math.ceil(v/10**(e-2)-1e-9)
    return "%.2fe%d"%(q/100,e)
ok=True
for y,r,s in R:
    out=m.run("short route",m.parse(s),y,r,verbose=False); ok=ok and out[1]
    print("   caps (rounded up):"," ".join("(%d,%d) %s"%(a,b,up3(Y/m.D)) for a,b,Y in out[0]))
print("ALL SHORT ROUTES PROVE THE PRINTED LINES:",ok)
