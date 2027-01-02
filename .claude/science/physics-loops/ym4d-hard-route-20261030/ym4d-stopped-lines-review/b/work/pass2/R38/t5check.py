# Independent check of the table of test T5: free photon slab, end slices at 0 and 2b, middle at b.
# Middle field = (end field) * 1/(2 cosh(omega b)), 4 sinh^2(omega/2) = sum 4 sin^2(p/2) on Z^3 (large box).
import numpy as np
N=160
p=2*np.pi*np.fft.fftfreq(N)
s=4*np.sin(p/2)**2
S=s[:,None,None]+s[None,:,None]+s[None,None,:]
om=2*np.arcsinh(np.sqrt(S)/2)
for b in [1,2,3,4,5,6,8,12,16]:
    g=np.fft.ifftn(1/(2*np.cosh(np.minimum(om*b,700)))).real
    d=g-np.roll(g,1,axis=0)
    # plaquette (1,2) responds to links of direction 1 and 2: two difference kernels per plaquette
    row=2*np.abs(d).sum()
    ent=np.abs(d).max()*4*b**3
    print(b, 'sum %.3f'%row, 'entry*4b^3 %.3f'%ent, 'flux row sum (1/16 allowed) %.3f'%np.abs(g).sum())
