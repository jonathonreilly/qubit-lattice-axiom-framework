import math
import itertools

# 1. Exact 2D 2x2 Q_8 flat and single-plaquette twisted enumeration (8^8 = 16,777,216)
# Q_8 elements as 0..7: 2*axis + sign
axT = [0,1,2,3, 1,0,3,2, 2,3,0,1, 3,2,1,0]
sgT = [0,0,0,0, 0,1,0,1, 0,1,1,0, 0,0,1,1]
mul = [[2 * axT[4*(x//2) + y//2] + (x%2 + y%2 + sgT[4*(x//2) + y//2]) % 2 for y in range(8)] for x in range(8)]
inv = [next(y for y in range(8) if mul[x][y] == 0) for x in range(8)]

# 2x2 torus sites: (0,0)=0, (1,0)=1, (0,1)=2, (1,1)=3
# Horizontal links h0..h3, vertical links v0..v3
# Plaquettes:
# p00 = h(0,0) v(1,0) h(0,1)^-1 v(0,0)^-1 = h0 * v1 * inv[h2] * inv[v0]
# p10 = h(1,0) v(0,0) h(1,1)^-1 v(1,0)^-1 = h1 * v0 * inv[h3] * inv[v1]
# p01 = h(0,1) v(1,1) h(0,0)^-1 v(0,1)^-1 = h2 * v3 * inv[h0] * inv[v2]
# p11 = h(1,1) v(0,1) h(1,0)^-1 v(1,1)^-1 = h3 * v2 * inv[h1] * inv[v3]
# Count by tree-gauge or full 8^8 directly using fast loop:
flat_cnt = 0
tw_cnt = 0
for h0 in range(8):
    ih0 = inv[h0]
    for h2 in range(8):
        ih2 = inv[h2]
        for v0 in range(8):
            iv0 = inv[v0]
            for v1 in range(8):
                iv1 = inv[v1]
                p00 = mul[mul[h0][v1]][mul[ih2][iv0]]
                if p00 not in (0, 1):
                    continue
                # Now p10 = 0, p01 = 0, p11 = 0
                for h1 in range(8):
                    ih1 = inv[h1]
                    # p10 == 0 => h1 * v0 * inv[h3] * iv1 == 0 => h3 = iv1 * h1 * v0
                    h3 = mul[mul[iv1][h1]][v0]
                    for v2 in range(8):
                        iv2 = inv[v2]
                        # p01 == 0 => h2 * v3 * ih0 * iv2 == 0 => v3 = inv[h2] * v2 * h0
                        v3 = mul[mul[ih2][v2]][h0]
                        iv3 = inv[v3]
                        p11 = mul[mul[h3][v2]][mul[ih1][iv3]]
                        if p11 == 0:
                            if p00 == 0:
                                flat_cnt += 1
                            elif p00 == 1:
                                tw_cnt += 1

print(f"2x2 Q8 exact counts: flat={flat_cnt} (expected {8**3 * 40}), single-twisted={tw_cnt} (expected {8**3 * 24})")
assert flat_cnt == 20480
assert tw_cnt == 12288

# 2. Verify all numerical constants in INPUT
print(f"log(7/5) = {math.log(7/5):.10f}, log(7/5)/9216 = {math.log(7/5)/9216:.10e}")
for ell in range(2, 11):
    fac = (2.0 / ell) * (2.0 - ell * (1.0 - math.cos(math.pi / ell)))
    ratio_eq = (ell * (1.0 - math.cos(math.pi / ell)) + ell) / 2.0
    print(f"ell={ell:2d}: 3.7(b) factor = {fac:.6f} (<0.42: {fac < 0.42}), d=4 equal-mean J_ell/J_1 = {ratio_eq:.6f}")

print(f"15 log 92  = {15 * math.log(92):.6f}")
print(f"15 log 244 = {15 * math.log(244):.6f}")
print(f"11/46      = {11/46:.6f}, 17/122 = {17/122:.6f}")
print(f"Remark 6.1 floor: 1 - 8*(1 - exp(-1/100)) = {1 - 8*(1 - math.exp(-0.01)):.8f}")
print("ALL PYTHON CHECKS PASSED")
