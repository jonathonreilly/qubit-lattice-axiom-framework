"""Run with signed116.py for two extra finite exact projection controls."""
from signed116 import Q, product, faces, fs, direct, I

# The height sums of the two vertical curl components are the gradients
# of the axial last links. All these gradients vanish.
for i in (0, 1):
    columns = {}
    for (x, a, b), val in zip(fs, direct):
        if a == i and b == 2:
            columns[x[:2]] = columns.get(x[:2], Q()) + val
    assert not any(columns.values())

# One free unit cube. Its exact face space has codimension one,
# perpendicular to the oriented boundary. Compare to even periodic
# reflection with duplicate coordinate planes at period 4.
small = list(faces(1))
source = ((0, 0, 0), 0, 1)
normal = [(-1)**(i+j+1) * (2*x[3-i-j]-1) for x, i, j in small]
target = [Q(f == source) - Q(c*normal[small.index(source)], 6)
          for f, c in zip(small, normal)]
# Reflection x -> 3 - x sends an x-directed unit edge at 0
# to the reversed edge at 2.
images = {(x, y, z): (-1)**((x+y)//2)
          for x, y, z in product((0, 2), (0, 2), (0, 3))}
periodic = [Q() for _ in small]
for k in product(range(4), repeat=3):
    u = [I[t] - 1 for t in k]
    norm = int(sum((v.conjugate() * v).real for v in u))
    if not norm:
        continue

    def phase(x):
        return I[sum(a * b for a, b in zip(x, k)) % 4]

    g = sum(sign * phase(x).conjugate() for x, sign in images.items())
    vector = [-u[1].conjugate() * g, u[0].conjugate() * g, 0]
    for a, (x, i, j) in enumerate(small):
        term = phase(x) * (u[i] * vector[j] - u[j] * vector[i])
        assert term.real == int(term.real)
        periodic[a] += Q(int(term.real), 64 * norm)
assert periodic == target
print("signed116 axial cancellation and free projection pass", target[0])
