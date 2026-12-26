# (VIR-band): attempt on the band-constant thermal shift lemma (row 1888, Fable)

Worker: Claude Fable 5.2, laptop subagent. Clone pinned at commit 06be00be7. Started 2026-11-29T19:40Z (date -u).
Status: FINISHED. Author run. No second reader checked anything below. No numeric job. No Lean. Nothing committed.

Labels: PROVED (argument written here), CITED (file and line), ARGUED, GUESSED. GUIDE marks a float that is in no proof.

## 0. Plan (written first)

1. Read the target: `library/gap-band-mid-fable.md` Section 4 ((VIR-band), the obstruction 4.4).
2. Read Theorem TR, Lemma 4.2, Remark CH, Corollary TR1 in `library/gap-mid-max.md`.
3. Read the closest attempts: rows 708, 1072, 1326, 1522, 1867; `library/gap-r11-thermal-solve-fable.md`.
4. State the collective-level bound that (VIR-band) needs, with constants.
5. Try to prove it. Test each idea on U(1) 4D, SU(2) 5D and K7.
6. If no proof closes: prove the sharpest statement of what cannot work.
7. RESULT line.

All seven steps are done. No proof of (VIR-band) was found.

## 1. What was read

Read in full: `library/gap-band-mid-fable.md` (row 1867, 231 lines); `library/gap-mid-max.md` L44-L58 and L98-L184 (Sections 2 C-A, 4.1 to 4.5: Lemma 4.1, Lemma 4.2, Theorem TR, Remarks CH and LEV, Proposition Delta, Corollary TR1, the three ways); `library/gap-r11-thermal-solve-fable.md` (row 1522, all); `library/ladders/README.md`; `library/gap-crux-restate.md` L33-L41 ((TM), Lemma A, (LB)). Read as RESULT text only: FINISH rows 710, 1072, 1326, 1867, 1888. Not read: the proofs of Theorem S and Theorem SH; `library/gap-vir-sc.md` beyond the statement of Theorem U (L67-L80); `library/gap-zf-box-x.md` beyond Proposition B (L155, L207).

Repo search (counts of files in `library/*.md` and `parts/*.md` that contain the term): "SU(5)" 3; "mean field" or "mean-field" 36; "Gross-Witten" 10; "specific heat" 19; "reweight" 53; "interaction measure" 20; "beta function" 36; "metastab" 26; "level curve" 10. I opened only the hits named in this file. So I call no idea below new. Where I know a file that holds it, I name the file.

## 2. The target and its exact standing

Notation of row 708. B = b^3 with b = 2^20, abs(B) = 2^60. T(s) is the transfer operator of B. S(t) = sum over i >= 1 of rho_i^t, G = log(1 + S), E_i = -log rho_i, m = E_1. eps_t = -dG/dt.

(VIR-band) (CITED: `gap-band-mid-fable.md` L153-L155). There is a continuous K >= 0 on [1/25600, 11/5] with integral at most 19 log 2 - log 20 = 10.174 (PROVED arithmetic; GUIDE value). On the curve t = 20 exp(integral of K) the upper right s-derivative of G is at most K t eps_t.

Facts on file that fix what is still open.

- (S1) CITED, row 1522 Remark BAND (`gap-r11-thermal-solve-fable.md` 3.1; PROVED there, not checked). The inequality is needed only at points of the curve with 5.05e-4 <= G < 1e-3.
- (S2) CITED, row 1522 Section 6.1. In this form the lemma is at least as strong as (NOCRIT) on the band. It is a restatement of its own conclusion: K is the logarithmic derivative of the time at which the cube is cold.
- (S3) CITED, row 1522 Proposition CB1. The proved rate at integer t is 1/(s log(4/s)) + c_s t abs(B)/log(1/S). With t = 20 and abs(B) = 2^60 this is about 10^20. The target is about 10.
- (S4) CITED, row 1522 Section 6.1, first bullet. The inequality with a rate of order log b is not proved at any coupling on a large cube. Row 710 covers s abs(B) <= 1/10 only. For b = 2^20 that range lies below beta_0. So (VIR-band) is open at every point of [1/25600, 11/5], the first point included. By (S1) this costs nothing where G < 5.05e-4.

## 3. The collective level in the thermal form (a correction of the filter of row 1867, 4.4)

Row 1867, 4.4 writes the danger as a rate: a level with energy abs(B) phi and slope -6 abs(B) Du has the rate 6 Du/phi, and a proof must bound that rate. (VIR-band) is the thermal form. In the thermal form the requirement is weaker and has another shape.

**Arithmetic TW (PROVED as arithmetic; the two-family model is ARGUED, as in row 1867 4.4 and row 1522 5.2).** Let S = S_p + S_c. S_c = exp(-t abs(B) phi) is one collective level with action deficit 6 abs(B) Du, Du <= 2. S_p is the rest; assume the rest obeys the rate K_p, and its mean energy is at least m. By (F2) of row 1522, (1 + S) dG/ds = t (sum of deficits times rho_i^t) and (1 + S) t eps_t = t (sum of E_i rho_i^t). So the total obeys the rate K when

    12 abs(B) S_c <= (K - K_p) m S_p.

S_p >= exp(-t m). So it is enough that t (abs(B) phi - m) >= log(12 abs(B)/((K - K_p) m)). With abs(B) = 2^60, t >= 20 and (K - K_p) m >= 1: log(12 x 2^60)/20 < 2.21. So it is enough that

    (COLL)   abs(B) phi >= m + 2.21.

In the other direction: if abs(B) phi < m and the level carries the thermal weight, the rate is 6 Du/phi > 6 Du abs(B)/m.

Reading (ARGUED).
1. On the fixed cube the collective level must be compared with the weight of ONE particle level, exp(-t m). Coldness of the same cube gives only exp(-t abs(B) phi) <= S, that is t abs(B) phi >= 6.9. The particle band has about abs(B) states, so t m is about log(abs(B)/S), about 49. Coldness is short by the entropy of the band, 3 log b. This is the exact form of "data on the same box fail".
2. (COLL) asks for phi >= (m + 2.21)/2^60. Any positive lower bound on phi that does not go to zero with the cube is enough. A seed on a cube of side 2n at the same coupling gives phi > 0.926/n^4 (row 1867 4.4). That is enough for every n up to about 12000 (GUIDE: (0.926 x 2^60/48.2)^(1/4)). So row 1867's filter is right, and its content is: **the big cube needs, at each s, a positive lower bound for phi from a box smaller than about 2^14. It does not need the rate 6 Du/phi.**
3. This moves the burden, it does not remove it. If cubes of all sides 2^8 to 2^20 are transported together (one first-exit argument for the family), each cube gets phi from the smallest one. The smallest cube has no smaller one. On it the level is cheapest, and its own rate is bounded only by CB1, which is the 13 n^4 of row 1867. A first-order point in the band stops the smallest cube, and then all of them. The family transport is not a proof step. I record it as the exact place where "smaller boxes" ends: at the smallest box.
4. So (VIR-band) has two separate inputs. (C): no level crossing in the band; in the model this is phi(s) > 0 with a margin that may be as small as 2^(-57). (L): the rate of the local excitations, K_p. Section 4.2 gives a rigorous tool for (C). I found no tool for (L).

Twin readings. U(1) 4D: phi goes to 0 at 1.0111 (first order, CITED row 1838 through row 1867 2.5), so (COLL) fails in a window of width about (m + 2.21)/(6 Du abs(B)) around it, and K is not integrable there. 5D SU(2): the same at 1.64. K7: the same on its line. The arithmetic is blind; the hypothesis (COLL) reads the model.

## 4. Attacks, each with its first failing line

### 4.1 Order between the operators at two couplings (fails; Lemma NOORD, PROVED)

Idea. Remark LEV of row 708 asks rho_i(s') <= rho_i(s)^theta for every i, theta = exp(-integral of K). By min-max this follows from the operator inequality T(s')/lambda_0(s') <= (T(s)/lambda_0(s))^theta. It would need no level-by-level work.

**Lemma NOORD (PROVED).** Let A and C be positive compact operators with largest eigenvalue 1, simple in both, with unit eigenvectors psi_A and psi_C. If A <= C, then psi_A = psi_C up to a phase.

Proof. 1 = <psi_A, A psi_A> <= <psi_A, C psi_A> <= 1. So <psi_A, C psi_A> = 1 = norm of C, and psi_A is an eigenvector of C for the eigenvalue 1. That eigenvalue is simple. QED

Use: take A = T(s')/lambda_0(s') and C = (T(s)/lambda_0(s))^theta. (TM) gives simplicity (CITED: `gap-crux-restate.md` L33). So the order holds only if the vacuum vector is the same at s and s'. It is not (ARGUED: at s = 0 the vacuum is the constant function, and T(s) 1 is not constant for s > 0 because the spatial action is not constant). Every order argument therefore needs a map that carries one vacuum to the other. That is route B1 (the vector field of row 669; CITED through row 1522 4.4). Twin readings: the lemma is blind to group, dimension and weight. It closes a route for all of them; it proves nothing false.

### 4.2 Large deviations from a small torus (works for (C) as a statement; no evaluator; PROVED lemma)

This is the "data from smaller boxes at the same coupling" in rigorous form, for a homogeneous second phase.

**Lemma LD (PROVED from (TM), Lemma A (a), (LB)).** Let n >= 3, t >= n, b >= n be integers, Lambda the torus t x b^3, A the total action on Lambda (6 abs(Lambda) plaquettes, each term in [0, 2]). For s > 0, lambda >= 0 and real u_0:

    P_(Lambda, s)(A <= 6 abs(Lambda) u_0) <= exp(-abs(Lambda) J_n(s; u_0, lambda)),
    J_n(s; u_0, lambda) := f(s) - F(n^4; s + lambda)/n^4 - 6 lambda u_0.

Here F(n^4; .) = log Z of the torus n^4 and f is the bulk free energy per site.

Proof. Chebyshev: P(A <= a_0) <= E exp(lambda (a_0 - A)) = exp(lambda a_0) Z_Lambda(s + lambda)/Z_Lambda(s). Lemma A (a) (CITED: `gap-crux-restate.md` L37): (Tr T^k)^(1/k) is non-increasing in k. Apply it in each of the four directions, with (TM) and the symmetry of Z in the sides, as in the proof of Proposition Delta (`gap-mid-max.md` L146): Z_Lambda(s + lambda) <= Z(n^4; s + lambda)^(abs(Lambda)/n^4). (LB) (CITED: `gap-crux-restate.md` L41): Z_Lambda(s) >= exp(f(s) abs(Lambda)). QED

**Corollary LD1 (PROVED GIVEN Lemma 4.2 of row 708).** Let t >= max(3, n) be an integer, s outside N_B, W the event A > 6 abs(Lambda) u_0. Then

    dG/ds <= 6 t abs(B) E_t[(abar_inf - A/(6 abs(Lambda))) 1_W] + 12 t abs(B) exp(-t abs(B) J_n).

Proof. dG/ds = 6 t abs(B) (abar_inf - E_t[A/(6 abs(Lambda))]). Split the expectation on W and its complement. On the complement drop the term -A <= 0 and use abar_inf <= 2. Apply Lemma LD. QED

What it gives. In the limit of exact data, sup over lambda of [f(s) - f(s + lambda) - 6 lambda u_0] is the large-deviation rate of the action density. For a second phase with action u_2 that becomes stable at s_c > s it equals the integral of 6 (u - u_2) from s to s_c. That is phi (ARGUED: the Legendre form). So Lemma LD reproduces the energy of the collective level from free energies alone, and the last term of LD1 is the level's part of the shift. By Arithmetic TW it is harmless once J_n >= (m + 2.21)/abs(B).

Why it is not a proof.
1. Resolution (ARGUED). The data are f(s) from below and F(n^4; sigma)/n^4 from above, on sigma in [s, s + lambda]. With a bracket of width delta per site, J_n > 0 can be shown only for a deviation eta = u(s) - u_0 with 18 eta^2/f'' > delta (optimise lambda; f'' is 6 times the specific heat per plaquette). A first-order point with latent action below that eta is not seen. The rate of the collective level, 1/(s_c - s), does not depend on Du. So small-torus free energies with a finite error exclude strong transitions only.
2. No evaluator. The brackets I can prove by hand at s = 1 are f >= -6 (Jensen with the Haar mean of the action) and f <= log(2 I_1(6)/6) - 6 = -2.98 (Holder with exponent 6, each link lies in 6 plaquettes; RECALLED form of the inequality, not rebuilt). Width 3.0 (GUIDE floats). A useful bracket is below about 1e-2. An exact F(3^4) is an integral over 324 group elements (row 1326, Lemma DIM).
3. The term on W is untouched. It holds the local part (L) and every inhomogeneous state (droplets). The conditional law on W has no reflection positivity.

Twin readings. Lemma LD and LD1 hold for U(1), for 5D (with n^5 and 10 plaquettes per site) and for K7 (with the mixed action in place of A and its own bounds). At a first-order point J_n <= 0 for u_0 at or above the action of the second phase: f(s_c + lambda) >= f(s_c) - 6 lambda u_2 by convexity, so the supremum is at most 0 (PROVED, one line). So the lemma fails in the twins exactly where it must. Away from the transition it holds in the twins too; it is not the place where SU(2) is read.

### 4.3 Complex coupling and the Borel-Caratheodory inequality (fails at an extensive cancellation)

**Lemma BC (PROVED GIVEN the Borel-Caratheodory inequality for the first derivative, RECALLED: if g is analytic on the disc of radius r about s and Re g <= M there, then abs(g'(s)) <= 2 (M - Re g(s))/r).** Let t >= 4 be an integer. Assume G(t; B; .) extends analytically to the disc of radius r about s with Re G <= C G(s) on it, C > 1. Then dG/ds <= 2 (C - 1) G(s)/r, and the inequality of (VIR-band) holds at (t, s) with K = 2 (C - 1) G/(r t eps_t).

Loss (GUIDE). If S is about N exp(-t m(z)), the hypothesis holds with r = log C/(t abs(m')), and the lemma returns 2 (C - 1)/log C times the true rate. The factor tends to 2. The true integral of the rate is about 3.4 (row 708 GUIDE), so 6.8 against the allowed 10.17. The lemma fits the room.

First failing line. Re G(z) = log abs(Z_Lambda(z)) - t Re e(z). The only bound I have is abs(Z_Lambda(z)) <= Z_Lambda(Re z). Then Re G(x + iy) <= G(x) + t (e(x) - Re e(x + iy)), and e(x) - Re e(x + iy) is about (y^2/2) e''(x), which is extensive: 3 chi abs(B) y^2. So C - 1 is of order t abs(B) y^2/G. That is Lemma SQ of row 1522 again (a square root of the volume). The hypothesis of Lemma BC needs the same cancellation between F and t e at complex coupling that (VIR-band) needs at real coupling. It also needs Z_Lambda and lambda_0 free of zeros on a disc of radius about 1/(K t m), about 1/300, uniformly on a torus with 2^60 t sites. That is a zero-free statement of the kind of Route Z (`gap-zf-box-x.md` L155, L207), with a radius that shrinks like 1/log b and not with the gap. I did not prove it. Twin readings: Lemma BC is blind; its hypothesis fails at a transition (zeros reach the real axis at distance 1/volume).

### 4.4 The symmetric torus and the reflection chain (no gain)

Proposition Delta (CITED, `gap-mid-max.md` L144) is a downward tool: G(a; b^3) <= (b/a)^3 Delta(a^4). It bounds G, not its s-derivative. The s-derivative of Delta(a^4) is the finite-size shift of the plaquette on the torus a^4. That is the same problem in a symmetric form. The reflection chain bounds F from above and (LB) bounds it from below, each with errors per site. The target needs a relative error of order one on a quantity of size 1e-3 spread over 2^60 t sites. This is Way 3 of row 708. No new line.

### 4.5 What was not attacked

- The strong-coupling segment on the large cube ((BAND-sc), row 1522 6.3 row 2). It is open (S4). It moves no endpoint, and by (S1) it is not needed where the cube is colder than 5.05e-4.
- (L), the rate of local excitations, by any direct method. Rows 708 (three ways) and 1522 (four attacks) stand.
- No guide run of the two-side test of row 1867 4.5.

## 5. What cannot work, and what a proof must contain

**Proved in this file.**
- Lemma NOORD: no order between the normalised transfer operators at two couplings unless the vacuum is the same. Operator-monotone arguments for (LEV_K) are closed without a vacuum-to-vacuum map.
- Lemma LD, Corollary LD1: the part of the thermal shift from configurations with low total action is at most 12 t abs(B) exp(-t abs(B) J_n), with J_n read from one small torus and the bulk free energy. At a first-order point J_n <= 0.
- Arithmetic TW: in the two-family model the collective level is harmless on the cube 2^20 when abs(B) phi >= m + 2.21.
- Lemma BC: (VIR-band) at a point follows from a one-sided bound of Re G on a complex disc, with a loss factor 2 (C - 1)/log C.

**Argued.**
- (R1) The filter of row 1867 4.4 is right in a sharper form. The big cube needs a positive lower bound on phi from a box of side below about 2^14 at the same coupling. It does not need the level rate. The burden ends on the smallest box of any family.
- (R2) Small-torus free energies with a finite error per site exclude only transitions with a latent action above a resolution. The collective rate does not depend on the latent action. So free-energy data alone cannot give (C) on a whole interval; they can give it at single couplings.
- (R3) After (C), the open input is (L): the logarithmic fall of the levels of local excitations. It is a bound on the lattice beta function read from the spectrum. No attack of this file touches it.
- (R4) No qualitative property decides. The four false twins on file share every structural property of the 4D SU(2) Wilson weight in some combination: U(1) Wilson (log-linear, d = 4), 5D SU(2) Wilson (same group, same weight), K7 (same group, same dimension), SU(5) Wilson in 4D (log-linear, d = 4, simple and simply connected; CITED: `gap-crux-fp.md` L283 and `gap-largen-gpu-build-astra62.md` L6, numerics of Lucini, Teper and Wenger, not opened here). So log-linearity in (1/2) tr U_p, the only exact property named in row 708 L357, cannot be sufficient even with d = 4 and a simple group. A proof must contain an inequality with a numerical margin that reads N = 2, d = 4 and beta_A = 0 together. This agrees with the ladder rule of 2026-11-29T07:21:12Z.

**Readings of the main claims.**

| Claim | U(1) 4D | SU(2) 5D | K7 |
|---|---|---|---|
| Arithmetic TW | holds; (COLL) fails near 1.0111 | holds; (COLL) fails near 1.64 | holds; (COLL) fails on the line |
| Lemma NOORD | holds (blind) | holds (blind) | holds (blind) |
| Lemma LD, LD1 | hold; J_n <= 0 at 1.0111 | hold with n^5; J_n <= 0 at 1.64 | hold with the mixed action; J_n <= 0 on the line |
| Lemma BC | holds; hypothesis false at the transition | same | same |
| (R4) | is a twin | is a twin | is a twin |

None of the proved statements gives a false result for a twin. None of them reads SU(2).

## 6. For the lead

1. (VIR-band) is not proved. No collective-level bound is proved for 4D SU(2). The strong endpoint did not move.
2. The "smaller boxes" direction is now exact. For the collective level the tool exists as a statement (Lemma LD). It needs F(n^4; sigma)/n^4 and f(s) to a per-site error below about 18 eta^2/f'', and no evaluator gives that. It cannot see weak transitions. I do not recommend a further row on it unless a row can bound F(3^4) or F(4^4) to about 1e-3 per site at s between 0.5 and 2.2. That is a certified-computation question (row 1326 says no for exact contraction).
3. The remaining input (L) is the beta-function bound. This is the seventh record that the route returns to it (rows 708, 934, 1517, 1520, 1522, 1867, here). I name no new entry point.
4. Checks owed if any statement here is used: Lemma LD (the four applications of Lemma A (a) for t and b not multiples of n; the use of (LB) on the torus t x b^3); Lemma NOORD (the simplicity input for the theta-th power); Lemma BC (the recalled inequality; analyticity of G at integer t is (F2) of row 1522); Arithmetic TW (the constant 2.21).

## 7. Not done

- No proof of (VIR-band), of (C) or of (L).
- No computation. The numbers 10.174, 2.21, 12000, -6, -2.98 are floats from a few lines of Python, used as guides or as plain arithmetic bounds; no proof step rests on a float except log(12 x 2^60)/20 < 2.21 (2.2037).
- Borel-Caratheodory and the Holder form are recalled, not rebuilt.
- I did not read the proofs of Theorem S, Theorem SH, Theorem U, or the Neon twin (row 1872; no file on this clone).
- The two-family model is a picture, not a theorem about the spectrum.

RESULT: the strong endpoint did NOT move (it stays at 0.50212); (VIR-band) is not proved and no collective-level bound for 4D SU(2) is proved. Proved by hand, author only, unchecked: Lemma LD with Corollary LD1 (reflection chain plus Chebyshev: on every torus t x b^3 the part of the thermal shift from low-action configurations is at most 12 t abs(B) exp(-t abs(B) J_n), J_n read from one small torus n^4 and the bulk free energy at the same coupling; J_n <= 0 at a first-order point, so it fails for U(1), 5D and K7 where it must); Lemma NOORD (no operator order between two couplings unless the vacuum is the same); Lemma BC (a complex-disc sufficient condition with loss factor 2); Arithmetic TW (on the cube 2^20 a collective level is harmless once abs(B) phi >= m + 2.21, so the big cube needs only a positive lower bound on phi from a box of side below about 2^14, not the level rate). ARGUED: row 1867's "smaller boxes" filter holds in this sharper form and ends at the smallest box; small-torus free-energy data cannot exclude weak transitions and have no evaluator; the open input after the collective level is the local rate (the lattice beta-function bound), which no attack here touches; with SU(5) as a fourth twin, log-linearity of the Wilson weight cannot be the deciding property, so a proof needs a numerical margin that reads N = 2, d = 4 and beta_A = 0 together.
