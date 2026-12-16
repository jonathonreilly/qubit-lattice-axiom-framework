#!/usr/bin/env python3
"""Finite diagnostics only for thin-packet Wilson auxiliary obstruction F18.

Gaussian control with exact p0 integration and finite spatial torus; conditional
expectation identities on a finite finite-state probability space with rational
weights. No Wilson sampling or numerical proof.
"""
import itertools
from fractions import Fraction as Q
import numpy as np


def thin_gaussian(m):
    # Spatial period increases in packet units too; avoid huge 3D work array.
    n = 8 * m
    x = np.minimum(np.arange(n), n - np.arange(n)) / m
    b = np.zeros(n)
    mask = x < 1
    b[mask] = np.exp(-1 / (1 - x[mask] ** 2))
    forward = lambda a: np.roll(a, -1) - a
    k = 3
    d = b.copy()
    for _ in range(k):
        d = forward(d)
    # f=m^(k-1) b1 b2 d3. Separate Fourier factors and count Parseval weights.
    w = abs(np.fft.fft(b)) ** 2 / n
    w3 = (m ** (2 * k - 2)) * abs(np.fft.fft(d)) ** 2 / n
    a = 4 * np.sin(np.pi * np.fft.fftfreq(n)) ** 2
    a12 = a[:, None] + a[None, :]
    w12 = w[:, None] * w[None, :]
    variance, adjacent = 0.0, 0.0
    for i in range(n):
        D = a12 + a[i]
        den = np.sqrt(D * (D + 4))
        magnetic = np.divide(a12, den, out=np.zeros_like(den), where=den != 0)
        # integral a0/(a0+D)=1-D/sqrt(D(D+4))
        temp = 1 - np.divide(D, den, out=np.zeros_like(den), where=den != 0)
        variance += w3[i] * np.sum(w12 * magnetic)
        adjacent += w3[i] * np.sum(w12 * a12 * temp)
    gradient_cost = 2 * (m ** (2 * k - 2)) * np.dot(forward(b), forward(b)) \
        * np.dot(b, b) * np.dot(d, d)
    assert 0 < variance and 0 < adjacent <= gradient_cost * (1 + 1e-12)
    gradient_cost_fourier = 2 * np.dot(a, w) * w.sum() * w3.sum()
    assert abs(gradient_cost_fourier - gradient_cost) < 1e-12 * max(1, gradient_cost)
    print(f"m={m:3d} v={variance:.9g} m*adjacent={m*adjacent:.9g} "
          f"m*gradient_bound={m*gradient_cost:.9g}")
    return variance, adjacent


def conditional_control(rho):
    # A 3-site open chain with positive symmetric transition. Distinguishes
    # conditional independent samples sharing exterior from independent fields.
    states = list(itertools.product((-1, 1), repeat=3))
    p = {s: (1 + rho * s[0] * s[1]) * (1 + rho * s[1] * s[2]) / 8
         for s in states}
    assert sum(p.values()) == 1
    pg = {(a, c): sum(p[a, b, c] for b in (-1, 1))
          for a,c in itertools.product((-1, 1), repeat=2)}
    B = {(a,c): sum(b * p[a,b,c] for b in (-1,1)) / pg[a,c] for a,c in pg}
    var = sum(p[s] * s[1] ** 2 for s in states)
    assert sum(p[s] * s[1] for s in states) == 0 and var == 1
    rayleigh = sum(p[s] * (s[1] - B[s[0], s[2]]) ** 2 for s in states)
    difference = sum(p[s] * (s[1] - s[2]) ** 2 for s in states)
    conditional_double = sum(pg[a,c] * sum(
        (u-v)**2 * p[a,u,c] * p[a,v,c] / pg[a,c]**2
        for u,v in itertools.product((-1,1), repeat=2)) for a,c in pg)
    independent_double = sum(p[s] * p[t] * (s[1]-t[1])**2
                             for s in states for t in states)
    projection_overlap = sum(p[s] * s[1] * B[s[0],s[2]] for s in states)
    assert rayleigh == 1 - projection_overlap <= difference
    assert conditional_double == 2 * rayleigh and independent_double == 2 * var
    assert B[1,1] == 2*rho/(1+rho*rho)
    assert rayleigh == (1-rho*rho)/(1+rho*rho)
    print(f"rho={rho} K deficit={rayleigh}; conditional two-copy cost={conditional_double}; "
          f"independent cost={independent_double}")


def seam_counts(m):
    # Each interior 3D spatial edge crosses child seam of common side 2*2^v2(x+1).
    side = 4*m
    assert side & (side-1) == 0
    count = {}
    for x in range(side-1):
        common = 2*((x+1)&(-(x+1)))
        count[common] = count.get(common, 0) + 3*side**2
    assert all(q <= 3 * side**3 / a for a,q in count.items())
    assert sum(count.values()) == 3*side**2*(side-1)
    print("3D cell",side,"edges/side charges", sorted(count.items()),
          "weighted charge",sum(a*q for a,q in count.items()))


if __name__ == '__main__':
    for m in (4,8,16,32):
        thin_gaussian(m)
    for m in (4,16,64):
        conditional_control(Q(m-1,m))
    seam_counts(8)
