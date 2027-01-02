# Referee 12: report on Theorem 6 (Appendix C, version 7)

(Fresh subagent, did not see the reasoning; it read only `text.md` of this directory. Saved from its final message.)

## Verdict

**Theorem 6 is proved as written**, for d = 3 and d = 4, and with the changes of C.8 for general compact groups. I found no step that fails: no FATAL finding and no GAP. The five findings are MINOR. The first is a side remark that is wrong because it says too little: the area law on equal-sided tori follows at once from the text's own lemmas.

## Findings

**1. MINOR: wrong side remark, C.4, "Why this shape of box".**

The text says the transverse sides "have to grow like the area A" and that with four equal sides "the area law would be lost in the first step". C.0 says the equal-sided case "is not proved here". In fact, for every k >= 1:

o(2^k n) <= q^{2^{2k-1}}, which is e^{-σ_01·4^k n_0 n_1} for q = 50ε(n).

*Proof for odd k = 2k_0+1 >= 3.*
- [k_0,k_0;k,k] is already a box of C.4, so o <= 0.01 q^{2^{2k_0-1}}.
- Now double only directions 1 and 0 alternately, for j = k_0,…,k-1, by C.1 (c). This has no additive error.
- C.3 (c) gives d_1[j,j;k,k] <= 0.0041·4^{k-j-1}q_j and d_0[j,j+1;k,k] <= 0.0201·4^{k-j-1}q_j.
- Hence log o[j+1,j+1;k,k] <= 4 log o[j,j;k,k] + 0.0283·4^{k-j-1}q_j.
- The errors add up to less than 0.5. The gain from the factor 0.01 is 4.6·4^{k-k_0}.

*Other k.*
- For even k = 2k_0+2 >= 4, do one transverse doubling first. It gives o <= 0.11 q^{2^{2k_0-1}}, and the errors are below 7.3 against a gain above 140.
- For k = 1, 2, start from o <= 0.54 d_1.

*Consequences.*
- C.5 (b) then gives |<½ tr U_C>| <= 8^{T/(2^k n_0)} e^{-σ_01 TR} on the torus 2^k n itself, for T < 2^k n_0 and R <= 2^{k-1}n_1.
- The same argument gives o[k,m;m,m] <= q^{2^{k+m-1}} for m >= max(2k, k+2).
- So (b) and (c) follow directly on the natural tori, and (b3) is not needed. The long boxes are needed only for the induction in C.4.

**2. MINOR: C.0 (4) and C.9, shape of the spatial torus.**

"The test must then fail for every box n" compares the state in (c), defined along sides 2^m n_i, with whatever spatial tori Borgs and Seiler use. C.9 admits that other shapes were not examined.

Repair: repeat C.6 (c) with i, j restricted to the directions ≠ μ, and with x_K from C.3 (a) in place of ε(2^K n). This gives the same limit for all shapes whose other sides have bounded ratios.

**3. MINOR: C.0, heuristic remark.**

"About 2e^{-2σ n_μ n_ν}" omits the number of parallel flux lines, Π_{l≠μ,ν} 2n_l. For example, for Z_2, d = 4, n = (1,1,1,1) with one dominant coupling, ε ≈ 8W(1,1)², not 2W(1,1)². This changes only an additive constant in the logarithm.

**4. MINOR: C.6 (c), "Dyadic sides".**

- d_j(E_i[e']) is reached from the lowered box by e_j-1-K doublings. So 1.2 (c) must be iterated, or used once and followed by (Cb).
- The displayed bound for A_0(k,c) holds only once its right side is <= 1/10, that is, for large k.
- Both points are harmless.

**5. MINOR: C.0 (2).**

10^{-3}/β_L is "of the order" of 3/(2β_L) only as a power of β_L. The constant is about 1400 times smaller.

The remaining comments in C.0 are correct as worded, given the cited results. That covers the telescoping identity for Φ(D), the bound in physical units, the numbers in (2), and the logic of (3).

## Checked by hand

- **Section 1:** 1.1–1.5 and every constant and index in the proof of Theorem 1.
- **C.1:** the twist in all directions, including sides 1 and 2, and Lemma C.1 (a)–(d) with the convexity step.
- **C.2 and C.3:** which numbers enter each maximum, the case m = k-1, and the exchange of directions 0 and 1.
- **C.4:** every pair (k,m) is reached, B' is a box of the hypothesis, p-m'-1 = k, and p-1 >= m.
- **C.5:** the Hölder exponents, M†M = 2, and the order of A_0 and A_R.
- **C.6 and C.7:** the boxes N^-, inequality (Cc), the recursion for A_l, and independence of the limit from n.
- **C.8:** the sectors for general N, complex twisted weights in (d), and the prefactors 3 and δ².

## Checked by program

- **Bounds from the lemma rules only.** I closed the rules mechanically over all exponent boxes (d = 3 up to 16, d = 4 up to 12). All bounds of Theorem 1, C.3, C.4, C.6 (b1)–(b3) and the dyadic part of (c) hold. A replay of the text's own route up to k, m = 40 made 2.8 million checks without a violation.
- **Trace formulas against brute force.** I used Z_2, Z_3, Z_4 in d = 3 and Z_2 in d = 4, with sides 1–4 and random anisotropic couplings. This covered Z in all directions, the twisted Z, the loop formula of C.5 (b), and c_R computed both ways. Agreement is 5e-11 or better.
- **Non-abelian ordering in C.5 (b).** With the group Q_8 and T = 2, 3, the operator formula agrees with enumeration to about 10 digits.
- **Lemmas 1.2, 1.3, C.1 and (Cc)** on exact d = 3 spectra of Z_2, Z_3, Z_4: about 28,000 checks of (Cc) and 150–3700 of each other inequality, no violation. C.6 (a) (Z_2 only): 27,000 checks, no violation.
- **Attempted refutation.** I maximised rigorous Griffiths lower bounds on infinite-volume Wilson and Polyakov loops against the claimed bounds, over anisotropic Z_2 couplings that pass the test.
  - Boxes: ten shapes in d = 3 (nine fully covered for Polyakov loops), and (1,1,1,1) in d = 4 for Wilson loops.
  - No violation. The largest log-ratio per unit area was -0.66 (d = 3) and -2.99 (d = 4).
- **Consistency with known transitions.** In isotropic 3d Z_2, the eight boxes tried pass only for b <= 0.119, far below the transition at 0.7614. At b = 0.77 all eight fail, as C.0 (3) requires.
- **Finding 1:** checked for k <= 60 and ten values of q.

## Not checked

- The content of any cited paper.
- Theorem 3 and Section 7, that is, the input to C.0 (2).
- The statements about the project record: Theorem F, Lemma TD, (TUBE'), (TS-theta). They are not defined in the text.
- No numerics for SU(2) or U(1) themselves, and none in d = 4 beyond tiny tori.
- For C.6 (c) with arbitrary sides, only (Cc) was tested numerically. The rest is by hand.

## Stronger or simpler versions

1. **Equal-sided tori:** finding 1.
2. **C.1 (d) can be sharpened.** Apply 1.2 (c) to T_i^tw. If d_i(n) + g(E_i n) <= 1/10, then g(E_i² n) <= 2g(E_i n) + 0.6(d_i(n) + g(E_i n))². The factor 3 becomes 2 and the error becomes quadratic. About 2900 checks on exact spectra gave no violation.
3. **The 50 in σ_μν (not in m_i) is far from needed.** Closing the text's own rules, for ε between 10^{-5} and 10^{-2}, gives about 15 (d = 4) and 2.6 (d = 3) in its place. With item 2 it becomes about 7 and 2. At ε = 1/100 and d = 4, log(1/(50ε)) = 0.69 is replaced by about 1.9 or 2.6. This is program evidence up to k = 6, not a written proof.
4. **(c) holds for every sufficiently large even L, not only L = 2^k n_μ.** By C.6 (c), and because S_i decreases in the side i, ε(n') -> 0 uniformly over boxes n' with 2^k n_μ <= n'_μ <= 2^{k+c} n_μ. So the theorem applies to n' with n'_μ = L/2, with σ computed from n'.

**Published results.** I know of no published theorem that contains Theorem 6; this is from memory, without a search. The ingredients are known:
- the electric-flux inequality ('t Hooft; Tomboulis–Yaffe);
- the functional in C.0 (1), which is the logarithm of the "number of phases" ratio Z(L)^{2^d}/Z(2L) used by Borgs and Kotecký in finite-size scaling.

My programs are in `work/referee12/scratch`. The main ones are `closure.py`, `path.py`, `equal2.py`, `direct_c.py`, `improve2.py`, `bf.c`, `q8.c`, `lem.c`, `c6a.c`, `refute.c` and `z2d4.c`. text.md was not modified.
