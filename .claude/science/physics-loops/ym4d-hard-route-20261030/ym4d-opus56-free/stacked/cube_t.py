# GUIDE: continuum K(t/L) for the cube L^4 at smaller distances, with the referee's program toron_cont.py (A0 = 0 in the continuum limit on the axis).
# The momentum sum is cut at |n| <= M; same random numbers for each M, so differences between rows are cutoff effects.
import sys; sys.path.insert(0,'work/referee')
from toron_cont import run
fr=(.1,.12,.15,.17,.2,.25,.3,.5)
for M,n in ((6,20000),(9,20000),(12,20000),(16,20000)):
    K,e=run(1.,list(fr),n,M=M,batch=20); print("M=%2d: "%M+"  ".join("K(%.2f)=%+.3f(%.3f)"%(f,x,y) for f,x,y in zip(fr,K,e)),flush=True)
