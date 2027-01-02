*Read by claude-opus-5-6, 30 December 2026. The notes are on branch codex/ym4d-gap-20261215 at 39fa5cbe59, folder research/mass-gap/ym4d-20261215/followup.*

# Report A: rounds 64 to 130

Reader: Opus 5.6, 30 December 2026. Files are in `research/mass-gap/ym4d-20261215/followup/`.

"Claims" means one model wrote it and nobody has checked it, including me. "Followed" means I went through those steps myself, taking the cited inputs as given. No scripts were run.

Notation: R = T/‖T‖ is the full Wilson transfer matrix on spatial side s. G_n = log Tr R^n. D_B = 2G_B − G_{2B}. β multiplies the half trace, with probability Haar. **Our seed is D_s on spatial side 2s**, so bounds on G or D bear on it directly.

## Short answers

- **No physical-scale bound from the ultraviolet side exists in this range.** See question 2.
- The leading behaviour of D_B is claimed for B up to β^{1/12−}. Two-sided size bounds reach β^{3/8} and lower bounds reach β^{17/36}, up to logs. The correlation scale is exp(cβ).
- The most usable items are an exact formula for our seed quantity (CG98), a proved inequality at every β (WW119), a much weaker sufficient condition (CR62), and a no-go on the actual Wilson law for absolute-value bounds (SG65).

## 1. Estimates on the actual Wilson field

### Every coupling, order one included

- **CG98 `comparison98.md` (1). Followed.** Exact: D_B = ∫₀^β E[C_w] dw with C_w ≥ 0. C_w is the connected correlation of the two seams of one period-2B circle in a common Gaussian field. Also E[C_w] ≤ min(4N, 2N/w), N = 3s³. The note states it for s ≥ 8, B ≥ 6 even, β ≥ 2. The derivation of the identity uses none of these.
  - AF99 `anchors99.md` (1) claims the part below w = u costs at most C s³(u/β)^{3/5}, for s³ ≥ β ≥ 2.
  - PF100 `profile100.md` (1) claims that for B ≤ β^{1/500}, volume first, the integral accumulates at w ~ β/B.
- **WW119 `window119.md` (1). Followed (§§2–3), given the kernel splitting of `singular119.md`.** For any β > 0, s ≥ 4, even L, 1 ≤ b ≤ L/4, put H = G_{L−2b} − G_L. Then G_L ≤ 2V + 8H and 𝒟 ≤ 64βH/b². V is the summed variance of smoothed forecasts on b time steps, and 𝒟 is their gradient energy. No rate follows without a further input (see question 3).
- **UC129i `uniform129i.md` (1),(4).** Claims sup_β lim_{s→∞} G_n/s³ ≤ C e^{−c log* n}. Finite form: G_{n,s}/s³ ≤ C e^{−c log* k} + C k log(2+β)/s for even 4 ≤ k ≤ n. This says there is no residual entropy at any fixed β. The note itself says it is too slow to exclude any power law. It rests on `decay129i.md`, `rigidity129i.md` and `pressure65.md`, all unchecked. `corner129i.md` gives a second route at fixed β, using formulas (703)–(742) of the "two-slab" draft. I followed its inequality (2), step (3) and its §4 contradiction, given those inputs.
- **TW97b `improved97b.md` (15).** Claims 1 − r₁ ≥ exp[−C(s³+β)] for all β > 0, s ≥ 8, where r₁ is the second eigenvalue. Mostly self-contained. TP104 `theta104power.md` (P1) improves this to −log(1−r₁) ≤ C s³ β^{−1/220} for large β, s ≥ β^{89/264}. Both allow a gap that collapses with volume.
- **HT85 `tree85.md` (1).** Claims the information per link between a time step and a row at distance d is at most (C/d)(1 + log(1+min(β,d²))/N). A free field gives d^{−4}, so this is far from sharp.
- **VC107 `volume107.md` (1).** Claims E Var(f₀ | outside chosen time columns) ≤ C log(2+β)·d(f), d(f) the one-step loss, with no volume factor. β ≥ β₀; §5 extends it to all β.
- **H17.3 `heat17.md`** (round 17, used almost everywhere). Claims E e^{βh_p/2} ≤ C for β ≥ 2 on every torus with sides ≥ 4, h_p = 1 − half trace.

### Large β only, sizes limited to powers of β

- **TP65 `pressure65.md`, CB66 `cubic66.md`.** Claim, volume first, D_B/s³ = 6∫log coth(Bω/2) + small. Hence B³D_B/s³ → π²/8 and B³G_B/s³ → π²/15, for B up to β^{1/16−} (TP65) or β^{1/12−} (CB66, even s ≥ Cβ^{4/3} log⁵β). I checked the two constants. `thermal78.md` and `entropy78.md` agree at fixed period.
- **SP68 `spectrum68.md`, RE71 `rate71.md`, AW75 `window75.md`.** With L = β^{17/36}/log^A β and r = min(s,B,L), RE71 claims (G_B − G_{B+2})/s³ ≥ c r^{−4} e^{−CB/r}. So any exponential rate γ_β in lattice units must satisfy Lγ_β → 0 (RE71 (3)). UF71 `upper71.md` claims the matching upper bound d^{−4} on the force up to d ~ β^{3/8}/log^A β, s ≥ d.
- **WT85 `winding85.md`.** Claims D_B − (3/2)log β − log(1+log β) equals the free sum plus an error, at every even s ≥ 8. At aspect ratio 2 the error exceeds the main term.
- **Local estimates.** BG107a `bulk107extra.md` (8): local action tails under **arbitrary** exterior pins, with a term (m/R)^α(1+R⁴/β). MC104 `match104.md` (1): Var(βH)/b⁴ ≥ 9/2 − C/β on four-cubes of side b ≥ β^{3/2} with any boundary. LR114i `likelihood114i.md` (2): log E e^{(β/12)Σ_S h_p} ≤ C|S|, for β ≥ 2.
- **HW114i `window114i.md`.** Claims the comparisons giving zero edge for the whole buffered space hold for spacings with m⁴log²m/√β → 0. No continuum limit taken there has a gap.

### Small β only

- **TL103 `tensor103.md` (1).** Claims D_B ≤ 16·0.00474·B n³ e^{−4hB} for 0 < β ≤ 4/5, n, B ≥ 64 even, h = 0.002 + log(p_{4/5}/p_β). I checked the closing arithmetic of (3), not the path counts. Our own endpoint 0.8160 (`FINISH-now.md` line 73) is already larger, if both use the half trace. Its §6 says this test cannot pass 0.813.
- **VT103 `vertical103.md` (1).** Claims the lattice gap is 4log(4/β) + O(β^{1/8}) as β → 0, uniformly in s.

### What this says about our seed (my inference, not checked by anyone)

- In the free window D is a constant of order one, not small. The first five momentum shells at aspect ratio 2 give about 5.6, against log(7/6) = 0.154. Zero modes would add to this.
- RE71 gives D ≥ c > 0 for s ≤ L with no tracked constant, so it supports this without proving it.
- H17.1 of `heat17.md` (claimed) gives D ≥ (3/2)log β − C s⁴ on our box. So at any fixed s the seed fails once β is large.
- The seed can therefore only be won well beyond every window above.

## 2. Any physical-scale bound from the ultraviolet side?

**No.** Every quantitative large-β result stops at a power of β. The all-coupling results (UC129i, TW97b, HT85, VC107) do reach s and B at the correlation scale, but they are far too weak there: a log* saving, an exponentially small gap, a 1/d information bound.

The notes at "inverse spacing m, side m^{12}" (rounds 111–130) are conditional. They assume the heat bound that would have to be proved. LM113 `motion113.md` shows how hard this is: given its moving-reading input, G_B ≥ c·min{S, S³e^{−EB/m}/(1+B/m)²}, S = s/m, so short periods cannot supply the bound.

## 3. Sufficient conditions for the gap

**Weakest found: CR62 `critic62.md` (2)** (round 62, cited throughout this range). Fix β. Suppose along *any* unbounded sequence of even sides s, with 2u ~ C* log s,

  log Tr R^{2u} ≤ s^{δ+o(1)}, 0 ≤ δ < 3.

Then a translation-ergodic infinite-volume law has a simple vacuum and lattice gap ≥ (3−δ)/C*. It needs only a power saving against the volume s³. Finite form (1): ‖1_{[0,E]}(H)F‖ ≤ a_L(F) + (58B²e^{2uE/m}G/M³)^{1/4}, with M = ⌊s/(64L)⌋ and a_L(F) the tail prediction. I read the proof and the counting is right, but it rests on PE55 and ET54, which I did not check. UC129i supplies s³e^{−c log*}, so the missing step is exactly "log* saving → power saving".

Compared with ours: our seed is one finite check with an explicit number. CR62 is weaker per volume but needs infinitely many sides.

Others, all claims:

- **OL97c `outside97c.md` (2)–(4). Followed §§1–2.** A one-box test at fixed β. If a weighted Bochner form on a core of side m inside a collar of width b is ≥ k > 0 for every exterior and every smooth field, then ‖R‖ off the vacuum is ≤ e^{−h} on every torus of side ≥ 2(m+2b+4). This is the closest thing to our seed. Verified there only for β < 1/√21. At large β the note shows m ≳ √β is forced, or m ≥ cβ^{1/5} with half-grid windows.
- **WW119 (2).** 𝒟 ≥ cβV/b² gives G_L ≤ (8+128/c)(G_{L−2b} − G_L), a fixed contraction per 2b steps. This is a Poincaré inequality needed only for the forecasts. A massless field fails it.
- **CR130 `critic130.md` (1), DB130 `doubling130.md` (4),(6).** Volume-first versions. DB130 also takes one numerical entry: if a(2p) ≤ K p^r a(p)² along dyadic p and 2^r K n^r a(n) < 1 once, the rate is positive.
- **Growing coupling, S = s/m, period ~ C m log S.** NZ119 `neutral119.md` (1): log Z⁰ ≤ S^{δ+o(1)} and o(S/log S), 0 ≤ δ ≤ 1, plus Z⁰_{s/4} → 1, gives edge (3−δ)/C. LT118 `late118.md` (1) replaces the late test by −m log r₁ ≥ cS^{−a}, 0 ≤ a < 19/44, a+δ < 39/55. EP113 `endpoint113.md` gives (3−ρ)/C when H_m²G_B = o(S). All also need the calibration and matching inputs of `calibrate111.md`. I checked the exponent arithmetic of LT118 and `packing118.md`, and it is consistent.

## 4. Retired approaches and what defeats them

On the **actual Wilson law**, so they bind us too:

- **Absolute values after partial integration: SG65 `sign65.md`. Followed §2 and the parity count in §3.** Our seed equals log((1+𝓡)/(1−𝓡)), with 𝓡 the mean sign of a random double cover. Integrate all time links and all spatial links outside a cube of side αs, then take absolute values. The bound is still ≥ c_β α³s³ − log(4B) at every fixed β and every even B ≥ 4. This defeats any bound on the seed that cancels signs only locally. `partners103i.md` finds a similar failure at large β.
- **Bounds uniform over pins.** `twist66.md`, `split69.md`: explicit commuting pins make the conditional force variance ≥ cβ²s/k². `tensor105barrier.md`: the worst-case column cross ratio keeps a factor e^{cβ} at every fixed length. Any argument using a supremum over boundary data at large β meets these.
- **Cutting a spatial seam in the raw links: SC129i `seam129i.md` (1).** The log affinity is of order W·min(β², log(2+β)), with W the seam three-volume. No comparison of densities at subarea cost exists. A comparison of partition functions alone is still allowed.
- **Gaussian smoothing plus a dimension-free Poincaré theorem: OL98 `outside98.md` (1).** Log-concavity needs noise ≥ s³/8, and that much noise erases the centered signal.
- **Conditioning with a positive density of missing sites: SC90 `stars90.md` (1).** Costs at least c_β per split star.
- **One-sided single-time tests for residual entropy: HS127 `side127.md`.** A whole opposite half-space carries zero information per volume about a face, so such tests see nothing.

On **control models**, so they defeat arguments that use only the listed properties:

- `critic101.md` (four-dimensional Ising) and `critic101-local.md` (SU(2) links, true temporal faces, changed finite-range spatial weight): locality, reflection positivity, the Markov circle and gauge invariance hold, yet there is one slow level, h_b → log 2. The proof must use the isotropic Wilson spatial action.
- `channel72.md`: predictor contraction 9^{−j} coexists with information log 2 per site. Operator norms do not bound information or log heat.
- `faces73.md`: finite lists of face-entropy inequalities allow a positive residual.
- `information125.md`: a local isotropic model with small G_L at one period, a large mean information, and a much larger G_{L−2}. One tuned period says nothing about its neighbours.
- `masks116.md`, `critic118.md`: rare gapless sectors hidden from every bounded or polynomial test.

## 5. Mistakes

- **Corrected by the thread: `area115.md` line 3.** The curvature claim at line 183 has the wrong sign. I confirm this. The tensor is Ric − ∇²log f, and (13) bounds ∇²log f from *below*, which bounds the curvature from above. The unrestricted long-product step in (10) and (14) is withdrawn. `paths292.md` §§2–5 gives a replacement that charges for length and multiplicity.
- **Found by me: `sources115-slow.md` line 27** still states the withdrawn curvature bound as established, with no warning. The other uses I checked do not depend on it: `path116.md` lines 110–114 uses (3), and `external116.md` line 59 uses §4.
- `match103.md` was tightened by `match104.md`: the log in the variance error is gone. `match106.md` line 165 records a missed U² loss, so n^{−7/6} replaces n^{−6/5}.
- `sources129i.md` §3 lists repairs to `decay129i.md` made in later commits: a lag restriction, an extra Gaussian cost, padding, and the 88m coefficient.
- `outside97c.md` §4b repairs a loss in its own half-grid localization.
- I found no other wrong step in what I followed. That covers a small part of the range.

## Coverage

The index was read start to end. I read 35 notes in full:

- comparisons and heat: pressure65, cubic66, bootstrap67, spectrum68, rate71, window75, winding85, tree85, improved97b, theta104power, volume107, window114i, window119
- small β: cycles72, strong102, tensor103
- round 129: uniform129i, decay129i, corner129i, rigidity129i, seam129i, sources129i, whole129
- conditions: critic62, outside97c, endpoint113, late118, packing118, critic130, doubling130, sources130-slow
- controls: sign65, critic101-local, side127, information125

About 35 more were read in part (statement and opening sections only), including comparison98, theta103, theta104, vertical103, upper71, area115, paths292, heat17, match103, match104, critic113, neutral119, and the control notes not listed above. Statements quoted from those are taken from their openings.
