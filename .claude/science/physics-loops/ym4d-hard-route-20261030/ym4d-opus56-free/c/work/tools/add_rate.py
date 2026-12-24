# one-time: explicit rate in Theorem 6 (a), and the exchange of the limits volume -> infinity and cutoff -> 0
def rd(p): return open(p,encoding='utf-8').read()
def wr(p,s): open(p,'w',encoding='utf-8').write(s)
def rep(s,a,b):
    assert s.count(a)==1,(s.count(a),a); return s.replace(a,b)
s=rd('anchor3/s1.md')
s=rep(s,"If all sides N_μ go to infinity, in whatever way, then <F>_N converges. The limits define one state <·>_∞.",
 "If all sides N_μ go to infinity, in whatever way, then <F>_N converges. The limits define one state <·>_∞. The rate does not depend on the couplings: if K >= 4, N_μ >= 2^Kn_μ for all μ, |F| <= 1, and F depends only on links in 2^{K-1}n_i successive steps of each direction i, then |<F>_N - <F>_∞| <= 4^d 2^{-2^{K-1}}.")
s=rep(s,"the string tension in physical units, σ/a², stays >= 0.34/ℓ².",
 "the string tension in physical units, σ/a², stays >= 0.34/ℓ². The infinite volume limit is then uniform in the cutoff, by the rate in (a). So if F_a are gauge invariant observables, |F_a| <= 1, in a region of fixed physical size, and <F_a> has a limit a → 0 on the torus of side 2^kℓ for every large k, then <F_a>_∞ has a limit too, and it is the limit k → ∞ of the limits on the tori: the limits a → 0 and volume → ∞ can be exchanged.")
a="so that u = ε(2^{K-1}n) <= q_{K-1}/50. For large K (depending on n and on the support of F) it says that |<F>_N - <F>_{2^Kn}| <= 25·4^d ε(2^{K-1}n) sup|F| for all boxes N with N_μ >= 2^Kn_μ for all μ. The right side goes to 0 as K → ∞. So the numbers <F>_{2^Kn} form a Cauchy sequence. Let <F>_∞ be its limit. Then <F>_N → <F>_∞ when all sides of N go to infinity, in whatever way."
b="so that u = ε(2^{K-1}n) <= q_{K-1}/50 <= 2^{-2^{K-1}}/50. For K >= 4 this is at most 4^{1-d}/100. So if |F| <= 1 and F depends only on links in 2^{K-1}n_i successive steps of each direction i, then |<F>_N - <F>_{2^Kn}| <= 25(4^d-1)u <= ½4^d2^{-2^{K-1}} for all boxes N with N_μ >= 2^Kn_μ for all μ. The right side goes to 0 as K → ∞. So the numbers <F>_{2^Kn} form a Cauchy sequence. Let <F>_∞ be its limit. Then <F>_N → <F>_∞ when all sides of N go to infinity, in whatever way, and the rate in (a) holds, because <F>_N and <F>_∞ both differ from <F>_{2^Kn} by at most ½4^d2^{-2^{K-1}}."
s=rep(s,a,b)
wr('anchor3/s1.md',s)
b=rd('brief_section.md')
b=rep(b,"So if your test holds at one fixed physical size along a sequence of cutoffs, both stay positive in physical units along that sequence.",
 "So if your test holds at one fixed physical size along a sequence of cutoffs, both stay positive in physical units along that sequence. The infinite volume limit is then also uniform in the cutoff (explicit rate), so it can be exchanged with the limit a -> 0.")
wr('brief_section.md',b)
l=rd('log18.md')
l=rep(l,"  *Lean.* The two Lean files now also contain (Ce)",
"""  Added after the text went to the referee of version 9: the explicit rate in Theorem 6 (a), which is C.6 (b) with its constants inserted, and the remark in C.0 (1) that the limits of infinite volume and of vanishing cutoff can be exchanged once the test holds along the cutoffs.
  *Lean.* The two Lean files now also contain (Ce)""")
wr('log18.md',l)
print('ok')
