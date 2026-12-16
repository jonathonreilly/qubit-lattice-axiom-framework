"""Finite R24 tests of normalized endpoint transport. Not Wilson proof verification."""
import math
import numpy as np
from numpy.polynomial.legendre import leggauss

# Q8 uniform quadrature for hidden quaternion variables in a simple rotor chain.
q = np.concatenate((np.eye(4), -np.eye(4)))
beta = 2.3


def arc(u, x, y, beta=beta):
    K = np.exp(-beta*(1-q @ q.T))/len(q)
    a = np.exp(-beta*(1-q @ x))/len(q)
    b = np.exp(-beta*(1-q @ y))
    return (a @ np.linalg.matrix_power(K, u-2)) @ b


def dlogarc(u, x, y, dy):
    K = np.exp(-beta*(1-q @ q.T))/len(q)
    a = np.exp(-beta*(1-q @ x))/len(q)
    b = np.exp(-beta*(1-q @ y))
    weights = (a @ np.linalg.matrix_power(K, u-2)) * b
    # Moving-endpoint H derivative = -q dot dy for the final bond.
    reading = beta*(q @ dy)
    assert np.max(np.abs(reading)) <= math.pi*beta+1e-12
    return np.dot(weights, reading)/sum(weights)


def path(v, w, t):
    dot = np.clip(v @ w, -1., 1.)
    angle = math.acos(dot)
    if angle < 1e-12:
        return v, np.zeros_like(v)
    if abs(angle-math.pi)<1e-10:
        j = np.argmin(np.abs(v))
        side = np.eye(4)[j] - v*v[j]
        side /= np.linalg.norm(side)
    else:
        side = (w-dot*v)/math.sin(angle)
    return (v*math.cos(angle*t)+side*math.sin(angle*t),
            angle*(-v*math.sin(angle*t)+side*math.cos(angle*t)))


def transport(u, x, y, t, w):
    sums = []
    for v, target in ((x, y), (y, x)):
        total = 0.
        for tj, wj in zip(t, w):
            point, velocity = path(v, target, tj)
            total += wj*dlogarc(u, v, point, velocity)
        sums.append(total)
    exact = math.log(arc(u,x,y)) - (math.log(arc(u,x,x))+math.log(arc(u,y,y)))/2
    observed = sum(sums)/2
    assert abs(exact-observed)<1e-11
    assert -math.pi*beta-1e-12 <= exact <= 1e-12
    mx, my = .013, 4.2
    g = mx*my*arc(u,x,y)/math.sqrt((mx*mx*arc(u,x,x))*(my*my*arc(u,y,y)))
    assert abs(math.log(g)-exact)<1e-12
    return exact


def main():
    nodes, weights = leggauss(96)
    t, w = (nodes+1)/2, weights/2
    x = np.array([1., 0., 0., 0.])
    y = np.array([.5, .5, .5, .5])
    results = []
    for u in (2,4,12):
        results.append(transport(u,x,y,t,w))
        results.append(transport(u,x,-x,t,w))
    print("Endpoint geodesic integral including antipodes:", np.round(results, 9))

    # Telescoping exact-rejection work in a fixed endpoint rotor bridge with one hidden point.
    H = 2 - q @ x - q @ y
    hmin = H.min()
    def Z(t):
        return np.mean(np.exp(-t*H))
    direct = math.exp(-beta*hmin)/Z(beta)
    for m in (1,2,7,100):
        times = np.linspace(0,beta,m+1)
        work = 1.
        for a,b in zip(times[:-1],times[1:]):
            accept = math.exp((b-a)*hmin)*Z(b)/Z(a)
            assert 0 < accept <=1+1e-12
            work /= accept
        assert abs(work-direct)<1e-10
    log_D2 = math.log(Z(2*beta))-2*math.log(Z(beta))
    assert direct >= math.exp(log_D2)-1e-12
    print("Recursive rejection work all ladders:", round(direct, 8), "second moment", round(math.exp(log_D2),8))

if __name__ == "__main__":
    main()
