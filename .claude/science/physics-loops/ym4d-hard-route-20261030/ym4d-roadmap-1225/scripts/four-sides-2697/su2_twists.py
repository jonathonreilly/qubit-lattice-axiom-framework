# weak-coupling end of D_tw(N) for SU(2), neutral states, all three classes of space twists
import numpy as np, math
from weakend import colours, basis, lattice_logZ
for m in ((0,0,1),(0,1,1),(1,1,1)):
    cols=colours(2,m); ch=basis(2,cols)
    print(m,[(N,round(16*lattice_logZ(2,cols,ch,N)-lattice_logZ(2,cols,ch,2*N),3)) for N in (1,2,3,4,6,8,12,16)])
