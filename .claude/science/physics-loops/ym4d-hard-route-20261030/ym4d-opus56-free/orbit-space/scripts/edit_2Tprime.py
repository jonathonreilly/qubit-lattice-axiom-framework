s=open('attack.md',encoding='utf-8').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:90])
    s=s.replace(a,b)
rep("space tori with sides in {2n, 4n} carries a gauge-invariant excitation of energy aE <= C/xi_a(beta). On that torus every margin satisfies 1 - theta <= C' beta/xi_a(beta), and log xi_a(beta)/beta -> 3 pi^2/11.",
    "space tori with sides in {2n, 4n} carries a gauge-invariant and CENTRE-NEUTRAL excitation (no electric flux) of energy aE <= C/xi_a(beta). On that torus every margin satisfies 1 - theta <= C' beta/xi_a(beta), also if the\nmargin inequality is asked for centre-neutral functions only, and log xi_a(beta)/beta -> 3 pi^2/11.")
i=s.index(" (2) Lemma 7.9 there at size 2n:"); j=s.index("Theorem 2T with tau = (2/beta)(1+o(1)) gives c <= aE/tau")
new=""" (2) Lemma 7.9 there at size 2n: D(2n)/16 <= F((2n)) <= sum of g(2n;w) over four such w. So g(2n;w) >= D(2n)/64 for one of them, that is 1 + S(2n;w) >= exp(D(2n)/64).
 (3) Neutral part. For k in {0,1}^3 let C_k change the sign of the links that cross the slices y_i = 0 with k_i = 1. C_k commutes with T and with gauge transformations, and T^t has a positive kernel, so Tr(C_k T^t) > 0 on gauge-invariant functions.
     The trace over the sector of electric flux e is (1/8) sum_k (-1)^(k.e) Tr(C_k T^t), so it is largest for e = 0, and the neutral trace is >= 1/8 of the whole. The lowest level is neutral. With S_0 = the sum over the other neutral levels:
     1 + S_0(t;w) >= (1 + S(t;w))/8. If lambda_2^0 is the second neutral eigenvalue, S_0(2n;w) <= (lambda_2^0/lambda_1)^n S_0(n;w) <= (lambda_2^0/lambda_1)^n exp(27 D(n)) by (1).
 (4) Theorem 7: D(n) -> DD(x), D(2n) -> DD(2x) as beta -> infinity (DD = the limit function); DD is finite and continuous, and DD(y) -> infinity for y -> 0. Choose x with DD(2x) >= 178 > 64 log 16. For large beta then 1 + S(2n;w) >= 16,
     so S_0(2n;w) >= 1 and n log(lambda_1/lambda_2^0) <= 27 D(n) -> 27 DD(x).
The test functions of Theorem 2T may be restricted to the neutral sector, because exp(sig Delta), W and Psi are centre symmetric. """
s=s[:i]+new+s[j:]
k=s.index("-"*100)
s=s[:k].rstrip("\n")+"\n"+"""- [B5] Corollary 2T' improved: the light state can be taken centre neutral (positivity of the twisted traces Tr(C_k T^t)). This removes the reservation "may carry electric flux" of the first pass.
"""+"\n"+s[k:]
open('attack.md','w',encoding='utf-8').write(s)
i=s.index("**Corollary 2T'"); print(s[i:s.index("## 7. The metric alone")])
