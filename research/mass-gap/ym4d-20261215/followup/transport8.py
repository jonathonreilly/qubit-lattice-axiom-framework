"""Finite controls for transport8. No Wilson spectral input."""
import itertools
import numpy as np

def prod(x, y):
    return np.r_[x[0]*y[0]-x[1:]@y[1:],
                 x[0]*y[1:]+y[0]*x[1:]+np.cross(x[1:], y[1:])]

def bar(x):
    return x*np.array([1.,-1.,-1.,-1.])

def u(theta):
    return np.array([np.cos(theta),np.sin(theta),0.,0.])

def h(x):
    return (2+np.tanh(x))/8

def unit(z):
    return z/np.linalg.norm(z)

rng = np.random.default_rng(20261215)
for beta in [1, 4, 64]:
    for parity in [-1,1]:
        a,b = h(rng.normal(size=2))/np.sqrt(beta)
        frame = [unit(z) for z in rng.normal(size=(4,4))]
        raw = [u(parity*a),u(0),u(-parity*b),u(0)]
        edges = [prod(prod(frame[i],x),bar(frame[j]))
                 for (i,j),x in zip([(0,1),(1,2),(3,2),(0,3)],raw)]
        t = .5
        # Two equally weighted opposite noise values per edge suffice
        # for this multilinear conditional mean.
        noises = rng.normal(size=(4,4))
        means = []
        for signs in itertools.product([-1,1],repeat=4):
            x,y,z,w = np.sqrt(t)*np.array(edges)+np.array(signs)[:,None]*noises
            means.append(prod(prod(x,y),prod(bar(z),bar(w)))[0]/t**2)
        assert abs(np.mean(means)-np.cos(a+b)) < 1e-12
print("Gauged face mean and parity passed")
for j in range(200):
    x,y = [unit(z) for z in rng.normal(size=(2,4))]
    a,b = x-u(0), y-u(0)
    B = a@a+b@b
    conj = np.eye(4)
    avg = np.mean([prod(prod(z,x-y),bar(z)) for z in conj],axis=0)
    assert np.linalg.norm(avg[1:]) < 1e-12
    assert avg@avg <= B*((a-b)@(a-b))+1e-12
    for l in [2,3]:
        aa,bb = a.copy(),b.copy()
        for _ in range(l-1):
            aa,bb = np.kron(aa,a),np.kron(bb,b)
        assert np.linalg.norm(aa-bb) <= l*B**((l-1)/2)*np.linalg.norm(a-b)+1e-12
print("Conjugation cancellation and tensor differences passed")
for n in [8,16,32,64]:
    ax = np.fft.fftfreq(n)
    k = np.stack(np.meshgrid(ax,ax,ax,indexing='ij'),axis=-1)
    e = 2*np.arcsinh(np.linalg.norm(np.sin(np.pi*k),axis=-1))
    e[0,0,0] = 1.
    r = 1/np.cosh(n*e/4)
    v = 1/(2*np.sinh(e)*np.tanh(n*e/4))
    v[0,0,0] = 0.
    phase = np.exp(2j*np.pi*(k@np.array([n//2,n//4,n//8])))
    # Rows are the factors of the first slice, second and shifted second.
    a,b = np.sqrt(v*(1-r)), np.sqrt(v*r)
    zero = np.zeros_like(v)
    x,y,z = (np.stack(row,axis=-1) for row in
               [(a,zero,b),(zero,a,b),(zero,a,phase*b)])
    assert np.allclose(np.sum(z*np.conj(z),axis=-1),v)
    assert np.allclose(np.sum(z*x,axis=-1),v*r*phase)
    diff = (np.abs(z-y)**2).sum(axis=-1).mean()
    assert diff <= 4*(v*r).mean()
    print("n=%d  scaled site difference variance %.7f" % (n,n*n*diff))
# Stress test an invalid unbounded-strength extrapolation.
for n in [8,64,1024]:
    beta,t = n**4,n**2
    assert n*t**4/beta**2 == n and n*t/beta == 1/n
print("Unbounded-strength failure reproduced")
