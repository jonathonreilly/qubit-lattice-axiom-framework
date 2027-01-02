# Referee 18: (Cg), (Ch), (Ci) and the case ε(n) = 0 (short narrow reading, version 9)

(Final message of a fresh referee who saw only `work/referee18/text.md`. Saved as received.)

**Verdict: proved as written, for all three items. I found no step that does not follow.**

## Fatal errors or gaps
None.

## Minor points
1. **Remark, last paragraph.** "For transverse sides shorter than 2M_i the area bound is proved only for the dyadic boxes of C.4" is true of the text, but it reads like a limit of the method.
   - The same proof runs with M_i/2 in place of M_i, because q_{P-1} = X already.
   - The inputs are:
     - g[k,m;P,P] <= 2.7·10^{-4}X by (Cd). For k = m = 1 it is <= 0.0044X, from o <= 0.54·0.004X and 2.01 instead of 2.2 in C.1 (a).
     - S_2[k,m;P-1,P] <= 0.54·0.001X.
     - d_3[k,m;P,P-1] <= 0.001X.
   - So (Ci) holds with 0.023 for all integers M'_i >= M_i. The constants come out as 0.0215 (k = m = 1) and 0.0052 (otherwise) for d = 4, and 0.0098 and 0.0016 for d = 3.
   - This is optional; "2M_i" in that sentence would then become "M_i".
2. **Remark, hypothesis.** (Ci) does not repeat ε(n) <= 1/100, and the proof starts from q = 50ε(n) > 0. Add: if ε(n) = 0, all couplings vanish, Z = Z^{tw}, and (Ci) reads 0 <= 0.
3. **Trivial case.** Three facts are used without being named:
   - The vacuum of T_μ is even (proof of C.1 (b)).
   - ∫w_b ½tr U > 0 for b > 0 (1.1 only states >= 0).
   - S_μ > 0 gives d_μ > 0, since e^d >= (1+S)²/(1+S²) > 1.
4. **Notation.** In the remark, k is first the power of T_i^{tw} and then the exponent of a side. P is k+m there, but the gauge projector in 1.1.

## What I checked by hand
**(Ch).**
- My derivation gives (M'/M-1)g(2M) + (M'/M-2)log(1+S_i(M)), slightly better than the text.
- As a statement about two spectra it is sharp: for T = (1), T^{tw} = (1/N,…,1/N), M = 1 there is equality for every M'.

**(Ci).**
- **C.4** is used at p = k+m+1, which is allowed.
- **C.3 (b)** is used at P = k+m >= m+1 for every k >= 1, so y_P <= 3·10^{-6}q_P. It is also used at P-1 >= m. Equality there means k = 1, which is the worst case and still gives d_2(M_2,M_3) <= 0.6·10^{-6}q_P.
- **m = k** plays no special role.
- **(Cc)** needs only integers M'_2 >= 2M_2; dyadic sides are not used.
- **log(1+S_3) <= d_3** needs no smallness. This matters because d_3(M'_2,M_3) is not bounded as M'_2 grows.
- **m >= k** is a true symmetry: ε(n), Z^{tw}, C.3, C.4 and (Ci) are invariant under exchanging directions 0 and 1.
- **d = 3** needs only the first step.
- **The closing sentences** are correct. In fact q_P = X².

**(Cg).**
- C.1 (d) is applied at the boxes (p-1,p) and (p+1,p-1). C.2 with N = (p-1,p-1) has u = y_{p-1}, which gives 3 + 2.006 = 5.006.
- Case p = k+m+1: y_{k+m-1} <= 0.001Q, total 0.0075Q.
- (Ce): p-1 >= 2k-1 >= k+1 for k >= 2, total 0.0226Q. For k = 1 the direct bound is 0.0355q².
- d = 3: the one-step formula is right, and both uses hold with room.

**Trivial case.**
- The claim is true and proved, also for sides equal to 1.
- If n_ν = 1, the closed line is a single loop link and φ = ½tr U_ν is still gauge invariant and odd.
- If another side of the slice is 1, a plaquette contains the same ν-link twice and the sign cancels.
- T_μ does not depend on n_μ, so n_μ = 1 is covered.

I also found no error in 1.1–1.3, Theorem 1, C.1, C.2, (Cc) and the rest of the proof of C.4. C.3 was taken as given, but its bounds follow from 1.2, 1.3 and C.2 with the stated constants.

## Numerical tests
There were no violations in any test. A script also recomputed the constants, and none fails.

| Test | Result | Control that should fail |
|---|---|---|
| SU(2), β_01 and β_23 only, 50 digits, d = 4 and d = 3, 1500 random sets each | (Ci): 18000 tests, max lhs/rhs 0.0087; C.4: 11594, max 0.040; (Cg): 20880, max 0.44 (d = 4) and 0.67 (d = 3) | (Ci) with exponent 2σA: 12234 fail; (Cg) with 9→3.9: 6701 of 10314 fail; with 3→1.9: all 10566 fail |
| Interacting SU(2), only β_{0ν} non-zero (T_0 diagonal in spin networks), d = 3, all integer sides from 2M_2 to 5M_2, k < m, k = m and k > m | (Ci): 16384 tests, max 0.0087; (Ch): 34560 | exponent 2σA: 6883 fail; (Ch) with half the factor: 22715 fail |
| Same model, d = 4, small boxes | (Ch): 6624; (Cc) with i = 3, j = 2, including side 3: 920; both steps of the remark: 3680; (Cg) at p = 1: 18 | (Ch) with half the factor: 5275 fail |
| Random spectra near the extremal case | (Ch): 600000 tests, max 1.0000 | factor reduced by 0.03: 12398 fail; S_i(M) dropped: 150 fail |

- **Rounding.** In double precision, 164 of 10056 (Cc) tests in d = 3 looked violated at ratio 1.000, with absolute excess at most 5.6·10^{-15}. I recomputed all 164 with 50 digits and every one satisfies (Cc).
- **Sensitivity.** In these models (Ci) holds with a factor of at least 100 to spare. The tests detect a wrong exponent or combinatorial factor, not a wrong 0.023; that constant rests on the recomputation.

## Not checked
- The paper's own proof of C.3.
- (Ci) for d = 4 in an interacting model at its real box sizes.
- Any model with all couplings non-zero.
- Theorem 6 beyond the quoted paragraph.

All programs are in `work/referee18/scratch`: `constants.py`, `solvable.py`, `network.c`, `cc_check.py`, `cc_flagged.py`, `spectra.py`. One helper command that edited my own test file ran without `-I`; every test program ran with it.
