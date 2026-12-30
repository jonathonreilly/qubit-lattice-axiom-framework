"""Finite stress tests for aniso285.md, without extrapolation to the mesh limit."""
import numpy as np

def close(x,y):
    np.testing.assert_allclose(x,y,rtol=1e-10,atol=1e-12)

def plane():
    m = 4
    L = m**6
    p = 2*np.pi*np.fft.fftfreq(2**17)
    b = 1/np.log(m)
    x = 4*L*L*np.sin(p/2)**2
    D = b*b+x
    E = 2*m*np.arcsinh(np.sqrt(D)/(2*m))
    W = 1/np.sqrt(D*(D+4*m*m))
    # Integrate p_1 first, retaining periodic images on the finite circle.
    for omega in [0.,.24,1.5]:
        a = b*b+4*m*m*np.sin(omega/2)**2
        images = 1/np.tanh(len(p)*np.arcsinh(np.sqrt(a)/(2*L)))
        close(np.mean(1/(a+x)),images/np.sqrt(a*(a+4*L*L)))
    # Direct time-frequency integration.
    t = np.linspace(-np.pi,np.pi,1024,endpoint=False)
    for k in [0,1,10,100,12000]:
        for s in (0,1,2):
            close(np.mean(np.cos(m*s*t)/(D[k]+4*m*m*np.sin(t/2)**2)), W[k]*np.exp(-s*E[k]))
    # Full conditional variance versus the best predictor in a box.
    g = np.fft.ifft(W).real
    h = np.fft.ifft(W*np.exp(-E)).real
    full = np.mean(W*np.exp(-2*E))
    near = []
    for n in [0,1,4]:
        idx = np.arange(-n,n+1)
        G = g[np.subtract.outer(idx,idx)]
        H = h[np.subtract.outer(idx,idx)]
        near.append(h[idx] @ np.linalg.solve(G,h[idx]))
        Q = np.linalg.inv(np.linalg.cholesky(G))
        s = np.linalg.eigvalsh(Q @ H @ Q.T)
        assert s.min()>-1e-9 and s.max() < np.exp(-E[0])
    assert near[0] < near[1] < near[2] < full
    # With flat dispersion one point recovers the whole predictor.
    flat = np.mean(W)*np.exp(-E[0])**2
    close(flat,(np.mean(W)*np.exp(-E[0]))**2 / g[0])
    print('Finite predictor squared norm / raw variance, point, two boxes, full:', *(round(c/g[0],7) for c in near+[full]))

def dual_test(d):
    m,n = 4,32
    z = np.meshgrid(*([np.arange(n)-n//2]*d),indexing='ij')
    cutoff = np.prod([np.clip((2*m+1-abs(x))/m,0,1) for x in z],axis=0)
    f = np.prod([np.exp(-x*x/(m*m))*(abs(x)<=m) for x in z],axis=0)
    f = f - np.roll(f,1,axis=0)
    y = np.array([.1,.13,.07][:d])
    wave = np.exp(1j*sum(x*p for x,p in zip(z,y)))
    test = wave*cutoff
    A = 1e-6
    Q = A+4*m*m*sum(np.sin(np.pi*x/n)**2 for x in z)
    V = np.mean(abs(np.fft.fftshift(np.fft.fftn(f)))**2 / Q)
    inv = np.mean(abs(np.fft.fftshift(np.fft.fftn(test)))**2 * Q)
    mass = A*np.sum(abs(test)**2)
    diff = m*m*sum(np.sum(abs(test-np.roll(test,1,axis=i))**2) for i in range(d))
    close(inv,mass+diff)
    # The mass term alone cannot pay for the dual bound.
    eval2 = abs(np.vdot(wave,f))**2
    close(eval2,abs(np.vdot(test,f))**2)
    assert mass*V < eval2 < inv*V

if __name__ == "__main__":
    plane()
    dual_test(2)
    dual_test(3)
    print("Temporal and spatial integrals, local prediction, flat and gradient controls passed.")
