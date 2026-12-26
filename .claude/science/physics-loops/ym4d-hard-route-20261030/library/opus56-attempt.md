Provenance: Claude Opus 5.6 (claude-opus-5-6), 2026-12-21, in the lead session, at the owner's direct request ("look at our attack on the mass gap and try yourself now that we have opus 5.6"). Author only; not checked by another model. No mass gap is proved here and no band endpoint moves.

# One decimation step for the full torus pressure: an exact form, a consumer, and three tests

## 0. Result in short

- **Candidate (MK-Phi)_b.** One Migdal-Kadanoff step by b lowers the size and does not lower the pressure defect: Phi2[f](bD) <= Phi2[R_b f](D). Section 2 has the exact quantifiers. It is **OPEN** for SU(2).
- **Why it is worth one more look.** Row 1025 set the decimation line aside for two reasons: it reads only the flux half, and its length is not physical. The first does not apply to Phi2 (section 3). The second is answered by Theorem T (row 1332, check 1335) for b = 2 and b = 3 only (section 4).
- **b = 2 probably fails step by step at large size (GUIDE, indirect).** Published SU(2) couplings fall by less than the b = 2 map between sizes 16, 8 and 4 (section 5.2). I did not test this directly at D >= 3.
- **b = 3 survives every test made (GUIDE),** with a small rate margin.
- **D = 1 fails for b = 2 (GUIDE, direct),** so any true version needs D >= 2.
- **First unproved step:** the sign of (2) below. No known inequality gives it, and it is false for some groups, so a proof must use the curvature of SU(2).

## 1. Setting and the exact step

G is a compact group with Haar probability measure, f a real continuous class function with f(U) = f(U^-1). For the periodic four-torus of side N, Z_N(f) is the integral over links of prod_p exp f(U_p). Phi2[f](D) = 16 log Z_D(f) - log Z_{2D}(f). Wilson: f = beta (1/2) tr U; an additive constant in f cancels in Phi2.

Fix b >= 2 and D >= 1. On the torus of side bD call a plaquette *kept* if both coordinates transverse to it are multiples of b. One plaquette in b^2 of each orientation is kept. Put w_p = b^2 - 1 if p is kept and w_p = -1 if not, and give p the weight exp((1 + alpha w_p) f), 0 <= alpha <= 1. Let phi_N(alpha) be log Z of this model on side N, for N = bD and 2bD, and

    G_N(f) := phi_N(1) - phi_N(0).

Let R_b f be defined by exp(R_b f) = the b^2-fold convolution power of exp(b^2 f). It is a positive class function.

**Lemma 1 (PROVED; the classical exact decimation, on file in row 1025 as part of Identity MOV).** Z of the alpha = 1 model on side bN' equals Z_{N'}(R_b f), for every N' >= 1.
Proof. At alpha = 1 a kept plaquette has weight exp(b^2 f) and the others have weight 1. The kept plaquettes tile the coarse plaquettes, b^2 to a tile. A link inside a tile of the plane (mu, nu) has a coordinate in this plane that is not a multiple of b. A kept plaquette of another plane through this link needs this coordinate to be a multiple of b. So the link lies in kept plaquettes of its own tile only. Integrating the interior links of a tile gives the b^2-fold convolution at the coarse boundary holonomy. The links in no kept plaquette integrate to 1. The coarse links are products of b links, hence Haar and independent. QED
Check: exact integer sum over all 2^24 configurations for Z_2, d = 3 (kept weight f^(b^(d-2))), b = 2, N' = 1, at three weights: equal (ident.c).

**Lemma 2 (PROVED; same source).** phi_N is convex, phi_N'(0) = 0, and G_N(f) = int_0^1 (1 - alpha) Var_alpha(sum_p w_p f(U_p)) d alpha >= 0.
Proof. phi' is the mean and phi'' the variance of sum w_p f(U_p). At alpha = 0 the mean of f(U_p) depends only on the orientation of p, and the w_p of one orientation add to 0. Taylor. QED

**Proposition 3 (PROVED; the full-pressure form).** For every D >= 1,

    Phi2[R_b f](D) - Phi2[f](bD) = 16 G_{bD}(f) - G_{2bD}(f).        (1)

Proof. By Lemma 1 on sides bD and 2bD, Phi2[R_b f](D) = 16 phi_{bD}(1) - phi_{2bD}(1). Subtract Phi2[f](bD) = 16 phi_{bD}(0) - phi_{2bD}(0). QED

Identity (1) has no bulk loss. If G_N/N^4 did not depend on N, the right side would be 0. Every bound that treats the two pressures separately loses an amount proportional to the volume.

## 2. The candidate

**(MK-Phi)_b at (f, D):**   16 G_{bD}(f) >= G_{2bD}(f), equivalently   Phi2[f](bD) <= Phi2[R_b f](D).        (2)

In words: the bulk gain of bond moving, per site, is not smaller on the smaller torus.

**Proposition 4 (PROVED, given the flow).** Let f_0 = beta (1/2) tr, f_{k+1} = R_b f_k, and let D_0 >= 3, K >= 1. If (2) holds at (f_k, b^(K-1-k) D_0) for k = 0, ..., K-1, then Phi2[f_0](b^K D_0) <= Phi2[f_K](D_0).
Proof. Apply (2) K times. QED
The map R_b sends every SU(2) Wilson weight to strong coupling (CITED: Ito's flow theorem as used in row 1025; Mueller and Schiemann; not rebuilt here). So Phi2[f_K](D_0) -> 0. If (2) holds along the flow, then every beta > 0 has a side with Phi2 <= 1/100, and S12 (kernel) propagates it. That is a lattice gap at every beta.

## 3. Why the first objection of row 1025 does not apply

Row 1025, Lemma FAC: the flux ratio of G_1 x G_2 with a twist in G_1 reads G_1 only. For the full pressure Z factorizes, so Phi2[f_1 + f_2] = Phi2[f_1] + Phi2[f_2], and R_b respects the sum. A small Phi2 of the product is a small Phi2 of each factor. A hidden massless factor is seen.

## 4. The rate, and which b can pay the consumer

At weak coupling one step lowers beta by Delta_b = (b^2 - 1)/(3 b^2) (row 1025, Estimate RATE; ARGUED there). The size at which the chain ends grows like exp(c_b beta), with c_b = log(b)/Delta_b:

| b | Delta_b | c_b | fraction of the one-loop rate |
|---|---|---|---|
| 2 | 0.2500 | 2.773 | 0.971 |
| 3 | 0.2963 | 3.708 | 0.726 |
| 4 | 0.3125 | 4.436 | 0.607 |

The one-loop size exponent is 3 pi^2/11 = 2.692. Theorem T allows an infrared carry (A2) with exponent below (3/2)(3 pi^2/11) = 4.037 when the ultraviolet carry has rate L^(-2) (its GUIDE reading of (A3)). So b = 2 and b = 3 fit and b >= 4 does not. A chain that ends in strong coupling has its base in the hand range beta_w < 2/9. By the remark after Theorem T no computed base (KER) is then needed.

So, ARGUED: (2) with b = 2 or b = 3 along the flow, plus (A0) and (A1), gives the seed of Theorem T for the scalar theory. (A1) is OPEN. The step from Phi2 to the seed quantity S(N; (2N)^3) of (A2), with uniform constants, uses S12 and is not written out here.

This is a conditional statement with an unproved input. Under rule 13 (d) it is not progress on the crux.

## 5. Tests

**5.1 Weak coupling at fixed D (exact tree-level sums, floating point; GUIDE).** As beta -> infinity with D fixed, the logarithms of beta in (1) cancel. What stays is F(D) - F(bD), with F(D) = -3 [16 S(D) - S(2D) - 30 log D] and S(D) the sum of log khat^2 over nonzero momenta. The term 30 log D is the count of the constant modes (12 constant link modes with a quartic action, less 3 global gauge modes: +6 log D in log Z). For SU(2) in four dimensions the constant-mode integral is marginal and brings a further log(beta D^4) factor; its D-dependence vanishes as beta -> infinity. This count is ARGUED. Values: F(1) = 92.20, F(2) = 125.15, F(3) = 109.73, F(4) = 96.31, F(6) = 86.05, F(8) = 83.34, F(12) = 81.79, F(24) = 80.97. F decreases for D >= 2. So the sign in (2) is right for every tested pair (D, bD) with b = 2, 3 and D >= 2, and wrong for D = 1. **Any true version needs D >= 2.**

**5.2 Scale test (GUIDE; it speaks against b = 2).** sigma_b(beta) is the Wilson coupling beta' whose flow meets the flow of beta one step later (equal u_{1/2} after 3 and 4 steps). At large size, (2) needs beta - sigma_b(beta) to be at most the true drop of beta when the size falls by b. True drops are differences of the published deconfinement couplings: beta_c = 1.8800(30), 2.1768(30), 2.2986(6), 2.4265(30), 2.5115(40), 2.7395(100) at time extents 2, 3, 4, 6, 8, 16 (Fingberg, Heller and Karsch, arXiv:hep-lat/9208012, Table 5; read in the HTML version by a reading agent).

| sizes | b | true drop | map's drop | |
|---|---|---|---|---|
| 16 -> 8 | 2 | 0.2280(108) | 0.257 | map too fast, 2.7 standard errors |
| 8 -> 4 | 2 | 0.2129(40) | 0.258 | map too fast, 11 standard errors |
| 6 -> 3 | 2 | 0.2497(42) | 0.258 | map too fast, 2 standard errors |
| 4 -> 2 | 2 | 0.4186(31) | 0.259 | consistent |
| 6 -> 2 | 3 | 0.5465(42) | 0.301 | consistent |

The first two true drops, rescaled by log 3/log 2, are 0.361(17) and 0.337(6); the b = 3 map drops 0.300 there. So b = 3 passes. At beta = 3 to 10 the b = 3 map has 0.70 to 0.72 of the two-loop rate.
Reading: within errors, Phi2 increases with beta at every tested coupling and side (5.3). So **(2) with b = 2 is expected to fail for large D near beta = 2.4 to 2.7,** and a step-by-step proof at b = 2 is not a good target. The many-step comparison (TB)_n of row 1025 is not refuted: the true flow is much faster below beta = 2.3 and can make up the loss.
Limits. (i) The test treats two weights with the same later flow as if they had the same physical scale. That is not proved; the offset should vary slowly and cancel over many steps, but not exactly in one step. (ii) Thermal couplings are used for a symmetric-torus quantity, and small time extents carry lattice artefacts.

**5.3 Direct test on small tori (Monte Carlo; GUIDE; criteria in PREREG.md, written first).** Entries are Phi2 with one standard error. Kill: Wilson above map by more than 5 standard errors.

| b | D | beta | Wilson, side bD | map, side D | map - Wilson |
|---|---|---|---|---|---|
| 2 | 1 | 1.50 | 9.27(0.16) | 45.34(0.05) | 36.07(0.17) |
| 2 | 1 | 1.75 | 22.07(0.22) | 54.44(0.06) | 32.37(0.23) |
| 2 | 1 | 2.00 | 43.26(0.29) | 61.12(0.07) | 17.86(0.30) |
| 2 | 1 | 2.25 | 62.70(0.33) | 66.24(0.08) | 3.54(0.34) |
| 2 | 1 | 2.50 | 72.26(0.35) | 70.33(0.10) | -1.93(0.36) |
| 2 | 1 | 2.75 | 78.54(0.36) | 73.87(0.10) | -4.67(0.38) |
| 2 | 1 | 3.00 | 83.42(0.37) | 77.01(0.10) | -6.41(0.38) |
| 3 | 1 | 1.50 | 0.12(0.36) | 47.48(0.06) | 47.36(0.37) |
| 3 | 1 | 1.75 | 0.85(0.45) | 56.04(0.06) | 55.19(0.46) |
| 3 | 1 | 2.00 | 8.11(0.60) | 62.07(0.08) | 53.97(0.61) |
| 3 | 1 | 2.25 | 37.93(0.92) | 67.12(0.08) | 29.19(0.92) |
| 3 | 1 | 2.50 | 57.78(1.04) | 71.05(0.10) | 13.27(1.05) |
| 3 | 1 | 2.75 | 65.86(1.08) | 74.46(0.10) | 8.60(1.08) |
| 3 | 1 | 3.00 | 71.36(1.10) | 77.38(0.10) | 6.02(1.10) |
| 2 | 2 | 1.50 | 0.62(0.46) | 8.02(0.28) | 7.41(0.54) |
| 2 | 2 | 1.75 | 1.19(0.81) | 23.10(0.42) | 21.91(0.91) |
| 2 | 2 | 2.00 | 1.57(1.15) | 46.54(0.58) | 44.97(1.29) |
| 2 | 2 | 2.25 | 21.17(1.88) | 64.76(0.66) | 43.59(1.99) |
| 2 | 2 | 2.50 | 52.15(2.29) | 72.36(0.68) | 20.21(2.39) |
| 2 | 2 | 2.75 | 63.02(2.40) | 79.97(0.78) | 16.95(2.52) |
| 2 | 2 | 3.00 | 69.66(2.45) | 82.45(0.87) | 12.79(2.60) |

- b = 2, D = 1: violated, clearly at beta = 2.75 and 3.00. This agrees with the sign F(1) < F(2) of 5.1. It bounds D_0 only.
- b = 3, D = 1: no violation up to beta = 3. By 5.1, F(1) < F(3), so a violation is expected at larger beta.
- b = 2, D = 2: no violation. The margin falls as beta grows (43.6, 20.2, 17.0, 12.8 from beta = 2.25 to 3.00). This does not test the large-D reading of 5.2.
- Not tested: b = 3 with D = 2 (it needs tori of side 6 and 12), and every D >= 3.
Quadrature. Half-step nodes change the D = 2 map values by at most 1.4, and the side-4 Wilson integral over [1.875, 2.75] by 2.4. The quoted errors are statistical only.
Correction made after the first analysis: I had set the integrand to 0 at the start of the path for the D = 1 map tori. A side-1 plaquette is a commutator, so that value is not 0. The node was run and added; it moved the D = 1 differences by +1.5 to +3.9 and changed no verdict at beta = 2.75 and 3.00.

**5.4 Controls.**
- Weakly coupled U(1): the map does not change the Villain coupling except by terms exp(-c beta). If (2) held along the whole flow, U(1) would have a gap at every beta. The deconfinement theorems (Guth; Froehlich and Spencer; CITED) exclude this. So (2) fails for U(1) somewhere on the flow. A proof of (2) must use the term (b^2 - 1)/(3 b^2), which comes from the curvature of SU(2).
- Z_2: row 1025, Proposition SIGN, shows that bond moving has no fixed sign on the twist ratio. I did not transfer this to Phi2.
- Finite subgroups and SU(N) with a bulk transition: (2) at every beta and D >= D_0 is not expected for a group with a first-order bulk transition. The statement is for SU(2).

## 6. What I tried on the sign, and where it stops

1. *Convexity.* It gives G_N >= 0 on each torus and nothing on the difference (1).
2. *Correlation inequalities.* A comparison of the two variances for all ferromagnetic weights would also give U(1), where (2) fails on the flow.
3. *Finite-size expansion.* To leading order the right side of (1) is (true drop - map's drop) times d Phi2/d beta (ARGUED). Its sign then needs two facts: Phi2 increases with beta, which is (MONO-Delta) of row 720 and open, and a lower bound on the true rate, which is the physics that we want. So for large D the candidate is **close to a renaming** of the scale-stepping engine M5 of row 2048. It adds an exact finite form and a definite loss, not an independent mechanism.

**First unproved step:** (2) for b = 3 and SU(2), first at (f, D) = (Wilson beta, D) for one D >= 2 and beta in [2, 3].

## 7. What this changes

- Do not send a step-by-step b = 2 decimation proof unless a direct test at D >= 3 first clears it.
- If the decimation line is used again, use b = 3, D >= 2 and the full pressure Phi2. The loss is fixed in advance (0.726 of one loop against the needed 0.667).
- No mechanism for the sign is offered. I do not recommend a new allocation on this note alone.

Sources used: rows 1025, 1332, 1335, 2048, 2344 of this lane; E. T. Tomboulis (arXiv:0707.2179), K. R. Ito and E. Seiler (0711.4930, 0803.3019) and T. Kanazawa (0805.2742) through row 1025's reading.

Files: ../opus56-attempt/ (PREREG.md; ident.c exact identity; mk2.c flow and scale test; free.c tree level; mc.c, anal2.awk, mc.log, mc2.log, mc-table.txt Monte Carlo). The size-12 rows of mk2.log use a coupling that Table 5 does not print; this note does not use them.

RESULT: no proof of the crux. PROVED (elementary, unchecked): Proposition 3 and, given the flow, Proposition 4. OPEN and first unproved step: the sign (2) for b = 3 and SU(2). GUIDE: b = 2 is doubtful at large size; D = 1 fails. Endpoints unchanged.
