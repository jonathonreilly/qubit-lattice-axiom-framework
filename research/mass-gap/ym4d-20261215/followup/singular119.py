"""Exact finite controls for the cyclic and stationary comparisons. Python 3."""
from fractions import Fraction as F
from itertools import product


def inner(x, y):
    return sum(a*b for a, b in zip(x, y))


def entries(t):
    def entry(i, j, n):
        return (1 + (1 if i == j else -1) * t**n) / 2
    return entry


def circle(t, length):
    # The actual two-state path weight is the product of alternating rectangular
    # factors A(x,z)A(z,x'). Direct summation below uses neither a power formula
    # nor a guessed marginal for the phasing. Top one, second t for A.
    idx = range(2)
    A = [[(1+t)/2, (1-t)/2], [(1-t)/2, (1+t)/2]]
    r = t*t
    entry = entries(t)
    heat = lambda k: 1+r**k
    cp = lambda i, j, n: entry(i, j, 2*n)
    norm = cp(0, 0, length)
    v = [[cp(i, j, length//2) for j in idx] for i in idx]
    u = [[tuple(sum(A[x][z]*A[z][y]*v[z][i] for z in idx) /
                sum(A[x][z]*A[z][y] for z in idx) for i in idx)
          for y in idx] for x in idx]
    total = F()
    lag = [F() for _ in range(length)]
    ul = [F() for _ in range(length)]
    frame = [[F() for _ in idx] for _ in idx]
    moment = bad_moment = F()
    row = list(product(idx, repeat=length))
    for x in row:
        y = x[1:] + x[:1]
        mean = [u[i][j] for i, j in zip(x, y)]
        row_mass = F()
        for z in row:
            p = F(1)
            for i, j, k in zip(x, z, y):
                p *= A[i][j]*A[j][k]
            row_mass += p
            for h in range(length):
                lag[h] += p*inner(v[z[0]], v[z[h]])/norm
            for i, j in product(idx, repeat=2):
                frame[i][j] += p*v[z[0]][i]*v[z[0]][j]/norm
            pin = z[length//2]
            moment += p*entry(pin, x[0], length-1)/entry(pin, z[0], length)
            # Perturb the opposite arc by one factor.
            bad_moment += p*entry(pin, x[0], length-2)/entry(pin, z[0], length)
        total += row_mass
        for h in range(length):
            ul[h] += row_mass*inner(mean[0], mean[h])/norm
    assert total == heat(length)
    assert moment == heat(length-1) and bad_moment != moment
    assert all(frame[i][j] == cp(i, j, length) for i, j in product(idx, repeat=2))
    assert lag[0] == total and ul[0] < total
    assert ul[1:] == lag[1:] and ul[0] >= lag[1]
    d = heat(length-1) - heat(length+1)
    D = total - lag[1]
    assert 0 < D <= d
    for h in range(length):
        predicted = sum(cp(i,j,h)*cp(i,j,length-h)*cp(i,j,length)/norm
                        for i, j in product(idx, repeat=2))
        assert lag[h] == predicted
        assert total - lag[h] <= h*D
    for b in range(1, length+1):
        retained = sum(ul[(i-j) % length] for i, j in product(range(b), repeat=2))/b**2
        assert retained >= total-b*D
    # Replication multiplies heats even when the leading loss is unchanged.
    assert heat(length)**2 == sum(q**length for q in (F(1), r, r, r*r))
    assert heat(length)**2 > heat(length)


def gaussian(r, b):
    # Scalar stationary AR recursion with unit crossing coefficient.
    variance = r/(1-r*r)
    scale = 2*r/(1+r)
    weights = [scale/2]+[scale]*(b-1)+[scale/2]
    actual = sum(x*y*variance*r**abs(i-j)
                 for i,x in enumerate(weights) for j,y in enumerate(weights))
    expected = variance*(b*2*r*r/(1+r) +
                         2*sum((b-k)*r**(k+1) for k in range(1,b)))
    assert actual == expected
    assert scale**2 == 4*variance*r*(1-r)/(1+r)
    assert actual != expected - 2*variance*sum((b-k)*r**(k+1) for k in range(1,b))
    trial_variance = actual*r**(2*(b//2))/b**2
    trial_energy = sum(w*w for w in weights)*r**(2*(b//2))/b**2
    assert trial_variance >= variance*r**(2*b)
    assert trial_energy <= variance*(1-r**(2*b))/b**2
    assert (1-r)**2/r == 1/(variance*(1+r)/(1-r))


if __name__ == "__main__":
    for t, length in [(F(2,3), 4), (F(31,32), 6)]:
        circle(t, length)
    for r in (F(1,3), F(7,8), F(1019,1024)):
        for b in (2, 3, 11):
            gaussian(r, b)
    print("Cyclic frame, arc cancellation, conditioning, Gaussian sums and perturbations pass")
