# Referee report 44 (26 December 2026), text: round19/full.md

STATUS: complete (one reading of everything, second pass over all critical steps; working notes in notes_first_reading.md).

| item | verdict | severity |
|---|---|---|
| Prop. D4' (l. 1000-1004), proof | correct, every step derived again; one half-sentence missing in the bound of w | MINOR (M1) |
| D4', closing remark (l. 1005) on D5, D6, D9(c) | wrong as stated for D9(c); end of the road not specified | SERIOUS (S1) |
| Theorem FT (a)-(c) for SU(N) (l. 3842-3853) | correct, all seven steps; step (7) also by brute force for N = 2..5 | - |
| Theorem Q2 = q2d Theorem 1, sections 0-3, Remark (0) | correct, all constants recomputed | - |
| Q2, consequence "all real M > W_0-2 are gapped" | justified; the reference is incomplete | MINOR (M2) |
| Q3 against q2d Theorems 2F, 2H, 2P | statements agree | - |
| q2d l. 265 and 288: radius after Remark (0) | 1/W_0 must be 1/(2W_0) | MINOR (M3) |
| Lemma 9 (l. 384-385) | correct | - |
| Lemma 9, "In words" (l. 386) | one wrong sentence, one mixed-up gap | SERIOUS (S2), MINOR (M4) |
| Prop. Y4 (l. 3467-3473) | correct | - |
| "The lesson" (l. 3477) | contradicts itself, no label | SERIOUS (S3) |
| Appendix H.1, row "two short directions with flux" (l. 4007) | attributes to FT5 what it does not say | SERIOUS (S4) |
| Appendix H, Summary (l. 4043) | "Everything that is exact" is false | SERIOUS (S5) |
| Appendix H.1, example and the line after it | example correct; "passes the test U(1)" can be read the wrong way round | MINOR (M5) |

**Overall: no FATAL finding. The three new theorems (D4', FT for SU(N), Q2) are proved as stated. What has to be changed are words.**

## Findings

S1 (l. 1005). "Then Theorem D6 and Theorem D9(c) hold for roads in kappa, w and M, if Re M >= M_0 near the start."
The proof of D9(c) begins with "The F_i are positive for real couplings". With a gluino factor this is known for M >= 0 only: for M < 0 the Pfaffian can be negative for single block fields, and there is no transfer matrix for <F_i>, so <F_i> may vanish on the road and Phi_R is not defined. "Near the start" is not enough. And both theorems need the end t = 0 to be M = infinity (F_i(0) = 1). Also (u) holds with the number a of CYM only after a has been made smaller, depending on M_0: a label with j factors covers up to 625j blocks of side < 2m, so rho^{jm}e^{a d(Y)} is summable only for small a. (Allowed: D5 needs some a > 0, and (K) stays true for smaller a.)

S2 (l. 386). "... but then the end is again a statement about a box with short sides s." In Corollary FT4 the number s of sites is fixed and beta goes down; the file itself says that s = 100 is "far above" the confinement scale at the end. The sides are not short there. What is missing is the size of the certified gap: 1/n with n >> s, where at least 3.55/n with n <= s/2, that is 7.1/s, would be needed to let the sides s grow.

S3 (l. 3477). First "oddly, as an external field on the chiral order parameter: this part is harmless", then the wall on the small circle is ascribed to "operators that are no chiral order parameters: here the factor cosh b". But h cos(sigma)cosh(b) is ONE operator, linear in the mass, odd under sigma -> sigma+pi: it is the chiral order parameter of this theory. The wall at h = 4A comes from exactly this odd term (V(sigma=0) = A(cosh 2b - 1) - h cosh b). So "odd = harmless" is refuted by the model in which it is stated; true is: harmless when the holonomy is held fixed. And beyond the model the paragraph is ARGUED and has no label.

S4 (l. 4007). "Theorems FT, FT5: gap about pi/l in every flux sector, for all M" -- FT5 is for M = infinity only. At a fixed physical size l nothing is proved about a gap at finite M (7.7: "this is not yet a gap for the light gluino"; FT7 has no transfer operator). FT is for all M >= -1, but at a fixed number s of sites. Last column "gap times l is about pi and does not grow" contradicts the next paragraph ("has to grow") and is true only for l << 1/Lambda.

S5 (l. 4043). "Everything that is exact speaks about the action of the mass as an external field on the chiral order parameter." The table above it contains exact statements about the full dependence on M: convexity of log Z in log(M+1), positivity of the Pfaffian, Proposition F. Only the exact statements about ZEROS are of the kind described.

M1 (l. 1003). "Then w <= C[...]": a big link enters w also if the given block lies in the Y of one of its labels and not in its own 81 blocks. This needs the sum over the at most 4(2m)^4|Y| links of Y, and |Y|e^{|Y|/2} <= e^{|Y|}; it is covered by C_1, but not said.
M2 (l. 2888). Lemma 3 and the box number are four-dimensional; in two dimensions Phi(n) = 2R(n;n) + R(n;2n), and Lemma E1(iii) gives the gap. The numerical range of ref39 is n <= 8 at beta = infinity, n <= 3 at finite beta.
M3 (q2d l. 265, 288). For the analytic branch Remark (0) gives |E| <= ... for |kappa| < 1/(2W_0) only. Line 288 still says "there (for |kappa'| <= 1/W_0 <= 1/6, say)", and line 450 uses c_4 <= 1/W_0. Rename the constant.
M4 (l. 386). "its gap times s ... So m_0n <= m_0s/2": in Lemma 9 m_0 is the gap on the slice (2n)^3, not the gap with short sides s. In a box with all sides 2n <= s the gap times 2n is a number of the same kind, so m_0n is about pi/2 or smaller; the conclusion stays.
M5 (l. 4013). "adiabatic continuity passes the test U(1)": elsewhere "test U(1)" means that a step must FAIL for U(1).

## What was checked, and how
- D4': rank and norm bounds; |1-Ad U| <= 2|1-U|; k 4^{k-1} 8/(2k) = 4^k; labels j 625 81^{j-1} <= j 625^{j+1}; sum over r and j with 625e^{625}rho^m <= 1/2; Markov with x^6 (constants 3.74 Gamma(m+3/2) <= 6^m, m <= 6); e^{c_a} <= e^{C_1}; tree bound T_K <= sum weight e^{(1/4+T_{K-1})|o|}; KP with a = d = |X|/8; lifting of clusters with < n/(2m) blocks (also when a small torus has fewer than 5 blocks per direction: then Y contains a full row of blocks); number of blocks 16(n/m)^4 + (2n/m)^4; branch of the logarithm from M = infinity; kernel of the Higgs field.
- FT, SU(N): conj Pf = Pf for a real representation; Z_{-j} = conj Z_j = Z_j; uniqueness of the twist eaters (N^2 choices of central factors = conjugations by h_3^ah_4^b); 1/N from the stabilizer cross-checked with the two-dimensional formula: sum over the irreducible representations of SU(N) of omega^{k|lambda|} = prod_{j=1}^{N-1}(1-omega^{jk})^{-1} = 1/N; characters (kb,-ka); K_s; F_e bound; `sun_flux.py`: Z_j = sum_e omega^{ej} prod F_e and the shifted form for (c) to 1e-14, the bound never violated in 20000 random J for N = 2..5.
  (For even N clock and shift matrices need the factor e^{i pi/N} to have determinant 1. Harmless.)
- q2d sections 0-3: Lemma 1 (trace -1/4), 2 (2190 < 2200), 3, 4, 5, 6, 7, l >= 1500 <=> |W| >= 4.07e11, 72/(e log 2) = 38.2, 88e^3 delta_3 = 0.0884; Borel-Caratheodory with r = |kappa|, R = 2|kappa| gives the factor 2; N x 1: <exp(kappa N chi_1)> = e^{kappa N}I_0(2 kappa N), first zero |W| = 2N/2.4048 = 0.832N.
- H.1: M_c from h = 4A; 8.4: two vacua are degenerate only for Re m = 0, |m| < 8|m_Q| (from f(s) = 2-4s^2+|mu|s, s* = |mu|/8).

## Exact replacements proposed
S1. "A gluino on the coarse lattice of the block field can be added to Lemma D5 in the same way: its labels have the property (u) used there, with a smaller a > 0 that depends on M_0. With z = 1/(M+4) and z(0) = 0, so that the road ends in pure Yang-Mills theory, Theorem D6 then holds for roads in kappa, w and z, if Re M >= M_0 near the start; and Theorem D9(c) for real roads with M >= 0 everywhere, because its proof needs F_i >= 0.)"
S2, M4. "If the start has its gap only because one or two directions are short, then in a box with all sides 2n <= s its gap times 2n is a number like pi (the flux geometry, 7.7) or a small one (the monopoles on a small circle, C.11). So m_0n is about pi/2 or smaller, below 3.55, and the box number with such an n is not small at the start. With n much larger than s it can be small and be transported (Corollary FT4). But then only a gap >= 1/n is known at the end, for this one s, where 7.1/s would be needed to let the sides s grow, also if they are long in physical units there."
S3. "*The lesson (ARGUED; a theorem only for a fixed holonomy).* While the holonomy is held fixed, the gluino mass acts only as an external field on cos sigma. This is harmless: everything is ferromagnetic at theta = 0, and there are no zeros for Re m > 0. With a free holonomy the same term, h cos sigma cosh b, linear in the mass, also pushes the holonomy through the factor cosh b, and this makes the wall at a real mass. So a term that is odd in the mass is harmless only if its operator contains no second field that can order. In four long directions the second action of the mass is the shift of the gauge coupling, which is even in the mass, a function of m·mbar." (then on with "Anomalies, positivity ...")
S4. "| two short directions with 't Hooft flux (7.7) | Theorem FT: gap about pi/s in lattice units in every flux sector for all M >= -1, s fixed, weak coupling. At a fixed physical size l a gap only for pure Yang-Mills theory (Theorem FT5, relative to CYM and (TW)) | l up, in any order with M; no wall expected | no: gap times l is about pi while l << 1/Lambda, and Lemma 9 needs 7.1; the end is a thick twisted tube |"
S5. "The exact statements about zeros in this table speak only about the action of the mass as an external field on the chiral order parameter."
M1. "Then (a big link also counts if the given block lies only in the Y of one of its labels; Y has at most 4(2m)^4|Y| links, and |Y|e^{|Y|/2} <= e^{|Y|}) w <= C[...]"
M2. "The rest is Proposition K2 in the variable 1/(M+2), with the same proof in two dimensions and Lemma E1 in the place of Lemmas 2 and 3."; "in numerical tests on n × n lattices (n <= 8 at beta = infinity, n <= 3 at finite beta) no zero has |M+2| > 2.05"
M3. q2d l. 288: "... <= C n^2 for |kappa'| <= 1/(2W_0) (Remark (0) in 3.5)"; l. 265: "bounded uniformly in beta and n for |kappa| <= 1/(2W_0). So all their derivatives ... on |kappa| <= 1/(4W_0) (Cauchy)"; l. 450: "c_4 <= 1/(2W_0)".
M5. "So adiabatic continuity holds for U(1), too, and it cannot prove a gap in four long directions."
