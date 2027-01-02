# Report of referee 11 (fresh subagent; Theorem 7, Sections 1 to 7.4, text.md)

**Verdict on Theorem 7: correct as written. I found no step that fails, in the proof in 7.4 or in Sections 1 to 7.3. There are two MINOR remarks, and neither affects the theorem.**

## Findings

There are no FATAL findings and no GAP findings.

**MINOR 1. Section 7.4, paragraph "Section 5", together with 5.2 and 6.5.**
- 5.2 derives "2^{k-1} >= M >= max(8,4k), |Y| <= 4M² <= a²" from (S3), and 7.4 replaces (S3) by k >= k_0. It then refers only to "all smallness conditions of Sections 3 to 6".
- The proof also needs k-1 >= b(k), because 6.5 uses s_{k-1} <= 5^{-2^{k-1}}. That is not a smallness condition, and the list does not name it.
- It is true: 2^{b(k)} < 8k gives b(k) <= k-1 for all k >= 6.
- Repair: add one line saying that k_0 is also chosen so that k-1 >= b(k), 2^{b(k)} >= max(8,4k), 4M(k)² <= a_k² and a_k²/(4M(k)) >= β_0. All four hold for large k, with k_0 depending only on β_M, R and M_0.

**MINOR 2. Section 7.5, "So near the face one question is left: do the gauge invariant states of the face model have a gap …".**
- What Theorem 7 needs is that some box passes the test. Theorem 1 gives "test implies gap". The converse, that a gap of the gauge invariant states plus Theorem 4 puts the point in 𝓕, is neither stated nor proved in this file. Only the formulation with 𝓕 follows from Theorem 7.
- The question is also not open in the whole range β_T > 3·10^{-5}r(β_M)^{-2}. At β_M = 0 the face model is a product of two-dimensional gauge theories. The box (1,1,M_0,M_0) then passes with M_0 = 5, 15, 48 for β_T = 10, 100, 1000. By continuity it still passes for small β_M > 0, how small depending on β_T.
- That also shows the hypothesis of Theorem 7 can hold at arbitrarily large β_T.
- 𝓕 should be declared as a subset of {β_M > 0, β_T >= 0}, and "open" means relative to that set.

The rest of 7.5 is right:
- 𝓕 is open. For ε_f < 1/100 this is continuity. For ε_f = 1/100 the doubled box has ε_f <= 50·10^{-4} = 1/200.
- 𝓕 contains the region of Theorem 2.
- The stated consequences of Theorem 7 do follow.

## The list in 7.4 against Sections 1 to 7.3

I searched the text for every use of the seed data and found nothing the list misses, apart from the wording in MINOR 1.

- **Smallness of β_T:** used only in 2.3, which the hypothesis replaces. Everywhere else β_T enters through tr U_{23} (which does not see the twist and is invariant under the substitution, also for complex z), through K_T >= 0, or through normalised operators. The estimates are therefore uniform in β_T.
- **5^{-M} and 2/5:** these correctly become 5^{-2^b} in 3.1(b), 5^{-2^{b-1}} and μ_1 <= (2/5)^{1/M_0} in 3.1(c), and (2/5)^{2^{b-1}} in 3.6 and 3.7. The changes in (5.1) and 7.2 match.
- **R, r and 𝖡:** they enter through ρ = e^{-1/R}, 1-ρ >= 0.9/R (needs R >= 5), R/a = 2^{-k}, log R <= C𝖡, and N/2 even. All of this holds for R = 8R_0.
- **M_i >= 2, M/2 >= 4, b >= 1:** these hold since M_0 has become 8M_0 and b(k) >= 2.
- **M = 2^b as a power of 2:** used only to reach (·,·,M/2,M/2) by doubling the seed. M = 2^bM_0 does the same.
- **Order of quantifiers:** the constants depend on β_M, R and M_0, then k_0 is chosen, then β_L^0 above max_{l<k_0} a_l²/M(l). There is no circularity and no dependence on β_T.

## Checked by hand

I rederived every inequality, exponent and sign in these places:
- 1.1 to 1.4, and 2.1 to 2.4, including the positivity of T_2 and the 2↔3 symmetry.
- 3.1 to 3.7, 4.1, 5.1 and 5.2.
- 6.1 to 6.5, including the Lieb-Thirring direction, the reduction to matrices, the min-max count, the constants in (6.2), and 0.45 / 0.688 / 0.65 / 0.91 / 0.225.
- 7.1 to 7.4.

## Checked by program

- **Scalar constants.**
  - Theorem 1 chain at ε = 0.01: 2.006, 4.036, 8.170, 40.05. In 2.3, 50ε <= 0.193.
  - Lemma 3.1 in the 7.4 form, for b <= 7 and k <= 14: s_k·5^{2^k} <= 0.017, ratio in (b) <= 0.021, μ_1^{M_0} <= 0.4.
- **Lemma 4.1.** β_L(1-r_{1/2}) has minimum 1.4033 on [5,205], at 5. There were no violations of r_j <= r_{1/2}^{2j} or of (b). The constants in (d) stayed bounded, at about 4, 12.3 and 272.
- **Lemma 3.4.**
  - The real-part inequality has largest ratio 0.52, against the allowed 1.
  - The complex substitution and the invariance of tr U_{23} hold to 10^{-15}.
  - 𝓔(f)/log a falls from 1.29 at a = 8 to 0.88 at a = 1024.
- **2.1 and Lemma 3.6.**
  - The direction-2 reading with the twist agrees on random SU(2) configurations to 10^{-13}.
  - For S_3 and Q_8 with β_T from 3 to 6, T_2 >= 0 up to rounding. Z_Y[v] = Tr(T_2^{M_2-2}E_v*E_v) agrees with direct summation to about 10^{-11} (M_2 = 2, 3, 4), and Z_Y[v] <= Z_Y[1].
- **(3.1), Lemmas 3.2 and 3.5, for finite groups with β_T on.** All bounds hold. For S_3, a = 2, n = 4, the overlaps agree with 𝒢 to 4·10^{-6}, while 1-𝒢 is about 2·10^{-4}.
- **Section 6.1, S_3 with n = N = 2.** The row identity is exact, and 𝖹 is below the Lieb-Thirring bound in all three cases.
- **Lemma 6.2 with (6.2).** 28 random cases gave no violation.
- **Propositions 5.1 and 6.1 together, exact Z_2 analogue, d = 3, n = N = 4, 6, 8.** With the flux suppressed, the difference between log 𝖹 and the predicted formula shrinks as nN grows. These sizes are small, so this is supporting evidence only.

## Not checked

- Theorems A, 4 and 6, the paper [OA] and the appendices, none of which are in the file.
- The classical theorems that are quoted (Lieb-Thirring/Araki, Neumann's formula, Mercer), taken as known.
- Actual values of C, K_1, k_0 and β_L^0. I checked only that they exist and do not depend on β_T.
- Any SU(2) numerics in the true asymptotic regime.

The programs are in work/referee11/scratch. I did not change `text.md`.
