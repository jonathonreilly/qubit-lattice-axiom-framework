# check of the lower bound in Theorem 6 (b): harmonic measure of a slit J on the axis in a strip of half-width w, seen from distance d to its right.
# exact for the slit (-oo,0] in the infinite strip: (2/pi) arcsin(exp(-pi d/(2w))).  Compared with a random walk on a grid / relaxation.
import numpy as np, math
def relax(w=0.5,h=0.05,left=3.0,right=4.0,it=6000):
    ny=int(round(2*w/h))+1; nx=int(round((left+right)/h))+1; u=np.zeros((nx,ny)); jy=(ny-1)//2; j0=int(round(left/h))
    slit=np.zeros_like(u,bool); slit[1:j0+1,jy]=True; u[slit]=1
    om=2/(1+math.sin(math.pi/ny))
    X,Y=np.meshgrid(np.arange(nx),np.arange(ny),indexing='ij'); inner=(X>0)&(X<nx-1)&(Y>0)&(Y<ny-1)&~slit
    red=inner&((X+Y)%2==0); blk=inner&~red
    for k in range(it):
        for m in (red,blk):
            av=np.zeros_like(u); av[1:-1,1:-1]=(u[2:,1:-1]+u[:-2,1:-1]+u[1:-1,2:]+u[1:-1,:-2])/4
            u[m]+=om*(av[m]-u[m])
    return [(round(d,2),u[j0+int(round(d/h)),jy]) for d in (.25,.5,1.0,1.5,2.0)]
for d,v in relax(): print('d=%.2f'%d,'numerical %.5f'%v,'formula %.5f'%(2/math.pi*math.asin(math.exp(-math.pi*d/(2*.5)))))
print('threshold w = 11/(9 pi) = %.5f, gapped world pi/(2 C_0) = %.5f'%(11/(9*math.pi),math.pi/2/(3*math.pi**2/11)))
