"""Z2 square with four temporal interactions and independent endpoint gauges.
Check the likelihood differences, including the exterior edge, by summing paths.
"""
from itertools import product
import numpy as np

beta = .72
links = np.array(list(product([-1., 1.], repeat=4)))
plaquette = links.prod(axis=1)
D = np.exp(.5*beta*plaquette)
projection = (plaquette[:, None] == plaquette).astype(float)/8
raw = D[:, None]*np.exp(beta*links@links.T)*D
scale = np.linalg.norm(raw)
T = raw / scale
step = T @ projection
powers = [np.linalg.matrix_power(step, d) for d in range(17)]
errors = []


def check(a, b):
    errors.append(np.max(np.abs(a-b)))
    assert errors[-1] < 5e-11, errors[-1]


def first_three(x, y, length):
    law = (T[x, :, None, None]*T[:, :, None]*T[None, :, :]
           * powers[length-3][None, None, :, y] / powers[length][x, y])
    check(law.sum(), 1.)
    return law


def layer_check():
    wrong = []
    t, v, w = (links[:, 0, None, None], links[None, :, 0, None],
               links[None, None, :, 0])
    outside = (links[:, 2, None, None] + links[None, None, :, 2])*links[None, :, 2, None]
    L = plaquette[None, :, None]+v*w
    for x, z, y in [(0, 1, 0), (4, 10, 13), (6, 14, 9), (15, 2, 15)]:
        pa, pj = first_three(x, z, 5), first_three(x, y, 7)
        W = plaquette[:, None, None]+links[x, 0]*t
        stripped = (pa-pj)/np.exp(beta*(W+t*v+L+outside))
        assert np.max(abs(stripped)) > 1e-9
        for axis, bit in [(0, 8), (1, 8), (1, 2)]:
            flipped = np.take(stripped, np.arange(16) ^ bit, axis=axis)
            check(flipped, stripped)
        bad = stripped*np.exp(beta*outside)
        wrong.append(np.max(abs(bad-np.take(bad, np.arange(16)^2, axis=1))))
        # Reconstruct the lower record by two-state convolution on link zero.
        diff = (pa-pj).sum(axis=2)
        core = diff/np.exp(beta*(W+t*v))[:, :, 0]
        check(core[:8], core[8:])
        transformed = (core[:8].reshape(8, 2, 8).sum(axis=2)
                       @ np.exp(beta*np.outer([-1, 1], [-1, 1])))
        check(transformed.T.reshape(16), diff.sum(axis=1)/np.exp(beta*W[:, 0, 0]))
        # The two deleted measures at the first step cannot depend on the start bit.
        for end, length in [(z, 5), (y, 7)]:
            deleted = []
            for start in (x, x ^ 8):
                p = first_three(start, end, length)/np.exp(beta*links[start, 0]*t)
                deleted.append(p/p.sum())
            check(*deleted)
    assert min(wrong) > 1e-8
    print(f"omitted exterior edge min={min(wrong):.6g}")


def return_check():
    # f on a two-step arm, using both spatial signs and a temporal face.
    f = (.4*plaquette[None, None, :]+.3*plaquette[None, :, None]
         +.3*links[:, 1, None, None]*links[None, :, 1, None])
    F = ((T[:, :, None]*T[None, :, :]*f).sum(axis=1)) @ projection
    M = powers[2]@F-F.T@powers[2]
    check(M, -M.T)
    wrong = []
    for j in (5, 6, 7, 8):
        Z = np.trace(powers[2*j])
        mass = powers[j]**2/Z
        p = (F@powers[j-2])/powers[j]
        cov = (F@powers[j-4]@F.T)/powers[j]-p*p.T
        opposite = -np.trace(M@powers[j-4]@M@powers[j-4])/Z
        check(opposite, 2*np.sum(mass*cov))
        assert opposite > 0
        wrong.append(abs(opposite-2*np.sum(mass*(cov+p*p.T))))
        # Perturb only the reverse first step and differentiate the tilted normalizer.
        u = beta*links[:, 0, None]*links[None, :, 0]
        def last(t):
            return ((T*np.exp(t*u))@projection).T

        def log_tilt(t):
            return np.log1p(.5*(F@powers[j-3]@last(t))/(powers[j-1]@last(t)))

        dt = 1e-5
        change = (log_tilt(dt)-log_tilt(-dt))/(2*dt)
        score = ((T*u)@projection).T / step
        screen = (F@powers[j-3])/powers[j-1]
        weights = powers[j-1][:, :, None]*step[None, :, :]/powers[j][:, None, :]
        centered = screen[:, :, None]-p[:, None, :]
        check((centered*weights).sum(1), np.zeros_like(p))
        check(change, (centered*weights*score).sum(1)/(2+p))
    assert min(wrong) > .01
    print(f"omitted conditional centering min={min(wrong):.6g}")


def walk():
    chances = []
    for h in (1, 2, 5, 11):
        m = 4*h
        r = 1 - 1/(1000*m)
        values = np.zeros(m+1)
        values[0] = 1.
        matrix = np.eye(m+1)
        matrix[1:-1] = (r*matrix[:-2]+matrix[2:])/(1+r)
        for _ in range(100*m*m):
            values[1:-1] = (r*values[:-2]+values[2:])/(1+r)
        check(values, np.linalg.matrix_power(matrix, 100*m*m)[:, 0])
        chances.append(values[h])
    assert min(chances) > .5
    print(f"minimum finite hitting chance={min(chances):.9g}")


if __name__ == "__main__":
    layer_check()
    return_check()
    walk()
    print(f"{len(errors)} comparisons, maximum absolute error {max(errors):.5g}")
