"""Referee K: the author's six routes (text of work/scripts/growth_certificate.py) checked by my exact integer checker,
and the 20 printed caps of the route table compared with exact upper caps."""
import re, os, sys, importlib.util
here=os.path.dirname(os.path.abspath(__file__))
spec=importlib.util.spec_from_file_location("refK_growth_exact",os.path.join(here,"refK_growth_exact.py"))
m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
txt=open(os.path.join(here,"..","scripts","growth_certificate.py")).read()
rates={'0.0081':'0.177','0.0086':'0.041','0.024':'0.059','0.0275':'0.044','0.092':'0.073','0.165':'0.063'}
res={}
for y0,body in re.findall(r"\('([0-9.]+)', \[((?:\(\d+, \d+\)(?:, )?)+)\]\)",txt):
    r=[(int(a),int(b)) for a,b in re.findall(r"\((\d+), (\d+)\)",body)]
    k=0
    while True:
        out=m.run("author",r,y0,rates[y0],verbose=False)
        if out is not None and out[1]: break
        r.append((2*r[-1][0],2*r[-1][1])); k+=1
        if k>8: break
    print("   -> threshold",y0,"doublings appended before the tail:",k,"claimed rate",rates[y0],"PROVED" if out and out[1] else "NOT PROVED", "worst rate %.5f"%out[2])
    res[y0]=out
print()
tab="""(2,3) 8.10e-3 (6,10) 9.61e-3 (21,31) 7.12e-4 (48,65) 4.54e-6
(2,4) 2.57e-2 (8,12) 4.95e-3 (25,37) 3.70e-4 (56,74) 9.53e-7
(3,5) 1.27e-2 (10,16) 5.06e-3 (30,43) 1.40e-4 (64,84) 2.10e-7
(4,6) 7.42e-3 (13,20) 2.87e-3 (35,50) 5.74e-5 (76,98) 2.09e-8
(5,8) 9.02e-3 (17,25) 1.32e-3 (41,57) 1.78e-5 (90,114) 1.40e-9"""
caps={(a,b):Y/m.D for a,b,Y in res['0.0081'][0]}
bad=0
for a,b,c in re.findall(r"\((\d+),(\d+)\) ([0-9.e-]+)",tab):
    v=caps[(int(a),int(b))]; c=float(c)
    # printed caps are said to be rounded up to three digits
    e=10**(int(("%e"%v).split('e')[1])-2)
    import math
    up=math.ceil(v/e-1e-9)*e
    ok=abs(up-c)<1e-6*c
    bad+= (not ok)
    print("(%s,%s) exact upper cap %.5e  printed %.3e  %s"%(a,b,v,c,"ok (rounded up)" if ok else "DIFFERS"))
print("wrong printed caps:",bad,"of",len(caps))
# do the printed (rounded) caps still satisfy the claim r=0.177 at each stage?
E=m.exp_upper(m.Fr('0.177'))
print("run 2456 start value 0.00813, same route, rate 1/6:")
r=[(a,b) for a,b,Y in res['0.0081'][0]]
m.run("run2456",r,'0.00813',m.Fr(1,6),verbose=False)
