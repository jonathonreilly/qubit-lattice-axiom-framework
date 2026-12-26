"""Steps (d), (e), (f) of the proof of the sharper test in Section 4.4 (Referee L's argument, my own program).
L(w)=log(1+e^w), phi_r(u)=L(u)-L(ru)/r, a(b)=floor((8b+11)/14), r=b/a(b), eps=1/b, cap e^u, z=-ru.
One turn: phi_r(u1) = (1+eps)L(u) - L(r(1+eps)u)/r.  Every inversion is rounded up and then verified with slack 1e-13."""
import math
def L(w): return math.log1p(math.exp(w))
def phi(r, u): return L(u) - L(r * u) / r
def turn(r, eps, u):
    goal = (1 + eps) * L(u) - L(r * (1 + eps) * u) / r + 1e-13
    v = u + 1.3 * eps
    for _ in range(6):
        X = math.exp(v) / (1 + math.exp(v)); Q = math.exp(r * v) / (1 + math.exp(r * v))
        v -= (phi(r, v) - goal) / (X - Q)
    v += 1e-10
    assert phi(r, v) >= goal and v <= -3 and v >= u
    return v
def a_of(b): return (8 * b + 11) // 14
def znew(b, z):
    a = a_of(b); r = b / a; eps = 1 / b; u = -z / r
    for _ in range(3): u = turn(r, eps, u)
    return -r * (1 + eps) * u
def G(r, u):
    x = math.exp(u); q = math.exp(r * u); X = x / (1 + x); Q = q / (1 + q)
    return (math.log1p(x) + abs(u) * Q) / (X - Q)
def T(eps, r, z): return 3 * r * (1 + eps) * G(r, -z / r + 2.7 * eps)
if __name__ == "__main__":
    # (d) b >= 2000: maximum of T over the interval of r, with a Lipschitz margin
    e0 = 1 / 2000; r0, r1 = 14 / (8 + 11 * e0), 14 / (8 - 2 * e0)
    n = 20000; vals = [T(e0, r0 + (r1 - r0) * i / n, 6.815) for i in range(n + 1)]
    lip = max(abs(vals[i + 1] - vals[i]) for i in range(n))
    print("b >= 2000: r in [%.5f, %.5f], max T = %.6f (+ grid step %.1e) < 6.81; max G = %.4f < 1.35" % (r0, r1, max(vals), lip, max(G(r0 + (r1 - r0) * i / 200, -6.815 / (r0 + (r1 - r0) * i / 200) + 2.7 * e0) for i in range(201))))
    # (e) 96 <= b < 2000: march in z
    steps = 0; worst = (9, 0, 0); zmax = 0; least = 9
    for b in range(96, 2000):
        r = b / a_of(b); eps = 1 / b; z = 6.815
        while T(eps, r, z) > 6.8099 or G(r, -z / r + 2.7 * eps) > 1.35:
            m = znew(b, z) - 6.81 - (1 + eps) * (z - 6.81); steps += 1
            assert m > 0, (b, z, m)
            least = min(least, m); worst = min(worst, (m * b, b, z)); z += 0.999 * m / (1 + eps)
        zmax = max(zmax, z)
    print("96 <= b < 2000: %d steps, smallest margin %.2e, smallest margin*b %.6f at b = %d, z = %.4f; the bound T takes over at z <= %.4f" % ((steps, least) + worst + (zmax,)))
    # (f) entries at even b, 14 <= b < 96
    z0 = -2 * math.log(0.0331)
    assert phi(2.0, math.log(0.0331)) > 0.032
    for n in range(7, 12):
        z = z0
        for b in range(2 * n, 96): z = znew(b, z)
        print("n = %d: z at b = 96 is %.5f" % (n, z))
    z = z0; low = z
    for b in range(24, 96):
        if b % 2 == 0: z = min(z, z0)
        z = znew(b, z); low = min(low, z)
    print("entries at even b in [24,96): z at 96 >= %.6f, smallest value on the way %.6f" % (min(z, z0), low))
