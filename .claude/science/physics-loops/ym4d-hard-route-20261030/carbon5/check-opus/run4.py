import sys, time
sys.path.insert(0, sys.argv[1])
from fractions import Fraction as Fr
from fsq import run
t=time.time()
r,n = run(4, Fr(91,200), Fr(1535,1000), exact=False); print("Q4 1L float", [float(v) for v in r], n, time.time()-t)
r,n = run(4, Fr(229,500), Fr(1555,1000), cs=Fr(1154914661367,10**13), cc=Fr(163976687213,125*10**11), exact=False); print("Q4 2L float", [float(v) for v in r], time.time()-t)
