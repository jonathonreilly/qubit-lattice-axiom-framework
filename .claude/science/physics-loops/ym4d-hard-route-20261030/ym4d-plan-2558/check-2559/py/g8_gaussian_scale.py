"""G8. Physical normalisation of (I) and (J) in free lattice fields (guide, own argument, used for no verdict).
Scalar field, action (b/2) sum (d phi)^2 + (b/2) m^2 a^2 phi^2, 4D. Linear predictor f_j = sum_x c_j(x) phi_x of a prepared local mark.
Per step I = sum|c_j|^2/(b(8+m^2a^2)), S_j = sum_p |c_j(p)|^2/(2 b sinh w_p). Expected: I_h/H_h -> <E>/4 with <E> the mean energy of the state, no power of a.
For the square :(f_j)^2: the ratio J/I (all ordered pairs) is a*(I/H) of the linear one, so it should vanish linearly in a.
Fixed before the run: FAIL if I_h/H_h changes by more than a factor 2 between a = 1/4 and a = 1/8 in windows h >= 1, or if the massive case tends to 0 in h."""
import numpy as np
P=8.0; b=1.0; u=0.5
for m in (0.0,1.0):
    for N in (16,32,64):
        a=P/N; p=2*np.pi*np.fft.fftfreq(N); k=2-2*np.cos(p)
        k2=k[:,None,None]+k[None,:,None]+k[None,None,:]
        ch=1+(k2+(m*a)**2)/2; w=np.arccosh(ch); w[0,0,0]=max(w[0,0,0],m*a)
        mask=k2>0; w=w[mask]; g=(k2[mask]/a**2)**2*np.exp(-2*w*(u/2/a))
        n=int(round(b/a)); row=[]
        for h in (0,1,2,4,7):
            j=np.arange(h*n,(h+1)*n); num=den=0
            for jj in j:
                e=g*np.exp(-2*w*jj); num+=e.sum()/(8+(m*a)**2); den+=a*(e/(2*np.sinh(w))).sum()
            row.append(num/den)
        print('m %.0f a %.4f  I_h/H_h at h=0,1,2,4,7: '%(m,a)+' '.join('%.4f'%x for x in row)+'   J/I of the square at h=1: %.5f'%(a*row[1]))
print('box side 8, so the massless lowest nonzero energy is 2 pi/8 = %.4f and the ratio saturates at a quarter of it, %.4f'%(2*np.pi/8,2*np.pi/32))
