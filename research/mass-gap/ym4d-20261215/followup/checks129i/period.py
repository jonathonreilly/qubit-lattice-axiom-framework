"""FD129i and QR129i, finite controls. Run from this directory with -B -W error."""
import math
import sys
from itertools import product

from corner import budget

budget()
import numpy as np


def center_transfer():
    # The center subgroup {+1,-1} on a 2 x 2 periodic spatial square.
    # A plaquette with product +1 costs zero. With product -1 its relative
    # weight is 1/4. Omit constants and use counting measure.
    vertices = list(product(range(2), repeat=2))
    edges = [(x, y, a) for x, y in vertices for a in range(2)]
    faces = [[(x, y, 0), (1-x, y, 1), (x, 1-y, 0), (x, y, 1)]
             for x, y in vertices]
    edges = faces[0] + [e for e in edges if e not in faces[0]]
    # x (low four bits) is one closed plaquette, c is its complement.
    spins = np.stack([1-2*((np.arange(256) >> i) & 1) for i in range(8)], axis=1)
    happy = sum(np.prod(spins[:, [edges.index(e) for e in face]], axis=1) > 0
                for face in faces)
    half = 2**happy
    # Direct temporal integration. Each temporal link assignment is a gauge.
    a = [vertices.index((x, y)) for x, y, _ in edges]
    b = [vertices.index((x ^ (1-i), y ^ i)) for x, y, i in edges]
    direct = np.zeros((256, 256), dtype=np.int64)
    for gauges in product((-1, 1), repeat=4):
        g = np.array(gauges)
        matches = (8+(spins*g[a]*g[b])@spins.T)//2
        direct += 4**matches
    # Fourier projection. Only even edge subsets survive the gauge sum.
    subsets = (spins == -1).astype(int)
    incidence = np.eye(4, dtype=int)[a]+np.eye(4, dtype=int)[b]
    loops = subsets[~((subsets@incidence) % 2).any(axis=1)]
    assert len(loops) == 32
    chars = 1-2*((subsets@loops.T) % 2)
    size = loops.sum(axis=1)
    assert np.array_equal((chars*(3**size * 5**(8-size)))@chars.T, direct*16)
    t = direct*half[:, None]*half
    return t/np.linalg.eigvalsh(t.astype(float))[-1], half


def entropy(p):
    return -np.sum(p*np.log(p))


def test_period(p, half, n):
    powers = [np.linalg.matrix_power(p, j) for j in range(n+1)]
    trace = np.trace(powers[n])
    pi = np.diag(powers[n])/trace
    h = entropy(pi)
    for j in range(1, n//2):
        pair = powers[j]*powers[n-j]/trace
        ell = h+np.sum(pair*np.log(powers[j]))
        pair2 = powers[2*j]*powers[n-2*j]/trace
        ell2 = h+np.sum(pair2*np.log(powers[2*j]))
        info = 2*h-entropy(pair)
        # Contract the triple directly in small slices, holding x fixed.
        two = 0.
        for row in powers[j]:
            triple = np.outer(row, row)*powers[n-2*j]/trace
            two += np.sum(triple*np.log(np.outer(row, row)/powers[2*j]))
        assert abs(two+h-(2*ell-ell2)) < 1e-10
        assert ell <= info+1e-11 <= two+h+2e-11
        assert 2*ell <= info+math.log(np.trace(powers[2*j]))+1e-11
        assert (np.diag(powers[n])-np.diag(powers[2*j])).max() < 1e-12
    # Partial trace versus normalized columns given c and the opposite row.
    k = powers[n//2].reshape(16, 16, 256)
    weights = (k*k).sum(axis=1)/trace
    cond = k*k/(trace*weights[:, None, :])
    rho = np.einsum('cicj->ij', powers[n].reshape((16,)*4))/trace
    joined = np.einsum('ciy,cjy,cy->ij', np.sqrt(cond), np.sqrt(cond), weights)
    assert np.max(np.abs(rho-joined)) < 1e-12
    marginal = pi.reshape(16, 16)
    im = entropy(marginal.sum(axis=0))+np.sum(weights[:, None, :]*cond*np.log(cond))
    assert im >= -math.log(np.linalg.eigvalsh(rho)[-1])-1e-11
    wrong = np.sqrt(marginal).T@np.sqrt(marginal)
    assert np.max(np.abs(wrong-rho)) > 1e-9
    # Treating one full spatial weight as a departing half distorts the columns.
    wrong = cond*half.reshape(16, 16, 1)**2
    wrong /= wrong.sum(axis=1, keepdims=True)
    assert np.max(np.abs(wrong-cond)) > 1e-3


def harmonic():
    # Exact pairing-series truncation versus direct quadrature on S^3.
    a = np.pi*(np.arange(4096)+0.5)/4096
    for beta, l in product((0.25, 1., 3., 8.), range(9)):
        angular = (2/(l+1))*np.mean(np.exp(beta*(np.cos(a)-1)) *
                                     np.sin(a)*np.sin((l+1)*a))
        lead = math.exp(-beta)*(beta/2)**l/math.factorial(l+1)
        term = lead
        val = lead
        for j in range(1, 80):
            term *= (beta/2)**2/(j*(l+1+j))
            val += term
        assert val >= lead and abs(val-angular) < 3e-15


if __name__ == "__main__":
    matrix, half_weight = center_transfer()
    print("256 x 256 center transfer agrees exactly with 32 closed subsets")
    for period in (6, 8, 10):
        test_period(matrix, half_weight, period)
        budget()
    print("9 bridge identities, entropy inequalities and diagonal tests passed")
    print("3 partial traces agreed and detected omitted opposite rows and wrong half weights")
    harmonic()
    print("36 spherical kernel eigenvalues agreed with angular quadrature")
    print("nice, peak RSS bytes", budget(), file=sys.stderr)
