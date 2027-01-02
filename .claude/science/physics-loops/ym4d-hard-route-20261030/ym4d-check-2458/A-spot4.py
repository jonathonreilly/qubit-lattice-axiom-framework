# Spot check (guide only) of (121): the 4D interpolation I satisfies ||Ia||_4 <= ||a||_4 and ||d Ia||_2 <= ||d a||_2,
# and of the claimed structure "fine curl = (1/4) x transverse interpolant of coarse curl"; abelian (scalar) components suffice.
import numpy as np, itertools
rng = np.random.default_rng(3)
def interp(a, n):
    # a[i] : coarse array shape (n,n,n,n) for direction i ; returns fine arrays shape (2n,)*4
    out=[]
    for i in range(4):
        f = a[i]
        for k in range(4):
            if k==i:
                f = np.repeat(f,2,axis=k)                      # piecewise constant along its own direction
            else:
                ev = f; od = 0.5*(f+np.roll(f,-1,axis=k))      # linear interpolation transversally
                st = np.stack([ev,od],axis=k+1)                # insert after axis k
                shp = list(f.shape); shp[k]*=2
                f = st.reshape(shp)
        out.append(0.5*f)
    return out
def curl(a):
    return {(i,j): (np.roll(a[j],-1,axis=i)-a[j])-(np.roll(a[i],-1,axis=j)-a[i]) for i in range(4) for j in range(i+1,4)}
worst4=0; worst2=0
for trial in range(20):
    n = 3
    a = [rng.normal(size=(n,)*4)*rng.choice([1.0,5.0]) for _ in range(4)]
    Ia = interp(a,n)
    n4c = sum((x**4).sum() for x in a)**0.25; n4f = sum((x**4).sum() for x in Ia)**0.25
    cc = curl(a); cf = curl(Ia)
    n2c = sum((x**2).sum() for x in cc.values())**0.5; n2f = sum((x**2).sum() for x in cf.values())**0.5
    worst4=max(worst4,n4f/n4c); worst2=max(worst2,n2f/n2c)
print("max over trials  ||Ia||_4/||a||_4 = %.4f   ||dIa||_2/||da||_2 = %.4f  (claim: both <= 1)" % (worst4,worst2))
# doubled transports agree: sum of the two fine values along a coarse edge equals the coarse value
i=1; chk = Ia[i][::2,::2,::2,::2] + np.roll(Ia[i],-1,axis=i)[::2,::2,::2,::2] - a[i]
print("doubled-edge sum minus coarse value, max abs:", np.abs(chk).max())
# pure gauge: a = d u (coarse) must give zero fine curl
u = rng.normal(size=(3,)*4); a = [np.roll(u,-1,axis=i)-u for i in range(4)]
print("fine curl of interpolated coarse gradient, max abs:", max(np.abs(x).max() for x in curl(interp(a,3)).values()))
# Gram determinant used in Lemma 37 lower bound: det(1 - (1/V) 1 1^t) on V-1 coordinates = 1/V
for V in (16,81):
    print("V=%d det=%.6f 1/V=%.6f" % (V, np.linalg.det(np.eye(V-1)-np.ones((V-1,V-1))/V), 1/V))
