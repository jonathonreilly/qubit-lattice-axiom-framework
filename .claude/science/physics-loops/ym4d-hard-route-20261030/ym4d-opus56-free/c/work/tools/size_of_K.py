# How large must K_1 be if every other absolute constant were 1?
# demand: D^4 M^6 2^-k <= 1e-3 * 2^(-k/10), D^2 = (2^k/K1)^(2/5) * k (worst case allowed by (S3))
import math
def M(k):
    m=1
    while m<4*k: m*=2
    return m
best=0
for k in range(1,2000):
    # K1^(4/5) >= 1e3 * k^2 * M^6 * 2^(-k/10)
    v=3*math.log10(10)+2*math.log10(k)+6*math.log10(M(k))-(k/10)*math.log10(2)
    v*=1.25
    if v>best: best=v; kk=k
print("log10 K1 >= %.2f at k=%d ; log10 K >= %.2f"%(best,kk,2*best))
# same with D^2=(2^k/K1)^(2/5)*k*log2 (log a >= k log 2)
best=0
for k in range(1,2000):
    v=3+2*math.log10(k*math.log(2))+6*math.log10(M(k))-(k/10)*math.log10(2)
    v*=1.25
    if v>best: best=v; kk=k
print("with log 2: log10 K1 >= %.2f at k=%d ; log10 K >= %.2f"%(best,kk,2*best))
