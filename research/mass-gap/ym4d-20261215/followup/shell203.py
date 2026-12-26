"""Additional PH203 smooth-frequency controls. Requires numpy."""
import numpy as np

# Haar angle and one coordinate of the uniform axis. Keep the original
# product when pushing forward the changed complex weight.
u, weight = np.polynomial.legendre.leggauss(32)
theta = np.arange(1, 128)[:, None]*np.pi/128
haar = np.sin(theta)**2 * weight[None, :] / 128
z = np.cos(theta)+1j*np.sin(theta)*u
tau, beta = 0.37, 2.75
assert abs(haar.sum()-1) < 2e-14
ordinary = np.exp(beta*np.cos(theta))
changed = np.exp(beta*(np.cosh(tau)*np.cos(theta)-1j*np.sinh(tau)*np.sin(theta)*u))
for ell in range(1, 5):
    base = np.sum(haar*ordinary*z**ell)
    moved = np.sum(haar*changed*z**ell)
    assert abs(moved-np.exp(ell*tau)*base) < 2e-13
    assert abs(moved-np.exp(-ell*tau)*base) > 1e-4
    n = ell+1
    d = np.arange(-ell, ell+1, 2)
    assert abs(np.exp(tau*d).mean()-np.sinh(n*tau)/(n*np.sinh(tau))) < 1e-13

# A sampled compact cutoff suffices to test these finite multiplier identities.
def chi(x):
    y = np.clip(abs(x)-1, 0, 1)
    return np.cos(np.pi*y/2)**2


n = np.arange(1, 118)
moved_factor = np.sinh(n*tau)/(n*np.sinh(tau))
blocks = [chi(n)]
for K in (1, 2, 4, 8, 16, 32, 64):
    band = chi(n/(2*K))-chi(n/K)
    assert np.all(band[(n <= K) | (n >= 4*K)] == 0)
    blocks.append((band/moved_factor)*moved_factor)
assert np.max(abs(np.sum(blocks, axis=0)-1)) < 1e-14
assert np.max(abs(np.sum(blocks[:-1], axis=0)-1)) > 0.5
# The degree multiplier is n-1. Omitting the shift charges the constant.
assert np.max(abs((n-1)*np.sum(blocks[1:], axis=0)-(n-1))) < 2e-13
print("PH203 undeformed product, positive exponent, axis trace and telescoping passed")
