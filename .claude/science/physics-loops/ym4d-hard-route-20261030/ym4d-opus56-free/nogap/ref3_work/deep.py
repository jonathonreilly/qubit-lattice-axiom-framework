# NOTE: part (1) also counts zeros of smaller boxes (these cancel in the full Z); superseded by deep2.py. Part (2), the gas at complex x, is used.
import numpy as np, math, warnings
warnings.filterwarnings('ignore')
src=open('mkzeros.py').read().split("C=2.72")[0]; exec(src)
# (1) zeros of the size 2^13 and 2^15 hierarchical lattice at Re beta far left of the crossover: Re beta < log(size)/4.04, i.e. size > e^(4.04 Re beta)
for k in (12,14):
    lim=(k+1)*math.log(2)/4.0376
    zs=(np.arange(1.4,lim,0.02)[:,None]+1j*np.arange(0.24,0.36,0.02)[None,:]).ravel(); tot=[]
    for lev in range(k-6,k+1):       # a zero of any earlier normalisation integral is a zero of Z too
        w=zs.copy()
        for it in range(18):
            h=1e-7; f=a0(w,lev); d=(a0(w+h,lev)-a0(w-h,lev))/(2*h); s=f/d
            s=np.where(np.abs(s)>0.005,0.005*s/np.abs(s),s); w=w-s
        f=a0(w,lev); d=(a0(w+1e-7,lev)-a0(w-1e-7,lev))/2e-7
        ok=np.isfinite(f)&(np.abs(f/d)<1e-7)&(np.abs(f)<1e-4)&(w.imag>0.05)&(w.imag<0.5)&(w.real<lim)&(w.real>1.0)
        tot+=list(np.round(w[ok],4))
    r=np.unique(np.array(tot)); r=r[np.argsort(r.imag)]
    print('size 2^%d, Re beta < %.2f: %d distinct zeros; lowest'%(k+1,lim,len(r)),' '.join('%.3f%+.4fi'%(q.real,q.imag) for q in r[:6]),' | number below .385:',int((r.imag<.385).sum()))
# (2) the text's own dilute gas (scratch/kappa_gas.py: glueballs + winding tubes) at complex x = |x| exp(-i 2.6917 y)
M=[(3.781,1),(5.349,5),(5.7,1),(7.22,5)]; m=np.arange(-25,26)
def one(x,tt,L,tubes=True):
    k1=(2*np.pi*m/L)**2; k3=(k1[:,None,None]+k1[None,:,None]+k1[None,None,:]); s=0
    for mm,g in M: s+=g*np.exp(-tt*np.sqrt(mm*mm+k3)).sum()
    if tubes:
        k2=(k1[:,None]+k1[None,:]); s+=3*np.exp(-tt*np.sqrt(L*L-2*np.pi/3+k2)).sum()
    return s
def p(x,tubes): return 2*one(x,x,2*x,tubes)-one(x,2*x,2*x,tubes)
print('log|p| of the gas:   y = |Im beta|')
ys=(0,.10,.20,.25,.28,.30,.33,.389,.45)
print('   |x|          '+' '.join('%8.3f'%y for y in ys))
for X in (4.,6.,8.):
    for tb in (False,True):
        print('  %4.1f %s '%(X,'with tubes' if tb else 'glueballs '),' '.join('%8.1f'%math.log(abs(p(X*np.exp(-1j*2.6917*y),tb))) for y in ys))
