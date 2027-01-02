#!/usr/bin/env python3
# pace.py USED RESETS_AT CEIL [LAG]: weekly pacing. The allowed use rises in a straight line from 4% at the start of the week to CEIL at its end, minus LAG.
# Prints "GO line" or "WAIT line" (percent). USED and CEIL in percent. After RESETS_AT the used value counts as 0 and a new week starts.
import sys,time
u,r,c=map(float,sys.argv[1:4]); lag=float(sys.argv[4]) if len(sys.argv)>4 else 0.; W=7*86400; now=time.time()
if now>=r: u=0.; r+=W*(int((now-r)//W)+1)
e=min(1.,max(0.,1-(r-now)/W)); line=4+(c-4)*e-lag
print(("GO" if u<=line else "WAIT"), f"{line:.1f}", f"{u:.1f}")
