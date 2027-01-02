# convergence of the plane shifts in the regulator mass
import sys,numpy as np,time
sys.path.insert(0,'work/tests/path')
from planes_core import shift,planes
t=time.time()
u=float(sys.argv[1]); ex=float(sys.argv[2])
for m in [float(x) for x in sys.argv[3].split(',')]:
    b=shift(0.0,m,(2,0),ex); r={n:shift(u,m,pl,ex)-b for n,pl in planes.items()}
    av=(r['01']+r['23']+2*r['02']+2*r['20'])/6
    print("u %.2f m %.3f iso %.5f "%(u,m,b)+" ".join("%s %.5f"%(k,v) for k,v in r.items())+"  sum01+23 %.5f average %.5f  time %.0f"%(r['01']+r['23'],av,time.time()-t),flush=True)
