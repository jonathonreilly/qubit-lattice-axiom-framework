"""Finite checks for OD43. Quadrature is illustrative, with no error certificate."""
import math
from fractions import Fraction
import numpy as np

d = 0.25
v0 = math.asin(d)
q = math.sin(v0/4)
A = 3*(v0-d)/d**2 - (1/math.sqrt(1-d*d)-1)/d
B = (1/math.sqrt(1-d*d)-1)/d**2 - 2*(v0-d)/d**3


def f(u):
    t = np.sin(u)
    return q*t*(1 + t*(A+B*t))


S = q*v0 + 4*math.cos(v0/4)
assert S > 4 and 2*f(math.pi/2) + 4 > S
assert (abs(A) < .003 and A < 0 and .181 < B < .182 and .063 < q < .064)
assert q*(1-2*abs(A)) > .061 and q*(1+2*abs(A)+3*B) < .10
assert q*(2*abs(A)+6*B) < .071 and 4*(.10+.071) < 1/math.sqrt(2)
assert d/(1-d*d)**1.5 > 2*A+6*B*d
assert abs(q*(1+2*A*d+3*B*d*d)*math.cos(v0)-q) < 1e-15
v = np.unique(np.append(np.linspace(0, math.pi/2, 301), v0))
L = f(v[:, None]) + f(v) + 4*np.cos((v[:, None]+v)/4)
assert abs(np.max(L)-S) < 1e-14 and np.sum(L >= S-1e-14) == 2
power = Fraction(-6) - 1 + 2 - Fraction(-13, 2)
assert power == Fraction(3, 2)
print(f"q={q:.9f} S-4={S-4:.9f} isolated maxima=2 derivative price={power}")


def plaquette(beta, n):
    # Four successive zonal convolutions. Average the two transverse S²
    # directions analytically. Overall crossing scalars cancel in the ratios.
    u = np.arange(1, n+1)*(math.pi/(n+1))-math.pi/2
    w = (2/(n+1))*np.cos(u)**2
    diff = u[:, None]-u
    z = 2*beta*np.cos(u[:, None])*np.cos(u)
    j = -np.expm1(-z)
    K = np.exp(-2*beta*np.sin(diff/2)**2)*(j/z)*w
    grad = K*(-beta*np.sin(diff)+np.tan(u[:, None])*(1-z*np.exp(-z)/j))
    h = np.exp(beta*f(u))+np.exp(beta*f(-u))
    p = np.column_stack((h*(u > 0), h*(u < 0)))
    for _ in range(3):
        p = K@p
    a, b = (K@p).T
    da, db = (grad@p).T
    pi = w*h*(a+b)
    pi /= pi.sum()
    pos = a/(a+b)
    neg = b/(a+b)
    assert np.max(np.abs(pos-neg[::-1])) < 1e-10
    # Avoid cancellation of a tiny loss against the unit initial norm.
    loss = pi @ (4*pos*neg)
    slope = 2*(da*neg-db*pos)/(a+b)
    signal = pi @ (slope**2)
    assert 0 < loss < 1 and np.isfinite(signal)
    return math.log(loss), signal/(beta*loss)


print("plaquette quadrature beta, log(loss), derivative²/(beta loss), finer-grid changes")
for beta in (40, 100, 300, 700):
    r = plaquette(beta, 384)
    s = plaquette(beta, 768)
    print(f"{beta:3d} {s[0]:10.5f} {s[1]:9.5f} {abs(s[0]-r[0]):.2g} {abs(s[1]-r[1]):.2g}")
    assert np.max(np.abs(np.subtract(r, s))) < 0.05


# Test the split in (3) on a noncommuting finite array of tangent projections.
rng = np.random.default_rng(43)
nx, ny, dim = 7, 15, 6
mass = 0.01+rng.random((nx, ny))
mass /= mass.sum()
w = rng.normal(size=(ny, dim))
field = rng.normal(size=(nx, dim))
units = rng.normal(size=(nx, dim))
units /= np.linalg.norm(units, axis=1)[:, None]
proj = np.eye(dim)-units[:, :, None]*units[:, None, :]
field = np.einsum('xij,xj->xi', proj, field)
px, py = mass.sum(axis=1), mass.sum(axis=0)
H = proj @ np.einsum('xy,yi,yj->xij', mass/px[:, None], w, w) @ proj / 2
M = np.linalg.eigvalsh(np.einsum('xy,xij->yij', mass/py, H)).max()
l = .6
vals, basis = np.linalg.eigh(H)
hi = np.einsum('xij,xj->xi', (basis*(vals >= l)[:, None, :]) @ basis.transpose(0, 2, 1), field)


def cost(b):
    return py @ (np.sum((mass.T@b)*w, axis=1)/py)**2


def norm2(b):
    return px @ np.sum(b*b, axis=1)


assert cost(field-hi) <= 2*l*norm2(field-hi)
assert cost(hi) <= np.max(np.sum(w*w, axis=1))*M*norm2(hi)/l
assert cost(field) <= 2*(cost(field-hi)+cost(hi))
print("ambient low/high matrix split ok")


# Directly test the shifted-Gaussian bound on a nonuniform discrete measure.
x = rng.normal(size=(19, 8))
rho = rng.uniform(size=len(x))**3
beta = 1.7
delta = x[:, None, :]-x
kernel = np.exp(-beta*np.sum(delta**2, axis=2)/2)
pair = kernel*rho[:, None]*rho
pair /= pair.sum()
P = pair/pair.sum(axis=1)[:, None]
for t in .3*rng.normal(size=(20, 8)):
    assert np.sum(pair*np.exp(delta@t)) <= math.exp((t@t)/(2*beta))
    assert np.sum((pair@P)*np.exp(beta*(delta@t))) <= math.exp(2*beta*(t@t))
print("shifted crossing and two-step moments ok")


def ratio(wait, slow_energy, weight):
    a = math.exp(-wait)
    b = weight*math.exp(-slow_energy*wait)
    return (a*math.exp(-1)+b*math.exp(-slow_energy))/(a+b)


eta = 1e-24
assert ratio(120, 1, eta) < .37
assert ratio(120, 1e-5, eta) > .99998
assert ratio(120, 0, eta) > .99999 and ratio(0, 0, eta) < .37
print("unit-increment ratios, late massive / soft / tiny static")
print(" ".join(f"{ratio(120, e, eta):.8f}" for e in (1, 1e-5, 0)))
