#!/usr/bin/env python3
# Test 3: Lemma B.2 (chessboard estimate) with functions F_k that depend on ALL spins of the closed cell,
# including the boundary spins shared by neighbouring cells.  s=2, torus 4x4 (N_mu=2) and 8x4 is too large for
# brute force, so we do 4x4 exhaustively with a two-valued spin and a non-symmetric-looking but symmetric w.
import random, itertools, math
random.seed(5)
s = 2; N0 = N1 = 2; n0 = s*N0; n1 = s*N1
def fold(k, z):   # r_k(z)
    out = []
    for mu, n in ((0, n0), (1, n1)):
        out.append(((s*k[mu]+z[mu]) if k[mu] % 2 == 0 else (s*(k[mu]+1)-z[mu])) % n)
    return tuple(out)
Q = [(a, b) for a in range(s+1) for b in range(s+1)]
cells = [(a, b) for a in range(N0) for b in range(N1)]
site = {(a, b): a*n1+b for a in range(n0) for b in range(n1)}
maps = {k: [site[fold(k, z)] for z in Q] for k in cells}
edges = []
for a in range(n0):
    for b in range(n1):
        edges.append((site[(a, b)], site[((a+1) % n0, b)])); edges.append((site[(a, b)], site[(a, (b+1) % n1)]))
nt = 5
import time
t0 = time.time()
# precompute configurations: spins in bits; weight via number of (00,01,11) bonds
trial_w = []
for t in range(nt):
    a, b, c = [math.exp(random.uniform(-1.5, 1.5)) for _ in range(3)]
    trial_w.append((a, b, c))          # w(0,0)=a, w(0,1)=w(1,0)=b, w(1,1)=c ; not even assumed PSD
Fs = [[[random.random()**random.choice([1, 6]) if random.random() < 0.6 else 0.0 for _ in range(2**9)] for _ in cells] for t in range(nt)]
acc = [[0.0]*(2+len(cells)) for _ in range(nt)]
for conf in range(2**16):
    bits = [(conf >> i) & 1 for i in range(16)]
    n00 = n11 = n01 = 0
    for (x, y) in edges:
        q = bits[x]+bits[y]
        if q == 0: n00 += 1
        elif q == 2: n11 += 1
        else: n01 += 1
    codes = []
    for k in cells:
        c = 0
        for p in maps[k]: c = 2*c+bits[p]
        codes.append(c)
    for t in range(nt):
        a, b, c = trial_w[t]
        w = a**n00*b**n01*c**n11
        F = Fs[t]; A = acc[t]
        A[0] += w
        pr = w
        for i in range(4): pr *= F[i][codes[i]]
        A[1] += pr
        for i in range(4):
            Fi = F[i]
            A[2+i] += w*Fi[codes[0]]*Fi[codes[1]]*Fi[codes[2]]*Fi[codes[3]]
for t in range(nt):
    A = acc[t]
    lhs = A[1]/A[0]
    rhs = 1.0
    for i in range(4): rhs *= (A[2+i]/A[0])**0.25
    print("w=(%.2f,%.2f,%.2f) PSD=%s  E prod F = %.6g <= %.6g : %s" % (*trial_w[t], trial_w[t][0]*trial_w[t][2] >= trial_w[t][1]**2, lhs, rhs, lhs <= rhs*(1+1e-12)))
print("%.0fs" % (time.time()-t0))
