"""F5-T2 redone in exact-sign arithmetic (mpmath, 80 digits) via Fourier coefficients. GUIDE only."""
import mpmath as mp
mp.mp.dps = 80
def step(B, m):
    J = int(mp.sqrt(2 * B * 200)) + 3
    a = {j: mp.e ** (-mp.mpf(j) ** 2 / (2 * B)) for j in range(-J, J + 1)}
    p = dict(a)
    for _ in range(m - 1):  # Fourier coefficients of f^m = m-fold convolution
        q = {}
        for i, x in p.items():
            for j, y in a.items():
                q[i + j] = q.get(i + j, 0) + x * y
        p = q
    cmix = p[1] / p[0]
    return -1 / (2 * mp.log(cmix ** m))
m = 4
for B0 in ['0.3', '1', '3', '6']:
    B = mp.mpf(B0); seq = [B]; inc = False
    for it in range(10):
        Bn = step(B, m); inc |= Bn >= B; B = Bn; seq.append(B)
    print(f"B0={B0}: " + " ".join(mp.nstr(x, 8) for x in seq[:6]) + f" ... B10={mp.nstr(seq[-1],8)}  any increase: {inc}")
for B0 in ['3', '6', '10']:
    B = mp.mpf(B0); print(f"loss at B={B0}: {mp.nstr(B - step(B, m), 6)}")
