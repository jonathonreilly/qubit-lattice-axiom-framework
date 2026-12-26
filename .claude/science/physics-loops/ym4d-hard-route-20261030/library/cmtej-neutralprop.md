# Row 2281: does a zero-flux seed on one physical box propagate to all large tori? (cmtej-neutralprop)

Status: complete (RESULT at the end). Author: Claude Opus 5.5 (laptop subagent), 2026-12-06. Checked by no one else.

Labels. PROVED = complete written proof here. CHECKED = checked by a named party (with file). CITED = file
and line. ARGUED = reasoned step with a named gap. GUESSED = estimate. Floating-point runs are guides only.

## 0. Sources read

LANE = `~/ym4d-lead/clone/.claude/science/physics-loops/ym4d-hard-route-20261030`, read-only.

| Source | Lines read |
|---|---|
| `library/cmtei-oneneutralphase-opus.md` (row 2279) | all (424) |
| `library/cmtei-boxgap-fable.md` (row 2262) | all (233) |
| `library/cmte-contraction-opus.md` (row 2206) | all (178) |
| `library/cmte-pressure-opus.md` (row 2214) | all (311) |
| `library/cmteh-thermalport-astra62.md` (row 2245) | L1-75 (§1) |
| `library/cmtei-neutralslice-opus.md` (row 2271) | §9 |
| `library/cmteg-thermal-opus.md` | L55-90 (§2) |
| `library/gap-flux-exercise.md` (rows 721/731 exercise) | L467-615 (§§8.3-8.7) |
| `library/gap-flux-exercise-check.md` | verdict lines (grep: TM-tw, CL, S-w, RESULT) |
| `library/gap-solve9-astra62.md` (row 1161) | L1-60, L150-300 (one-cube test, S12 text, (13)-(14)), L370-423 ((26), RESULT) |
| `library/gap-solve9-check-opus.md` (row 1162) | L60-185 (S1-S12), L245-275 (S18-S19) |
| `library/gap-select-astra62.md` (row 1948) | L231-283, L400-445, L446-680 (§3, §4) |
| `library/gap-wpar-astra62.md` (row 1953) | L15-60 |
| `ym4d-term/GapChain/CubicDefect.lean` | L1-80 (`thermal_le_phiQ`) |
| `lean/gapchain/GapChain/TheoremS.lean` | L315-340, L448-475 (`BoxSpectrum`, `TorusData`) |
| `FINISH.md` | L60-80 (rules, yardstick), rows 1162, 1948, 1953, 2245, 2252, 2262, 2271, 2279-2281 |

## 1. GUIDE: criteria fixed before any computation was run or read

Written before the scripts in `cmtej-neutralprop/` were run. Floating point is a guide only; the finite
algebra of G1 and the arithmetic of G3 are also sent to the Lean kernel (section 9).

- **G1 (finite twist algebra).** Enumerate the 64 twists `n` in `F_2^6` (planes 12,13,14,23,24,34). For each
  time axis `mu`, each magnetic part `m` (planes not containing `mu`) and each electric character `e` (dual to
  the three planes containing `mu`), compute `q_w(mu,m,e) = sum_{k in K_mu} w(k+m) (-1)^{e.k}` for four weights:
  `w_per = delta_0`, `w_full = 1/8`, `w_kappa = (1/8)(-1)^{Pf}`, and the neutral weight `w_0 = (1/8) 1_{K_4}`.
  Criteria: `q_per, q_full, q_kappa` take values in `{0,1}` in all four frames; for `w_kappa` exactly one `e` per
  `(mu,m)` has `q = 1`; `q_0` takes the value `1/4` in frames 1-3. Also: 36 twists with `Pf = 0`, 28 with
  `Pf = 1`; `|union of K_mu| = 23`. Any failure falsifies the statement that the Pfaffian ensemble is a
  unit-multiplicity positive trace in every frame while the neutral ensemble is not.
- **G2 (T2 ledger, free lattice photon).** Two polarizations per nonzero momentum, transfer eigenvalue
  `e^{-omega}`, `cosh omega = 1 + 2 sum_i sin^2(k_i/2)`; all multi-photon states are neutral.
  (a) The brief's aspect-two neutral form `W^0 = 8 th_0 + 4 th_1 + 2 th_2 + th_3` at period `D`, `D = 8..64`.
  Criterion: `W^0 > 1/200` at every `D` (the seed must fail; T2). (b) The one-cube form
  `s(n/512; n^3)` for `n = 512, 1024, 2048`. Criterion: `log(1 + s) > log(3/2)` by a wide margin. If either
  criterion fails, my reading of where U(1) fails is wrong and T2 is not answered.
- **G3 (exact arithmetic of the chain).** Rational checks: `2^36 (7/10)^64 / 1050 <= 511 * 3/20`;
  `20/17 < 3/2` (used as `e^{3/20} <= 1/(1-3/20) = 20/17`); `5041 * 52 < 2^18`. Any failure breaks
  section 5 or 6.

## 2. GUIDE results (run after section 1 was written)

Scripts and outputs in `cmtej-neutralprop/` (`nice`, one BLAS thread, under 1 GB).

- **G1 PASS** (`g1_twist.py` -> `g1_twist.out`). 36 twists with `Pf = 0`, 28 with `Pf = 1`; `|union K_mu| = 23`.
  `q_per, q_full, q_kappa` lie in `{0,1}` in all four frames. For `w_kappa` exactly one `e` per `(mu,m)` has
  `q = 1`, and it is the dual of `m` (complementary planes 12<->34, 13<->24, 14<->23). For the neutral weight
  `q_0` lies in `{0, 1/4}` in frames 1-3 and in `{0,1}` only in frame 4. Kernel-checked (section 11).
- **G2 PASS** (`g2_photon.py` -> `g2_photon.out`). Free lattice photon. (a) `th_0 = 0.0388, 0.0292, 0.0271,
  0.0267` at `D = 8, 16, 32, 64` (agrees with row 2262 G2, 0.0266, by a separate script); `W^0 = 4.99 ... 4.23`
  at `D = 8..64`, about 850 times the threshold `1/200`. (b) `log(1 + s(n/512; n^3)) = 4.4e7, 6.0e7, >= 1.4e7`
  at `n = 512, 1024, 2048` (the last is a partial sum of positive terms, so a lower bound). The photon fails both
  neutral forms by enormous margins, as T2 requires.
- **G3 PASS** (`g3_arith.py` -> `g3_arith.out`). `2^36 (7/10)^64/1050 = 0.0080 <= 76.65 = 511*3/20`;
  `20/17 < 3/2`; `5041 * 52 = 262132 < 262144 = 2^18`. Kernel-checked (section 11).

## 3. Answer in short

The question has a positive answer, and most of it is already in the record. The brief does not cite these
rows. The record pieces are rows 731/732 (Pfaffian sector set
and its crossing theorem), row 1161 with its check row 1162 (one neutral trace forces the Pfaffian seed), and
row 1948 §4 with its check (twins fail the same neutral test). This row assembles them with rows 2206, 2214,
2245, 2262 and 2279, adds the port to the October target tori, adds a second derivation of the propagation
step, and runs T1-T4.

1. **Seed.** `N(r)`: on the periodic cube of physical side `r` (lattice side `n = r/a`, `4 | n`, `n >= 2^70`),
   the excited neutral thermal sum at period `u = floor(n/512)` obeys `s(u; n^3) <= 1/2`. It is purely
   untwisted and neutral: one cube, one period, the neutral projection `P_0` only.
2. **(i) PROVED (composition of checked or kernel-checked parts).** The full criterion `Phi_2(D) <= 1/100` at
   side `r_0` gives `N(2^15 r_0)` with `s <= e^{3/20} - 1 < 0.162`. `N` is strictly weaker in the class: the
   deconfined `Z_2` model passes `N` and fails the full criterion (T4).
3. **(ii) PROVED (given row 1161 S12, checked by row 1162, and Theorem S-w, checked by row 732).** `N(r)` gives
   the Pfaffian seed on the same cube, and that seed gives N1-N3 of row 2279 on every target torus of side
   `P >= r`, with physical neutral gap `m >= 2 log 52 / r` and `s_0 <= (1/71) 52^{-P/(2r)}`, uniformly in the
   mesh. A second derivation of the propagation step (from row 2206's purity contraction) is in §6.
4. **The catch (CITED, checked).** Row 1161 S12 also proves that `N(r)` forces, on the same cube, **either** the
   ordinary periodic seed (electric flux suppressed) **or** the all-magnetic seed (magnetic flux suppressed).
   For the Wilson family the magnetic branch is excluded if and only if the elementary twist cost is sublinear
   in the box at each fine coupling (row 1161 (13); open, expected true). So the electric-flux hypothesis is
   not needed for N1-N3, but for Wilson SU(2) any proof of `N` proves the electric-flux bound too, unless the
   Wilson family sits in the magnetic branch. The charged half leaves the statement of the target. It does not
   leave its difficulty.
5. **The brief's natural candidate** (neutral sums `th^0_j` on the four aspect-two boxes at one size) is
   implied by the full criterion, but its propagation is open. It is the record's (EV-STEP) (row 731 §8.5).
   The contraction cannot run on the neutral trace: in a crossed frame its coefficients are `1/4`, not
   integers (kernel-checked). I found no model in the class where it holds at one size and N1-N3 fail.

No model in the class has the seed `N` and lacks N1-N3: (ii) is a proof. So there is no K1.

## 4. What is reused, and its check status

| Item | Statement used here | Source | Status |
|---|---|---|---|
| (TM-tw) | For a twist `n = (k; m)` in frame `mu`: `Z^n = Tr_{H_m}(C_k T_m^t)`, `T_m >= 0` trace class, `C_k` commuting involutions; holds with `Pf(n) = 1` | row 731 §8.1; check row 732 L167 | CHECKED (Codex gpt-6-astra, row 732: HOLDS) |
| Lemma W, Prop. CL | `W_kappa = (1/8) sum_n (-1)^{Pf(n)} Z^n` is, in every frame, `sum_m Tr_{H_m}(P_{chi=m} T_m^t)`; top eigenvalue `lambda_0` | row 731 L499-505, L481-491 | CHECKED (row 732: HOLDS); finite part kernel-checked here |
| Theorem S-w | `S_kappa(N;(2N)^3) = s < 1/5041`, `q = 5041 s` give, for every `L >= 2N`, `D = 2^{k+1}N <= L < 2D`: `S_kappa(D/2; L^3) <= q^{2^k}/71`, simple top, every other eigenvalue of `T^kappa_{L^3}` at most `lambda_0 e^{-log(1/q)/N}` | row 731 L507-517 | CHECKED (row 732 L271: HOLDS) |
| S12 | `4 | n`, `n >= 2^70`, `s(u) <= 1/2` for one integer `3 <= u <= n/512` give, on the cube `n^3` at time `n/2`: `S_per < 2^{-19}` or (`S_full < 2^{-18}`); in both cases `S_kappa < 2^{-18}` | row 1161 L215-227 | CHECKED (row 1162 S12, Claude Opus 5.5: HOLDS, constants recomputed) |
| (13) | The magnetic branch is excluded at a fixed fine coupling iff the elementary twist cost is sublinear in the box | row 1161 L171-183 | CHECKED (row 1162 S13, S14) |
| Row 2206 | Purity contraction `Phi_2(2x) <= 70 Phi_2(x)^2` on `Phi_2 <= 1/100` for any family with rectangular positive unit traces (I1) | `cmte-contraction-opus.md` L25-41, L64-75 | CHECKED (row 2206 is the check of row 2080) |
| Row 2214 P1 | `T = 2^k D`, any `Q >= 2`: `d_Q(T) <= s_k/15`, `s_k <= s_0 (70 s_0)^{2^k-1}` | `cmte-pressure-opus.md` L69-71, L43-49 | PROVED there (Opus), constants kernel-checked; not checked by another model |
| `thermal_le_phiQ` | `(q-1) log(1 + th(cube qn, time n)) <= phiQ q n` for any `TorusData` | `CubicDefect.lean` L56-80 | Lean (record build) |
| Row 2245 §1 | From a contracting defect to simple top, gap and excess on every target slice | `cmteh-thermalport-astra62.md` §1 | CHECKED (FINISH row 2245, check recorded there) |
| Row 2279 | N1-N3 give one gapped, nontrivial October phase with no flux premise | `cmtei-oneneutralphase-opus.md` | unchecked; check row 2280 running |
| Row 1948 §4 (13) | Twin at its kink: `s^+_{floor(m/512)} > 1/2` on every cube `4 | m`, `m >= 2^70` | `gap-select-astra62.md` L543-667 | CHECKED with correction (Opus: "PROVED GIVEN" the class extension of row 1161) |

I re-derived here, and did not only cite: `Z^n <= Z^0` for all 64 twists and the tops (§6.1), the
twist algebra (kernel), the composition (i) (§5), the port to the October tori (§7), and the second derivation
of propagation (§6). I did not re-derive S12; I read its text and its check.

## 5. The seed, and (i): the full criterion implies it

**Definition.** For a coupling `beta` and an integer `n` with `4 | n`, `n >= 2^70`, put `u = floor(n/512)` and
`s(u; n^3) = Tr(P_0 T^u)/lambda_0^u - 1`, the excited neutral thermal sum of the untwisted periodic transfer on
the spatial cube `n^3`. The seed at physical side `r` along the family is: for the jointly good `(N,P)` (row 2245
convention, coupling `beta_{N,P}` on every auxiliary torus), with `n = r/a_N`,

    N(r):   s_{N,P}(floor(n/512); n^3) <= 1/2.

**Proposition 5.1 (i). PROVED (composition).** Let `D >= 3` with `Phi_2(D) <= 1/100` at coupling `beta`. Put
`T = 64 D` and `n = 512 T = 2^15 D`. Then `s(T; n^3) <= e^{3/20} - 1 < 0.162`. Hence the full criterion at
side `r_0` gives `N(2^15 r_0)` on the fine meshes where `2^15 D >= 2^70`.

Proof. Row 2214 P1 with `k = 6` (`T = 2^6 D` exactly) gives `d_512(T) <= s_6/15` and
`s_6 <= s_0 (70 s_0)^{63} <= (1/100)(7/10)^{63}`, so `Phi_512(T) = 512^4 d_512(T) <= 2^36 (7/10)^{64}/1050`.
This is at most `511 * 3/20` (kernel: `phi512_six`). `thermal_le_phiQ` with `q = 512`, `n = T` gives
`511 log(1 + th) <= Phi_512(T)`, with `th` the full thermal sum of the cube `512T` at time `T`. So
`log(1 + th) <= 3/20` and `th <= e^{3/20} - 1 <= 20/17 - 1 < 1/2` (`e^x <= 1/(1-x)`; kernel: `e_bound`). The
untwisted top is neutral (row 2279 §2.2: `Z_e <= Z_0` at all periods), so the neutral excited levels are a
sub-multiset of the excited levels counted in `th`. Hence `s(T; n^3) <= th`. Also `T = n/512`, `4 | n`. ∎

`N` is strictly weaker than the full criterion in the class (positive transfer, RP, (TM-tw), centre flips):
see T4, where `N` holds and the full criterion fails. Whether `N` is strictly weaker **for the Wilson family**
is §8.

## 6. Propagation of the Pfaffian ensemble: a second derivation

### 6.1 Tops (PROVED)

For every twist `n`, `0 < Z^n <= Z^0` on every torus with sides at least 3. Proof: `Z^n > 0` because every seam
weight `w(-U) > 0`. In frame `mu`, `Z^{(k;m)} = Tr_{H_m}(C_k T_m^t) <= Tr_{H_m}(T_m^t) = Z^{(0;m)}`, since `C_k`
is a unitary involution commuting with `T_m >= 0`. Apply this in frame 1, then frame 2: the planes containing
1, then those containing 2, are removed. What is left lies in the plane 34, which contains 3; remove it in frame
3. ∎ With `t -> infinity` at a fixed box: the top of every `T_m` is at most `lambda_0 = ||T_0||`, and the top of
`T_0` is neutral. So the largest eigenvalue of the Pfaffian transfer `T^kappa = (+)_m T_m P_{chi=m}` is
`lambda_0` (agrees with Lemma W (c)).

### 6.2 The contraction applies to `W_kappa` (PROVED, given (TM-tw))

By (TM-tw), `W_kappa(x) = (1/8) sum_n (-1)^{Pf(n)} Z^n(x) = sum_m sum_chi q(mu,m,chi) Tr_{H_m}(P_chi T_m^{x_mu})`
in every frame `mu`, with `q(mu,m,chi) = sum_{k in K_mu} (1/8)(-1)^{Pf(k+m) + chi.k}`. The kernel check
`kappa_unit` proves `q in {0,1}` with `q = 1` exactly at `chi = dual(m)`. So in every direction and for every
transverse box with sides at least 3, `W_kappa(x) = sum_j lambda_j^{x_mu}` with nonnegative integer
multiplicities: input (I1) of row 2206. Row 2206's proof uses nothing else (its §2, CHECKED). Therefore:

- `Phi_kappa(2x) <= 70 Phi_kappa(x)^2` on the sublevel `Phi_kappa <= 1/100`, with
  `Phi_kappa(D) = 16 log W_kappa(D^4) - log W_kappa((2D)^4)`;
- Lemma E of row 2262 holds for `W_kappa` (its proof uses only positive weights): the Pfaffian entrance is
  `8 th^kappa_0 + 4 th^kappa_1 + 2 th^kappa_2 + th^kappa_3 <= 1/200` up to the factor 1.0203;
- row 2245 §1 holds for `W_kappa` word for word (it uses only (I1), pressure monotonicity and the contraction),
  with the top `lambda_0` of §6.1: simple top, gap `log(10/7)/(2r)`, excess `S_X <= (64/1050) e^{-cX/D}`.

This is a different derivation from Theorem S-w (which uses Lemmas K, X, E, E' of `gap-crux-restate.md`). Both
rest on the same input, Lemma W (b) and (TM-tw); so it is not an independent check of that input.

The neutral weight fails (I1): in frames 1-3 its coefficients are `1/4` (kernel: `neutral_quarter`,
`neutral_quarter_occurs`). Then `a_i = -log(sum p_j^2) - log 4` can be negative, and the single-axis step of
row 2206 fails. This is row 731 Proposition CL (a) and Proposition EVL in one line.

## 7. (ii): the seed gives N1-N3 on every target torus (port to the October family)

**Theorem 7.1. PROVED, given S12 (checked by row 1162) and Theorem S-w (checked by row 732).** Suppose `N(r)`
holds for the jointly good `(N,P)` of the family. Then for every target torus of spatial side `P >= r` (lattice
side `X = P/a`) at the same `beta_{N,P}`:

- N1: the neutral top of `T` on `X^3` is simple;
- N2: every other neutral eigenvalue is at most `lambda_0 e^{-m a}` with `m = 2 log(1/q)/r >= 2 log 52 / r`;
- N3: `s_0(N,P) = Tr(P_0 T^X)/lambda_0^X - 1 <= (1/71) q^{2^k} <= (1/71) 52^{-P/(2r)}`, for every `N` in the
  good set; so `limsup_N s_0(N,P) -> 0` as `P -> infinity` (mesh limit first, then `P`).

Proof. S12 at `n = r/a` gives `S_kappa(n/2; n^3) < 2^{-18}`. Put `N_s = n/2`, so the box is `(2N_s)^3`, and
`s = S_kappa(N_s; (2N_s)^3) < 2^{-18} < 1/5041`; `q = 5041 s < 5041/2^18 < 1/52` (kernel: `q_bound`). Theorem
S-w at the same coupling: for `L = X >= 2N_s = n`, with `D = 2^{k+1} N_s <= X < 2D`, the top of `T^kappa_{X^3}` is
simple, every other eigenvalue is at most `lambda_0 e^{-m_0}` with `m_0 = log(1/q)/N_s`, and
`S_kappa(D/2; X^3) <= q^{2^k}/71`. The neutral untwisted block `T P_0` is a direct summand of `T^kappa` (`chi = m
= 0`) and contains the top (§6.1). So N1 holds, and every excited neutral eigenvalue is at most
`lambda_0 e^{-m_0}`; in physical units `m = m_0/a = log(1/q)/(N_s a) = 2 log(1/q)/r`: N2. For N3,
`s_0 <= S_kappa(X; X^3) <= S_kappa(D/2; X^3)` (all terms nonnegative; ratios at most one, `X >= D/2`), and
`2^{k+1} > X/(2N_s) = P/r` gives `2^k > P/(2r)`. Every bound is uniform in `N`. ∎

With row 2279 (unchecked; its check is row 2280), Theorem 7.1 gives one gapped, nontrivial October phase from
`N(r)` alone, with no electric-flux premise. With Proposition 5.1 it follows from the full criterion at `r/2^15`.

## 8. What the seed contains: the two flux branches (the catch)

**CITED (row 1161 S12, checked).** `N(r)` gives, on the same cube at time `n/2`, either (I) `S_per < 2^{-19}`
(the ordinary periodic seed: the seven untwisted electric sectors and the neutral excited levels are light in
weight) or (II) `S_full < 2^{-18}` (the all-magnetic seed: the seven neutral magnetic sectors are light). (I) is
the full criterion's content up to a fixed side change (ARGUED: Theorem S for `w = per` and the shape
comparison B3 of `gap-seed-shape.md`; row 2206 §6 states the same equivalence). (II) is the content of the
deconfined phase.

**CITED (row 1161 (13)-(14), checked S13-S14).** At a fixed fine coupling, branch (II) at one size forces the
elementary twist ratio to decay exponentially in the box, `zeta_beta(b) <= (8/71) exp[-b log(1/q_*)/(2n)]`. So
(II) is excluded exactly when `liminf_b -log zeta_beta(b)/b = 0` at each fine coupling. For confining Wilson
SU(2) this is expected (vortex free energy tends to zero), but it is open (row 1161 L196-197).

**Consequence (PROVED from the two citations).** For the Wilson family, `N(r)` together with (13) gives the
periodic seed at side `r`. So any proof of `N` for Wilson SU(2) proves the electric-flux bound as well, unless
the Wilson family is in the magnetic branch. In the class, `N` is strictly weaker than the full criterion
(T4). For Wilson SU(2) it is weaker only by branch (II).

## 9. The aspect-two neutral form (the brief's candidate)

`W^0 = 8 th^0_0 + 4 th^0_1 + 2 th^0_2 + th^0_3 <= 50/9801`, with `th^0_j` the neutral thermal sum at period `D` on
`(2D)^j x D^{3-j}` in the frame of direction `j+1`.

- (i) PROVED: the untwisted top is neutral, so `th^0_j <= th_j` term by term; Lemma E (row 2262) gives
  `W <= 50/9801` from `Phi_2(D) <= 1/100`.
- (ii) OPEN. This is (EV-STEP) of row 731 §8.5 at one size. What is known, and what I add:
  - The contraction cannot run on `Z_0`: coefficients `1/4` in crossed frames (kernel); the crossing loss is
    `Theta in [1/4, 4]` per doubling (row 731 Proposition EVL; I re-read the proof).
  - Row 1161 S12 needs the aspect `K = 512` because the misaligned-sector bound `h = (3/2)(3/4)^{K-1}` must be
    tiny; at aspect two `h = 9/8` and the derivative argument gives nothing (PROVED by inspection of S12's
    constants).
  - Row 1161 (26) reaches `N` from neutral data at two sizes `b` and `512 b`, at the price
    `[8(1 + s(b/2;b))]^{(1024)^3}` (CHECKED, row 1162 S18). This is not a one-size seed.
  - No model in the class is known where `W^0` holds at one size and N1-N3 fail (row 731; I found none). Why a
    model is hard to build (ARGUED, not proved). Any 4D massless mode keeps `th^0_0` above about 0.011 per
    scalar mode at every size (G2: 0.0266 for the photon), above `1/1568`. In a positive gapped phase the
    Pfaffian set is the light set in both confined and deconfined regimes (row 731 reading; the oblique phase
    would need `Z^n/Z^0 -> (-1)^{Pf(n)} < 0`, against `Z^n > 0`, §6.1). So a model needs neutral degeneracy
    (coexistence or a broken neutral symmetry) that appears only beyond `D` while the neutral gap at `D` is
    at least about `10/D`. That needs an interface tension far below `m^3` (GUESSED: fine tuning).
  - Opposite fluxes on halves (below) are the concrete reason the single-size aspect-two data are short.

**How the arguments handle neutral states with opposite fluxes on the two halves of a doubled slice.**
(a) In the propagation step (§6, S-w), each doubling is done in the frame whose time axis is the doubled side.
The slice does not change in that step. In that frame `W_kappa` is a unit positive trace; the frame-4 states
that are neutral on the doubled slice but carry flux `e` on one half and `e` on the other are, in the crossed
frame, contributions to magnetic sectors `m'` whose labels are the frame-4 electric fluxes. `W_kappa` counts them
once each, in the sector `chi' = m'` (`kappa_unit`). `Z_0` counts them with weight `1/4` and no fixed flux per
half (`neutral_quarter`); that weight is the loss `Theta`. (b) In the step `N => kappa` (S12), every sector
trace at the short period is bounded by the neutral trace at the same period (row 1161 (3)), and a pair of
opposite fluxes on a slice of side `n` at period `n/512` is itself a neutral state of that slice. So `N` prices
it directly. The aspect-two seed sees such pairs only at the size `D` (inside the boxes `(2D)^j D^{3-j}`), not at
`2D, 4D, ...`.

## 10. Tests

- **T1 (strong coupling, `beta <= 0.816009490`, even periods `>= 26`). PASS.** The full criterion holds there
  on large even cubes (yardstick, FINISH L72; row 2262 T1, row 2252 L187; CITED, not re-derived). Proposition
  5.1 gives `N` at `2^15` times that side; Theorem 7.1 gives N1-N3. N1-N3 also hold directly from the
  Kotecky-Preiss expansion on every torus (CITED yardstick).
- **T2 (4D compact U(1), weak coupling). FAIL, as required.** Ledger: the neutral excitation ledger, the
  multi-photon neutral states. In the Gaussian photon surrogate `log(1 + s(n/512; n^3)) >= 1.4e7` (G2 (b));
  the aspect-two form has `W^0 = 4.2`, about 850 times the threshold (G2 (a)). For compact Wilson U(1) the
  photon at weak coupling is CITED from memory (Guth 1980; Froehlich-Spencer 1982), not re-read; monopole
  loops are not modelled (ARGUED).
- **T3 (coexistence twins). FAIL, as required.** Row 1948 twin and the original TWIN at its transition:
  row 1948 §4 (13) is exactly the negation of `N` on every cube `4 | m`, `m >= 2^70` (CHECKED with correction:
  "PROVED GIVEN" the class extension of row 1161). Row 1953 twin
  (`w = e^{-b(1-x)} + e^t e^{-Rb(1-x)}`, pressure kink in `t`): ARGUED by the same route. If `N` held at one
  cube, Theorem 7.1 and S-w give uniform exponential clustering on a neighbourhood of the kink, so bounded
  second derivatives of the pressure and no kink. The gap: row 1948's REG/COV extension is stated for the
  linear family `exp(F_0 + J V)`, `|V| <= 1`; the row 1953 family is nonlinear in `t`, with insertion
  `d_t log w in (0,1)` and bounded `d_t^2 log w`; I did not write out that extension.
- **T4 (positive control: 4D `Z_2` gauge theory, weak coupling). PASS.** The full criterion fails: the eight
  electric sectors are degenerate (row 2214 §4: `Phi_q = (q^4 - 1) log 8` at `beta = infinity`). `N` holds: at
  `beta = infinity` the neutral block has one state, `s = 0` (PROVED, row 2214 §4 model); at large finite
  `beta` the neutral sector is gapped with `s(n/512; n^3) <= C n^3 e^{-m n/512} -> 0` (ARGUED, standard
  low-temperature expansion). S12 then takes branch (II); its inputs ((TM-tw), positivity, compensated
  translations) hold for `Z_2` (ARGUED; S12 is written for SU(2)). The Pfaffian seed holds and N1-N3 hold.
  My propagation does not fail T4.

## 11. Lean and numerics

Lean 4.36.0 (commit 611c117bfaf7), Mac mini, folder `/Volumes/SANDISK SSD/lean-replay/r2281`, command
`~/.elan/bin/lean -j1 -M 4000 R2281.lean`, free memory 68 percent before the run, exit 0, core only, plain
`decide`, no `native_decide`, no `sorry`. File `cmtej-neutralprop/R2281.lean`, SHA-256
`578573e8c8aeae91e2291e66c7620555991ac0290d5d6cd6a06559d0e32b9da1` (same hash on the Mini). Statements the kernel
checked, exactly:

- `kappa_unit`: for each frame mask `K in {7, 25, 42, 52}`, each magnetic mask `m` inside `63 - K` and each
  electric mask `e` inside `K`, the number of `k` inside `K` with `(-1)^{|e & k| + Pf(k | m)} = +1` is 8 and with
  `-1` is 0 when `e = dual(m)`, and 4 and 4 otherwise.
- `neutral_quarter`, `neutral_quarter_occurs`: for `K in {7, 25, 42}` the same signed counts restricted to
  `k | m` inside the frame-4 mask 52 are `(2,0)`, `(1,1)` or `(0,0)`, and `(2,0)` occurs.
- `pf_counts`: 36 masks with `Pf = 0`, 28 with `Pf = 1`. `union_K`: 23 masks lie inside some `K`.
- `phi512_six`: `2^36 * 7^64 * 20 <= 511 * 3 * 1050 * 10^64`. `e_bound`: `20 * 2 < 3 * 17`.
  `q_bound`: `5041 * 52 < 2^18` and `5041 < 2^18`.

Output, verbatim:
```
'R2281.kappa_unit' depends on axioms: [propext]
'R2281.neutral_quarter' depends on axioms: [propext]
'R2281.neutral_quarter_occurs' depends on axioms: [propext]
'R2281.pf_counts' depends on axioms: [propext]
'R2281.union_K' depends on axioms: [propext]
'R2281.phi512_six' does not depend on any axioms
'R2281.e_bound' does not depend on any axioms
'R2281.q_bound' does not depend on any axioms
```
`propext` enters through the `Bool`/`List` decidability instances; no `sorryAx`. Negative control
`R2281neg.lean` (one expected count changed from 0 to 1): `decide` reports the proposition false (error at line
28), as it should. Not kernel-checked: the analytic steps (§5 composition, §6.1, §7), and the cited S12 and S-w.

## 12. First unproved step

`N(r)` at the actual couplings: for one fixed physical side `r` and all jointly good `(N,P)` of the family,
`s_{N,P}(floor(n/512); n^3) <= 1/2` on the periodic cube `n = r/a_N`. Said plainly, as rule 13 (d) requires:
this is **not** the full criterion restated, and it is strictly weaker in the class (T4). But by row 1161 S12
(checked) it is equivalent, up to fixed side changes, to "the periodic seed **or** the all-magnetic seed" at side
`r`; for the Wilson family, adding the open branch condition (13) makes it equivalent to the full criterion up to
fixed side changes. The next weakest links are: the twisted transfer input (TM-tw) and row 2279 itself (check row
2280); the extension of row 1948's kink argument to the row 1953 family (T3).

RESULT: PROVED, by composing checked record results (row 1161 S12 checked by row 1162; Theorem S-w and (TM-tw) checked by row 732) with new steps here (finite twist algebra and constants kernel-checked in Lean 4.36.0, propext only, no sorry): the neutral one-cube seed N(r) — excited neutral thermal sum at most 1/2 at period floor(n/512) on one periodic cube of side n = r/a, 4 | n, n >= 2^70 — (i) follows from the full criterion Phi_2 <= 1/100 at side r/2^15 (s <= e^{3/20} - 1 < 0.162, via rows 2206/2214 and thermal_le_phiQ) and is strictly weaker in the class (deconfined Z_2 passes N and fails the full criterion); (ii) gives the Pfaffian seed S_kappa < 2^{-18} on the same cube and then N1-N3 of row 2279 on every target torus of side P >= r at the same coupling, with neutral gap m >= 2 log 52 / r and s_0 <= 52^{-P/(2r)}/71 uniformly in the mesh; the Pfaffian ensemble (1/8) sum_n (-1)^{Pf(n)} Z^n is a unit positive trace in every frame (kernel) so row 2206's contraction and row 2245 §1 apply to it (a second derivation of S-w's conclusion), while the neutral ensemble has coefficients 1/4 in crossed frames (kernel) and does not contract. No model in the class has N and lacks N1-N3, so there is no K1. T1 pass, T2 fail (neutral photon ledger, log(1+s) >= 1.4e7; aspect-two W^0 = 4.2), T3 fail (row 1948 §4 (13) is the negation of N; row 1953 ARGUED), T4 pass (branch II). CAVEAT, CITED and checked: N forces either the periodic (electric) seed or the all-magnetic seed on the same cube, and for Wilson SU(2) the magnetic branch is excluded iff the elementary twist cost is sublinear (row 1161 (13), open); so the electric-flux part is not needed as a hypothesis for N1-N3, but any proof of N for Wilson proves it unless Wilson is in the magnetic branch. Most of this answer was already in the record (rows 731/732, 1161/1162, 1948); the brief did not cite it. OPEN: the aspect-two one-size neutral form (EV-STEP); neither proof nor model. FIRST UNPROVED STEP: N(r) at the actual couplings, equivalent by S12 to "periodic seed or all-magnetic seed" at side r, and for Wilson, with the open condition (13), to the full criterion up to fixed side changes.
