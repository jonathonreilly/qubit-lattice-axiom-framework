"""RMJ131. Finite SU(2) relabelling identities, both half-layer joins."""
import numpy as np
rng = np.random.default_rng(130131)
def group(shape):
    a = rng.normal(size=(*shape,4))
    a /= np.linalg.norm(a,axis=-1,keepdims=True)
    z = a[...,0]+1j*a[...,1]
    w = a[...,2]+1j*a[...,3]
    return np.stack((z,w,-w.conj(),z.conj()),axis=-1).reshape(*shape,2,2)

def dag(a):
    return a.conj().swapaxes(-1,-2)

def ahead(a,d):
    return np.roll(a,-1,axis=2+d)  # replica, time, x, y, z

def cost(a,b,d,e):
    h = a@ahead(b,d)@dag(ahead(a,e))@dag(b)
    if d == 0:  # open x
        h = h[:,:,:-1]
    return np.sum(1-h[...,0,0].real)

def action(u,h2,remote=False):
    # h2 is twice the x threshold in physical index units.
    n = u.shape[1]
    x = [u[...,d,:,:] for d in range(4)]
    end = [np.roll(a,-1,axis=1).copy() for a in x[:3]]
    total = 0.
    for d in range(3):
        mask = 2*np.arange(u.shape[2])+(d==0) <= h2
        end[d][:,-1,mask] = end[d][::-1,-1,mask].copy()
        if remote:
            end[d][:,n//2-1] = end[d][::-1,n//2-1].copy()
        p = x[d]@ahead(x[3],d)@dag(end[d])@dag(x[3])
        if d==0:
            p=p[:,:,:-1]
        total+=np.sum(1-p[...,0,0].real)
    for d,e in ((0,1),(0,2),(1,2)):
        total += (cost(x[d],x[e],d,e)+cost(end[d],end[e],d,e))/2
    return total

def change(u,wrong=False):
    # The exchanged times are STARTING times also for the time links.
    a = u[:,:,::-1].copy()
    a[...,0,:,:] = dag(ahead(a[...,0,:,:],0))
    a[:,u.shape[1]//2:] = a[::-1,u.shape[1]//2:].copy()
    if wrong:
        a[...,3,:,:] = u[:,:,::-1,...,3,:,:]
    return a

def gauge(u,remote):
    g = group(u.shape[:5])
    # Same endpoint gauges at time zero on both sheets suffice for all
    # partial sewings. At the remote full swap transport to the other sheet.
    g[1,0] = g[0,0]
    out = u.copy()
    for d in range(4):
        dest = ahead(g,d) if d<3 else np.roll(g,-1,axis=1)
        if d==3 and remote:
            t=u.shape[1]//2-1
            dest[:,t]=dest[::-1,t].copy()
        out[...,d,:,:] = g@u[...,d,:,:]@dag(dest)
    return out

for n in (4,5):
    for h,c in ((0,1),(1,2)):
        R=1
        u=group((2,n,2*R+c+1,4,4,4))
        t=change(u)
        masks=(2*R+h,2*R+h+1)
        def two(a,remote):
            return np.array([action(a,j,remote) for j in masks])
        for remote in (False,True):
            s=two(u,remote)
            back=two(t,not remote)
            np.testing.assert_allclose(s,back[::-1],rtol=1e-13,atol=2e-11)
            np.testing.assert_allclose(s,two(gauge(u,remote),remote),
                                       rtol=1e-13,atol=2e-11)
            assert abs(s[1]-s[0])>1e-6
            assert np.max(abs(s-two(change(u,True),not remote)[::-1]))>1e-5
        wrong=action(u,2*R,False)-action(t,2*R+2,True)
        assert abs(wrong)>1e-6  # whole-step reflection fails at these centres
print('RMJ131: SU(2) odd/even joins, endpoint gauges, reflection, sign and wrong masks passed')
