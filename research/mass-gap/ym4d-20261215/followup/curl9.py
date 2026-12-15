"""Finite controls for curl9.md. No spectral verification for Wilson theory."""
import numpy as np

rng = np.random.default_rng(13059)
n = 6
shape = (n,)*3
x = rng.uniform(-.1,.1,size=shape)
x -= x.mean()
c = np.array([1., 1.41, 1.73])  # finite no-wrap fixture only
phase = x[...,None]*c
phase[...,0] += np.pi/(2*n**3)
z = np.exp(1j*phase)
def su(a,b):
    return np.stack((a,b,-b.conj(),a.conj()),axis=-1).reshape(a.shape+(2,2))
def adj(a):
    return a.conj().swapaxes(-2,-1)
w = rng.normal(size=shape+(4,))
w /= np.linalg.norm(w,axis=-1,keepdims=True)
g = su(w[...,0]+1j*w[...,1],w[...,2]+1j*w[...,3])
u = [g@su(z[...,j],np.zeros(shape))@adj(np.roll(g,-1,axis=j)) for j in range(3)]
# Root transport down a coordinate tree.
p = np.zeros_like(g)
p[0,0,0] = np.eye(2)
for v in np.ndindex(shape):
    if not any(v):
        continue
    j = next(i for i in range(3) if v[i])
    prev = list(v)
    prev[j] -= 1
    p[v] = p[tuple(prev)]@u[j][tuple(prev)]
axis = np.eye(2)
for a,b in np.ndindex(n,n):
    axis = axis@p[0,a,b]
    for r in range(n):
        axis = axis@u[0][r,a,b]
    axis = axis@adj(p[0,a,b])
assert np.allclose(axis,g[0,0,0]@np.diag([1j,-1j])@adj(g[0,0,0]))
curves = []
for j,k in [(1,2),(2,0),(0,1)]:
    h = p@u[j]@np.roll(u[k],-1,axis=j)@adj(np.roll(u[j],-1,axis=k))@adj(u[k])@adj(p)
    co = np.trace(h,axis1=-2,axis2=-1).real/2
    si = np.trace(adj(axis)@h,axis1=-2,axis2=-1).real/2
    curves.append(np.fft.fftn(np.arctan2(si,co)))
freq = np.stack(np.meshgrid(*([np.fft.fftfreq(n)]*3),indexing="ij"),axis=-1)
symbol = np.cross(np.exp(2j*np.pi*freq)-1,c)
den = np.sum(abs(symbol)**2,axis=-1)
den[0,0,0] = 1
recovered = (symbol.conj()*np.stack(curves,axis=-1)).sum(axis=-1)/den
assert np.max(abs(np.fft.ifftn(recovered)-x))<1.e-11
print("Gauged winding orientation and finite curl inversion passed")
for n in (8,16,32,64):
    f = np.stack(np.meshgrid(*([np.fft.fftfreq(n)]*3),indexing="ij"),axis=-1)
    e = 2*np.arcsinh(np.linalg.norm(np.sin(np.pi*f),axis=-1))
    e[0,0,0] = 1.
    vr = 1/(2*np.sinh(e)*np.sinh(e*n/4))
    vr[0,0,0] = 0.
    phase = np.exp(2j*np.pi*f[...,0]*(n//4))
    power = vr*abs(phase-1)**2
    grad = power*abs(np.exp(2j*np.pi*f[...,1])-1)**2
    cov = np.fft.ifftn(power).real
    assert abs(grad.mean()-2*(cov[0,0,0]-cov[0,1,0])) < 1.e-13
    print("n=%d  scaled gradient variance %.7f" % (n,n**4*grad.mean()))
# Cyclic symmetric channel, two-sided posterior redraw
for p in [0.,.001,.08,.5,1.]:
    n = 12
    j = np.arange(n)
    pair = np.exp(2*np.cos(2*np.pi*(j[:,None]-j[None,:])/n))
    pair /= pair.sum()
    f = np.sqrt(n*pair)
    k = (1-p)*np.eye(n)+p*np.ones((n,n))/n
    err = np.mean(np.sum(f*f,axis=1)-np.sum((k.T@f)**2,axis=1))
    def aff(a):
        return np.sqrt(a*np.roll(a,3,axis=1)).sum()
    obs = k.T@pair@k
    redraw = k@obs@k.T
    assert aff(pair)-1e-12 <= aff(obs) <= aff(redraw)+1e-12
    assert aff(redraw)-aff(pair) <= 4*np.sqrt(max(0.,2*err))+1e-12
print("Posterior redraw bounds passed")
# Compare real-mode average row overlap to direct quadrature on two inputs.
knots, weights = np.polynomial.hermite.hermgauss(72)
weights /= np.sqrt(np.pi)
for r in [.1,.35,.6,.8]:
    v = 2.25
    x = np.sqrt(2*v)*knots
    moments = np.exp(-r*r*(x[:,None]-x[None,:])**2/(8*v*(1-r*r)))
    mean = weights@moments@weights
    assert abs(mean-(1+r*r/(2*(1-r*r)))**(-.5))<1e-11
print("Real-mode mean row norm by quadrature passed")
