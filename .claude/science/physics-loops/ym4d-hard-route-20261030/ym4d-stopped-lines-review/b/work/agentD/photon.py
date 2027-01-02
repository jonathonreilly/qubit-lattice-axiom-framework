# free lattice photon on a slab: derivative of mean middle curvature w.r.t. a pin link
import numpy as np
N=48
k=2*np.pi*np.fft.fftfreq(N)
KX,KY,KZ=np.meshgrid(k,k,k,indexing='ij')
kh2=4*(np.sin(KX/2)**2+np.sin(KY/2)**2+np.sin(KZ/2)**2)
om=np.arccosh(1+kh2/2)
print("b  max|K|  1/(4b^3)  ratio   sum_i|K| per plaq  (vs 1/4)  sum_P|K| per link (vs 1/4)  K at lowest mode (norm)")
for b in [1,2,3,4,5,6,7,8,10,12]:
    g=1/(2*np.cosh(om*b))
    G=np.fft.ifftn(g).real           # kernel for each link component
    # plaquette in xy plane at 0: theta = A_x(0)+A_y(ex)-A_x(ey)-A_y(0)
    # derivative wrt pin A_x(z): G(0-z)-G(ey-z); wrt pin A_y(z): G(ex-z)-G(0-z)
    dx=G-np.roll(G,1,axis=1)         # as a function of displacement
    dy=np.roll(G,1,axis=0)-G
    mx=max(abs(dx).max(),abs(dy).max())
    s1=abs(dx).sum()+abs(dy).sum()   # sum over pin links for a fixed plaquette
    # sum over plaquettes for fixed link: each link x in planes xy and xz: 2*sum|dx|
    s2=2*abs(dx).sum()
    print(b,"%.6f %.6f %.4f  %.4f  %.4f   %.4f"%(mx,1/(4*b**3),mx*4*b**3,s1,s2,g.flat[1]))
