import io
P='work/new/'
def rd(f): return io.open(P+f,encoding='utf-8').read()
def wr(f,s): io.open(P+f,'w',encoding='utf-8').write(s)
def sub(s,a,b,n=1):
    assert s.count(a)==n,(s.count(a),a[:90])
    return s.replace(a,b)
# --- Section 0
s=rd('sec0.md')
s=sub(s,"The two-point function of tr F^2 on the thin twisted torus: at distances between s and Ks it is, uniformly in the cutoff, that of three free gluons whose momenta are shifted by the twist, up to a factor that tends to 1 for B -> infinity.",
"The two-point function of tr F^2 on the thin twisted torus, for separations between s and Ks along a direction of the base: uniformly in the cutoff it is a constant times that of three free gluons whose momenta are shifted by the twist, up to a factor that tends to 1 for B -> infinity. (The constant is the normalisation of the field. It does not depend on the distance; it may depend on the cutoff, within fixed bounds.)")
wr('sec0.md',s)
# --- Appendix B
s=rd('appB.md')
s=sub(s,"this section finds the connected two-point function at distances comparable with the thin side. Up to a factor 1 + o(1) for B -> infinity it is that of free gluons, uniformly in the cutoff.",
"this section finds the connected two-point function for separations along a direction of the base that are comparable with the thin side. Uniformly in the cutoff it is that of free gluons, up to a normalisation constant, which does not depend on the distance but may depend on the cutoff, and a factor 1 + o(1) for B -> infinity.")
s=sub(s,"r_i depends on the links that start in a support S_i, and S_i contains 0. There are numbers e_i >= 0",
"r_i depends on the links that start in a support S_i, and S_i contains 0; it is three times continuously differentiable at all fields without flags in S_i. There are numbers e_i >= 0")
s=sub(s,"`supBounds`, `dirBound` in `RG/Masks.lean`. The exponent p_0","`Regular`, `supBounds`, `dirBound` in `RG/Masks.lean` (differentiability is the field `smooth` of `Regular`). The exponent p_0")
s=sub(s,"Let J_0 >= 7, let s be as in Theorem 8 and s >= L^{40}, and let O_N(x) be normalised at level zero.",
"Let J_0 >= 7, let s be as in Theorem 8 (so s >= L^{40}), and let O_N(x) be normalised at level zero.")
s=sub(s,"and G(t) = S(O(x) O(x + t e_3)) - S(O(x))^2. Then G(t) > 0 for all t > 0, and G(t) = int e^{-tE} drho(E)",
"and G(t) = S(O(x) O(x + t e_3)) - S(O(x))^2. For large B, G(t) > 0 for all t > 0, and G(t) = int e^{-tE} drho(E)")
s=sub(s," The proof of (B.21) uses of a function O_i only that it depends on the links in one cell, and C_3 <= B^C.",
" The proof of (B.21) uses of a function O_i only that it depends on the links in one cell, and of the mesh only that s/ell is an even integer; here s/ell = 2. So (B.21) holds here for all N >= 1, with C_3 <= B^C.")
s=sub(s," In particular G(t) = |v_y|^2. By (a) and (B.23) G(t) is positive for integers t >= s: use (a) for the N of the subsequence and let N -> infinity. So v_y is not 0 for y_3 = t/2, and then v_y is not 0 for every y_3 > 0,",
" In particular G(t) = |v_y|^2. By (a) with K = 1 and (B.23), G(s) > 0 if B is large: use (a) for the N of the subsequence and let N -> infinity. So v_y is not 0 for y_3 = s/2, and then v_y is not 0 for every y_3 > 0,")
s=sub(s,"Its connected two-point function is positive, at distances comparable with s it is that of three free gluons with shifted momenta, and it decays at the rate (1 + o(1)) 2 pi/(2s), the energy of two gluons.",
"Its connected two-point function, for separations along a direction of the base, is positive; at distances comparable with s it is a constant times that of three free gluons with shifted momenta, up to a factor 1 + o(1); and it decays at the rate (1 + o(1)) 2 pi/(2s), the energy of two gluons.")
s=sub(s,"(B.22) determines the two-point function only up to a factor 1 + o(1).",
"(B.22) determines the two-point function only up to the number w_N, which lies in [c_2,C_2] and may depend on N, and up to a factor 1 + o(1). (w_N is a function of the coefficients of the rows at level zero. If (CONV) is used for this calendar too, they converge, and only the factor 1 + o(1) is left.)")
# B.13, Step 5: finite N, one level for all factors
s=sub(s," For w in WW_+ and large N the function w, with the conditional means put in, is a bounded, local, gauge-invariant function of U_N. So the proof of (c) of Corollary 8.2 applies to it",
" Let w be in WW_+. Lift all its factors of the second kind to one level M, as above; this does not change [w]_0, and now ta_t w is the translate of w for the multiples t of 2/d_M, also with the conditional means of a finite N put in. For large N the function w, with these means, is a bounded, local, gauge-invariant function of U_N. So the proof of (c) of Corollary 8.2 applies to it")
s=sub(s,"for all large N and all multiples t >= 0 of 2/d_M, M the largest level that occurs in w; for products of local fields","for all large N and all multiples t >= 0 of 2/d_M; for products of local fields")
wr('appB.md',s)
# --- Section 5: growing base
s=rd('sec5.md')
s=sub(s,"*Proof.* The proof is the same. The volumes are at most 4 k^2 s^4 <= s^5, and powers of k are absorbed in s^C. These are the places where something changes.",
"*Proof.* The proof is the same. The volumes are at most 4 k^2 s^4 <= s^5. In several places a constant C becomes C k^C, which is absorbed in s^C: the bound for the sides, the upper bound for |t om|^2 and the numbers C s^4 tau in Step 2 (f), the constants in Proposition 2.2. Besides, these are the places where something changes.")
wr('sec5.md',s)
# --- Section 9
s=rd('sec9.md')
s=sub(s,"Theorem 11 on the two-point function of tr F^2 uses (INS), the exact formula for insertions at level zero.",
"Theorem 11 on the two-point function of tr F^2 (for separations along a base direction, and up to a normalisation constant) uses (INS), the exact formula for insertions at level zero.")
wr('sec9.md',s)
# --- referee log
s=rd('sec7.md')
if not s.endswith('\n'): s+='\n'
s+="""
**Round 16, on Section B.14.**

Theorem 11 (the two-point function of tr F^2), the remark on a growing base in Section 5.3 and the repaired proof of Theorem 10 (c) were read by one referee, the transcription (INS) by another. Both were fresh subagents.

*Referee T* (files in `work/refT/`; asked for the first step that does not follow, for wrong uses of the inputs, for false consequences, and for numerical tests). Verdict: no step fails. His points, all accepted:
1. An overclaim in the headline: (B.22) contains the number w_N, so the two-point function is that of free gluons only up to a constant that may depend on the cutoff. The dependence on the distance and all of part (b) are not affected. Corrected in Section 0, in the introduction of B.14 and in its Remarks 1 and 3.
2. The theorem is about separations along a direction of the base. This is now said where the result is summarised.
3. In B.13, Step 5, the inequality for finite N holds as written only if all blocked factors of a word belong to one level. Repair: lift them to one level first.
4. Step 2 (a) of B.14 needs that the r_i are twice continuously differentiable. The source has this (field `smooth` of `Regular`); it is now part of (INS).
5. "G(t) is positive for integers t >= s" is more than (a) gives. The value t = s is enough.
6. In the remark on a growing base the list of the places that change was incomplete (powers of k that are absorbed in s^C).
7. (B.21) is used for a mesh of side s/2 and for functions that are not local fields; one sentence on this was missing.
His tests: (B.23) for s up to 64; Claim 2 and (B.26) in a finite box with W not a multiple of 1 and random gauge-invariant forms (the quotient minus 1 goes from 3.4 at s = 4 to 0.07 at s = 16 for radius 1); the identity of the tree gauge; the chessboard step in (B.27) in 24 Ising models; the sums over grids for growing k; a Monte Carlo run for N = 0 on 4x4x8x8 at beta = 200, where the covariance divided by the prediction is 0.989, 0.989 and 0.969 (error 0.02) at t = 0, 1, 2. No contradiction.
Not checked by him: (INS), (FB), (CONV) and Theorem R against the source; Theorems 1, 2 and 8 and Sections B.3 to B.9 beyond what is used here.

*Referee V* (files in `work/refV/`; asked to compare every clause of (INS) with the Lean source). Verdict: a fair reading; no clause is contradicted or unsupported. Two of the clauses need a short step that is mine: real parts of the r_i, and the mixed derivative as the mean of two ordered ones. One reference was wrong: for reference levels 0 the bounds (FB) do not come from the structure `Jewel`, whose reference levels are >= 1, but from the theorem `genuine` for every `Run`. Corrected; I looked up the lemmas that he names. He found no `sorry` and no axiom under `YM/` by a text search. Not checked by him: the proofs of the lemmas; nothing was compiled.
"""
wr('sec7.md',s)
print('ok')
