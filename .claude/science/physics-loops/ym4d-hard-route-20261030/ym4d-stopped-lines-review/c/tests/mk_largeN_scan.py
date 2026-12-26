import sys, numpy as np
sys.path.insert(0,'work/tests')
from mk_largeN_run import *
b=int(sys.argv[1]); steps=int(sys.argv[2]); Ds=[int(x) for x in sys.argv[3].split(',')]; betas=[float(x) for x in sys.argv[4].split(',')]
for be in betas:
    h=lambda c: be*c; dh=lambda c: be; lin=be
    for st in range(steps):
        h1,dh1=image(h,dh,b); row=[]
        for D in Ds:
            A=Delta(b*D,h,dh,lin); B=Delta(D,h1,dh1); row.append("%d:%+.3e(%.2f)"%(D,B-A,(B/A if A!=0 else 0)))
        print("b %d beta/N %.3f step %d  D:diff(ratio) "%(b,be,st+1)," ".join(row),flush=True)
        h,dh,lin=h1,dh1,None
