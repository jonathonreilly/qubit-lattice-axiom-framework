import sys, signal; signal.alarm(100)
import importlib.util
p=sys.argv[1]
s=importlib.util.spec_from_file_location("seam",p); m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
# known values: one cube = 1 + 4 r1^6 + 9 r2^6 + ...; two disks at any area = sum d_n^2 r_n^(a+b)
b=1.0; r=lambda n: m.bes(n+1,b)/m.bes(1,b)
print("cube check", m.Z((1,5),b,{1:8,5:6}), 1+sum((n+1)**2*r(n)**6 for n in range(1,7)))
print("three-disk check (N^2=N) against the class integral:")
import math
def K(a,th,cut): return sum((n+1)*r(n)**a*math.sin((n+1)*th)/math.sin(th) for n in range(cut+1))
M=400; tot=0
for k in range(1,M):
    th=math.pi*k/M; tot+=2/math.pi*math.sin(th)**2*K(1,th,8)*K(5,th,6)**2*math.pi/M
print(m.Z((1,5,5),b,{1:8,5:6}),tot)
print("cutoff check at beta 4 and 6")
for b2 in (4.0,6.0):
    print(b2, m.run((1,5,5,5,5),b2,{1:14,5:9}))
print("other areas, five disks, worst gain")
import itertools
bad=None
for b2 in (1.0,1.85,3.0,6.0):
    w=(9,None)
    for ar in ((1,1,1,1,1),(1,1,1,1,9),(1,1,5,5,9),(1,5,5,9,9),(1,1,1,5,13),(3,3,3,3,3),(1,9,9,9,9)):
        cut={a:(7 if a<=3 else 5) for a in set(ar)}
        g=m.run(ar,b2,cut)
        if g[0]<w[0]: w=(g[0],ar,g[1])
    print(b2,w)
