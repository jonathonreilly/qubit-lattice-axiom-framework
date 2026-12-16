"""Finite linear algebra checks for MP30. No physical Wilson spectrum computed."""
import numpy as np

def matrix_power(t, z):
    vals, vecs = np.linalg.eigh(t)
    assert min(vals) > 0
    return (vecs * (vals ** z)) @ vecs.T

def schatten(a, p):
    return np.linalg.norm(np.linalg.svd(a, compute_uv=False), ord=p)

def words(a, p):
    if p == 1:
        return [a]
    return words(a.conj().T @ a, p // 2) + words(a @ a.conj().T, p // 2)

def dyadic():
    rng = np.random.default_rng(101)
    fails, total = 0, 0
    for n in (53, 71):
        for p in (2, 4, 8, 16):
            w = 3
            for _ in range(5):
                m = rng.normal(size=(5,5))
                t = m.T @ m + np.eye(5)
                t /= np.linalg.eigvalsh(t)[-1]
                raw = rng.normal(size=(5,5)) + 1j*rng.normal(size=(5,5))
                a = t @ raw @ t
                a /= np.linalg.norm(a)
                gap = n / p - w
                left = gap * rng.uniform()
                z = left + 1j*rng.normal()
                shifted = matrix_power(t,z) @ a @ matrix_power(t,gap-z)
                end = np.linalg.matrix_power(t,n-p*w)
                bound = max(abs(np.trace(y @ end)) for y in words(a,p))**(1/p)
                assert schatten(shifted,p) <= bound + 2e-12
                wrong = abs(np.trace(np.linalg.matrix_power(a,p) @ end))**(1/p)
                fails += int(schatten(shifted,p) > wrong + 1e-8)
                total += 1
    assert fails > 0
    print("dyadic cases", total, "planted missing adjoints detected", fails)

def spacing():
    for n in (439, 512, 851):
        for r in (2,4,8,16):
            first = list(range(round(n/(2*r))-n//(16*r),
                               round(n/(2*r))+n//(16*r)+1))
            groups = [first]
            while len(groups) < r:
                cut = round(n * len(groups)/r)
                assert all(cut - n/2 < x < cut for g in groups for x in g)
                groups += [[2*cut - x for x in g] for g in groups]
            groups.sort(key=min)
            assert min(min(groups[(j+1)%r])+(n if j==r-1 else 0)
                       - max(groups[j]) for j in range(r)) >= n/(2*r)
    print("rounded site cuts and cyclic spacing verified")
    for p in (2,4,8,16,32):
        for rem in range(p):
            n = (6*p+1)*p + rem
            w = n//p
            for k in range(p):
                # First and last admissible centers after the initial padding.
                for x in (k*w+2*p, (k+1)*w-2*p):
                    assert k*n+p*p <= p*x <= (k+1)*n-p*p
    print("fractional reblocking margins verified")

def activation():
    # Exact finite spin transfer. Average all positions separately.
    t = np.array([[0.985,0.015],[0.015,0.985]])
    g = np.diag([1+0.9j,1-0.9j])
    n = 137
    norm = np.trace(np.linalg.matrix_power(t,n))
    def read(sets):
        product = np.eye(2)
        prev = 0
        for indices,mark in sorted(sets, key=lambda s: min(s[0])):
            start, stop = min(indices), max(indices)
            product = product @ np.linalg.matrix_power(t,start-prev)
            product = product @ (sum(np.linalg.matrix_power(t,k-start) @ mark @
                                np.linalg.matrix_power(t,stop-k) for k in indices)/len(indices))
            prev = stop
        value = np.trace(product @ np.linalg.matrix_power(t,n-prev))/norm
        assert abs(value.imag) < 1e-12
        return value.real
    groups = [([6,7,8,9,10],g)]
    base = read(groups)
    assert abs(base-1) < 1e-12
    wrong = read(groups + [([34-x for x in groups[0][0]],g)])
    assert wrong < base**2-1e-2
    values = [base]
    for cut in (17,34,68):
        groups += [([2*cut-x for x in indices],mark.conjugate()) for indices,mark in groups]
        values.append(read(groups))
        assert values[-1] >= values[-2]**2 - 1e-12
    print("reflection means", [round(float(x),6) for x in values],
          "without conjugation", round(wrong,6))

if __name__ == "__main__":
    dyadic()
    spacing()
    activation()
