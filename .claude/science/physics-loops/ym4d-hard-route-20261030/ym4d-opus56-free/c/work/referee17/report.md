# Referee 17: C.6, C.7, Consequence (1), long transverse sides (narrow reading, version 9)

(Final message of a fresh referee who saw only `work/referee17/text.md`. Saved as received.)

**VERDICT: proved after minor corrections.**

Theorem 6, Lemma C.6, C.7 (a)–(c), the spatial-loop remark and Consequence (1) follow from the given material with the stated constants. The first step that does not follow is the last sentence of the very last remark (point 1 below). It lies outside the theorem and one line repairs it.

## FATAL ERRORS / GAPS

None.

## MINOR POINTS

1. **End of C.7, last sentence:** "per unit of transverse length it stays exponentially small in the area of the plane section".
   - The displayed inequality g(M') <= (M'/M − 1)(g(2M) + S_i(M)) is correct, but this sentence does not follow from it. S_i(M) is controlled by the length M, not by the area.
   - Example: SU(2), d = 4, only β_01 = β_23 ≠ 0. Then S_2(M) = (Σ_l r_l^{M n_3})^{n_0 n_1} − 1 with r_l = I_l(β)/I_1(β). At fixed M this grows with the area n_0 n_1.
   - Numbers: n = (1,1,1,1), ε = 10^-6, torus 2³n, 2M = 8. Here e^{-σA} = 2.3·10^-138, but S_2(M) = 2.2·10^-109.
   - I have no counterexample to the sentence itself, only to the inference.
   - *Correction:* for the plane section 2^k n_0 × 2^m n_1 take M = 2^{k+m} n_i, and for d = 4 the other transverse side 2^{k+m+1} n_j. C.4 with p = k+m+1 gives g(2M) <= 0.022 q^{2^{k+m-1}}. C.3 (b) gives S_i(M) <= 1.7·10^-6 q_{k+m}. Hence g(M') <= 0.023 (M'/M − 1) e^{-σA} for all integers M' >= 2^{k+m+1} n_i.
   - For shorter transverse sides the text proves the area bound only for dyadic ones (max(k,m) <= p <= k+m+1). Say so.
   - If both transverse sides are long, use log(1+S_i(M)) in place of S_i(M). The proof gives this anyway.

2. **C.7 (b), "0.01(1+S_0(N)) <= 1":** no reason is given. Add: by 1.2, S_0(2^k n) <= 0.54·0.6·ε(2^{k-1}n)² <= 4·10^-5 for k >= 1.

3. **C.6 and Theorem 6 (a), "links in t successive steps of direction i":** this is not defined in the extract. The proof is correct for the links U_i(x) with a <= x_i < a+t together with U_ν(x), ν ≠ i, a <= x_i <= a+t (t steps, t+1 slices). State this.

4. **C.6 (b), k >= 2:** two hypotheses for N^{(1)} are used silently. They are u(N^{(1)}) <= u/2 <= 4^{1-f}/100, and locality, since N°_i <= N^{(1)}_i. Both hold; add half a line.

5. **C.6 (a):** the letter f denotes both <Ω,AΩ>λ_0^{-t} and the number of free directions. Rename one.

6. **C.7 (c), Step 2, "as in (ii) of the proof of C.4":** this recursion is used twice and should be a numbered formula: g[·;p+1,p+1] <= 9g[·;p,p] + 5.006 y_{p-1}. I derived it from C.1 (d), used twice, together with d_3[·;p+1,p−1] <= 2y_{p-1} + 0.6y_{p-1}².

7. **Spatial-loop remark:** "the lemmas … hold for it" is asserted, not shown. It is true (item 5 below). Better: state C.3 and C.4 for a general set of scaled directions.

8. **ε(n) = 0:** this occurs only for β ≡ 0. If β_{μν} > 0, then T_μ is non-zero on the odd functions, so o > 0, S_μ > 0 and ε > 0. The case is consistent but trivial; say so.

9. **Theorem 6 (a):** K should be called an integer. The rate depends on the couplings through the choice of n. For d = 4, K = 4 the bound is just 1.

10. **Consequence (1):** "area law on the tori 2^k D" holds only in the sense of (b), that is T, R <= 2^{k-1}D with prefactor 3. Delete "the function in which the problem was posed to me".

## WHAT I CHECKED

I recomputed all constants of 1.2, C.1, C.2, C.6 and C.7 with exact rationals (exp and log in floating point). None fails.

**1. C.6**
- (a): |r − f s'|/(1+s') <= s+s' <= 2s for both sides, so 4S_i(N^-) is right.
- (b), k >= 2:
  - The claim is available for N^{(1)} with k−1, because the ratios to N^{(1)} are half as large.
  - The side to be doubled is 2N°_i, which is even. N^- is exactly N°(i,S) with |S| = s.
  - The cost is 2.16·15.246u = 32.93u. For f = 1 only 2.16u is needed, against 37.5u available.
- (b), k = 1:
  - 1.3 gives d_j(M) <= u + 0.3u². So S_j(M) <= 0.542u and S_j(E_iM) <= 0.0033u, and (Cc) gives u(N°°) <= 3.12u <= 4u.
  - An odd N_j is harmless, because direction j is never halved afterwards.
  - The sum 2.16u + 25(4^f − 4)u is at most 25(4^f − 1)u.

**2. C.7 (a)**
- u <= 2^{-2^{K-1}}/50 is at most 4^{1-d}/100 for K >= 4. K = 3 fails: 1/800 against 1/1600 (d = 3) and 1/6400 (d = 4).
- 25(4^d−1)/50 = 31.5 <= 32 and 127.5 <= 128. The Cauchy argument, independence of n and invariance are correct.

**3. C.7 (b)**
- 2^{2k-1} = N_0N_1/(2n_0n_1), 2.2·0.01 = 0.022 <= 0.03, and 8^{1/2} = 2.83 < 3.
- Flux: λ_-^{N_0} <= Tr_odd T_0^{N_0} = o(1+S_0)λ_0^{N_0}. Taking the root gives e^{-σN_1}.

**4. C.7 (c)**
- Step 1: 2(0.004+0.0108)+0.0044 = 0.034; y^L constants 0.00296 and 2.2·10^-5; v constant 0.0353.
- Step 2: with L = (1+s)2^k n_0 the exponent is (1+s)2^{2k-1} = 2^{k-1}L/n_0. The constants are 0.0363, e^{0.144}·0.037² = 0.00158, and 0.0326 <= 0.037.
- Step 3: 2^{m-1}(L/n_0)·R/(2^m n_1) = LR/(2n_0n_1), and likewise with T for rectangles. C.6 (b) applies with f = d−1.

**5. Spatial loops**
- d = 3 (two free directions): o[1,1] <= 0.54·0.6ε'² and o[k,m] <= o[k,m−1]² e^{0.02}.
- d = 4: this is the d = 3 version of C.3 and C.4, with constants no larger.
- log(1/(50·0.035/4))/2 = 0.4133, and 2^k D <= L gives 0.41/L².

**6. Consequence (1)**
- The telescoping identity is correct, and σ >= (log 2)/2/D² = 0.3466/D².
- Exchange of limits: |<F_a>_{2^kℓ} − <F_a>_∞| <= δ_k uniformly in a, so limsup − liminf of <F_a>_∞ is at most 2δ_k → 0. The stated hypotheses suffice once the region is no larger than 2^{k-1}ℓ.

**7. Long transverse sides**
- The inequality is re-derived and sharp (equality at M' = 2M in the one-plane theory). For the closing sentence see minor point 1.

**8. Theorem 6 against its proof**
- Hypotheses, quantifiers, constants and the case ε(n) = 0 agree with what is proved.

**Numerical tests.** "Ratio" means left side / claimed bound, and no violation was found.

*SU(2), only β_01, β_23 ≠ 0, exact.* 1020 coupling sets with d = 3 and 4 and sides 1 to 41, including odd and very unequal ones:

| Claim | Cases | Worst ratio |
|---|---|---|
| (b) loops, finite volume | 283,557 | 0.33 |
| (b) loops, infinite volume | 1,020 | 0.997 |
| (b) twist | 3,989 | 0.0034 |
| (b) flux energy | 4,080 | 0.88 |
| (c) line pairs | 24,480 | 0.11 |
| (c) rectangles | 521,448 | 0.993 |
| (Cf) | 11,453 | 0.043 |
| C.6 (b), f = 1–4, separate run | 4,812 | 0.0017 |

The value 0.997 means the exponent σ cannot be improved in general.

*Z₂ gauge theory, d = 3, three interacting couplings.* Solved exactly through its dual and validated by brute force on 11 cases:

| Claim | Cases | Worst ratio |
|---|---|---|
| Twist | 2,010 | 0.0034 |
| Flux energy | 1,550 | 0.17 |
| Loops on 2n | 2,736 | 0.17 |
| C.4 | 11,634 | 0.020 |
| C.5 (a) | 11,932 | 0.71 |
| C.5 (b) | 54,146 | 0.85 |
| (Cf), including odd L | 3,330 | 0.011 |
| Reduced theory (spatial loops) | 1,330 | 0.006 |
| (c) at transverse size 24×(2 to 4) | 1,936 | 0.28 |

*Ising tori, 2D and 3D, with field.* About 98,500 boxes with sides up to 257, using the exact supremum over |F| <= 1:

| Claim | Worst value found | Claimed bound |
|---|---|---|
| C.6 (b), sup|ΔF|/u, f = 1 | 0.30 | 75 |
| C.6 (b), sup|ΔF|/u, f = 2 | 0.40 | 375 |
| C.6 (b), sup|ΔF|/u, f = 3 | 0.30 | 1575 |
| u(N°°)/u (3,864 cases) | 1.75 (1.98 in the SU(2) model) | 4 |
| (Cc), ratio (47,361 cases) | 1.000 | 1 |

*Other searches*
- Adversarial positive matrices for C.6 (a), 1.2 million evaluations: supremum of |ΔF|/S_i(N^-) = 1.000, claimed 4.
- Final remark: 10,322 cases, worst ratio 1.000. The corrected form in minor point 1: 27,000 cases, worst ratio 0.035.

## NOT CHECKED

- The author's own proofs of C.3, C.4 and C.5, which are not in the extract. My own reconstruction reproduces their constants, for example 0.00409, 0.0201, 0.00886 and 0.0354, and 8 = 4·2 in C.5.
- C.8 (other groups), and Theorem 2 with the face model.
- Whether ε(n) <= 1/100 holds for any box at interesting coupling. It is assumed throughout.
- Numerics for SU(2) with coupled planes sharing a direction. The interacting tests used Z₂ in d = 3, and d = 4 was tested only as a product of two-dimensional models.
- The K >= 4 rate of (a) was checked only analytically, because boxes of at least 16n are out of reach numerically. The infinite-volume statement (c) was tested exactly only in the SU(2) product model.

The test programs are in `work/referee17/scratch`. text.md was not changed.
