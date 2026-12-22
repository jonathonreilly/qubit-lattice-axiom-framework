# Check Ic of run I of the row 2558 plan, FINISH row 2561

Status: finished 2026-12-22. Checker: Claude Fable 5.2, a fresh session, not the author (gpt-6.3-astra). The last line, beginning `RESULT:`, gives the verdict in one paragraph.

**How to read this file.**

- **I** is `LANE/library/plan-2558-I-astra63.md` (603 lines, SHA-256 `9c7d2cdaabd8b28493266479055808d99bc742ce311579b9b312d656eb5a3e82`). `I:n` is its line n. Equations (23)–(62) are I's.
- **PLAN** is `LANE/library/next-plan-2558-astra63.md`, revision 2558.1 (543 lines, SHA-256 `dae016b6…b264`, the hash check 0 recorded). `P:n` is its line n. E, `E_p`, (I), (J) and equations (1)–(22) are PLAN's.
- **Check 0** is `LANE/library/next-plan-2558-astra63-check.md` (420 lines); `0:n` is its line n. LANE is `.claude/science/physics-loops/ym4d-hard-route-20261030`. Short file names are in `LANE/library`.
- **HOLD**: I re-derived the statement at the scope given and found no invalid step. **OPEN**: neither proved nor refuted. **FAIL** does not occur in this check.
- **Labels (house rule 1).** A HOLD verdict means "PROVED in writing by the author, CHECKED here by Claude Fable 5.2 by hand re-derivation". Statements of mine with a complete proof in this file are marked PROVED; calculations I only sketch are ARGUED; quotations of the record are CITED with file and line. Section 10 lists my own new arguments. Nobody has checked them, and no HOLD or OPEN verdict below depends on them.
- **Guide n**: a numerical test of mine (section 9.3), with direction and failure criterion fixed in the script header before the first run. A guide is never a proof step.
- **Sections.** "Section n" and a bare "§n" (as in the last column of the table in section 3) are sections of this file. Sections of I are written "I §n", those of PLAN "PLAN §n" (in section 8 the clauses §3(1)–§3(8) are PLAN's), those of check 0 "0 §n".
- **Notation.** `S_j = ‖f_j‖²`, `H_h = aΣ_{j in h}S_j`, `Δ_h = S_{hn} − S_{(h+1)n}`, `Δ_h^- = S_{hn−1} − S_{(h+1)n−1}`. `U_h^D`, `U_h^L`, `B_h` are (23); `A_h` is (38); `V_h` is (47); `R_h` is (45). d = 24 is the number of colours.

## 1. Verdict in short

1. **No claim of I FAILS.** Every statement I marks PROVED holds at its stated scope by my own re-derivation. First failure: none.
2. **(I) stays OPEN.** I says so, and that is correct. I contains **no actual lower bound**: nothing in it bounds `I_h^⊥`, `U_h^L`, `B_h`, `A_h` or `V_h` from below by a positive multiple of `H_h` on any window.
3. **What is proved are comparison inequalities**, each a proved input to a lower bound and nothing more. The angular union `U_h^L` (hence `I_h^⊥`) pays, up to stated slack terms, for the polynomial modes that become visible when the two time staples of a link move (24), for full strong-field variations at a force price (41), (46), and for the joint conditional variance of the well-aligned part of a row (48). A further inequality (56) pays one-link restricted variances from `I_h^⊥` with multiplicity. The constants exist by compactness and are not computed.
4. **The three union credits are themselves at most the window loss**: `B_h ≤ U_h^D ≤ dΔ_h`, `A_h ≤ U_h^D ≤ dΔ_h`, and `V_h ≤ Δ_hΔ_h^-/(Δ_h+Δ_h^-) ≤ Δ_h` by I's own (59). A lower bound for any of them in units of `H_h` is therefore already a statement about how fast `S_j` falls across that window. (The one-link sum on the left of (56) is not bounded by the loss: it carries multiplicity, which is why it needs the price of J.)
5. **(62) is sufficient, not weaker.** The implication from (62) to a response bound and to a conditional gap HOLDS (I:532–537). (62) itself is OPEN. It is not a strict weakening of (I) in the r8 sense, and I claims none. I add one observation, new and unchecked (section 10, N1): the occupation clause of (62) alone, `V_h ≥ vH_h` on upper density θ, already gives the window decay (2) with `v` in place of `λ/[d(1+M)]`, without (48), without the force clause and without (61). So for the gap consumer (62) asks at least for the rate itself. P:366 and PLAN §3(8) say such a target is not to be commissioned; I:530 does not recommend it either.
6. **No strict weakening anywhere.** Reformulations (exact identities): (42), (58), (59), and the ledger (60). Controls outside the class: the free wave of I §7.1 and the labels and spectators at I:564. The two controls of I §1 and the bump of I §3 are statements about test functions of one link, not about the prediction.
7. **E for J:** the default form cleared by check 0, unchanged: unselected, no train, the angular `L_i` in both sums, one matched SU(2) witness, b free, constants common to all displacements r. No switch to the full version and no use of `E_p` is earned. Details in section 7.
8. **Decision under PLAN §3:** I is an ordinary open result. No K1, K2 or K3 was found, so no R and Rc. J and then Jc are released under §3(4) on the independent target (J). (62) and its variant `B_h ≥ vH_h` are not to be commissioned. Details in section 8.
9. **Receipts.** The author's Lean file replays under Lean 4.36.0 with axiom lines identical to the author's log; it covers finite rational algebra only, as I says. My own Lean file and four guides (1, 2, 2b, 3) are in section 9. None of the preset adverse criteria of the guides was met.

Nothing here moves an endpoint or proves a gap.

## 2. What kind of statement is what

| Kind | Content of I |
|---|---|
| **Actual lower bound** on the response in units of `H_h` | **None.** |
| **Proved input** to such a bound: an inequality with the angular statistic on the paying side | (24) with (26), (27), (32); (37); (41); (46); (48) with (49)–(55), (57); (56). Each holds for the prediction of the raw mark on the finite periodic SU(2) Wilson law for β above an unnamed threshold. (36), the cluster estimate of I §4.4 and (61) are proved accounting inputs, conditional on the imports named in section 3. |
| **Strict weakening in the r8 sense** (cmtev-contract-r8.md, entry "Strictly weaker": the old statement implies the new one and the converse fails, with evidence) | **None claimed, none found.** (62) implies (I) (I:532–533, HOLD). (I) ⇒ (62) is not shown, so (62) is a sufficient condition and not a weakening. As a replacement input in the line "(I) and (J) give (3)", (62) is unproved and not shown strictly weaker, so by FINISH rule 13(d) the step to (62) is no progress as a reduction. I says the same (I:530). |
| **Reformulation** (exact identity, moves no estimate) | (42), the derivative of the prediction as an adjoint of the time innovation; (58), translation balance; (59), time interpolation; (60), the definition of the unpaid part; the limit formulas (33)–(34). |
| **Control outside the class** | I §7.1: free Gaussian wave (outside Wilson; linear projections, no stress, no compact links). I:564: shared label and independent spectator. |
| **Controls on one-link test functions** (inside the one-link laws, but not predictions) | I §1: the transverse square at a fixed staple; an orthonormal sequence at fixed β. I §3: the bump at the antipode. I:316: one responsive factor among many. |
| **Imported hypotheses**, used and not verified | The matched November witness and the running `β/log(1/a) → 11/(3π²)`; premise L (bounded approximation with `limsup_* K_{X−F}(u_a) ≤ ε²`, 0:33); the phase premises and the rate identity (10) with its imports (for (61) and the implication from (62)); the plaquette estimate (V16) of row 2547. |
| **Open** | (I); (62), both clauses; any positive lower bound on a credit of (60). |

## 3. Verdict by claim

| # | Claim | I | Verdict | Scope and evidence |
|---|---|---|---|---|
| 1 | Scope, definitions, "exact target not previously spent", V counted as one debit | 15–17 | HOLD, as status statements | 0:352–375 and FINISH rows 2559–2560 opened and agree; gap-solve34-astra62.md:118–121 and gap-solve35-astra62.md:182–192 opened |
| 2 | Control: transverse square at a fixed staple has zero angular response | 21 | HOLD | §4.2; guide 1A prints 0 at the frozen staple |
| 3 | Control: orthonormal sequence at fixed β, angular fraction → 0 | 21 | HOLD, for arbitrary link functions only | §5 |
| 4 | Tangent matrix B, dim V ≥ 2, when a direction is missing | 27–31 | HOLD | §4.2 |
| 5 | Three-link law (25); the tested function does not depend on the two copies | 60–65, 171 | HOLD, finite stage, fitting tails | §4.1 |
| 6 | Two uniform facts on normalized polynomials | 77–83 | HOLD | §4.3 |
| 7 | (27) with (28)–(30): small total staples need no field hypothesis | 88–123 | HOLD, large β | §4.2; guide 1C |
| 8 | (31), (32), (33)–(34): moving the two time staples | 128–165 | HOLD, large β, existence constants | §4.3; guides 1A, 1B |
| 9 | (26) | 67–73, 167 | HOLD, large β | §4.3 |
| 10 | Paying once per colour; (24), both inequalities, also with a deterministic index | 49–56, 171 | HOLD for β ≥ β_0, every window including h = 0 | §4.3 |
| 11 | Control: bump at the antipode | 178 | HOLD | §5 |
| 12 | Running constant `k_0 = 11/(3π²)` and the margin (35) | 182–190 | HOLD | §4.4; kernel `CheckI.margin_window`, `half_running_fails` |
| 13 | (36): the cap tail vanishes in the order `*` | 194–204 | HOLD, conditional on the running and on premise L; fixed h and r | §4.4 |
| 14 | (37) | 208–224 | HOLD, large κ | §4.4 |
| 15 | (42) | 260–265 | HOLD, exact at finite stage | §4.4 |
| 16 | (43), (41) | 229–276 | HOLD at finite stage for large β, with the cap term `2Z_h^-` kept on the right. That term tends to 0 only by (36), which is conditional. No claim that any non-zero weight meets (40) | §4.4 |
| 17 | (44) | 280–295 | HOLD. My count of incidences gives 13 in place of 18; 18 is valid | §4.4; kernel `CheckI.incidences` |
| 18 | (45)–(46) | 297–311 | HOLD at finite stage for large β, cap term explicit as in (41). No smallness of (45) is claimed | §4.4 |
| 19 | The region: exact Wilson law on a product of cubes, `|w_i| ≥ s_2` on it | 320–333 | HOLD, small fixed ℓ | §4.5 |
| 20 | (49) | 347–351 | HOLD, small ℓ, large β | §4.5 |
| 21 | (50), (51) | 353–376 | HOLD | §4.5 |
| 22 | (52) | 378–382 | HOLD | §4.5 |
| 23 | (53) | 387–391 | HOLD, large κ | §4.5; guide 2 |
| 24 | (54), (55), (56) | 392–408 | HOLD, large β | §4.5 |
| 25 | (57), the truncated union, (48), both lines | 335–343, 410–420 | HOLD, h ≥ 1, large β | §4.5 |
| 26 | Frozen clusters | 425–436 | HOLD, conditional on (V16), the running and premise L | §4.6 |
| 27 | Zero sums and (58); the remote-row limit | 443–464 | HOLD (identities); the limit conditional on the phase premises | §4.6 |
| 28 | (59) | 468–478 | HOLD (identity) | §4.6; kernel `CheckI.bridge'`, `below_each_loss` |
| 29 | Ledger (60), `0 ≤ L^union ≤ U^L`, `L^one ≤ I^⊥` | 487–506 | HOLD (definitions and the cited bounds) | §4.6 |
| 30 | (61) | 508–520 | HOLD, conditional on the P imports and the non-zero reading | §4.6; kernel `CheckI.loss_ratio`, `telescope`, `markov` |
| 31 | (62) | 524–530 | **OPEN** (I labels it GUESSED) | §6 |
| 32 | (62) ⇒ response bound and conditional gap | 532–537 | HOLD, conditional | §4.6; kernel `CheckI.viaUnion` |
| 33 | Return for J | 539 | HOLD, as a statement of scope | §7 |
| 34 | Free-wave control | 546–562 | HOLD, outside Wilson | §5; guide 3 |
| 35 | Labels and spectators | 564 | HOLD, as controls | §5 |
| 36 | Cross-checks by the author | 568–572 | HOLD | §4.3 |
| 37 | Scope the author gives the Lean file; the execution record | 577–601 | HOLD | §9.1, replayed |
| 38 | (I) | 9, 603 | **OPEN** | first unpaid bound, unchanged from 0:20–22 |

Wording points, none affecting a result. (a) I:292–295 uses 18 where 13 suffices. (b) I:533 routes the decay through `U_h^L ≤ dΔ_h`; the shorter route of N1 gives a larger constant. (c) I:506 says the new bounds "are not identities between the target and another rate". That is true. The reader should still note item 4 of section 1: every credit is bounded above by the loss.

## 4. My derivations

Everything in this section is CHECKED by me by hand unless a different label is given. I list what I verified and where I used a calculation different from the author's.

### 4.1 What is integrated out in each test

| Test | Integrated | Held fixed |
|---|---|---|
| `L_i`, `P_i`, `D_i` of PLAN (P:56–69) | link i alone, law ∝ exp(β x_i·w_i) | every other bond of the four-dimensional lattice; the other links of the colour are parameters |
| (26) and (24) | link i (called x) and its two copies one time step on either side (y, z), with the law (25) | all time bonds and every other spatial bond |
| the polynomial, cap and angular terms of (37), (41), (46) | link i alone at its actual staple, on `|w_i| ≥ s_*` | everything else |
| the gradient term `𝒟_h` in (43), through (42) | the interior of the arc between row j and R that contains Q | the row X(j) and R |
| `V_h` in (47)–(52) | all active links of row j jointly | every bond outside the row, all flags, the inactive links of the row |
| (55)–(57) | as (26) at the tested link | as (26); the count of marked sites among the *other* links of the component is kept on both sides |

**The law (25).** The link x lies in six plaquettes: four spatial ones in its row and two temporal ones. Each temporal plaquette contains exactly one copy. Writing a copy in the frame of x with its two joining time bonds gives the term β x·y. The copy lies in five further plaquettes, which gives b_1·y with `|b_1| ≤ 5`; the four spatial staples of x give s·x with `|s| ≤ 4`. Left and right multiplication by the fixed time bonds preserves Haar measure. No plaquette contains both copies. So the law of (x, y, z) given everything else is (25). HOLD.

**Why the tested function does not depend on the copies (I:171).** `f_j` is a function of row j and R. For another link l of the same colour, `P_l` and `D_l` integrate `x_l` against exp(β x_l·w_l), and `w_l` contains the copies of l, not those of i: the only plaquettes that join row j to a neighbouring row through a given spatial link use that link's own copy. So the product of the other projections applied to `f_j`, at fixed values of everything except (x, y, z), is a function F of x alone. The fields s, b_1, b_2 do not depend on the other links of the colour either, because no plaquette contains two links of one colour. This is what lets (26) be integrated against the actual law of the rest.

### 4.2 Orientation, strength and small fields of the staple

- **Orientation.** With Re tr(x y⁻¹)/2 = x·y, the one-link density is exp(β x·w), so x concentrates at the pole e = w/|w|. The cap `T^-` of I §3.1 is at the antipode −e. The transverse linear functions are v·x with v ⊥ w, and all four directions at w = 0 (P:69).
- **Strength.** `|w| ≤ 6`. On `{|w| ≥ s_*}` with `s_* > 5`: `|w| = e·(s+y+z) ≤ 4 + e·y + 1`, so `e·y ≥ s_* − 5` and likewise for z.
- **The tangent matrix.** For a unit t ⊥ e, `⟨t, Bt⟩ = 2 − (y·t)² − (z·t)²`. On `e^⊥ ∩ y^⊥`, of dimension at least 2, this is at least 1. A direction with `⟨t,Bt⟩ < η` needs both staples within angle about √η of ±t, which forces `|e·y|, |e·z| < √η`. On `{|w| ≥ s_*}`, `(y·t)² ≤ 1 − (e·y)²`, so `B ≥ 2(s_*−5)²`: no direction is missing in a strong field.
- **Fixed staple (I:21).** For u ⊥ w the law `μ_w` is invariant under reflection of the coordinate u·x, and (u·x)² is even under it, while v·x is odd for v = u and independent of the sign for v ⊥ u. All transverse linear covariances of (u·x)² vanish. At w = 0 use x → −x. The variance is positive. So at a fixed staple the angular test misses this mode entirely. HOLD.
- **Small total staple, (27).** I re-derived (28)–(30). The points that carry the proof:
  1. `m_0(y,z) μ_w(dx) = exp β(b_1·y + b_2·z + (s+y+z)·x) dx` has no normalizing denominator, so moving y changes its density at x by the explicit factor exp(β(b_1+x)·(y′−y)).
  2. For two points x, x′ in the bulk `E_y`, moves y′ within distance β^{-1/2} in a band of directions with `|v·(x−x′)| ≤ β^{-1/2}` and in the half-sphere `v·(b_1+(x+x′)/2) ≥ 0` change both densities by a factor at least e^{-7/2}. The band has fraction min(1, r_0/(2M)) of directions by the uniform height law on the two-sphere, and the half-sphere keeps half of it by the symmetry v → −v.
  3. In the reverse direction, the y near a given y′ for which x lies in the bulk satisfy `|T_x(s+y+z)| ≤ |w||e−x| ≤ 2MD_0/β`, which confines two tangent coordinates of y to a disk of that radius. The fraction is at most `C_M r_0²`.
  4. One power of `r_0` is left over, and the dyadic shells sum to `C_M √(α + 1/β)`. The tail outside the bulk costs `o_M(1)` by (28).

  No hypothesis on the size of the field is used, and w = 0 is covered. HOLD for large β.
- **Why (27) is not a triviality.** For most F the configurations with small `|w|` simply carry little of the measure `m_0`: at every local maximum of b_1·y + b_2·z + |s+y+z| one has `|w| ≥ 1/6` (PROVED in N5, section 10), and guide 1C finds mean `|w|` ≈ 0.40 in the exterior s = 0, b_1 = −b_2 = 5e_0, where y + z = 0 is geometrically possible. But a function F concentrated at ±b_1/|b_1| gets nearly all its variance from configurations with `|w|` of order β^{-1/2}. There (27) holds for a different reason: F sits at angle about π/2 from the pole e, far in the tail of `μ_w`, and by (28) its polynomial part is a small fraction of its variance. Guide 1C tests both regimes: linear F and three widths of bump. The largest ratio found at α = 0.05 is 1.9·10⁻³ (β = 16) and it falls with β.

### 4.3 The moving-staple inequality: (32), (26), (24)

**The author's proof, steps verified.**

1. (31), `m_0(y′,z′) ≥ e^{-6} m_0(y,z)` on the two half-balls: the ratio is the `μ_w`-average of exp β[(b_1+x)·(y′−y) + (b_2+x)·(z′−z)]; Jensen, the half-ball sign and the two radial losses of at most 3.
2. In the contradiction sequence for (32) the functions are carried to L² of the standard Gaussian on R³ by the square root of the radial density ratio. A weak limit g exists. If mass escapes, g is small, but the polynomial test vectors converge **strongly** (they are dominated by C q² e^{-cq²} times a polynomial), so the lower bound τ on the polynomial part still gives a non-zero pairing of g with a limiting polynomial.
3. For fixed tangent moves (v_1, v_2) the density ratio of the moved law tends to exp(t·P − |t|²/2) with `t = T_e(v_1+v_2)/√a_0`, and the moved transverse coordinates tend to P − t. The exponent is bounded by `C_α q`, which is why the base field must satisfy `|w| ≥ α` in this step. The integrand of (32) therefore tends to `|∇G(t)|²` with all three tangent derivatives, also when the shifts span a plane. The subtraction of t is essential (I:568–570); I confirm it.
4. Fatou gives ∇G = 0 on the image of the two open half-balls, a relatively open subset of the range W of the shift map. G is entire, so ∇G = 0 on W and G = 0 on W because g is centred. The shift map times its transpose is B/a_0, so W is the range of the limiting B and contains the limit of V.
5. Derivatives of G at 0 along W are the pairings of g with Hermite polynomials in the W coordinates; one further normal derivative gives those polynomials times the normal coordinate. So g is orthogonal to every polynomial of degree at most one in the missing coordinate. This contradicts step 2 in both cases (V of dimension 3 or 2). The case of a small positive third eigenvalue of B is covered: W is then all of e^⊥.
6. (26): multiply (32) by `m_0`, use (31), enlarge to full balls, reverse the symmetric kernel; add (27) on `{|w| < α}`, where the range of `B^{m,η}` lies in the polynomials of degree at most m.

HOLD for large β. The constant is an existence constant.

**A different calculation (ARGUED, mine; guide 1A).** In the aligned exterior s = 4e_0, b_1 = b_2 = 5e_0 the Gaussian limit is explicit. In tangent coordinates at e_0 the quadratic form of (25) is (β/2)[6|x|² + 6|y|² + 6|z|² − 2x·y − 2x·z]. Given (y, z), the scaled link coordinate P = √(6β)·x is N(τ, 1) per direction with tilt τ = √(6β)(y+z)/6, and τ has variance v = 1/17 per direction. For F = g(P_u) put h(τ) = E g(τ + Z), Z standard normal. Then the angular response is h′(τ)² and the variance is Σ_{k≥1} h^{(k)}(τ)²/k!. For h the n-th Hermite polynomial of τ/√v the averaged ratio of variance to response is

    ((1 + 1/v)^n − 1)·v/n = (18^n − 1)/(17n):   1, 19/2, 5831/51, …

So the transverse square, invisible at a fixed staple, has response fraction **2/19 = 0.1053** once the staples move. Guide 1A, sampling the exact law (25) with no Gaussian approximation, gives 0.1004 at β = 8, 0.1024 at 16, 0.1040 at 32 and 0.1046 to 0.1057 for β from 64 to 1024 (standard error 0.0003). The same formula shows that the constant of the three-link inequality (26), which is the one (24) inherits, must be at least (18^m − 1)/(17m) for degree m as ε → 0 and β → ∞: "it may be large" (I:9) is geometric growth in the degree. (This bounds the constant the proof delivers. Whether the prediction itself has such modes is not known.) Guide 1B, with both time staples nearly along one transverse direction (`⟨e_1, Be_1⟩` ≈ 0.08), gives response fraction 0.0069 for the square in that direction and 0.164 for the square in a perpendicular one. This is the reason for the cut-off η and for restricting the degree along a missing direction.

**Paying once per colour, and (24).** Within a colour the three projections `P_i`, `L_i`, `D_i − L_i` at each link give a common orthogonal refinement of the product space. Components with different active sets A are orthogonal, and `L_{i(A)}F_A` lies in the range of the union projection `1 − Π(1−L_i)`. So the angular terms of all A together cost at most `U_h^L`: no factor for the number of links. The slack is ε‖F_A‖², summing to ε`U_h^D`, and `U_h^D ≤ dΔ_h` because every non-empty component annihilates `f_{j+1}` (P:332–336, checked in row 2559). Averaging over the choice functions gives the version with a uniform pick. HOLD. The second inequality of (24) is a lower bound on `U_h^L` by `C⁻¹(B_h − εdΔ_h)_+`, and `B_h` has no lower bound.

### 4.4 Strong fields: (35)–(46)

- **The running constant (CHECKED by me against the November release).** `LatticeFields.lean:13–18` defines `wilsonOneLoop = 11·casimir/(48π²)` with the Casimir formed from an orthonormal basis of the colour space and divided by (n+1)·m; `LatticeFields.lean:53–54` is the hypothesis `β/log(1/mesh) → 2·wilsonOneLoop`. With `YM/Gauge/Colors.lean:72` (−Re tr(c d) = repDim·⟨c,d⟩) and `MatrixGroup.lean:77,116` (repDim = n+1, Wilson energy 1 − Re tr/repDim), SU(2) has basis iσ_k, Casimir 48/(2·3) = 8, one-loop value 11/(6π²) and **k_0 = 11/(3π²) ≈ 0.3715**, the standard one-loop slope of β = 4/g². I:182–185 is right.
- **(35).** `k_0 s_*(2−ζ) > 4` needs `s_*(2−ζ) > 12π²/11 ≈ 10.77`, so `s_* > 5.39`. The author's 11/2 and 1/100 give 10.945. The value of `k_0` is load-bearing: with half of it no `s_* < 6` would do (kernel: `CheckI.margin_window`, `half_running_fails`).
- **(36).** On `{|w| ≥ s_*}` the cap has conditional probability at most C(1+β)^{3/2} exp(−β s_*(2−ζ)). A window at fixed period has O(a⁻⁴) link positions, so for the bounded mark the sum is at most 4M² a^{k_0 s_*(2−ζ) − 4 − o(1)} → 0. For the raw mark the difference of the two predictions is charged once, by d‖f_0 − f_0^ξ‖² ≤ dξ² in the limit, through the martingale of the difference; the number of positions never multiplies ξ. The order is: fixed h and r; mesh; period; then ξ → 0. HOLD, conditional on the running and on premise L. I:510 is right that this gives no diagonal in N.
- **(37).** From the divergence identity for g²∇u with Δu = −3u on the unit three-sphere, `(κ/2)∫(1−u²)g² ≤ 3 + (2/κ)‖∇g‖²`. Off the cap `1−u² ≥ ζ(1−u)`, so the mass there is tight in the scaled coordinate, and local compactness gives a Gaussian limit of squared norm 1 − t which is at most the limit p of the polynomial parts. Failure of (37) would need 2(p+t) ≤ 1. HOLD.
- **(42).** `f_j = E[f_{j−1} | X(j), R]` because the prediction given the whole exterior of the arc is `f_{j−1}` (P:229). Differentiating in the row: the spatial action of the row cancels in the quotient and only the temporal plaquettes towards Q remain, so `∇_i f_j = β Cov(Q, T_{x_i}Y_i | X, R)`. The joining time bonds lie in the exterior of the arc from row j−1, so Q may be replaced by `f_{j−1}`, and then by `f_{j−1} − f_j` because the force is centred. HOLD, exact at finite stage. This is an identity, not an estimate.
- **(43), (41).** (37) is applied in the chosen coordinate of each component on `{|w_i| ≥ s_*}`, where `B_i^{m,η}` is the full polynomial projection. The weight depends only on the complement of the colour, so it commutes with the other projections, and for each i the gradient terms of the components with index i add up to at most the weighted `|∇_i f_j|²`. HOLD. The order of choices q, then m, then the slack of (24), is right. (41) is empty unless some non-zero weight satisfies the budget (40), and I does not claim that any does.
- **(44).** A spatial copy enters one force and a joining time bond the forces of the six links at its site; each link has two such bonds. Cauchy–Schwarz gives `𝔡(Tv) ≤ (1 + 2·6)|v|² = 13|v|²`. The author's 18 is valid.
- **(45)–(46).** Split by the projection onto the large eigenvalues of `W^{1/2}T*TW^{1/2}` and by the spectral projection below t: `𝒟_h ≤ (K + 36/t)Δ_h^- + 2R_h`. HOLD (the kernel statement `Moving.forcePrice` is the scalar version). Nothing bounds `R_h`.

### 4.5 Many links at once: (47)–(57) and (48)

- **The conditional law.** Whether a link is active depends on its own flag and on data outside its colour, and the active set is a function of the recorded data. Given the record, the active links have the Wilson density restricted to a product of cubes. HOLD.
- **(49).** At v = 0 and z = y the two temporal terms have Hessian 2β·1; a spatial plaquette near the identity has Hessian with negative part O(ℓ)β and norm O(β), and each slot lies in four of them. So `cβ ≤ Ψ″ ≤ Cβ` for small ℓ and large β, whatever the number of cubes. Also `|w_i| ≥ 6 − (5 + 12√3)ℓ` on the region, so `|w_i| ≥ s_2` for small ℓ.
- **(50)–(51).** On a box with Neumann conditions the boundary terms of the Bochner identity vanish: on a face normal to k the factor ∂_k u is zero, and for i ≠ k so is ∂_k∂_i u. Hence `‖Au‖² = ∫(|u″|² + ∇u·Ψ″∇u)` and the same for each block, which gives (50) with `C_0 = max(1, C/c)`. Since `A_c u` has zero mean in its block, pairing with f gives (51). A different check (mine, PROVED in one line for Gaussians): for a Gaussian with precision A, `cβ ≤ A ≤ Cβ`, and a linear f = v·x, `Var f = vᵀA⁻¹v ≤ |v|²/(cβ) ≤ (C/c) Σ_c v_cᵀA_cc⁻¹v_c`, the same constant.
- **(52).** Given the exterior of a colour, its flags and its inactive values, each eligible link with true flag is averaged over its cube and every other link is left as it is; that is the operator `Π(1 − H_i)`. HOLD.
- **(53).** HOLD by the author's argument. A different calculation (guide 2, with the exact ground state as a check of the reduction): after separating g = G(φ)Y_l(ω) and substituting ψ = G·√weight, the generator becomes −ψ″ + V_lψ on (0, π) with `V_l = (κ²/4)sin²φ − (3κ/2)cos φ − 1 + l(l+1)/sin²φ`, and ψ_0 = e^{(κ/2)cos φ} sin φ is the exact zero mode for l = 0. Numerically the smallest non-zero eigenvalue is in the sector l = 1 and equals κ + 0.51, 0.50, 0.50, 0.49 at κ = 64, 256, 1024, 4096 (at 4096 the computed zero mode is off by 0.008, so the last figure is within the discretization error); it is 3.0 at κ = 0 and increases with κ. A state at the antipode would sit near 3κ. So the guide indicates that the constant C of (53) tends to 1.
- **(54)–(56).** In (54) the cube lies in `{x·e > 0}`, the mass there is tight, and the limit has squared norm at least 1 while its polynomial parts have at most 1/2. (55) is (54), then (32) at `η ≤ (s_2−5)²`, then (53) on the slack; the eligibility condition is imposed at the base only and dropped when the kernel is reversed, and a move from `|w| ≥ s_2` stays in `|w′| ≥ s_1`. (56) is (55) for `F = f_j` summed over links. HOLD. (56) bounds a sum over links, so it carries multiplicity and needs the price of J before it can be used in (2) (I:408 says so).
- **(57) and (48).** The union over the `H_i` respects the decomposition by active sets. Components with more than k marked sites cost at most `C_1𝒟_h^{(1)}/k` by (57). On the others at most k links of the component can respond; for each the condition "at most k−1 marked sites among the *other* links" does not involve the copies of the tested link, so (55) applies with it on both sides; on the angular side every paid term has at most k marked sites, and the common refinement charges `kC_{ρ_1}U_h^L`. With (52): `V_h ≤ C_0{kC_{ρ_1}U_h^L + (C_1/k + ρ_1)𝒟_h^{(1)}}`. HOLD, for h ≥ 1 and large β. The second line of (48) is the first with (45).
- **A cross-check in the free control (ARGUED, mine).** For the Gaussian wave of I §7.1 the same quantities per row and mode are `V = w/(2cosh ω)` and angular response `w/c_D`. So `V ≤ (c_D/2)·(response)` mode by mode: (48) holds there with constant 4 and no gradient term. Guide 3 confirms the ratio 4 at late times.

### 4.6 Frozen clusters, the two identities, the window accounting

- **§4.4 of I.** An inactive link has a plaquette of energy at least `c_ℓ` in a bounded neighbourhood (a failed flag or a failed z-test gives a temporal one; the spatial plaquettes of the transported row are those of the neighbouring row, by cancellation of the transports). (V16), opened at plan-2545-V-astra63.md:257–274 with its check at 309–330, and Chebyshev give probability at most exp(C_ℓm − c′_ℓβm) for a given set of m inactive links; connected sets through a link number at most C^m. With `c′_ℓ k_0 m_* > 4` the bad rows of a window have total probability → 0. The event is measurable in the record, so the bound passes to (47). HOLD, conditional.
- **(58).** Σ_v τ_v f_j = 0 because Q is a centred spatial difference and prediction commutes with translations; expanding the squares gives both lines. HOLD.
- **(59).** `(f_j)` is a reverse martingale for the decreasing exteriors (P:229–233), so the two neighbouring innovations are orthogonal; `f_{j−1}` and `f_{j+1}` are functions of bonds outside row j, hence measurable in the record. Pythagoras and completing the square give (59). HOLD. Consequence, already in I:480: `V_h ≤ pq/(p+q)`, hence `V_h ≤ min(Δ_h, Δ_h^-)` (kernel: `CheckI.below_each_loss`).
- **(61).** If `D_h^log ≤ B_0` then `Δ_h`, `Δ_h^- ≤ S_{(h−1)n} ≤ e^{B_0}S_{(h+1)n}` and `H_h ≥ na·S_{(h+1)n}`, so `(Δ_h + Δ_h^-)/H_h ≤ 2e^{B_0}/(na)`. Each one-window log drop is counted at most twice, so Σ_h `D_h^log` ≤ 2 log(S_0/S_{Nn}), and Markov with (10) gives the density `(4b/(uB_0)) log(1/ρ_r)`. The bound `ρ_r ≥ ρ_*` uses the selected readings at u and 2u, which converge to C(u), C(2u) > 0 on the non-zero reading, and the phase argument of P:362. HOLD, conditional on the P imports.
- **The implication from (62).** With `B_0` making the exceptional density below θ/2 and `ε(4e^{B_0}/b + R_*) ≤ v/2`, (48) gives `U_h^L ≥ (v/(2C))H_h` on upper density at least θ/2: for nested upper limits, limsup(a − b) ≥ limsup a − limsup b at both levels. Then `U_h^L ≤ dΔ_h` and P:346–364 give the stated conditional gap. HOLD.

### 4.7 Width, constants, witness, zero cases, order of limits

| Item | Finding |
|---|---|
| Width of the angular probe | `σ_i² = I_2(κ)/(κ I_1(κ))` exactly, comparable to 1/(1+κ) as in (11). I's scaled coordinate √κ·T_e x has unit variance in the limit, and the normalization by σ² is kept throughout. The one-link spectral gap is at most 1/σ² − 1 = κ + 1/2 + O(1/κ) (trial function v·x, N7) and numerically equal to it to two decimals (guide 2). |
| Constants | Independent of mesh, period, row size, r, h and N. Not computed: C and β_0 in (24), (26), (32), the degree m in (37) and (54), all thresholds. They depend on (m, η, ε), on (K, s_*, ζ) for (41), on (K, t) for (46), on (ℓ, s_1, s_2, k, ρ_1) for (48). No named coupling. |
| Witness | One matched defining SU(2) witness (next-plan-2553-astra63.md:338–358), b free. Nothing in I selects, weights or trains. |
| Zero cases | w = 0: four linear directions, covered by (27). Empty active set: its variance term is 0. p = q = 0 in (59): 0/0 read as 0. h = 0: (24) holds; (41), (46), (48) need h ≥ 1 because of `Δ_h^-`. `ρ_r = 0` or a null detector: (61) and the implication from (62) are not available; the hole convention of P:46 applies. |
| Order of limits | (27): M, then α, then large β. (32): α, m, η, τ fixed, then large β. (36): fixed h and r, mesh, period, then ξ. (41): q, m, slack. (48): ℓ, k, ρ_1, slack. (61) and the implication: fixed N, `limsup_*`, then N; `B_0` before ε. I found no interchange that is used and not justified. |

### 4.8 The cost per physical window, the raw preparation, replaced conditional means

- **Units.** `I_h^⊥`, `U_h`, `B_h`, `A_h`, `V_h` are sums over the n = ⌊b/a⌋ rows of a window with no factor a. `H_h` carries the factor a. (I) asks for a credit of at least λH_h ≈ λb·S.
- **The price side is under control, except for the force term.** The slacks are `εdΔ_h` in (24) and `ε(Δ_h + Δ_h^-)` in (41), (46), (48). By (61), outside a set of windows of upper density at most `(4b/(uB_0))log(1/ρ_*)` they are at most `ε·2e^{B_0}d/b` times `H_h`. The cap term `2Z_h^-` vanishes in the order `*` for each fixed N while `liminf_* S_{Nn} > 0`. The force term `R_h` has no bound.
- **The credit side has no lower bound.** No numerator of the table at I:489–495 is shown to be positive on any window. How much of λH_h is still missing: all of it. Coverage certified: no window.
- **The tested signal is the specified raw preparation.** Every inequality is for `f_j = E[Q | X(j), R]` with Q the raw `X_r` at time `u_a/2`, unselected and without train. The bounded substitute of premise L appears only inside the proofs of (36) and I §4.4.
- **Replaced conditional means**, each with an explicit inequality or identity: the mean on the bulk `c_y` and the mean at the moved staple in (27)–(30); the base mean in (32), harmless because the moved angular projection kills constants; the mean on the cube in `H_i`, which is exactly the conditional mean given the flags (52); the centring of the force given (X, R) in (39), which is the one (42) needs; `E[f_j | record]` in (58)–(59). I found no silent replacement.

## 5. Attempts to break the claims, and what each adverse test can reject

**Inside the class where the proofs claim to work** (one-link and three-link laws of the SU(2) Wilson measure, arbitrary functions of a row and R). These are the most damaging examples I could construct against the proved inequalities. None is adverse.

| Attempt | Aimed at | Outcome |
|---|---|---|
| Transverse square in the aligned exterior, the mode with zero response at a fixed staple | (26), (24) | Response fraction 2/19 once the staples move (§4.3, guide 1A). Survives. |
| Both time staples nearly along one transverse direction | the role of η in (24) | Response 0.007 along that direction against 0.164 across it (guide 1B). Small, positive, consistent with the restricted degree along a missing direction. |
| Exterior with s = 0 and b_1 = −b_2, where the total staple can vanish; linear F and bumps where `μ_w` has exponentially small mass | (27) | Ratio of (27) at most 1.9·10⁻³ at α = 0.05 and falling with β (guide 1C). Survives. |
| A product over k links of one colour of such squares | "once per colour" in (24) | The triples (x, y, z) of different links of a colour are conditionally independent, so the union captures the fraction 1 − (1−ρ)^k ≥ ρ. Survives. (ARGUED.) |
| A one-link function oscillating below the scale β^{-1/2} | (48) | Its variance is in `V_h` and the angular union does not see it, so the term ε`𝒟_h^{(1)}` is necessary. (48) has that term. Consistent. |
| A state concentrated at the antipode | (53) | None with small eigenvalue: the smallest non-zero eigenvalue is within 0.02 of κ + 1/2 for κ from 64 to 4096 (guide 2). Survives. |
| Half the running constant | (36) | (35) would be impossible (kernel). The claim is conditional on the stated constant, which I confirmed. |

**For the open statements (I) and (62)** I have no example inside the class. The nearest is the free wave, outside it.

**What each adverse test can reject.**

| Test | Class | It can reject | It cannot reject |
|---|---|---|---|
| Square at a fixed staple, I:21 | one-link test functions | a comparison of angular and full response staple by staple. This is the checked limitation of row 2529 (plan-2524-D-astra63.md:368, check 364–365), which check 0 staged (0:370) | (I); (24), which averages over the two copies |
| Orthonormal sequence at fixed β, I:21 | one-link test functions | a fixed angular share of the variance for *arbitrary* link functions, even after averaging over a fixed law of the environment | (I), which concerns one function, the prediction; (24), which pays bounded degree only |
| Bump at the antipode, I:178 | one-link test functions | compactness on one tilted sphere from a bounded scaled gradient alone | anything about the prediction; it is why (37) has a cap term |
| One responsive factor among many, I:316 | product test functions | charging through a uniformly picked link when the number of factors is unbounded | the union charge that I uses |
| Free wave, I:546–562 | **outside Wilson** | "a physical time normalization and a supply of mobile links give a positive late rate" | (I) for SU(2); an interacting weak Abelian theory (I:562 says so) |
| The same control, my addition (N6, guide 3; unchecked) | outside Wilson | "the proved inequalities of I can by themselves give (I) or (62)": in the control (48) holds with constant 4 and V/loss → 1/2, while V/(aS) → mean\|p\| ≈ 2/s → 0 | (62) or (I) for SU(2) |
| Labels and spectators, I:564 | abstract constructions | reading a response off a prediction when the carrier lies outside every tested link; it shows the detector premises P:42–46 are needed | (I) in E |
| N1 (unchecked) | the experiment E itself | reading (62) as a cheaper input than the rate for the gap consumer | the truth of (62) or of (I) |

No test here, mine or the author's, rejects (I), (J), or E.

## 6. The first unproved step

1. **For the plan:** still (I) for the angular one-link response on the matched law, with constants common to all r, exactly as at 0:20–22.
2. **For I's collective route:** (62). It has two clauses on a common set of windows of upper density θ: the occupation `V_h ≥ vH_h`, and the force price `R_h^{(1)}(K,t) ≤ R_*H_h`. I:530 notes that the occupation alone is already unpaid. The variant `B_h ≥ vH_h` through (24) has no force clause and is equally unpaid.
3. **Relation to (I).** (62) ⇒ (I) with λ = v/(2C) and density θ/2 (HOLD). The converse is not shown and I see no route to it: (I) concerns the angular union over all links, (62) the joint variance of the active links and a force term. So (62) is sufficient, and by rule 13(d) the passage to it is no progress as a reduction.
4. **Relation to the rate (N1, unchecked).** `V_h ≤ Δ_h`, so the occupation clause gives `Δ_h ≥ vH_h ≥ v·na·S_{(h+1)n}` and the decay `S_{(h+1)n} ≤ S_{hn}/(1 + na·v)` directly. For the gap, the force clause, (48) and (61) are then not needed. In this sense (62) contains the rate statement that the consumer wants.
5. **Relation to earlier open steps (ARGUED, from the CITED lines).** The second line of (58) writes `H_h/a − V_h` as the variance of the conditional means across the frozen records. A lower bound on `V_h` is thus a bound on that variance, the difficulty left open at gap-solve35-astra62.md:192 (row 1315) and, with a different conditioning, at (V23) (plan-2545-V-astra63.md:373–379; FINISH row 2548). The force term (45) is a slow spectral projection of the conditional force pairing, of the kind left open at (K18)–(K19) (plan-2545-K-astra63.md:327–352; FINISH row 2550); I:311 states the relation and the differences. I do not call either a duplicate: the conditioning and the derivative differ, and 0:366 already found that V's target and (I) do not imply each other. Whether (62) falls under the same source of gain for the count of PLAN §3(6) is for the lead.
6. **Where a property of the SU(2) law must enter.** Not in anything proved in I. The running constant enters (36) and I §4.4 only to discard tails. Everything else is soft and has an analogue in the massless control, where occupation fails. The first place is the occupation itself.

## 7. The version of E available for J

**Version.** E of revision 2558.1 (P:33–52) in the default form cleared by check 0 (0:16, 0:226): unselected periodic law, no train, no selector, no phase weight. I used exactly this (I:17) and nothing in this check changes it.

| Parameter | Value |
|---|---|
| Witness | the matched defining SU(2) Wilson witness of next-plan-2553-astra63.md:338–358 with its fixed representatives; one increasing period sequence with its refinement and character (next-plan-2545-astra63.md:24–47) |
| Law | product Haar probability with weight exp{−βΣ_p(1 − Re tr U_p/2)}, each plaquette once, side 2L, mesh a |
| Limits | `*` = mesh at fixed period, then refined period; N outermost; each r fixed until the last step |
| Mark | Q = raw `X_r` (the three curls of the `iT.stress_{0j}` tokens, denominator 2r, opposite rounded displacements, the fixed representatives and the same real and imaginary components throughout, P:43) at time `u_a/2`; `u_a` = four centred cell widths, an even number of steps, `u_a → u > 0`; one bounded sequence r ↓ 0 |
| Rows and windows | X(j) at time −ja, R at La, `f_j = E[Q | X(j), R]`; b > 0 free, n = ⌊b/a⌋, window h = {hn, …, (h+1)n−1}, `H_h = aΣS_j` |
| Measurement | d = 24 colours (direction and parities of the starting site); the angular `L_i` in **both** sums: `I_h^⊥ = Σ‖L_i f_j‖²`, `J_h^⊥ = Σ_{i≠l, same colour, ordered}‖L_iL_l f_j‖²`, and `q^⊥_{h,k}` with `L_i` and `1 − L_i`; all four directions at `w_i = 0` |
| Constants | b, λ, θ, M common to all r; the onset may depend on r |

**Target for J while (I) is open** (P:76–80, 155–165): for each fixed λ > 0, the outer upper density of windows with `I_h^⊥ ≥ λH_h` and `J_h^⊥ > M·I_h^⊥` tends to 0 as M → ∞, uniformly in r after the large-N limit; or the finite-degree alternative of P:86 on the same windows.

**Not available.** The full version: PLAN §3(4) allows the switch only on an express finding here that a paid full response can be used, and nothing is paid. `E_p`: not used by I; under 0 §6.4 it would need the same weight in both runs, so J stays at p ≡ 1.

**What J may take from I, as checked at the scope of section 3:** the three-link law (25) and the common-refinement bound of I §2.5; (24) and (56) as inequalities; the window accounting (61), conditional on the P imports. Two cautions. No window is certified: the set `{I_h^⊥ ≥ λH_h}` may be empty for all that is proved. And (56) bounds a sum over links, so it needs J's price, while a bound on the union `U_h^L` would need none (I:537).

## 8. Decision under PLAN §3

| Clause | Finding | Decision |
|---|---|---|
| §3(1) admission | This is the one other-model check of I. Sections 4 and 9 use different calculations for the key steps where I had one. My new arguments are isolated in section 10. | I's proved statements may be used at the scope of section 3. Nothing in section 10 is a premise. |
| §3(2) stop rule | I stopped after two successive changes, (58) and (59), that only relocate the occupation question (I:480). I agree with that reading: both are identities. | The stop is in order. |
| §3(4) release | I is an ordinary open result. No checked counterexample destroys the common use, and the angular version keeps its consumer (2)–(3). No paid full response exists. | **Release J, then Jc**, on E as in section 7, angular version, independent target (J). |
| §3(5) what counts | Proved and checked here: (24), (41), (46), (48), (56) as comparison inequalities on the matched family above an unnamed β_0, and (36), (61) conditionally. Contribution in response units: the credits of I:489–501, each a lower bound on `U_h^L` or `I_h^⊥`. Missing of λH_h: all of it. Coverage: none. No crossing, no endpoint move. | Record at that scope. |
| §3(6) accounting | By the lead's record (FINISH row 2559, item 3) V is one debit on the source of (I); I is the next round on it and ends open. J is a separate question. | No further ordinary run on (I) follows from this verdict. |
| §3(7) failures | No K1: nothing in the promised class is refuted. No K2: no defective step. No K3: no proof style is shown to fail by a checked necessary test inside the class. The end is the §3(2) stop on plain openness. | **No R and no Rc.** I ends in plain openness, for which §3(7) allows no repair, and no single correction is specified. The packet's one R and Rc pair is not used by this verdict. |
| §3(8) new decision | After Jc. Residual of I: (I), or on the collective route (62) with both clauses open. First place a Wilson-specific gain is needed: the occupation (section 6, item 6). | **Do not commission (62) or `B_h ≥ vH_h` as a target.** This follows from §3(8) ("no new parametrization of the rate"), P:366 and I:530 as they stand; N1 supports it and is not needed for it. |

**Stop decisions.** None beyond the above: E is not affected, no dispatch is stopped, and the open result leaves the mathematics of (I) open.

**For the lead when the returns come in.** A lower bound in units of `H_h` on any of the three union credits of I (`B_h`, `A_h`, `V_h`) is a rate statement on that window (section 1, item 4). So a future claim of the form "the paid part is a positive share of `H_h`" should be read as a claim about the decay of `S_j`, and checked as one.

## 9. Receipts

All files are under `check-2561/`. Hashes are in `check-2561/SHA256SUMS`.

### 9.1 The author's Lean file, replayed

`lean/author_Moving.lean` is a byte-identical copy of the staged `LANE/ym4d-plan-2558/I-2560/Moving.lean` (compared with `cmp`). It contains no `sorry` and no `native_decide`. Command, from `check-2561/lean/`:

~~~text
ELAN_TOOLCHAIN=leanprover/lean4:v4.36.0 ~/.elan/bin/lean -j1 -M 4000 author_Moving.lean
~~~

Preflight (`lean/preflight_replay.log`): no `lean` process, 67 percent of memory free. Exit 0. Output, verbatim (`lean/replay_author_Moving.log`); the axiom lines are identical to those of the author's `lean-02.log` (compared with `diff`):

~~~text
'Moving.margins' depends on axioms: [propext, Classical.choice, Quot.sound]
'Moving.division' depends on axioms: [propext, Classical.choice, Quot.sound]
'Moving.integral' depends on axioms: [propext, Classical.choice, Quot.sound]
'Moving.counts' does not depend on any axioms
'Moving.truncated' depends on axioms: [propext, Classical.choice, Quot.sound]
'Moving.tail' depends on axioms: [propext, Classical.choice, Quot.sound]
'Moving.square' depends on axioms: [propext, Classical.choice, Quot.sound]
'Moving.forcePrice' depends on axioms: [propext, Classical.choice, Quot.sound]
'Moving.credit' depends on axioms: [propext, Classical.choice, Quot.sound]
'Moving.joint' depends on axioms: [propext, Classical.choice, Quot.sound]
'Moving.bridge' depends on axioms: [propext, Classical.choice, Quot.sound]
~~~

**Extent.** I read the file in full. It contains: rational arithmetic for one admissible choice `s_* = 11/2, s_1 = 17/3, s_2 = 35/6, ζ = 1/100` in (35) with π replaced by 22/7 (`margins`); the polynomial division and the rational part of the integral of x⁴(1−x)⁴/(1+x²) (`division`, `integral`; the step from these to π < 22/7 is calculus and is not in the kernel); five counts (`counts`); two inequalities for finite lists of rationals behind the truncated union and its tail (`truncated`, `tail`); the scalar inequality behind `𝒟_h ≤ (K+36/t)Δ_h^- + 2R_h` (`square`, `forcePrice`); the step from a test above its cleared threshold to a lower bound on the union (`credit`); the window step (`joint`); the square completion of (59) (`bridge`). No statement about a measure, a limit, a spectrum or Yang–Mills. I:583 describes this extent correctly. I:577 names the folder `ym4d-I-2560/`; the staged copy is `LANE/ym4d-plan-2558/I-2560/`.

### 9.2 My Lean file

`lean/CheckI.lean`, same toolchain and command, `import Std` only. Tactics: `decide +kernel`, `decide`, `grind`, `simp`, `split`, `by_cases`, induction on lists and on a natural number, and the library lemma `Rat.mul_nonneg`. No `sorry`, no `native_decide` (the one match of a search for those words is the header comment that says so). The helper `hits_nonneg` has no axiom query of its own; it is used only inside `union_le_sum`, whose query covers it.

- Build 1 (`lean/run_checkI_build1.log`): exit 0, with three warnings for unused hypotheses (`0 ≤ sLast1` and `0 ≤ H` in `loss_ratio`, `0 ≤ B` in `markov`). I removed those hypotheses.
- Build 2 (`lean/run_checkI_build2.log`): exit 0, no warning. Preflights: no `lean` process, 68 and 69 percent of memory free.

Output of build 2, verbatim:

~~~text
'CheckI.sq_nonneg'' depends on axioms: [propext, Classical.choice, Quot.sound]
'CheckI.margin_window' depends on axioms: [propext, Classical.choice, Quot.sound]
'CheckI.half_running_fails' depends on axioms: [propext, Classical.choice, Quot.sound]
'CheckI.incidences' does not depend on any axioms
'CheckI.bridge'' depends on axioms: [propext, Classical.choice, Quot.sound]
'CheckI.below_each_loss' depends on axioms: [propext, Classical.choice, Quot.sound]
'CheckI.direct' depends on axioms: [propext, Classical.choice, Quot.sound]
'CheckI.directB' depends on axioms: [propext, Classical.choice, Quot.sound]
'CheckI.viaUnion' depends on axioms: [propext, Classical.choice, Quot.sound]
'CheckI.direct_is_stronger' depends on axioms: [propext, Classical.choice, Quot.sound]
'CheckI.loss_ratio' depends on axioms: [propext, Classical.choice, Quot.sound]
'CheckI.telescope' depends on axioms: [propext, Classical.choice, Quot.sound]
'CheckI.markov' depends on axioms: [propext, Classical.choice, Quot.sound]
'CheckI.union_le_sum' depends on axioms: [propext, Classical.choice, Quot.sound]
~~~

**What the kernel checked, exactly** (rational numbers throughout; nothing about measures or limits):

| Theorem | Statement | Used in |
|---|---|---|
| `margin_window` | 12(22/7)² < 11·(11/2)·(2 − 1/100); 12(22/7)² = 11·(2904/539)·2; 5 < 2904/539 < 11/2; 12(22/7)² < 11·6·(2 − 1/5); not 12(22/7)² < 11·6·(2 − 1/4) | (35) after clearing π by π < 22/7: the author's point, the borderline `s_*` at ζ = 0, and the limit on ζ |
| `half_running_fails` | not 4·6·3² < 11·6·2 | with half the running constant (35) reads 24π² < 11·s_*(2−ζ); the right side is below 11·6·2 and the left side above 24·3², so it fails for every `s_* < 6` |
| `incidences` | 1 + 2·6 = 13 ≤ 18 | (44) |
| `bridge'` | (p+q)(x²p + (1−x)²q) = pq + ((p+q)x − q)² | (59) |
| `below_each_loss` | if V ≤ x²p + (1−x)²q for every rational x, then V ≤ q and V ≤ p | `V_h ≤ min(Δ_h, Δ_h^-)` |
| `direct` | 0 ≤ v, V ≤ s − t, vH ≤ V, wt ≤ H give (1 + wv)t ≤ s | N1 |
| `directB` | 0 ≤ v, B ≤ d(s − t), vH ≤ B, wt ≤ H give (d + wv)t ≤ ds | N1 for the variant `B_h ≥ vH_h` |
| `viaUnion` | 0 ≤ v, 0 < C, U ≤ d(s − t), vH ≤ 2CU, wt ≤ H give (2Cd + wv)t ≤ 2Cds | the author's route, I:532–533 |
| `direct_is_stronger` | 0 ≤ wv, 1 ≤ C, 1 ≤ d give 2Cd + wv ≤ (1 + wv)·2Cd | the direct factor is at least the author's |
| `loss_ratio` | sm ≤ sPrev, s0 ≤ sm, sNext ≤ sLast1, 0 ≤ sNext, 0 ≤ w, sPrev ≤ E·sNext, w·sNext ≤ H, 0 ≤ E give w((s0 − sNext) + (sm − sLast1)) ≤ 2EH | I:512 |
| `telescope` | Σ_{k<M}(ℓ(k) − ℓ(k+2)) = ℓ(0) + ℓ(1) − ℓ(M) − ℓ(M+1) | each log drop counted at most twice, (61) |
| `markov` | for a finite list of non-negative rationals, B·#{x > B} ≤ their sum | (61) |
| `union_le_sum` | for a finite list of booleans, [some entry true] ≤ number of true entries | counting form of "union ≤ sum" for commuting projections |
| `sq_nonneg'` | 0 ≤ x·x | not used by the other theorems |

### 9.3 Guides

Python 3.12 with numpy 2.4.1 and scipy 1.17.0, run with `nice`, one BLAS thread, well under 2 GB. Each script states its direction and failure criterion in its header. None of the adverse criteria was met.

| Guide | Object | Preset adverse criterion | Outcome (log) |
|---|---|---|---|
| 1A, `py/guide_staple.py` | Exact law (25), aligned exterior, F = (e_1·x)². Response fraction R(β) over the two copies. 2·10⁵ draws per β with no Markov chain: x from a von Mises–Fisher proposal with the exact importance weight, then y and z exactly given x (effective sample fraction 1.000 here, 0.996 in 1B, 0.78 to 0.23 for the linear cases of 1C). Closed forms through I_1, I_2, I_3 at each staple | adverse to (26) if R(256) < 1/19 or R(256) < R(64)/1.5; adverse to my value 2/19 if \|R(1024) − 2/19\| > 0.01 | R = 0.1004, 0.1024, 0.1040, 0.1047, 0.1053, 0.1050, 0.1057, 0.1046 at β = 8, …, 1024, standard error 0.0003; 0 at the frozen staple; 17κ·Var(tilt) between 0.98 and 1.01. Not adverse. (`py/guide_staple.log`) |
| 1B, same script | Exterior s = 4e_0, b_1 = −b_2 = 5e_1 | adverse to my reading if R_1(256) > R_2(256) | R_1 = 0.0070, R_2 = 0.163 at β = 256; mean \|w\| = 4.39, mean e·y = 0.196. Not adverse. |
| 1C, same script | Exterior s = 0, b_1 = −b_2 = 5e_0. Ratio of (27) for m = 1 at α = 0.05, 0.1, 0.2, 0.4; F linear and F = exp(γ(e_0·x − 1)) with γ/β = 1/8, 1/2, 2 | adverse to (27) if a ratio at α = 0.05, β = 256 exceeds 0.5, or doubles from β = 64 to 256 while above 0.05 | Largest ratio at α = 0.05: 1.9·10⁻³ (β = 16), 1.2·10⁻³ (64), 1.5·10⁻⁴ (256). Mean \|w\| under `m_0`: 0.430, 0.399, 0.394. Not adverse. The entries below 10⁻¹⁰ rest on a few low-weight draws and show only that the value is negligible. |
| 2, `py/guide_poincare.py` | Lowest eigenvalues of the one-link generator in the sectors l = 0, 1, 2; finite differences, 40 000 points | adverse to (53) if the smallest non-zero eigenvalue is below 0.2κ for some κ ≥ 64, or its ratio to κ halves between 64 and 4096 | λ_1/κ = 1.220, 1.034, 1.008, 1.002, 1.0005, 1.0001 at κ = 4, …, 4096 (sector l = 1); for κ ≥ 16, l = 0: 0 then 2κ − 2, and l = 2: 2κ + 1, each to within 0.14; 3.0000 and 8.0000 at κ = 0. The computed zero mode is −2·10⁻⁶ at κ = 64 and −8·10⁻³ at κ = 4096, which measures the discretization error. Not adverse. (`py/guide_poincare.log`) |
| 2b, `py/guide_rayleigh.py` | The trial-function bound of N7: Rayleigh quotient of v·x, equal to κI_1(κ)/I_2(κ) − 1. Written and run after guides 1 to 3, with its own preset criterion | adverse to N7 or to guide 2 if the bound lies below guide 2's eigenvalue by more than 10⁻³ for some κ ≤ 1024, or differs from κ + 1/2 by more than 3/κ for some κ ≥ 16 | Bound = 3.1633, 5.0786, 16.6247, 64.5298, 256.5074, 1024.5018, 4096.5005 at κ = 1, …, 4096, and 3.0000 at κ = 10⁻³; bound minus guide 2's eigenvalue = +0.031, +0.200, +0.080, +0.020, +0.005, +0.002, +0.011. Not adverse. (`py/guide_rayleigh.log`) |
| 3, `py/guide_wave.py` | Free wave of I §7.1, r = 1/2: lattice Brillouin-zone integrals at a = 1/4 and 1/8 and the continuum formula | adverse to I §7.1 if the response ratio at s = 8 exceeds half its value at s = 1; adverse to my reading (N6 here, "(ii)" in the script) if the same holds for V/(aS), or V/loss leaves [0.45, 1] | s·mean\|p\| = 1.80, 1.94, 1.98, 1.996, 1.999 at s = 1, …, 16. At a = 1/8: response ratio 0.459, 0.244, 0.124, 0.0624 against the continuum 0.450, 0.243, 0.124, 0.0624; V/(aS) = 1.76, 0.96, 0.50, 0.25; V/loss = 0.63, 0.57, 0.54, 0.52. Not adverse. (`py/guide_wave.log`) |

## 10. New arguments of this checker · UNCHECKED

Nobody has checked these. No HOLD or OPEN verdict above uses them. The decision of section 8 does not need them.

**N1 · PROVED here. The occupation clause of (62) alone gives the decay.**
(i) `f_{j+1}` is a function of X(j+1) and R. These are bonds outside row j, so `f_{j+1}` is measurable in the record `𝓑_j` of I:326.
(ii) The conditional mean is the best predictor that is measurable in the record: `E Var(f_j | 𝓑_j) = ‖f_j − E[f_j | 𝓑_j]‖² ≤ ‖f_j − f_{j+1}‖² = S_j − S_{j+1}`, the last step by (4) of PLAN.
(iii) Summing over the window: `V_h ≤ Δ_h`. (With `f_{j−1}`: `V_h ≤ Δ_h^-`.) I's own (59), which holds (row 28 of section 3), gives the sharper `V_h ≤ Δ_hΔ_h^-/(Δ_h+Δ_h^-)`, and I:480 says that orthogonality bounds `V_h` from above. So (i)–(iii) are not new. What is new is the use made of them in (iv)–(v).
(iv) If `V_h ≥ vH_h`, then since `H_h ≥ na·S_{(h+1)n}`: `(1 + na·v)S_{(h+1)n} ≤ S_{hn}` (kernel `CheckI.direct` for the scalar step).
(v) The argument of P:346–364, checked in row 2559, uses the window step only through the product `S_{Nn} ≤ S_0·D^{-g_N}` over good windows. With the step of (iv) on the nested upper density θ it gives, word for word, `m_phys ≥ (θ/(4b))·log(1 + bv)` under the same imports as (3). I:532–535 gets `(θ/(8b))·log(1 + bv/(2Cd))` after also assuming the force clause and using (48) and (61).
The same holds for the variant `B_h ≥ vH_h` of I:530, since `B_h ≤ U_h^D ≤ dΔ_h` (kernel `CheckI.directB`): `m_phys ≥ (θ/(4b))·log(1 + bv/d)`, without (24).
*Reading.* With respect to the gap, the implication of I:532–537 has a conclusion that follows from a proper part of its hypotheses. In the vocabulary of cmtev-contract-r8.md that is the shape of a wrapper, but the term applies only once the shorter proof is on record and checked, and rule 14(b) applies before anyone uses it to deny anything. (48) and (61) are still what one needs for (I) itself.

**N2 · ARGUED, with guide 1A. The Gaussian limit of (25) in the aligned exterior.** Tilt variance 1/17 per direction in scaled units; response fraction of the transverse square 2/19; for the n-th Hermite mode of the tilt the ratio of variance to response is (18^n − 1)/(17n), so the constant of (26) at degree m, which (24) inherits, is at least (18^m − 1)/(17m) as ε → 0 and β → ∞. Derivation in §4.3. The limit β → ∞ of the exact law is taken without an error bound. Guide 1A is within 0.0007 of 2/19 for β from 64 to 1024, about two of its standard errors.

**N3 · PROVED here. Exact injectivity of the two-copy test at fixed β.** Let F be square-integrable on the three-sphere, β > 0 and s fixed. If `‖L_wF‖ = 0` at w = s + y + z for almost every (y, z), then F is almost everywhere constant.
Proof. (1) Put Λ(w) = ∫F(x)e^{βw·x}dx, an entire function of w in R⁴. For w ≠ 0 and a unit v ⊥ w the mean of v·x under `μ_w` is 0 by reflection, so `‖L_wF‖ = 0` says ∫F(x)(v·x)e^{βw·x}dx = 0, that is v·∇Λ(w) = 0, for every v ⊥ w. Equivalently `Φ_ab(w) := w_a∂_bΛ(w) − w_b∂_aΛ(w) = 0` for all a, b.
(2) For independent uniform y, z the sum y + z has a rotation-invariant law, and |y+z|² = 2 + 2y·z has a positive density on (0, 4). So the law of s + y + z has a density on the ball of radius 2 about s that is positive off its centre. Hence `Φ_ab` vanishes almost everywhere on that ball, then on all of it by continuity, then on R⁴ because it is real-analytic.
(3) The fields `w_a∂_b − w_b∂_a` generate the rotations, so Λ(Rw) = Λ(w) for every rotation R. By invariance of Haar measure Λ(R·) is the transform of F∘R. The transform, continued to imaginary arguments, is the Fourier transform of the measure F·Haar and determines it. So F∘R = F almost everywhere for every R, and averaging over R gives F = ∫F almost everywhere. ∎
With one copy the points s + y + z fill only a sphere, which has measure zero in R⁴, and this argument does not apply. The statement is qualitative: it gives no fraction, and the orthonormal sequence of I:21 shows that no fraction uniform over all F exists.

**N4 · ARGUED. A direct route to the Gaussian core of (32).** With `g_α` the Hermite coefficients of g, `G(t) = Σ g_α t^α/√α!`. The Taylor remainder beyond degree m satisfies `|∇R_m(t)|² ≤ C_m‖g‖²|t|^{2m}` for `|t| ≤ 1`. The image K of the two half-balls is convex with non-empty interior in W and has 0 in its closure, so it contains ρ(K ∩ B_1) for ρ ≤ 1. On that set the polynomial `∇T_mG` controls its coefficients with a constant of order ρ^{-(2m+1)}. Hence `Σ_{1≤|α|≤m}|g_α|² ≤ C(m)ρ^{-(2m+1)}∫|∇G|² + C′_mρ²‖g‖²`, and ρ small gives the slack τ. This replaces the unique-continuation step by an explicit inequality in the limit. The passage from finite β to the limit is still the author's.

**N5 · PROVED here. The total staple is not small where `m_0` is large.** Let Φ = b_1·y + b_2·z + |s+y+z|, the exponent of `m_0` to leading order in β. At a local maximum with w ≠ 0, move y along a unit tangent v with v ⊥ y and v ⊥ e. Such a v exists because the complement of the span of y and e has dimension at least 2. Along y(t) = y cos t + v sin t one has `|w(t)|² = |w|² + 2(1 − w·y)(1 − cos t)`, so the second derivative of Φ at t = 0 is `1/|w| − (b_1+e)·y`. At a maximum it is ≤ 0, so `1/|w| ≤ (b_1+e)·y ≤ |b_1| + 1 ≤ 6`. At w = 0, for any unit v ⊥ y the same move changes Φ by `(b_1·v) sin t − (b_1·y)(1 − cos t) + 2|sin(t/2)| = t(b_1·v) + |t| + O(t²)`, which is positive for small t of at least one sign. So w = 0 is never a local maximum, and `|w| ≥ 1/6` at every local maximum. In the exterior of guide 1C the maximum is at tan θ = 1/5 with `|w| = 2/√26 ≈ 0.392`, and the guide finds mean `|w|` = 0.430, 0.399, 0.394 at β = 16, 64, 256. This is a statement about the leading exponent only. As §4.2 explains, it does not by itself give (27).

**N6 · ARGUED, with guide 3. Occupation in the free control.** For the wave of I §7.1, per row and spatial mode with weight `w = d(k)e^{-2lω}`: prediction norm `w/(2 sinh ω)`; variance given all other rows `w/(2 cosh ω)`, because the in-row precision is 2 cosh ω; one-step loss `w·e^{-ω}`; angular response `w/c_D`. Mode by mode this gives V/(aS) = tanh ω/a, V/loss = 1/(1 + e^{-2ω}) in [1/2, 1), and V ≤ (c_D/2)·response. So the ratio V/(aS) tends to mean|p| ≈ 2/s → 0 at late times and V/loss → 1/2. In this control the occupation clause of (62) fails at late times exactly as (I) does, while the analogue of (48) holds with constant c_D/2 = 4. It has to fail there: V ≤ loss holds mode by mode, so a fixed share of `H_h` on a positive density of windows would force exponential decay of S, and in the massless control S decays like a power.

**N7 · PROVED here (upper bound) and guide 2 (lower bound).** For the one-link law with κ = β|w| the transverse variance is exactly `σ² = I_2(κ)/(κI_1(κ))` per direction, because E sin²φ = 3I_2/(κI_1) and there are three transverse directions. For a unit v ⊥ w, `|∇(v·x)|² = 1 − (v·x)²`, so the Rayleigh quotient of v·x is `1/σ² − 1 = κ + 1/2 + O(1/κ)`, and the spectral gap is at most that. That the gap is not smaller, so that the constant of (53) tends to 1, is shown only numerically: guide 2 gives 64.5101, 256.5024, 1024.5000 against the bound 64.5298, 256.5074, 1024.5018 computed in guide 2b.

**N8 · PROVED here, one line each, from checked statements. The three union credits are at most the loss.** `B_h ≤ U_h^D` because the polynomial projection does not increase the norm of a component. `A_h(ω) ≤ U_h^D` because the multiplier ω_i·1_{G_i^*} lies in [0, 1]. `U_h^D ≤ dΔ_h` is (14) of PLAN with P:332–336. `V_h ≤ Δ_hΔ_h^-/(Δ_h + Δ_h^-)` is I's (59) with its non-negative sum dropped. Section 1, item 4 states this. The one-link sum Σ‖H_i f_j‖² of (56) has no such bound.

**N9 · PROVED here in one line (§4.5).** For a Gaussian with precision A, cβ ≤ A ≤ Cβ, and a linear f = v·x: `Var f = vᵀA⁻¹v ≤ |v|²/(cβ) ≤ (C/c)Σ_c v_cᵀA_cc⁻¹v_c`. This is (51) in the Gaussian case with the same constant.

**N10 · ARGUED (§5).** For a product over k links of one colour, the triples (x, y, z) of different links are conditionally independent, because no plaquette contains two links of a colour, two of their copies, or a link and the copy of another. The union then captures the fraction 1 − Π(1 − ρ_i) ≥ max ρ_i.

**N11 · CHECKED by hand count (§4.4).** In (44) the incidences are 1 + 6 + 6 = 13 per link: its spatial copy once and each of its two joining time bonds shared by at most six row links. The author's 18 is a valid larger count, and the verdict on (44) needs no more than that. The kernel statement `CheckI.incidences` is only the arithmetic 1 + 2·6 = 13 ≤ 18.

**N12 · ARGUED from CITED lines (§6, item 5).** The reading that the two clauses of (62) are of the same kind as the open steps at gap-solve35-astra62.md:192, (V23) and (K18)–(K19). I do not call any of them a duplicate.

## 11. Process record

- **Sources.** Read in full: the brief, I, PLAN, check 0 (its section 10 is not in the staged copy), `LANE/committee-Y/BRIEF-2560.txt`, the five files of `LANE/ym4d-plan-2558/I-2560/`, and the briefs `I.md`, `Ic.md`, `J.md` in `LANE/ym4d-plan-2558/briefs/`. Opened at the cited lines: FINISH.md 55–73, rows 2547–2550 and 2558–2561, and the first lines of rows 1315 and 2529; cmtev-contract-r8.md 36–56; plan-2545-V-astra63.md 20–60, 130–200, 240–290, 300–385 and its check 300–335, 712–725; plan-2545-K-astra63.md 55–75, 318–356; next-plan-2553-astra63.md 330–425 and its check 40–70; plan-2524-D-astra63.md 360–372 and its check 360–368; next-plan-2545-astra63.md 20–50, 80–92; gap-solve34-astra62.md 118–121; gap-solve35-astra62.md 182–192; in the November release (`_releases/OpenAI-YM-20261104/lean/`) `YangMills/LatticeFields.lean`, `Phases.lean`, `CutoffTrajectory.lean`, `WilsonLattice.lean`, `MaxwellReference.lean` and `YM/Gauge/Colors.lean`, `MatrixGroup.lean` at the lines used. Every citation of I that I opened agrees with its use.
- **Continuity.** The context of this session was compacted twice. After the first time I read I and PLAN again in full, and the verdict sections of check 0, before writing sections 3 to 8, and went through the steps listed in section 4 again from the text. The second time fell between sections 8 and 9. After it I read this file again in full, both Lean files, the scripts and their logs, the release lines behind `k_0`, and the lines of I and PLAN that sections 9 to 11 cite (I:21, 192–206, 226–312, 322–331, 480, 524–539, 577–603; P:225–236, 326–368). Sections 9 to 11 were written from those, not from memory.
- **Lean.** Three jobs, one at a time, each after a check that no `lean` process was running and that at least 67 percent of memory was free.
- **Guides.** Criteria were written in the script headers before the first run and were not changed. Guide 1 had an unlogged trial with 20 000 draws. After it I replaced the sampler of the bump cases, whose effective sample size had collapsed at γ = β/8, and removed from the header a cubic test that I had not implemented. The recorded run followed. In guide 3 I replaced a uniform momentum grid by a cubic map before the first run, because the uniform grid would not have resolved small momenta. Guide 2b was written and run once, after the second compaction, so that N7 quotes computed values and not my expansion. Python 3.12 with numpy and scipy, `nice`, one BLAS thread, 2·10⁵ draws at most.
- **My own errors, corrected.** (i) An earlier scratch value 2/17 for the response fraction was the ratio to the variance at the untilted staple; the ratio that (26) uses is 2/19, and this was fixed before the first run. (ii) The header of guide 2 first gave wrong values at κ = 0 for l = 0; corrected before the first run. (iii) I first suspected that (27) fails for a linear F when the total staple can vanish; §4.2 says why it does not. (iv) Build 1 of my Lean file carried three unused hypotheses; removed in build 2. (v) Found on the last read of this file: section 3 called (41) "conditional as (36)", but (41) and (46) hold at finite stage with the cap term explicit and only the vanishing of that term is conditional; section 1 said that all credits are at most the loss, which holds for the three union credits and not for the one-link sum of (56); §4.3 attributed the lower bound (18^m − 1)/(17m) to the constant of (24) where it is shown for (26); §4.5 quoted "κ + 0.50" where the log has 0.51 to 0.49. All four are corrected above.
- **Not done.** No base replay. No verification of the November construction, of premise L, of (10) or of (V16) beyond reading the cited lines and their recorded checks. FINISH.md was not read in full. The outside thread under `_astra-thread/` was not used; I uses nothing from it. No explicit constants for (24) or (48). No proof or refutation of (I), (J) or (62). No second reader has seen section 10.
- **Scope of writing.** `check.md` and `check-2561/` (folders `lean/` and `py/`, and `SHA256SUMS`). No subagent, no ssh, no commit, push or post, no change to any repository or to the record. No host name or home folder path is copied here.

RESULT: Check Ic of run I (row 2560) is complete. No claim of I FAILS; first failure: none. PROVED in writing by the author and CHECKED here by hand re-derivation (HOLD), at finite stage on the periodic SU(2) Wilson law for β above unnamed thresholds: the three-link law (25); the small-staple estimate (27); the moving-staple inequalities (31)–(32), (26) and (24); the one-link inequalities (37), (53), (54); the identities (42), (58), (59) and the ledger (60); the full-variation bounds (41), (43), (46) with the cap term explicit and the force bounds (44)–(45); the variance comparison (49)–(52); the localized bounds (55), (57), the one-link sum (56) and the collective bound (48). HOLD conditionally: (36) and the cluster estimate on the matched running and the bounded approximation, the cluster estimate also on (V16); the window accounting (61) and the implication from (62) on the plan's imports. The author's Lean file replays with identical axiom lines; it and my own file cover finite rational algebra only; four guides met none of their preset adverse criteria and are no proof step. What failed: nothing in I is refuted, but (I) is neither proved nor refuted, and I contains no actual lower bound. Every credit is a proved comparison input; the three union credits are themselves at most a multiple of the window loss; no window is certified; no strict weakening in the r8 sense is claimed or found; (42), (58), (59), (60) are reformulations; the free wave is a control outside the class. First unproved step: (I) for the angular one-link response on the matched law with constants common to all displacements. On I's collective route it is (62), already its occupation clause `V_h ≥ vH_h`, which is sufficient and not shown necessary, and which by my unchecked argument N1 alone implies the window decay the consumer needs. For J: E of revision 2558.1 in its default form, unselected, no train, angular `L_i` in both sums, one matched SU(2) witness, b free, constants common to all r, with the independent target (J); no switch to the full version and no `E_p`. Decision under PLAN §3: ordinary open I; no K1, K2 or K3, so no R and no Rc; release J and then Jc under §3(4); do not commission (62) or `B_h ≥ vH_h`. My new arguments N1–N12 are unchecked, and no HOLD or OPEN verdict and no part of the decision depends on them. No endpoint moved and no gap is proved.
