# Guide only. Random finite positive transfers with 8 flux blocks (block 0 neutral, top 1),
# block-diagonal slab operator B. Checks: Z_0 >= Z/8 is NOT automatic for arbitrary blocks
# (it needs twisted positivity), so we impose the Wilson-type constraint Z_e <= Z_0 and test
# omega_0(Theta W W) <= (Z/Z_0) omega_per(Theta W W) and the 4-copy analogue.
import numpy as np
rng=np.random.default_rng(2279); worst=-1e9; worst4=-1e9
for trial in range(3000):
    k=rng.integers(1,4); n=rng.integers(4,12); w=1; g=rng.integers(0,3); h0=1
    blocks=[];Bs=[]
    for e in range(8):
        ev=rng.uniform(0,1,k); 
        if e==0: ev[0]=1.0
        else: ev*=rng.uniform(0,1)  # keep Z_e <= Z_0 typical
        Q=np.linalg.qr(rng.normal(size=(k,k))+1j*rng.normal(size=(k,k)))[0]
        blocks.append((Q,ev)); Bs.append(rng.normal(size=(k,k))+1j*rng.normal(size=(k,k)))
    def Tp(e,p):
        Q,ev=blocks[e]; return Q@np.diag(ev**p)@Q.conj().T
    Ze=[np.trace(Tp(e,n)).real for e in range(8)]
    if any(Ze[e]>Ze[0] for e in range(8)): continue
    Z=sum(Ze); Z0=Ze[0]
    gp=n-2*w-g
    if gp<0: continue
    F=[np.trace(Bs[e].conj().T@Tp(e,g)@Bs[e]@Tp(e,gp)).real for e in range(8)]
    om0=F[0]/Z0; omp=sum(F)/Z
    worst=max(worst,om0-(Z/Z0)*omp)
    hp=n-4*w-2*g-h0
    if hp>=0:
        Qe=[Bs[e].conj().T@Tp(e,g)@Bs[e] for e in range(8)]
        F4=[np.trace(Qe[e]@Tp(e,h0)@Qe[e]@Tp(e,hp)).real for e in range(8)]
        worst4=max(worst4,F4[0]/Z0-(Z/Z0)*sum(F4)/Z)
print("max(omega0 - (Z/Z0) omega_per) two-copy:",worst)
print("max(...) four-copy:",worst4)
