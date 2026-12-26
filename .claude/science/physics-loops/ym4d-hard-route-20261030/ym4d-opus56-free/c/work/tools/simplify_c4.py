# one-time edit: new proof of Proposition C.4 (one induction on k+m, all p together)
import sys
p='anchor3/s1.md'
s=open(p,encoding='utf-8').read()
i=s.index('*Proof.* d = 4; for d = 3 there is one transverse step instead of two, and the errors are smaller.')
j=s.index('**C.5 Lemma (Wilson loop and odd part on one torus).**')
new='''*Proof.* d = 4; for d = 3 there is one transverse step instead of two, and the errors are smaller. The claim is symmetric in the directions 0 and 1, so let m >= k. The proof is by induction on k+m; for given k and m all p are treated together. Put Q := q^{2^{k+m-1}}, the power in the claim.

*Start: k = m = 1.* By C.1 (b), 1.2 (b), (c) and C.3 (a), (c),
o[1,1;1,1] <= 0.54d_0(2n) <= 0.54·0.6ε(n)² <= 0.01q², o[1,1;2,2] <= 0.54d_1[1,1;2,2] <= 0.54·0.004q_1 <= 0.01q², o[1,1;3,3] <= 0.54d_1[1,1;3,3] <= 0.54·0.0041·4q_1 <= 0.01q².

*Step.* Let k+m >= 3. Then m >= 2 and m' := m-1 >= max(1,k-1).

(i) *Doubling of direction 1.* Let max(k,m) <= p' <= k+m. Then max(k,m') <= p' <= k+m'+1, so the claim is known for B' = [k,m';p',p']: o(B') <= 0.01q^{2^{k+m-2}}. By C.3 (c) with m' in place of m (the larger of the two constants covers both cases)
d_1(B') <= 0.0201·4^{p'-m}q_{m'} <= 0.0201·4^{m'+1}2^{-2^{m'}} <= 0.0201·4 <= 0.1,
because p'-m <= k <= m = m'+1, q_{m'} <= 2^{-2^{m'}}, and 4^l <= 2^{2^l} for l >= 1. So C.1 (c) gives
(Cd) o[k,m;p',p'] <= e^{0.1}(0.01q^{2^{k+m-2}})² <= 1.2·10^{-4}Q.
This is more than the claim for p = p'. So the claim holds for all p <= k+m.

(ii) *The case p = k+m+1.* Put p' = k+m. By (Cd) and C.1 (a), g[k,m;p',p'] <= 2.7·10^{-4}Q. Now double the directions 2 and 3. Let y_l be the numbers of C.3 (b). By C.1 (d) for direction 2 and then for direction 3,
g[k,m;p'+1,p'] <= 3g[k,m;p',p'] + d_2[k,m;p'-1,p'] <= 3g[k,m;p',p'] + y_{p'-1},
g[k,m;p'+1,p'+1] <= 3g[k,m;p'+1,p'] + d_3[k,m;p'+1,p'-1] <= 9g[k,m;p',p'] + 3y_{p'-1} + 2.006y_{p'-1};
the last bound is Lemma C.2 for 𝓓 = {2,3} with s = 1. Since p'-1 = k+m-1 >= m, y_{p'-1} <= 0.001q_{p'-1} = 0.001Q. So
o(B) <= g(B) <= (9·2.7·10^{-4} + 0.0051)Q <= 0.01Q. ∎

*Formal check.* The inductions in C.2, C.3 and C.4 and the iteration of Theorem 1 are also written in Lean 4 (`work/lean/AreaLawInduction.lean` for d = 4, `AreaLawInduction3.lean` for d = 3), for functions with values in an arbitrary linearly ordered field, with Lemma 1.2 and Lemma C.1 as hypotheses. Both files compile and use only the standard axioms of Lean.

*Where the errors come from.* A doubling of a transverse side has an additive error of about e^{-c·(transverse side)}, and this error must not exceed the bound e^{-σA} for the area A at that moment. In the proof transverse sides are doubled only in (ii), when they are already as large as 2^{k+m}n_i. All smaller transverse sides, among them those of the tori 2^kn, come from (i): there a side of the plane section is doubled at fixed transverse sides, and this has no additive error. If one starts with the box n and doubles all sides in turn, the errors are about e^{-c'√A}, and one gets no area law in this way.

'''
s=s[:i]+new+s[j:]
open(p,'w',encoding='utf-8').write(s)
print('done', len(s))
