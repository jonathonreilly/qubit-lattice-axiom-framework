# Check 2542 — check 2c of the row-2533 plan (the one check of its run H)

Checker: Claude Opus 5.5, maximum effort, fresh session, not the author.
INPUT: LANE/library/plan-2533-H-astra63.md (row 2540, author gpt-6.3-astra).
BRIEF: LANE/committee-Y/BRIEF-2540.txt.
PLAN: LANE/library/next-plan-2533-astra63.md (+ files in LANE/ym4d-plan-2533/), check 0 = row 2536.
LANE = ./.claude/science/physics-loops/ym4d-hard-route-20261030 (staged at lane tip fc70cb538 + rows 2536-2540).

Status: complete (file created at start; sections appended as work proceeded; the RESULT line is the last line).

## 0. Work log / checkpoint

- Started 2026-12-21. No earlier check.md existed: fresh run.
- Read BRIEF (= C.txt + footer), INPUT, BRIEF-2540 (= H.txt + owner frame), PLAN in full before any earlier assessment.
- Independent numerical guide done (check-2542/num/guide_bessel.py, .log): Bessel-K data path, reproduces the author's table.
- Then: Lean encoding of my own (jobs 1, 3); the author's Angle.lean rerun (job 2); base sources for §4/§5;
  then P0 (row 2536) for the CHECKED inputs INPUT cites (§7).
- Last: re-verified every INPUT and PLAN line reference used in §§9-11 against the files; companion Lean file
  Delay2542.lean (jobs 4 and 5) for note N7 and the remaining dispatch logic; register, dispatch, RESULT.
- No open obligation remains in this run. Nothing was written outside this folder.

## 1. Scope, imports and trust boundary (fixed before the line-by-line check)

Labels: PROVED = complete written proof given here; CHECKED = by whom; ARGUED; GUESSED; CITED (file:line).
L = LANE. N = _releases/OpenAI-YM-20261104/lean/YangMills (.lean implicit). In = INPUT line numbers.

Imported (not paid by INPUT, not re-verified here, per "no base verification"):
- I1. The November statements as hypotheses (matching, volume limit, phase selection by trains, station law,
  reconstruction, locality, spectrum condition, Lorentz covariance, implementation law, cyclicity, unique vacuum).
- I2. The positive spin-two curl representation (In:29-34, eq. (1)): C(t) = ∫ e^{-tE} dν with
  dν = s dρ2(s) |p|^4 d^3p/(2E), m = √s > 0; from plan-2524-D-astra63.md:20-28 (row 2529 check) and P0.
- I3. t^10 C(t) → Y0 > 0 (so d(0+) = 10 log 2) from N/ScalingLimits:94-114 + Maxwell contraction (P0:99-101).
- I4. PLAN's consumer (2) and "H iff (d bounded or m_W > 0)" (P:72-106, confirmed by check 0).
- I5. The 2524 support lemma (smoothing, wave in an extra coordinate, timelike-segment propagation,
  domain-safe frequency support, rotation/translation/boost endgame), next-plan-2524-astra63.md:398-453,
  checked in row 2525.

Everything in INPUT §§2, 3 and the controls of §6 is real analysis on the class (1) + I3; I re-derive it below
by my own route. §4 is lattice reflection-positivity reasoning resting on I1. §5 re-uses I5 with new geometry.

## 2. Integrity of what was checked

- PROVED (hash) · LANE/library/plan-2533-H-astra63.md has SHA-256 90d704c7…cc08, equal to the author's own pin of
  plan-2533-H.md in H-2540/audit.log. Angle.lean 3089aec7…618b, guide.py 251ff08c…a1, job2.log 323f429d…93 also
  match the pins, and job2.source equals Angle.lean byte for byte. PLAN (21b00c1e…1392) and P0 (e6033f41…61c7)
  match the hashes the author recorded, so INPUT was written against the same PLAN and check-0 texts I read.
- INPUT's citations of P0 (P0:25-75 §§2-5, 37-50 the detector, 54-68 §1.3 logic, 70-73 the cut, 99-101 the
  Maxwell constants 96p/72p, 319-338 register rows 1-16) point to the right places (read by me).
- Order of work: BRIEF, INPUT, BRIEF-2540, PLAN in full, the base files named in §4 below, my own derivations
  (§§3-6 here) and my guide; P0 was opened only afterwards, to verify INPUT's CHECKED inputs (marker: §7).

## 3. INPUT §2-§3 (the spectral criterion): line-by-line re-derivation

Setting (I2): σ := s dρ2(s) is a positive measure on masses m = √s > 0; per orbit, with x = tm, y = t(E−m),
C carries the density 2π(E²−m²)^{5/2}e^{−tE}dE, S_{−1} = F/5 carries (E²−m²)^{3/2}, S_1 carries (E²−m²)^{7/2}
(|p|^4 d³p/(2E) = 2π|p|^5 dE; I re-did the radial integration).

3.1 PROVED · One IBP on each orbit (boundary terms vanish at E = m and ∞) gives
  ∫E(E²−m²)^{β−1}e^{−tE}dE = (t/(2β))∫(E²−m²)^β e^{−tE}dE.
With β = 5/2 this is F' = −tC (so F(t) = ∫_t^∞ uC(u)du, F(∞) = 0 by domination); with β = 7/2 it is
g := −tC'/C = t²S_1/(7C). With b := t²C/F = −tF'/F: E_F[tE] = b, E_F[(tE)²] = t²F''/F = b(g−1)
(F'' = −C − tC'), hence U := Var_F(tE) = b(g−1−b), and t·d(log b)/dt = 2 − g + b, i.e. ḃ = b − U.
h := b/t = −F'/F has h' = −U/t² ≤ 0, and h ↓ inf supp(F-energy measure) = m_W (the weight |p|^{-2} is finite
and positive a.e., so F and C have the same support infimum). (3) HOLDS.
Spatial-moment check (In:66-71): E_F Z = 5b, E_F Z² = 35bg, Var_F Z = 35U + 35b + 10b². HOLDS (re-derived
with the IBP identity t∫E|p|^5 = ∫|p|^5 + 5∫E²|p|^3 per orbit; kernel identity in my Lean file).

3.2 Within-orbit bounds (In:73-95).
- PROVED, different route for b > 4, g > 6 · For the orbit law (E²−m²)^α e^{−tE} on E > m, the score identity
  ∫ d/dE[E(E²−m²)^α e^{−tE}] dE = 0 gives  t·E[E | m] = 1 + 2α·E[E²/(E²−m²) | m] > 1 + 2α  (m > 0).
  α = 3/2 (F law) gives b > 4; α = 5/2 (C law) gives g > 6. This is not INPUT's route (INPUT uses
  E(r/y) < 1/(2α)); same conclusion. Consequence (5): d − A = f(2t) − f(3t) = ∫_{2t}^{3t} g dℓ > 6 log(3/2). HOLDS.
- PROVED (same identities as INPUT, re-derived and kernel-checked as algebra) · With r = y/(y+2x), q = E r,
  n = E y: 1 = αE(1/y) + αE(r/y); n = 1+α+αq; Var y = n + αCov(y,r); Cov(y,r) = n(1−q) − 2xq ≥ 0
  (Chebyshev, r increasing); 1 − q = 2xE(r/y); E(r/y) ≤ qE(1/y) (Chebyshev, r ↑, 1/y ↓) gives
  α(1+q)E(r/y) ≤ q, hence Cov ≤ 1 − q and 1+α ≤ Var y ≤ 1+2α. Endpoint limits Gamma(α+1), Gamma(2α+1). HOLDS.
  Numerical guide (different data path, quadrature over x ∈ [0.001, 10^4]): §3.7.
- (4) PROVED · total variance: U = E_F[Var(y|x)] + V with E_F Var ∈ [5/2, 4]; and bR = [U−4]_+ by the
  definition of R (R = [U/b − 4/b]_+). So 0 ≤ V − bR ≤ 3/2 and R = 0 on one orbit. HOLDS.
  Remark (mine): U ≤ 4 + bR is the definition of R; (6), (8), (9) never use the variance bound, only b > 4.
  The bound is used for the reading "R measures mass changes" and in the controls (iii), (v) of §6.
- a' ∈ (0,1], V ≤ V_m, √V_m ≤ √V + 3/4: PROVED (re-derived: n' = Cov(y, 2α/(y+2x)) ≤ 0; in z = x+y the
  x-score −2αx/(z²−x²) increases in z and the endpoint density is 0; a is 1-Lipschitz; n ∈ [5/2,4]). HOLDS.

3.3 (6) PROVED · A = ∫_t^{2t}g dℓ − ∫_{2t}^{3t}g dℓ with g = 1 + b + U/b. The 1 gives log(4/3). The b part is
the second difference of log F = ∫λ_t U du/u² (since (log F)'' = U/u²); U ≤ 4 + bR, the tent integral of
4/u² is 4 log(4/3), and λ_t ≤ t, h ↓ give ≤ b(t)∫_{J_t}R dℓ. The U/b part: drop the negative integral,
U/b ≤ 4/b + R < 1 + R. Total L_0 = 5 log(4/3) + log 2. HOLDS. Series cost L_0·2^{1−K}: HOLDS.

3.4 (8), (9) PROVED · h' = −U/u² ≥ −4/u² − hR/u (since U ≤ 4 + bR) and the integrating factor
Φ = exp∫R dℓ give (9) on any interval (the restriction b ≥ B only serves to bound ∫R by I_B). The b part of
A equals ∫_t^{2t}[h(v) − h(v+t)]dv; the three cases (b(v) ≤ B; b ≥ B on [v,v+t]; first hit of B at w)
give h(v+t) ≥ e^{−I_B}h(v) − B/v, and ∫_t^{2t}b dℓ ≤ d (g > b). High part of U/b ≤ (4/B)log 2 + I_B; low
part via the absolutely continuous log min(b,B) ≤ log 2 + log(B/4); the 1 costs log(4/3) < log 2.
So A/d ≤ L_B/d + 1 − e^{−I_B} + I_B/d with L_B = (B+2+4/B)log 2 + log(B/4). Recrossings are harmless. HOLDS.

3.5 (10)-(12) PROVED ·
- (11): d = 2 log 2 + ∫_t^{2t} b dℓ + log(b(t)/b(2t)) (from U/b = 1 − (log b)˙); ∫_t^{2t} b dℓ = ∫h du ≤ b(t);
  b(2t) > 4 gives d(t) < b(t) + log b(t). Since x + log x increases, d(t0) ≥ D + log D ⇒ b(t0) > D. HOLDS.
- (10): with P_B ≤ P and b(t0) > D = Be^P, (9) gives b(w) ≥ 4 + (w/t0)(b(t0)e^{−P} − 4) > B up to any first
  return, so there is none, and m_W = lim h ≥ (b(t0)e^{−P} − 4)/t0 > (B−4)/t0. HOLDS (only ∫_{t0}^∞ is used).
- (12): visits at level k ≥ K (2^K ≥ D + log D) satisfy d/(4e^P) < b/(2e^P) ≤ m_W t ≤ d (b e^{−P} ≥ 8 gives
  b e^{−P} − 4 ≥ b e^{−P}/2; d < 2b), so J_t ⊂ [2^k/(4e^P m_W), 6·2^k/m_W]; each u lies in at most
  1 + ⌈log2(24e^P)⌉ of these intervals; 1 − e^{−z} ≤ z. The bound counts no visits and takes the full sup. HOLDS.
- Converse (In:157-162): bounded d ⇒ b < g ≤ 2d(t/2) bounded, high set empty; unbounded d with H ⇒ m_W > 0
  (P:84-92, I4) and ∫_T^∞ R dℓ ≤ ∫(U/b)dℓ = log(b(T)/(T m_W)); near 0, b < 2d(t/2) → 20 log 2 < 14. HOLDS.
  So on the class (1)+I3+I4: H ⟺ ∃B ≥ 8 with P_B < ∞ ⟺ (same with V/b or V_m/b). An equivalence, as INPUT
  says; no strict weakening is claimed and none exists.
- (13) PROVED: U/b ≤ 4/b + R ≤ 1/2 gives (log b)˙ ≥ 1/2, no return, P_B ≤ 2K1/(δB^δ), and the explicit
  m_W lower bound. (13) is strictly STRONGER than H on spin-two data (control (v) of §6 has a gap and R ≳ b^{1/3}
  along t_n), so it is a sufficient test, not a weakening. HOLDS.

3.6 What §§2-3 do not give. P_B < ∞ is H restated (both directions above), so the "first missing estimate"
of INPUT (a finite log-time integral of an envelope of (W) over b ≥ B) is H itself, rescaled. The threshold
(10) is usable only with a number P, and no P is known on any matched law. No unconditional K follows.

3.7 Guides (checker's own; never proof steps). check-2542/num/orbit_var.py (.log): direct quadrature of the
orbit law for α = 3/2, 5/2 and x from 10^-3 to 10^4: 1+α ≤ Var y ≤ 1+2α, x + n > 1+2α and both identities
hold at all 24 points (0 violations; Var decreases from 1+2α to 1+α). check-2542/num/ineq_guide.py (.log):
(5), (6), (8) for B ∈ {8,14,50} and (11) on three atom spectra built to have late crossovers (two atoms;
mass 5 plus an e^{-60} massless orbit; a three-step cascade), 26 times: 0 violations. The guide also shows
the effect INPUT prices: at a crossover b drops from 32 to 4.6 between t = 30 and 40 and R spikes to 2.7,
while A/d reaches 0.87 at d = 20; (8) holds there only because I_B is large.

## 4. INPUT §4 (Wilson estimate on rare half-cut events) and §4.6 ((W), (W1), (W2))

Base statements read for this section (no verification of their proofs): N/WilsonLattice:20-57 (product Haar
prior, one orientation per geometric plaquette, density exp(−β Σ(1 − Re tr U_p/(n+1)))), N/CutoffTrajectory:35
(4 divides every period, so both site reflections exist, each with a second fixed plane), N/FiniteVolume:13-50,
M0/Source/Construction:20-100 (`translation`, `reality`, `rotated`: a signed coordinate permutation and star
map cylinder tokens to tokens at the mirrored site). These are the statements INPUT cites for the second mirror.

4.1 Reflection positivity in both directions (In:185) · PROVED (standard; re-derived): for a site reflection
every bond and every plaquette lies in one closed half, seam plaquettes depend on seam bonds only, so the
Wilson weight factorizes as e^{−S_+}e^{−S_0}e^{−S_−}; the reflection preserves Haar and Re tr; hence
conditional independence of the open halves given the seam, and E[Θ(G)G] ≥ 0 with its Cauchy–Schwarz
|E[FG]|² ≤ E[F Θ(F)]·E[Θ(G)G] for bounded measurable F (closed negative half), G (closed positive half). HOLDS.

4.2 (14) · The identity E[H conj(p_Q) p_Q'] = E[H Θ0(QL_P) Q'L_P] for 0 ≤ H(X) ≤ 1 is PROVED (conditional
independence plus E[Θ0 F | X] = conj E[F | X]). Its limit for H = 1 (phase average of the central reflected
word weighted by |P|²) and the translation invariance of each phase signature (In:196) rest on I1 and on the
train argument of plan-2524-D:226-255 that check 0 accepted for PLAN (3). I read the argument; I did not
re-verify the tube-boundary details: ARGUED (by me), HOLD conditional on I1, no new import beyond PLAN (3).

4.3 (16) z(Θ1 W) = conj z(W) at every character · PROVED given I1 (station law) and the native token
transformations: spatial RP applied to the 1/J average of J time-station copies of D = W − Θ1Θ0W in x1 > 0
gives −(1−1/J)∫|d_W|² dμ_ph + O(1/J) ≥ 0, so d_W = 0 μ_ph-a.e., and everywhere by continuity and full support.
Uses time-station factorization only, no spatial clustering, as INPUT says. HOLDS.

4.4 (17) · PROVED given I1: with E in the closed negative spatial half and Q strictly in the positive half,
(a) the selector L_P may be replaced by LM (J-averaged trains of signature S on disjoint station lists, L left,
M right), which changes the prediction by o(1) in L² because every L_iM_j realizes S·S = P and the time
reflection keeps the two preparations apart; (b) spatial Cauchy–Schwarz (4.1) bounds |E[1_E Γ_L D_Q Γ_M]|² by
E[1_E Θ1(1_E) Γ_{LΘ1L}] · E[Θ1(D_QΓ_M) D_QΓ_M] (I checked Γ_LΘ1Γ_L = Γ_{LΘ1L}, which needs Θ0Θ1 = Θ1Θ0);
(c) the first factor is ≤ E[1_E |E[LΘ1L | X]|²] by (14) with H = 1_E 1_{θE} (both indicators are functions of X;
dropping 1_{θE} is legitimate only after time conditioning, exactly as INPUT warns); (d) off-diagonal pairs
L_iΘ1L_j have signature S·conj S = P by (16) (S real), diagonal pairs cost O_S(1/J); (e) J → ∞ at fixed S,
then localization. Result: limsup* E[1_E|p_Q|²] ≤ √π(E)·√G_Q. HOLDS. G_Q ≥ 0 by spatial RP; no bound on G_Q
as a function of t is claimed or available.

4.5 (19)-(20) · (19) PROVED given I1: the star-limit Gram of spatial translates of the predicted curl at height
t/2 is the Fourier transform of e^{−tE}dν (trace over components), so the multipliers 1, ip_a, 1/|p| give
C, S_1, S_{−1}. Density of span{e^{ip·x}: x in an open ball} in L²(e^{−tE}dν) on functions of p: PROVED (the
transform of ū e^{−tE}dν is analytic on |Im x| < t/2 since E ≥ |p|; vanishing on a ball forces u = 0).
(20) is the triangle inequality plus (17). HOLDS.

4.6 (21)-(22) · PROVED: with approximation error ≤ √S/4 and π2(E) ≤ [256(1+G/S²)]^{−1}, the discarded squared
norm is ≤ (1/4+1/4)²S = S/4; the conditional-mean test {j > 256(1+G/S²)w} satisfies (21) by integration
(E[1_E w] < E[j]/K ≤ 1/K), also on {w = 0}; and C(2t)² + J_keep ≥ 3S/4 gives
0 ≤ A_keep ≤ A ≤ A_keep + log(4/3). Summability with the retained numerator ⟺ H (cost ≤ 2^{1−K} log(4/3)). HOLDS.
Note: the trimming is relative to S = C(t)C(3t), not to the angular numerator S − C(2t)²; it removes nothing
specific to a change of direction. INPUT says so (In:280).

4.7 (W), (W1) · PROVED. Untrimmed, the (W) quotient equals g − 1 − b − 4/b + (λ−b)²/b with 0 ≤ (λ−b)²/b < 1/b.
Trimming S_j to S_j^o ∈ [(1−b^{−2})S_j, S_j] (from (20) with η = 1/(2b) and π(E_j) ≤ 1/(16b⁴(1+G_j/S_j²)))
and positivity of both coefficients (5λ² − 20 > 0 for λ ≥ 8) give R_o ≤ R + 1/b,
(1−ε)R ≤ R_o + ε(1+2λ), and with ε = b^{−2}, b ≥ 8, λ ≤ b: ε(1+2λ)/(1−ε) ≤ 3/b, so R ≤ 2R_o + 3/b and
U ≤ 7 + 2bR_o. (Kernel: w1Numeric, w1Rearrange, w1Upper, w1U.) HOLDS. The consumer (In:305): with an envelope
of log-time integral ≤ Q on b ≥ B ≥ 14, (9) holds with 7 and 2·envelope, D = Be^{2Q}, m_W ≥ (b(t0)e^{−2Q} − 7)/t0,
(8) with 7/B in L_B, (12) with P = 2Q (needs b e^{−2Q} ≥ 14). Re-derived. HOLDS. Converse via R + 1/b. HOLDS.
So the (W)-envelope criterion is again equivalent to H: no weakening.

4.8 (W2) · PROVED: low end, per orbit E_u/E_r ≤ 2/r and E_u − E_r ≤ 2 for r < a ≤ 1 ≤ u ≤ 2 give a removed
fraction ≤ 2e²a^{6+2j}/(6+2j) < 1/(4b²) at a = e^{−1}/b; high end, retaining e^{−tE/2} and C(t/2) = e^{d(t/2)}C(t):
fractions ≤ 1/(7g b²) and ≤ 5e^{−d(t/2)}/(4096 b³), both < 1/(4b²). With the restricted readings' own
threshold 256b⁴(1+G_j/S̃_j²) and η = 1/(4b), total removal ≤ 3/(4b²) < b^{−2}, so (W1) is unchanged. HOLDS.

4.9 Failed method (In:319-324) · PROVED: the signed integrand z/7 + (5λ²−20)/z − (1+2λ) equals
−(2λ²+7λ+20)/(7λ) < 0 at z = 7λ (kernel: signedAt7l), is positive near the lower annulus end, and z = 7λ lies
inside (W2) (Λ > 2b ≥ 16, Λ² > 7b). So no bound on each positive reading separately, and no positivity of the
spatial Gram alone, can bound (W) from above: the relative weights are needed. Exact scope: this one inference
(norm bounds on the two positive readings); it is not a Wilson counterexample and kills no target.

4.10 What §4 buys · All of §4 is in the same phase, with the same star-limit order and selected character.
Its permitted use: any future envelope bound for (W) may ignore half-cut events of small selected-vacuum
probability, at the stated t-dependent price (thresholds involve G/S², which is not controlled in t).
It pays no part of H. INPUT's own assessment (In:280, 305) is accurate.

## 5. INPUT §5: the full-space comparison (23), m_W/2 ≤ m_phys ≤ m_W

What is new relative to the checked 2524 lemma (next-plan-2524-astra63.md:398-453; P0 §3 re-derived it with the
constant a/16): (i) the bra is cut by the joint momentum spectral measure into finitely many pieces of radius
≤ r around centres c, before the support cone is used; (ii) the tips, observation strip and band are chosen
with free parameters instead of the fixed numbers (5/2−20, 15/2, 3, 4, 1/2). Everything else (smoothing by
sinc products of widths ∝ j^{−ζ}, the wave U in one extra coordinate, the timelike-segment propagation by
spherical harmonics, the energy argument on expanding balls, the cutoff removal, the rotation/translation/boost
endgame) is the imported lemma I5, used at the same scope.

5.1 Upper inequality · PROVED: ⟨Ω, W(f)Ω⟩ = 0 (curl of a translation-invariant expectation), so the energy
measure of W(f)Ω lives on spec(H|Ω⊥) and m_W = inf supp ν ≥ m_phys (ν ≠ 0 by I3). HOLDS.

5.2 The frequency support (24) · PROVED (re-derived): for ψ in 0 < H ≤ e, ψ_c = E_P(Δ_c)ψ is still in the
band and has momentum in Δ_c ⊂ ball(c, r). The term with W on the vacuum has frequencies in the 4-momentum
support of the curl, hence ω ≥ m_W (the energy marginal of a positive measure has the support infimum of ν;
no domain issue since AW(f)Ω is a vector and W(f)Ω = 0 when f̂ vanishes near that support). The other term
has frequencies p − q, p ∈ spec(ψ_c), q ∈ forward cone, so |q| ≥ |k − c| − r and ω ≤ e − |q| ≤ e + r − |k−c|.
The two-variable translation argument with a domain bra and norm approximation is the one checked in 2524
(441-443 there); restriction to the diagonal adds supports, the first being compact. HOLDS.

5.3 Geometry · PROVED, and kernel-checked for all parameter values (Check2542.lean: segmentInZero,
inDoubleCone, bandInStrip, parametersExist):
- after smoothing of radius ξ the zero-jet region on y = 0 contains {a − |k−c| < ω < M} if e + r + 2ξ < a and
  M < m_W − ξ (a ξ-move of the cone graph costs at most 2ξ by the 1-Lipschitz bound);
- with n the unit vector along k − c, |k + (1−θ)Ln − c| = |k−c| + (1−θ)L exactly, so every point of the segment
  from (l−L, k+Ln, 0) to (M', k, 0) satisfies ω − (a − dist) = (l − a) + |k−c| + θ(M' − l) > 0 and ω < M;
  the segment is timelike since M' > l;
- (τ, k, y) with |y| ≤ R is in the open double cone iff L² + y² < (L+τ−l)² and |y| < M' − τ; both hold under
  L² + R² < (L+τ−l)², τ + R < M';
- the slice ω = τ then vanishes with its ω-derivative for all k and |y| ≤ R; for |ω| < R − τ the ball of
  dependence of (ω,k,0) at height τ has radius |τ − ω| < R;
- feasibility: the constraints e + r + 2ξ < a < l < τ < R < M − τ, τ + R < M' < M < m_W − ξ, L large, are
  satisfiable iff 2(e + r) < m_W; the kernel checks an explicit choice (δ = (m_W − 2(e+r))/20, ξ = δ/2,
  a = e+r+2δ, l = e+r+3δ, τ = e+r+4δ, M = m_W − δ, R = M/2, M' = (R+τ+M)/2, Lδ = R² + δ) with R − τ > 0.
  Letting r ↓ 0 (finitely many pieces for each r) gives every e < m_W/2.
HOLDS.

5.4 Endgame · PROVED given I1 and I5: pairing with h(x⁰)(−|x|²/2) times a causal-shadow cutoff, ĥ supported
in |ω| < R − τ, ∫h = 1, gives ⟨ψ_c, δ_rot(A)Ω⟩ = 0 (integration by parts turns the curl moment into the local
rotation charge, cutoff-derivative terms are spacelike to supp A, implementation law on every letter); summing
over pieces, ⟨ψ, δ_rot(A)Ω⟩ = 0 for all compact words A; rotated words and cyclicity give R(θ)ψ = ψ; then
T(a)ψ = T(−a)ψ, so momentum 0; a boost moves positive energy at zero momentum to a disjoint momentum set,
and strong continuity forces ψ = 0. So the band (0, e] is empty for e < m_W/2: m_phys ≥ m_W/2. HOLDS.

5.5 Independent derivation (mine, different method; ARGUED, not a proof) · Jost–Lehmann–Dyson heuristic:
represent B̂ by two-sheeted hyperboloids (centre (u0,u), mass √s) that avoid the gap region
G = {e + r − |k−c| < ω < m_W}. Connectedness of each sheet and the asymptotics |k| → ∞ force the upper sheet to
satisfy u0 + √s ≥ m_W and the lower sheet u0 + |u − c| ≤ e + r. Then every lower-sheet frequency is
≤ u0 − √s ≤ 2u0 − m_W ≤ 2(e + r) − m_W (kernel: jldLowerSheet), while upper sheets are ≥ m_W. So B̂ = 0 on
(2(e+r) − m_W, m_W), which contains ω = 0 exactly when 2(e + r) < m_W: the same threshold as 5.3, by a different
route. (JLD with a causal shadow of positive radius D is used here only as a heuristic.)

5.6 Sharpness (mine; ARGUED) · For a free massive scalar of mass m0 (which satisfies every premise used: Wightman,
locality, a stress tensor implementing rotations on all fields, cyclicity), the curl creates two-particle states
with s ≥ 4m0², so m_W = 2m0 = 2m_phys: equality in (23). No argument from these premises can give a factor
above 1/2, and the old constant 1/8 was not sharp. This matches P0's own expectation "m_W ≤ 2m0" (P0 §3).

5.7 Verdict on (23) · HOLD, conditional on I1 (reconstruction of the selected phase with locality, spectrum
condition, covariance, implementation law, cyclicity, unique vacuum, nonzero detector) and I5 (the analytic
steps of the 2524 lemma). Trust boundary: the analytic propagation and smoothing lemmas are imported (checked in
row 2525 and re-derived in P0 §3); the new momentum cut, the support (24), the free-parameter geometry and the
feasibility threshold are verified here (geometry in the kernel). Consumer: PLAN (2)'s last line, so
m_phys ≥ (d(t0)/t0)·exp(−2Σ_{k≥K}e_k)/2, and with (10) m_phys ≥ (b(t0)e^{−P} − 4)/(2t0). Permitted use: replace
1/8 by 1/2 wherever the 2524 hole implication is applied with a = 2m_W−; it changes no open step.

## 6. INPUT §1 (falsifier, guide, detector), §6 (controls) and §7 (Lean)

6.1 Predeclared falsifier (In:7) · It targets a uniform fractional saving on A ≤ d from positivity and
kinematics; it fires (A/d ≈ 0.99 at d ≈ 502 with a positive massive continuum present). Correct use: it refutes
only that saving on spin-two data, which INPUT states. The guide table (In:15-21) is reproduced to every printed
digit by my independent Bessel-K implementation (check-2542/num/guide_bessel.log): radiation 0.415037;
e^{−1/s}ds at t = 4096: d = 288.36343, A/d = 0.164931; threshold 1 at t = 512: d = 515.12881, A/d = 0.002526;
500 + tiny radiation 0.990550; 500 + tiny mass-1 continuum 0.990367. CHECKED (by me) as a guide only.

6.2 Zero detector (In:34) · HOLD: Y0 = 72p > 0 (I3, P0 §7.6) excludes C ≡ 0; independently, C(t0) = 0 at one
t0 > 0 kills ν, and then the hole implication for every a removes all positive spectrum, contradicting the
centered trace amplitude (N/CorrelationHierarchy:177-197). This is an exact argument given I1, I3, I5.

6.3 Controls (In:368-380), each re-derived:
- Radiation: C ∝ t^{−10}, F ∝ t^{−8}, b = 8, g = 10, U = 8, R = 1/2; P_8 = ∞, P_B = 0 for B > 8 ("the choice
  of B matters"); min(s,1)ds gives C ≍ t^{−12} and bounded d without a radiative limit. HOLD.
- Thin e^{−1/s}ds: log C ~ −3·2^{−2/3} t^{2/3}; A/d → (2^{5/3} − 1 − 3^{2/3})/(2^{2/3} − 1) ≈ 0.161 > 0 by
  strict concavity of u^{2/3}; every high level visited; H and every (7) fail. HOLD.
- e^{−exp(1/m)}ds: with t = L²e^L, T = e^L, z = L²(m − 1/L), the cost is LT + T + T[z + e^{−z/(1+z/L)} − 1] ≥
  LT + T + T(z + e^{−z} − 1) on z > −L (I checked z/(1+z/L) ≤ z there); V_m = O(T), b = LT + O(√T), so
  R ≤ V_m/b = O(1/log b) → 0 while m_W = 0 and d → ∞. HOLD: R → 0 at a logarithmic rate does not give H.
- Flat above s0 > 0: m_W = √s0, H and (7) hold by the converse; no regular edge used. HOLD.
- Rate is extra: atoms e^{−4^j} at 1 + 2^{−j} plus ds on s ≥ 9; at t_n = 6·8^n the exponents are
  t + 4^n(r² + 6/r), r = 2^{j−n}: 7 at r = 1, 2, ≥ 12 for r ≤ 1/2, ≥ r² for r ≥ 4 (kernel: rateCosts); the two
  winners have orbit means differing by 3·4^n − O(1) (kernel: rateMeans), so V/b, hence R, grow like 2^n ~ b^{1/3},
  while m_W = 1 > 0 and H holds. HOLD: (13) is strictly stronger than H on spin-two data.
- Tiny later component and sharpness of (5): at t = 1, d → ∞ and d − A → log(2C_m(2)/C_m(3)); with a light flat
  density on [ε², 4ε²] of coefficient e^{−3M/2}, d − A → 6 log(3/2) as M → ∞ then ε → 0 (light readings → u^{−6}).
  HOLD: the subtraction 6 log(3/2) in (5) is the best uniform one on spin-two data.
None of these meets the hypotheses of a matched Wilson phase, and INPUT uses none adversely. Correct.

6.4 Other laws (In:382-391) · ARGUED in INPUT and labelled so; the conditional deductions there (Maxwell: radiation
row exactly; 5D: curl dimension 6, C ∝ t^{−12}; hidden spectator breaks the all-letter rotation premise of (23);
two vacuum vectors break uniqueness) are correct at the stated scope. No adverse use is drawn. HOLD as labelled.

6.5 INPUT §7 · The author's Angle.lean is reproduced: my rerun (check-2542/lean/job2.log, exit 0) equals the
author's job2.log byte for byte. Its content is ring identities and rational arithmetic only, as the author
says; it proves no analytic step. The description in INPUT §7 is accurate.

## 7. Earlier assessments (marker)

Up to this point the content of §§3-6 was derived from INPUT, PLAN, BRIEF-2540, the 2524 lemma text (the primary
source of I5) and the base files. I then opened P0 (row 2536) to verify the CHECKED inputs INPUT cites; I wrote
§§3-6 into this file after that, without changing a verdict. I opened no other assessment; no assessment of
INPUT exists in the staged folder (J and its check are not staged here).
What P0 supplies to INPUT, verified at the cited lines: the curl formula (1) re-derived (P0 §2), the detector
with a/16 (P0 §3, line 50 "m_phys ≥ m_W/8"), H ⟺ (d bounded or gap) and the converse (P0 §4, line 68), PLAN (3)
conditional on the train argument (P0 §5), Y0 = 72p (P0 §7.6), H's round count "0 rounds on file, its one run is
round one" (P0 §10.3), "an open estimate earns no P" (P0 §10.4, 10.6 row 9). Consistency: P0 confirms that 1/8
holds, not that it is optimal; P0 §3 itself expects m_W ≤ 2m0 for a light state, which is what (23) proves.
No disagreement with P0.

## 8. Checker's Lean (Lean 4.36.0 kernel, own encoding) and machine record

Folder check-2542/lean/. File Check2542.lean, generic over any ordered field in the sense of Lean core grind
(classes Lean.Grind.Field, OrderedRing, Std.IsLinearOrder, LawfulOrderLT), so each statement applies verbatim to
the reals; one statement over Nat; three decision-logic statements. Proofs by grind (ring normalization and
linear arithmetic) with explicit product lemmas Lean.Grind.OrderedRing.mul_nonneg / mul_pos /
mul_le_mul_of_nonneg_left/right / sq_nonneg, and decide/rfl for the logic. No sorry, no native_decide, no axiom
declarations (checked by kernel.zsh before the run). Final run job3 (job1 was the same file without
parametersNeed; identical output otherwise). Preflight (job3.pre): no other lean process
(pgrep -x lean empty), "System-wide memory free percentage: 68%", Lean (version 4.36.0, arm64-apple-darwin24.6.0,
commit 611c117b…, Release). Command: ELAN_TOOLCHAIN=leanprover/lean4:v4.36.0 ~/.elan/bin/lean -j1 -M 4000
Check2542.lean. Exit 0. Source SHA-256 42356afb…2f34 (job3.source; job1.source e6274873…520a). Trust boundary: the kernel checks the
finite algebra and inequalities only; the analytic facts that feed them (differentiation under the integral,
Chebyshev's association inequality, the variance identities as integrals, propagation for the wave equation,
the base statements) are outside it. The decision-logic inputs (row2540 fields) are my judgments.
job2: the author's Angle.lean rerun, exit 0, output identical to the author's job2.log.

Verbatim #print axioms output (job3.log):

```text
'Check2542.fLawVariance' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2542.bEvolution' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2542.spatialVariance' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2542.scoreVariance' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2542.tentRatio' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2542.meanAbove' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2542.orbitVarianceBounds' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2542.fourBounds' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2542.elevenStep' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2542.tenStep' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2542.tenIdentity' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2542.twelveChain' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2542.twelveRatio' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2542.thirteenStep' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2542.w1Numeric' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2542.w1Rearrange' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2542.w1Upper' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2542.w1U' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2542.w2Constants' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2542.signedAt7l' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2542.rareKeep' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2542.segmentInZero' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2542.inDoubleCone' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2542.bandInStrip' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2542.parametersExist' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2542.parametersNeed' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2542.jldLowerSheet' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2542.rateCosts' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2542.rateMeans' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2542.noRepairEarned' does not depend on any axioms
'Check2542.hAllocationSpent' does not depend on any axioms
'Check2542.noTwoRoundEnd' does not depend on any axioms
```

What each theorem covers: fLawVariance, bEvolution (3); spatialVariance (In:66-71); scoreVariance, meanAbove
(my route to b > 4, g > 6); orbitVarianceBounds (INPUT's chain, 1+α ≤ Var y ≤ 1+2α); fourBounds (4); tentRatio
(6); elevenStep (11); tenStep, tenIdentity (10); twelveChain, twelveRatio (12); thirteenStep (13); w1Numeric,
w1Rearrange, w1Upper, w1U (W1); w2Constants (W2); signedAt7l (the failed sign inference); rareKeep (21)-(22);
segmentInZero, inDoubleCone, bandInStrip, parametersExist, parametersNeed ((23) geometry; feasible iff
2(e+r) < m_W, both directions);
jldLowerSheet (my cross-check 5.5); rateCosts, rateMeans (control (v)); noRepairEarned, hAllocationSpent,
noTwoRoundEnd (dispatch logic of §11).

Companion file check-2542/lean/Delay2542.lean: same class setup, same kernel.zsh guards, same command with
Delay2542.lean.
- job4 · first version, 5 theorems. Exit 0. Source SHA-256 dcabc1c9…3d5d. The log had one linter warning, for the
  unused hypothesis `hiv` in delayCost.
- job5 · final version. The unused hypothesis is removed, and noRepairEvenIfK3 and noRepairWithoutChange are added.
  Preflight (job5.pre): no other lean process (pgrep -x lean empty), "System-wide memory free percentage: 66%",
  Lean 4.36.0 (commit 611c117b…, Release). Exit 0, no warnings. Source SHA-256 fa911a46…c024 (job5.source).
  Verbatim axioms output (job5.log):

```text
'Delay2542.delayCost' depends on axioms: [propext, Classical.choice, Quot.sound]
'Delay2542.delayCostUpper' depends on axioms: [propext, Classical.choice, Quot.sound]
'Delay2542.noStrictWeakening' does not depend on any axioms
'Delay2542.mGoesUnconditional' does not depend on any axioms
'Delay2542.noExtraHJob' does not depend on any axioms
'Delay2542.noRepairEvenIfK3' does not depend on any axioms
'Delay2542.noRepairWithoutChange' depends on axioms: [propext]
```

Coverage of the companion file:
- delayCost, delayCostUpper · the algebraic steps of my note N7 (§9, §12). The integrals stay outside the kernel.
- noStrictWeakening · PLAN §3 rule 2's strictness predicate is false for INPUT's three criteria, given my judgment
  that each reverse implication holds.
- mGoesUnconditional · P:151 and P:219: without a checked K, M takes its window form.
- noExtraHJob · rule 6: no extra job on an unchanged residual.
- noRepairEvenIfK3, noRepairWithoutChange · rule 6: P is ineligible whatever kill labels are assigned, as long as
  no concrete change has been specified. noRepairWithoutChange is proved by simp, hence its use of propext.
For these five dispatch statements, as for the three in job3, the kernel checks only the logic. The Boolean inputs
are my judgments, argued in §§9-11.

Numerics: check-2542/num/ (guide_bessel, orbit_var, ineq_guide; .py and .log), pure Python 3.9 standard
library, nice -n 10, OPENBLAS_NUM_THREADS=OMP_NUM_THREADS=1, each run under a second and a few MB. Guides only.

## 9. The H-specific tests of the brief, and the three tests PLAN assigns to 2c

- Prediction overlap · PLAN (3) (P:110-114, (p_r,p_s) →* C(r+s); HOLD in P0, conditional on the train argument) and
  the two-copy determinant of In:260-266. My expansion over two independent cuts: E Σ_ij |D_ij|² = ‖p‖²‖q‖² − |(p,q)|²
  exactly (the factor 1/√2 and the sum over all ordered pairs (i,j) give this). That is PLAN's J_2 (P:116-120), and it
  tends to C(t)C(3t) − C(2t)², since the heights t/2 and 3t/2 add to 2t. HOLD.
- Subtraction · A = log(S/C(2t)²) keeps it exactly. (6) and (8) keep it: their b part is the exact second difference
  of log F, a tent integral of U/u², not a difference of two separate bounds. In:71 notes that a bound of the right
  order on Var_F Z alone would lose it. (22) keeps it up to an additive log(4/3) after trimming, a summable cost
  2^{1−K}log(4/3). The trimming is relative to S, not to S − C(2t)², and INPUT claims nothing more (In:280). HOLD.
- Tails · The annulus (W2) removes at most 1/(4b²) of each trimmed reading at each momentum end. My §4.8 recomputes the
  high-end fractions as 1/(7gb²) and 5e^{−d(t/2)}/(4096b³). The earlier loss d(t/2) is priced inside Λ. The time tail
  F = ∫_t^∞ uC du is exact. HOLD.
- Visits to a level, supremum, summability · (12) bounds the full supremum h_k at every occupied level k ≥ K, late
  returns included, without counting visits or sampling times. Each log-time point is charged at most
  1 + ⌈log2(24e^P)⌉ times. HOLD.
- Threshold · (10): with P ≥ P_B, either d(t0) ≥ Be^P + log(Be^P) or just b(t0) > Be^P forces
  m_W ≥ (b(t0)e^{−P} − 4)/t0. HOLD as an implication. No value of P is known on any matched law, so there is no usable K.
- Both directions · On the class (1) + I3 + I4, H is equivalent to each of the following: some B has P_B < ∞; the
  same with V/b or V_m/b; some B has an integrable envelope of (W) on b ≥ B; summability with the retained numerator
  (22). (13) ⇒ H. On spin-two data H ⇏ (13) (control (v)) and R → 0 ⇏ H (control (iii)). There is no strict weakening
  anywhere, and INPUT claims none (In:162; kernel: noStrictWeakening).

The three tests in PLAN's row 2c (P:145): "summability over the entire level sets, rare configurations and the cost
of a delayed change in the dominant mass".
- Entire level sets · As above, (12) takes the full supremum over every visit, late returns included. HOLD.
- Rare configurations · §4 can remove an event that depends arbitrarily on one closed spatial half of the two time
  rows, or on both negative halves of two copies. It needs the event's selected-vacuum probability to be below a
  t-dependent threshold: (21), or 1/(16b⁴(1+G_j/S_j²)) for (W). The cost is at most log(4/3) in A, or at most b^{−2}
  of each reading in (W). HOLD at that scope. Not covered, as INPUT says (In:179, 280): events that are rare only on
  the joint full cut, and any control of G/S² uniform in t. A rare configuration of that other kind can still carry
  the angle.
- Cost of a delayed change in the dominant mass · This is my note N7. It follows from INPUT's (3) and (9) and needs
  its own check. For any 0 < v < w, with h = b/u,
      log( h(v) / (h(w) + 4/v) ) ≤ ∫_v^w R dℓ ≤ log( h(v)/h(w) ).
  Lower bound: (9) holds on every interval, because U ≤ 4 + bR always, and it gives h(v)e^{−∫R} ≤ h(w) + 4/v.
  Upper bound: R ≤ U/b, and by (3) ∫_v^w (U/b) dℓ = log(w/v) − log(b(w)/b(v)) = log(h(v)/h(w)). The kernel
  (delayCost, delayCostUpper) checks the algebraic steps.
  Consequences:
  - The two bounds differ by log(1 + 4/(v h(w))). So a switch of the dominant orbit from mass M to mass m with vm
    large costs about log(M/m). Where b ≥ B on [v,w], that cost is in P_B, and by (10) it multiplies the threshold
    Be^P by about M/m.
  - All changes after T cost between log(h(T)/(m_W + 4/T)) and log(h(T)/m_W). This is finite iff m_W > 0.
  - So P_B is at most the total log-decrease of h over the high set (h decreases, so the sum over disjoint stretches
    is ≤ log(h(v_1)/m_W)), and it equals that total up to the corrections above. This is a second route to the
    conclusion of §3.6: the unknown in INPUT's criterion is the gap statement itself.
  Falsification attempt on (10) at the guide's late crossover (In:21: flat densities above 500² and above 1, equal at
  t = 2, so m_W = 1). Firing (10) at t0 = 1 would need P < log(b(1)/B). But (9) forces P_B > log(b(1)/B) there:
  - if b returns to B after t = 1, the proof of (10) gives ∫R dℓ > log(b(1)/B) on the stretch before the return;
  - if it does not, N7 gives P_B ≥ log(b(1)/5), which exceeds log(b(1)/B) for B > 5.
  So (10) cannot fire falsely there. No counterexample.

## 10. Claim register

Key:
- HOLD = derived or reproduced by me at the stated scope. Every HOLD about the matched phase is conditional on
  I1-I5. No row is FAIL.
- "In" = line of INPUT. P = PLAN.
- U* = the common first unproved physical step, stated under the table.
- "—" = not applicable: a statement about spectral data, finite volume or finite algebra.

| # | In | Claim | Verdict | First unsupported inference | Least repair | First unproved physical step | Exact permitted use | Dispatch consequence |
|---|---|---|---|---|---|---|---|---|
| 1 | 29-34 | curl formula (1); C is minus the Euclidean sum; no zero detector | HOLD (I2, I3 imported; detector argument exact given I1, I3, I5) | none | none | — (imports) | hypotheses of the class for the rows below | none |
| 2 | 36 | d/t ↓ m_W; H ⟺ (d bounded or m_W > 0); m_phys ≥ m_W/8 | HOLD (CITED; checked in P0) | none | none | U* | conditional theorem | none; the factor 1/8 is superseded by row 23 |
| 3 | 43-64 | F' = −tC; g, b; ḃ = b − U; U = b(g−1−b); b/t ↓ m_W | HOLD | none | none | — | every positive measure of the form (1) | none |
| 4 | 66-71 | spatial moments; Var_F Z = 10b² + 35b + 35U | HOLD | none | none | — | same | none |
| 5 | 73-88 | 1+α ≤ Var y ≤ 1+2α; b > 4, g > 6 | HOLD | none | none | — | same | none |
| 6 | 90-95 | (4); 0 < a' ≤ 1; V ≤ V_m; √V_m ≤ √V + 3/4 | HOLD | none | none | — | same | none |
| 7 | 97-109 | (5) and its sharpness; (6); the C-law version | HOLD | none | none | U* | pointwise in t, at every t > 0 | none ((5) alone cannot sum, In:107) |
| 8 | 114-131 | (7), (8), (9), with arbitrary recrossings | HOLD | none | none | U* | same | none |
| 9 | 133-144 | (10), (11): the threshold D + log D | HOLD | none | none | a number P ≥ P_B on the matched law | only with such a P on the same tuple | no K, so M goes out in its window form (P:151; mGoesUnconditional) |
| 10 | 146-155 | (12) over the full suprema | HOLD | none | none | the same P | same | same |
| 11 | 157-162 | converse; H ⟺ ∃B P_B < ∞; V/b and V_m/b variants | HOLD | none | none | U* (this is H) | as an equivalence only | no progress (rule 2, P:255); no strict weakening (noStrictWeakening) |
| 12 | 164-174 | (13): a sufficient condition with an explicit m_W bound, not inferred from H | HOLD | none | none | the pointwise rate on the matched law (strictly stronger than H on spin-two data) | as a sufficient test | none |
| 13 | 185 | reflection positivity and conditional independence for both site reflections, for bounded measurable half functions | HOLD | none | none | — (finite volume) | the finite-volume Wilson law | none |
| 14 | 187-202 | (14), (15); selection by S² | HOLD given I1 and PLAN (3)'s train argument; the translation sketch In:196 is ARGUED by me | none in INPUT's logic | none | — | same phase, star-limit order | none |
| 15 | 206-212 | (16): the spatial mirror at every character | HOLD given I1 | none | none | — | same | none |
| 16 | 216-236 | (17): the split-selector bound | HOLD given I1 | none | none | a bound on G_Q uniform in t | half-cut events, fixed finite Q | none |
| 17 | 241-256 | (19), (20) | HOLD given I1 | none | none | the same | same | none |
| 18 | 260-278 | (21), (22) | HOLD given I1 | none | none | a bound on the retained angular numerator, with G/S² controlled uniformly in t | may drop rare half-cut events at a cost ≤ log(4/3) in A | none (the retained criterion is equivalent to H) |
| 19 | 280 | the limits of this payment | ARGUED; accurate | — | none | — | — | none |
| 20 | 285-305 | (W), (W1), their consumer and converse | HOLD given I1 | none | none | U* (an envelope of R_o on b ≥ B) | reformulates P_B; equivalent to H | no progress; no extra job on this residual (rule 6, P:259; noExtraHJob) |
| 21 | 308-317 | (W2), the annulus | HOLD | none | none | — | inside (W) | none |
| 22 | 319-324 | failed method: positivity of the spatial Gram alone cannot bound (W) | HOLD at that scope (signedAt7l) | none | none | the signed balance with relative weights | rules out that one inference | no K label (rule 6: an unpaid estimate is none of K1-K3); kills no target; P ineligible even if read as K3 (noRepairEvenIfK3) |
| 23 | 329-333 | (23): m_W/2 ≤ m_phys ≤ m_W | HOLD given I1, I5 | none | none | m_W > 0 on the matched law | replace 1/8 by 1/2 at P:92; the constant is sharp (my §5.6) | record as a checked conditional partial theorem; no endpoint moves; no interrupt |
| 24 | 335-363 | proof of (23): momentum cut, (24), free-parameter double cone, endgame | HOLD (geometry kernel-checked) | none | none | — | — | none |
| 25 | 368-380 | the six spin-two controls | HOLD as spectral data | none | none | — | constrain proofs; no adverse use against a matched phase | none |
| 26 | 382-391 | other laws | OPEN as labelled (ARGUED); the conditional deductions are correct | — | none | — | nothing adverse | none |
| 27 | 7, 15-21, 432 | falsifier and guide | HOLD as a guide (reproduced independently) | — | none | — | guide only | none |
| 28 | 396-430 | the Lean record | HOLD (rerun byte-identical) | — | none | — | finite algebra only | none |
| 29 | 179 | "PROVED · scope." | label only | — | relabel as a scope statement | — | — | none |
| 30 | 9, 436 | H on the matched law | **OPEN** | none (INPUT claims no proof) | none | U* | — | H round 1 of 1 is spent; no K4 (hAllocationSpent, noTwoRoundEnd); no P (noRepairEarned) |
| 31 | 436 | first unproved: an integrable envelope of (W) on b ≥ B, or bounded d | HOLD as a statement, but it is H restated (rows 11, 20; N7) | — | say "equivalent to H" | U* | — | no extra job on it (rule 6) |

First unsupported inference in INPUT: none found.

U*, the first unproved physical step, is either of two things on the matched law:
- an upper bound, for some finite B, on ∫_{b≥B} R dℓ. Here R is the positive excess of the normalized momentum spread
  t²S_1/(7C) − 1 − b − 4/b. By (4) it measures the variance V of the contributing orbit means (bR = V up to 3/2).
  Equivalently: an integrable envelope of (W), or a finite total log-decrease of h = b/t on the high set (N7);
- or a proof that d stays bounded.
By rows 9-11 and 20 this is equivalent to H itself.

## 11. Dispatch consequence

PLAN's decision rules are numbered within its §3: rule 2 (progress) is at P:255, rule 3 (combination) at P:256,
rule 4 (checks) at P:257, rule 5 (counts) at P:258, rule 6 (repair) at P:259 and rule 7 (new decision) at P:260.
Each decision-bearing use is pinned below with its text, scope, application and Lean statement.

D1 · The failed method
- Text: In:319-324, "why the remaining sign needs more than spatial positivity".
- Scope: one inference, namely an upper bound on (W) from separate bounds on its two positive readings, or from
  positivity of the spatial Gram alone, within (W2) with b ≥ 8.
- Application: INPUT stops at the signed inequality (In:434).
- Lean: signedAt7l, the value −(2λ²+7λ+20)/(7λ) < 0 at z = 7λ. That z = 7λ lies inside (W2) and that the integrand is
  positive at the lower end are elementary (§4.9).
- Verdict: HOLD at that scope. It is a negative result about a method, not a Wilson counterexample. It is no K1, it
  rejects no target and it closes no route. Rule 4 says "Until confirmed the route stays live", and the brief says
  "An unconfirmed obstruction rejects nothing".

D2 · Round count
- Rule 5 says "Use rule 13(c) literally" and "H and M each get one, with prior content overlap charged if found".
  P0 §10.3 records 0 earlier H rounds.
- INPUT is H's round one, so the allocation's H round is now spent.
- Rule 13(c) ends a line after two rounds without a proved lemma at a named coupling in the band. That is not reached:
  there is no K4. The H question stays live but has no further round in this allocation.
- If H and M are counted as one line, that line has used one of its two rounds in total (rule 5).
- Overlap: I found none to charge. §5 uses the checked 2524 lemma only as a tool (I5) and attempts no open step of
  another line. None of I, R, T, F, S+ or U is touched.
- Lean: hAllocationSpent, noTwoRoundEnd.

D3 · K labels and repair
- Rule 6: "An unpaid estimate alone is none of K1–K3". P needs a checked K2 or K3 together with "a concrete change,
  a surviving estimate and a specified consumer".
- No INPUT step is wrong, so there is no K2. No exact counterexample at the named scope exists, so there is no K1.
- I read the outcome as an unpaid estimate, so none of K1-K3 applies. INPUT uses D1 only to explain its stop.
- Even if D1 were read as a K3 (a failed style with the target open), P would still be ineligible. "Relative weights
  are needed" names the gap; it does not specify a change. Rule 6 also forbids a repair of an unspecified open
  residual.
- Lean: noRepairEarned (job3), noRepairEvenIfK3 and noRepairWithoutChange (job5).

D4 · Strict weakening
- Rule 2 requires sufficiency, O ⇒ W, and failure of W ⇒ O.
- INPUT claims none (In:162). Each of its criteria (P_B, the envelope of (W), the retained series) is equivalent to H
  on the class (§9). (13) is stronger than H, not weaker.
- Lean: noStrictWeakening.

D5 · K for M
- P:151 says "Prefer the finite version if 2c can provide K in time". P:219 says M's finite form needs "a checked
  sufficient threshold from H".
- This check supplies none: (10) needs a number P ≥ P_B on the matched law, and none is known.
- M therefore goes out in its unconditional window form, with the text of P:217-219 unchanged. Under that text, a
  checked entry from J is used where available (P:219).
- Lean: mGoesUnconditional.

D6 · (23) as a new input
- Text: In:329-331.
- Scope: the selected phase under I1 (including a stress that implements rotations on every letter, cyclicity and a
  unique vacuum) and I5.
- Application: replace m_W/8 by m_W/2 at P:92. Combined with (10) this gives m_phys ≥ (b(t0)e^{−P} − 4)/(2t0).
- Lean: parametersExist and parametersNeed, for the geometry.
- Against rule 2: (23) is a proved new input with a named consumer, conditional on I1 and I5. But it improves a
  constant in a step that already worked with 1/8, and it changes no open step, endpoint or yardstick. Record it as a
  partial theorem with those dependencies.
- Against rule 7: it does not change which proof to buy, since J, H and M are all still needed. So it is no interrupt.

D7 · H's stop clause and the residual
- P:207 says: "Stop if the only remaining advance after two reductions is a renamed residual".
- INPUT made two reductions, H → P_B (§3) and P_B → an envelope of (W) (§4.6). Both are equivalent to H, and INPUT
  stopped there (In:434). This complies.
- Rule 6 says "No extra job on an unchanged residual": the (W) residual may not be sent again in this allocation.
- Lean: noExtraHJob.

D8 · Screens
- INPUT names and uses none of the devices G2 excludes (P:198). In particular (23) avoids the ordered stress triple
  (In:363).
- G3 (P:199): no fixed physical side or matching scale. The spatial plane's offset is free (In:185), and (W2) has
  "no assumed matching scale" (In:317).
- The H brief's bans on assuming an edge, a particle, a regular edge density or excited-state operator bounds are
  respected (In:36, 346, 378).

Remaining consequences
- Adverse uses · None proposed by INPUT. None is allowed from its controls against a matched phase (rule 4: "No
  extrapolation ... from control data to Wilson").
- Interrupt · None. This is an ordinary planned return, with no checked result that changes the order (rule 7).
- J · INPUT uses nothing from J or M (In:39), and this verdict does not depend on J's return, which is not staged here.
- Record · The rule 2 partial theorems are (23), the §4 estimates (17)-(22), and (W1)-(W2). Their dependencies are
  I1 (the November statements listed at In:27), I2, I3, I5 and PLAN (3)'s train argument. No endpoint on the
  existing yardstick moves (In:434, agreed). I did not consult the row 2496 qualification named in rule 2, and
  nothing here depends on it.

## 12. My own new arguments (need their own check before any use)

- N1 · t·E[E | m] = 1 + 2α·E[E²/(E² − m²) | m] (score identity), giving b > 4 and g > 6 directly (§3.2).
- N2 · Var z = E z + 2α·Cov(z, x²/(z² − x²)) for the orbit law in z = tE (kernel: scoreVariance); not needed.
- N3 · (6), (8), (9) use only b > 4 and the definition of R; the orbit-variance bound enters only the reading of R
  and controls (iii), (v) (§3.2 remark).
- N4 · The Jost–Lehmann–Dyson heuristic giving the same threshold 2(e + r) < m_W for (23) (§5.5). ARGUED.
- N5 · Free massive scalar: m_W = 2m0 = 2m_phys, so (23) is sharp (§5.6). ARGUED.
- N6 · The explicit equivalence chain of §9, showing INPUT's first missing estimate is H restated. PROVED from
  INPUT's own statements (rows 9-11, 20) plus P0's H ⟺ (d bounded or gap).
- N7 · The cost of a delayed change in the dominant mass (§9). For all 0 < v < w,
  log(h(v)/(h(w) + 4/v)) ≤ ∫_v^w R dℓ ≤ log(h(v)/h(w)). So the cost after T lies between log(h(T)/(m_W + 4/T)) and
  log(h(T)/m_W). PROVED in writing from (3) and (9); the kernel checks only the algebraic steps (delayCost,
  delayCostUpper, job5). The same section applies it to the guide's late crossover: (10) cannot fire falsely there.
No novelty or priority verdict is given.

## 13. What was not verified

- The November construction and its proofs (instructed); I read only the declarations named in §4.
- The 2524 lemma's analytic steps (smoothing family, timelike-segment propagation) beyond reading them; imported as I5.
- The translation-invariance sketch In:196 in detail (rests on the base's tube statements).
- The JLD heuristic N4 for a causal shadow of positive radius.
- Whether H, entry or M holds on any matched law.
- J's return and its check (not staged).
- The row 2496 qualification named in PLAN rule 2 (not consulted; no verdict here depends on it).
- The Boolean inputs of the eight dispatch theorems (three in job3, five in job5) are my judgments; the kernel
  checks only their logic.
- N7's use on the guide row rests on the shape of that spectrum (b(1) large, m_W = 1), not on computed values.
I wrote only inside this folder (check.md, check-2542/). No repository edit, commit, push or post.

RESULT: PROVED/HOLD, re-derived by my own route and conditional on the November statements (I1), the curl formula (I2), t^10 C → Y0 > 0 (I3), PLAN's consumer (I4) and, for (23), the checked 2524 lemma (I5): INPUT's spectral bounds (3)-(13) and their converse; the two-reflection rare half-cut estimates (14)-(22), with the translation-invariance sketch at In:196 only ARGUED by me; the trimmed test (W1)-(W2); the failed-sign location at its exact scope; the six spin-two controls; and the full-space comparison (23), m_W/2 ≤ m_phys ≤ m_W, which replaces 1/8 at P:92 (its sharpness for a free scalar is my ARGUED note N5). The Lean 4.36.0 kernel checked finite algebra, the (23) geometry (feasible iff 2(e+r) < m_W) and the dispatch logic only (jobs 3 and 5, exit 0; the author's file reran byte-identical). FAILED: no row of INPUT fails and no unsupported inference was found. H is neither proved nor disproved on any matched phase, and every positive criterion in INPUT is equivalent to H, so there is no strict weakening and no progress beyond recording (23) and §4 as conditional partial theorems. Dispatch: H's one allocated round is spent; no K label, no K4; P is ineligible; no extra job on the residual; M goes out in its unconditional window form, because this check supplies no K. FIRST UNPROVED: a finite bound, for some B, on ∫_{b≥B} R dℓ on the matched law (equivalently an integrable envelope of (W), or a finite total log-decrease of b/t on the high set), or a proof that d stays bounded; this is H itself.
