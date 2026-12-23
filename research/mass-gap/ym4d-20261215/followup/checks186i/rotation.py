"""Finite controls on BF (3),(6), AR (6),(7) and GP (1),(2)."""
from itertools import combinations
from math import pi, sin, sinh
import numpy as np
from numpy.linalg import eigh, inv, matrix_power, norm
from scipy.spatial.transform import Rotation


def twisted(n, omega, d):
    """Invert a cyclic precision including its seam, compare to image Green."""
    diff = np.kron(np.diff(np.eye(n), axis=0), np.eye(3))
    seam = np.zeros((3, 3*n))
    seam[:, :3] = d
    seam[:, -3:] = -np.eye(3)
    mass = 2*sinh(omega/2)
    green = inv(diff.T @ diff + seam.T @ seam + mass**2*np.eye(3*n))

    def images(u, v, rotation):
        return sum(matrix_power(rotation, k)*np.exp(-omega*abs(u-v-k*n))
                   for k in range(-48, 49))/(2*sinh(omega))

    err = max(norm(images(u,v,d) - green[3*u:3*u+3, 3*v:3*v+3])
              for u in range(n) for v in range(n))
    transpose = norm(images(0,n-1,d.T) - green[:3,-3:])
    deficit = norm(images(0,n//2,np.eye(3))) - norm(images(0,n//2,d))
    return err, transpose, deficit


def bands(R, q):
    """Directly in link variables. Use the curl Gram on the free links."""
    n = 4*R
    grad = np.diff(np.eye(n+1), axis=0)[:,1:-1]
    e = np.hstack((np.kron(grad,np.eye(3)), -np.kron(np.eye(n),q[:,None])))
    b = np.zeros((3*(n-1), e.shape[1]))
    b[:, :3*(n-1)] = np.kron(np.eye(n-1), np.cross(q,np.eye(3)))
    mass = norm(q)
    longitudinal = np.outer(q,q)/(mass*mass)
    transverse = np.eye(3)-longitudinal
    ev, vec = eigh(e.T @ e + b.T @ b)
    active = ev > 1.e-9
    ev = ev[active]
    white = vec[:,active]/np.sqrt(ev)
    force = e[:3] @ white

    def prediction(t):
        rows = b[3*t-3:3*t] @ white
        return force @ np.linalg.pinv(rows, rcond=1.e-10) @ rows

    diff = prediction(R) - prediction(2*R)
    err = norm(longitudinal @ diff)
    omega = 2*np.arcsinh(mass/2)
    for k in range(n):
        w = k*pi/n
        a = 2*sin(w/2)
        x = mass**2 + a*a
        mask = abs(ev-x) < 1.e-9
        c = (1 if k == 0 else 2)/n
        u = force[:,mask]
        v = diff[:,mask]
        shift = sinh(omega)*(sin(w*R)/sinh(omega*R)-sin(w*2*R)/sinh(omega*2*R))
        err = max(err, norm(u @ u.T - c*np.cos(w/2)**2*(longitudinal+transverse*a*a/x)),
                  norm(v @ v.T - c*transverse*shift**2/x))
    return err


# SU(2) matrix basis. All array axes before the last two are batch axes.
tau = -1j*np.array([[[0,1],[1,0]], [[0,-1j],[1j,0]], [[1,0],[0,-1]]])


def adj(u):
    return u.conj().swapaxes(-1,-2)


def imaginary(u):
    return (u - adj(u))/2


def shift(f, i, step=1):
    return np.roll(f, -step, axis=i)


def face(u, i, j):
    return u[i] @ shift(u[j],i) @ adj(shift(u[i],j)) @ adj(u[j])


def action_gradient(u, i):
    """Six staples cyclically based on the positive i link."""
    result = np.zeros_like(u[i])
    for j in range(4):
        if j != i:
            forward = face(u,i,j)
            back = u[i] @ adj(shift(shift(u[j],i),j,-1)) @ adj(shift(u[i],j,-1)) @ shift(u[j],j,-1)
            result += imaginary(forward+back)
    return result


def gauge_test(u):
    # Compute the temporal derivative separately from a spatial gauge variation.
    temporal = action_gradient(u,0)[0]
    spatial = np.zeros_like(temporal)
    wrong = np.zeros_like(temporal)
    for j in range(1,4):
        f = imaginary(face(u,0,j))
        spatial += (f - shift(adj(u[j]) @ f @ u[j],j,-1))[0]
        wrong += (f - shift(f,j,-1))[0]
    return norm(spatial-temporal), norm(wrong-temporal)


def perturb(x, eps):
    length = norm(x, axis=-1, keepdims=True)[...,None]
    gen = np.einsum('...a,aij->...ij', x, tau)
    return np.eye(2)*np.cos(eps*length) + gen*np.sin(eps*length)/length


def refresh(x, y, eps):
    """Change one colour on a 4^4 torus. Deterministic inputs, not Gibbs draws."""
    u = perturb(x, eps)
    v = u.copy()
    mask = np.indices((4,)*4).sum(axis=0)%2 == 0
    v[0][mask] = perturb(y,eps)[mask]
    delta = (action_gradient(u,0)-action_gradient(v,0))[mask]/eps
    f = {(i,j): imaginary(face(u,i,j))/eps for i,j in combinations(range(4),2)}

    def d(a, i):
        return shift(a,i)-a

    cube = max(norm(d(f[j,k],i)-d(f[i,k],j)+d(f[i,j],k))
               for i,j,k in combinations(range(4),3))
    # At even bases the changed edge has positive incidence in 01.
    # At the neighbouring odd bases it has negative incidence.
    change = f[0,1] - imaginary(face(v,0,1))/eps
    error = max(norm(change[mask]-delta/6), norm(shift(change,1,-1)[mask]+delta/6))
    wrong = norm(change[mask]-delta/5)
    return cube, error, wrong


def main():
    d1, d2 = Rotation.from_rotvec([[.1,.4,.7],[-1.,.5,.2]]).as_matrix()
    assert norm(d1@d2-d2@d1) > .1
    trials = np.array([twisted(n,w,d) for n in (4,8,16) for w in (.25,.71)
                       for d in (d1,d2,d1@d2.T)])
    assert trials[:,0].max() < 1.e-12 and trials[:,1:].min() > 1.e-6
    print("Twist max residual, minimum transpose error and deficit",
          trials[:,0].max(), *trials[:,1:].min(axis=0))
    err = max(bands(R,np.array(q)/R) for R in (2,4,7)
              for q in ((.7,-.9,.2),(.1,.2,.3),(1.,0.,0.)))
    assert err < 1.e-10
    print("Three positive matrices max residual", err)
    rng = np.random.default_rng(186)
    x = rng.normal(size=(4,4,4,4,4,3))
    y = rng.normal(size=x.shape[1:])
    exact, wrong = gauge_test(perturb(x,.65))
    assert exact < 1.e-12 and wrong > 1
    print("Exact gauge identity and missing rotation", exact, wrong)
    runs = np.array([refresh(x,y,eps) for eps in (.01,.001,.0001,.00001)])
    ratios = runs[1:,:2]/runs[:-1,:2]
    assert np.max(abs(ratios-.1)) < .005 and np.min(runs[:,2]) > 1.
    print("Cube, refresh and wrong normalization", runs)


if __name__ == "__main__":
    main()
