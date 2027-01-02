# How fast does the control (K1) grow in the mesh? In (K1) c and d are tied by c = d/Z(d). Here c is fixed and d is scanned.
import numpy as np, math
src=open(__import__('sys').argv[1]).read().split("g=(3*math.pi/4)")[0]
src=src.replace("def solve(d, n=400000):","def solve(d, n=40000, cc=None):").replace("c = math.exp(math.log(d)-lZ)","c = math.exp(math.log(d)-lZ) if cc is None else cc")
ns={}; exec(src,ns); solve=ns['solve']
print("fixed c: joint price c E v'Mv per row, maximised over the number of links d")
for c in (1e-2,1e-4,1e-6,1e-8,1e-10):
    best=max(((solve(d,cc=c)[4]*d,d) for d in range(2,70,2)))
    print("  c=%.0e: max joint=%.3f at d=%d ; 2 log(1/c)=%.1f ; joint/log(1/c)=%.4f"%(c,best[0],best[1],2*math.log(1/c),best[0]/math.log(1/c)))
