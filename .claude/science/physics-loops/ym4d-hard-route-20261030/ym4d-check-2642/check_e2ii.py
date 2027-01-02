import math

def colored_partitions(n, q):
    dp = [0] * (n + 1)
    dp[0] = 1
    for k in range(1, n + 1):
        for _ in range(q):
            for s in range(k, n + 1):
                dp[s] += dp[s - k]
    return dp[n]

CACHE = {}
def log_inv_eps_q(q):
    if q not in CACHE:
        n = q + 1
        Dq = colored_partitions(n, q)
        G = n + Dq - 1
        kap = math.factorial(n) * math.comb(2 * q, q)
        lk = lambda h: math.log(1 + 2 * kap) + (Dq - 1) * math.log(1 + 2 * h)
        ell = math.log(4 * q * (q + 1))
        H = n + math.ceil(14.51 * n * (G ** 3) * ell)
        lKq = 1.0 + 6.0 * lk(2 * G)
        CACHE[q] = (
            max(
                math.lgamma(n + 1) + 2.0 * lk(2 * G),
                n * math.log(2.0) + 3.13 * n * ell + math.lgamma(n + 1) + lk(H),
                1.0 + lKq,
            ),
            G,
        )
    return CACHE[q]

alpha = math.log(3.0 + math.sqrt(8.0))

def solve_m(req, eta, L):
    disc = eta * eta - 4.0 * req / L
    if disc < 0:
        return None
    u = 2.0 * req / (eta + math.sqrt(disc))
    m = int(math.ceil(u))
    if m < 0 or m + 1.0 > eta * L / 2.0:
        return None
    return m

if __name__ == "__main__":
    failures = 0
    worst = (1e99, None)
    for idx in range(1900, 9501):
        N = idx / 1000.0
        s = math.ceil(math.exp(12.0 * N))
        L = float(s)
        best = -1e99
        for q in [math.ceil(N) - 1, math.ceil(N)]:
            if q < 1:
                continue
            n = q + 1
            if N >= n:
                continue
            tlog, G = log_inv_eps_q(q)
            lpref = math.log(2.0) + q * math.log(4.0)
            max_eta = (math.log(n) / math.log(N)) ** (1.0 / 3.0) - 1.0
            for i in range(1, 100):
                eta = max_eta * i / 100.0
                if eta <= 0 or eta >= 1:
                    continue
                M1 = N ** ((1.0 + eta * L / (L - 1.0)) ** 3)
                if M1 >= n:
                    continue
                log_d0 = (L - 1.0) * math.log(M1 / n) + n * math.log(M1) - math.lgamma(q + 1)
                m3 = solve_m((tlog + math.log(4.0) + lpref) * (G - 1.0), eta, L)
                if m3 is None:
                    continue
                m2 = solve_m((tlog + math.log(4.0) + lpref + m3 * alpha) * (G - 1.0), eta, L)
                if m2 is None:
                    continue
                m1 = solve_m((tlog + math.log(4.0) + lpref + (m2 + m3) * alpha) * (G - 1.0), eta, L)
                if m1 is None:
                    continue
                e0 = (m1 + m2 + m3) * alpha + log_d0
                margin = -e0 - (tlog + math.log(4.0))
                if margin > best:
                    best = margin
        if best < 0:
            failures += 1
        if best < worst[0]:
            worst = (best, N)
    print(f"Checked 7,601 points N in [1.900, 9.500]: failures={failures}, worst_margin=+{worst[0]:.4e} at N={worst[1]}")
