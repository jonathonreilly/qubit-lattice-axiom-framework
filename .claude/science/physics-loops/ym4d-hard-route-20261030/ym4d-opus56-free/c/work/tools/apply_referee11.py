# one-time edit: referee 11 (Theorem 7), two minor points, and the new statement of Theorem 6 in q0.md
def rd(p): return open(p,encoding='utf-8').read()
def wr(p,s): open(p,'w',encoding='utf-8').write(s)
def sub(s,a,b):
    assert s.count(a)==1,(s.count(a),a[:80]); return s.replace(a,b)
p='anchor3/q7.md'; s=rd(p)
s=sub(s,"So there is k_0, depending on β_M, R, M_0 only, such that for k >= k_0 all smallness conditions of Sections 3 to 6 hold and the sum of all error terms in 7.2 is at most 1/100.",
"So there is k_0, depending on β_M, R, M_0 only, such that for k >= k_0 all smallness conditions of Sections 3 to 6 hold and the sum of all error terms in 7.2 is at most 1/100. We also take k_0 so large that for k >= k_0 the relations between the scales hold that 5.2 draws from (S3): k-1 >= b(k), 2^{b(k)} >= max(8,4k), 4M(k)² <= a_k² and a_k²/(4M(k)) >= β_0 (Lemma 4.1). They hold for large k, because 2^{b(k)} < 8k.")
i=s.index("- *What decides near the face.*"); j=s.index("- *Volumes.*")
s=s[:i]+"""- *What decides near the face.* Let 𝓕 be the set of the (β_M,β_T) with β_M > 0, β_T >= 0 for which the face model passes the box test in some box (R_0,R_0,M_0,M_0). 𝓕 is open in {β_M > 0, β_T >= 0}, because the test is continuous in the couplings (and if ε_f = 1/100 in some box, then ε_f <= 1/200 in the doubled box), and it contains the region of Theorem 2. By Theorem 7 the full theory has a gap at (β_L,β_M,β_T) for every (β_M,β_T) ∈ 𝓕 and all large finite β_L.
  𝓕 also contains points with β_T as large as one likes and a small β_M: at β_M = 0 the face model is a product of two-dimensional gauge theories in the planes (2,3), which pass the test in a box (1,1,M_0,M_0) with M_0 large enough, and this remains true for small β_M > 0. The question that is left is whether 𝓕 contains points with β_M and β_T both large. If so, there is a gap with all six couplings weak (and very unequal). It is a question on a two-dimensional spin system.
  By Theorem 4 all states of this system with static charges have a gap for every β_T, and by B.9 they contribute little in large boxes. So it is a question on its gauge invariant states. (That a gap of these states would put the point into 𝓕 is plausible, but I have not proved it; what Theorem 7 needs is the box test.) I do not know the answer.
"""+s[j:]
wr(p,s)
p='anchor3/q0.md'; s=rd(p)
i=s.index("**Theorem 6 (the box test also gives an area law).**"); j=s.index("**Theorem 7 (a gap on the face")
s=s[:i]+"""**Theorem 6 (the box test also gives an area law).** Let d = 3 or 4, arbitrary couplings β_{μν} >= 0, and let n be a box with ε(n) <= 1/100. Then the torus states converge on all local gauge invariant observables to one limit state when the sides go to infinity with bounded ratios. The limit does not depend on the box that passes the test. It has the gap of Theorem 1, and in it every rectangular Wilson loop with sides T, R in a coordinate plane (μ,ν) satisfies
|<½ tr U_C>| <= e^{-σTR} with σ = log(1/(50 ε(n)))/(2n_μn_ν) >= 0.34/(n_μn_ν).
The test also gives confinement at the temperatures 1/(2^k n_μ), k >= 1, with the same σ. Theorem 1 and Theorem 6 hold for other compact groups as well, the area law then for loops in representations that are not trivial on the centre (C.8), for example for SU(N) and the defining representation, or for SU(2) and half-integer spin.
So in the region of Theorem 3 there is an area law in every coordinate plane, and for the isotropic theory the test at one box gives the gap and the area law together. The precise statement and the proof are in Appendix C. Theorem 6 does not make the test easier to verify.

"""+s[j:]
s=sub(s,"So a gap with all six couplings weak (and very unequal) would follow from the box test for a two-dimensional spin system at large β_M and β_T; by Theorem 4 only its gauge invariant states are in question.",
"So a gap with all six couplings weak (and very unequal) would follow from the box test for a two-dimensional spin system at one point with β_M and β_T both large. By Theorem 4 only the gauge invariant states of this system are in question. I do not know whether such a point exists.")
wr(p,s)
print("ok")
