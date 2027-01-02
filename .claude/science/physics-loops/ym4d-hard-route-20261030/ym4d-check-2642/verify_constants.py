import math
from decimal import Decimal, getcontext

getcontext().prec = 80

def colored_partitions(n, q):
    dp = [0] * (n + 1)
    dp[0] = 1
    for k in range(1, n + 1):
        for _ in range(q):
            for s in range(k, n + 1):
                dp[s] += dp[s - k]
    return dp[n]

print("=== Appendix E (Theorem E1) Exact Log Checks ===")
for q_val in [1, 2, 3, 4, 5]:
    n_val = q_val + 1
    Dq = colored_partitions(n_val, q_val)
    G = n_val + Dq - 1
    kap = math.factorial(n_val) * math.comb(2 * q_val, q_val)
    def log_K(h):
        return math.log(1 + 2 * kap) + (Dq - 1) * math.log(1 + 2 * h)
    ell = math.log(4 * q_val * (q_val + 1))
    H = n_val + math.ceil(14.51 * n_val * (G ** 3) * ell)
    log_Kq = 1.0 + 6.0 * log_K(2 * G)
    log_inv_e1 = math.lgamma(n_val + 1) + 2.0 * log_K(2 * G)
    log_inv_e2 = n_val * math.log(2.0) + 3.13 * n_val * ell + math.lgamma(n_val + 1) + log_K(H)
    log_inv_e3 = 1.0 + log_Kq
    log_inv_eps = max(log_inv_e1, log_inv_e2, log_inv_e3)
    ratio_2H = 2.0 * H / (H - n_val)
    r1 = 1.0
    r2 = 1.0 + ratio_2H * r1
    r3 = 1.0 + ratio_2H * r2
    H_eta_122 = (H / (H - n_val)) * r2
    c_diff_ratio = (r3 * ell / (8.0 * (H - n_val))) * (16.0 * n_val * (G ** 3))
    log_lhs_step7 = 8.0 / (15.0 * n_val) + (math.lgamma(n_val + 1) + 3.0 * log_K(2 * G)) / n_val
    log_rhs_step7 = log_Kq / n_val
    print(f"q={q_val}: Dq={Dq}, G={G}, log(1/eps_q)={log_inv_eps:.2f}, 2H/(H-n)={ratio_2H:.6f} (<=2.05), r3={r3:.4f} (<=7.253), H*eta/ell={H_eta_122:.4f} (<=3.13), c_diff_ratio={c_diff_ratio:.4f} (<=1), step7_diff={log_lhs_step7 - log_rhs_step7:.2f} (<=0)")

print("\n=== Theorem E2(i) Check for q=2, M_1=2 ===")
# (s-1) log(3/2) >= log(1/eps_2) + 3 log 2 - log 2!
q_val = 2
n_val = 3
log_inv_eps2 = 237.882555 # from above
rhs_e2i = log_inv_eps2 + 3.0 * math.log(2.0) - math.log(2.0)
s_min = 1.0 + rhs_e2i / math.log(1.5)
num_shapes_q2 = math.comb(12 + 3 - 1, 3) # {1,...,12}^3 up to permutation
print(f"q=2, M_1=2: shapes={num_shapes_q2} (claimed 364), s_min={s_min:.2f} (claimed s >= 592)")
