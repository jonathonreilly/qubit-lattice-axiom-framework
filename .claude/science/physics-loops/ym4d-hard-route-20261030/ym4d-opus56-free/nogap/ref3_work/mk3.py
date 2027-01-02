import numpy as np, math
exec(open('mk2.py').read().split("ys=np.arange")[0])
print('Re sigma(x+iy)/sigma(x) in the MK recursion against cos(2 C y); C=2.725')
C=2.725
ys=np.array([0,.05,.10,.15,.20,.24,.26,.27,.28,.285,.29,.30,.32,.34,.38,.42])
print('   x   '+' '.join('%6.3f'%y for y in ys))
print('  cos  '+' '.join('%6.3f'%math.cos(2*C*y) for y in ys))
for x in np.arange(4.00,4.26,0.025):
    o,s=classify(x+1j*ys); s0=s[0]
    print(' %.3f '%x+' '.join('%6.3f'%(v/s0) if o[i] else '  ----' for i,v in enumerate(s)))
# where is the minimum of Re sigma/sigma(x) on a fine vertical line?
ys=np.arange(0.15,0.45,0.0005); tot=[]
for x in np.arange(4.00,4.2545,0.0127):
    o,s=classify(x+1j*ys); o0,s0=classify(np.array([x+0j]))
    q=np.where(o==1,s/s0[0],0.0); 
    first=ys[np.nonzero(q<0.02)[0][0]] if (q<0.02).any() else None
    tot.append((x,first,ys[np.argmin(q)],q.min()))
for a in tot: print(' x=%.4f  first y with Re sigma/sigma(x)<.02: %s   argmin y=%.4f  min=%.4f'%(a[0],None if a[1] is None else '%.4f'%a[1],a[2],a[3]))
