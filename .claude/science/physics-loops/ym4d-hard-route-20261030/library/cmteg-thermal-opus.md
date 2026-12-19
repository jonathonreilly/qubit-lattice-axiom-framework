# FINISH row 2239 — finite Wilson seed to full-field bound, mesh limit first (Opus lane)

Status: complete (sections written in order).

Author: Claude Opus 5.5 (laptop subagent), 2026-12-05. Checked by no one else.

## 0. Sources read (pins)

| Source | Pin / path | Read |
|---|---|---|
| OpenAI October submission | `yang-mills-group/OpenAI-YM-20261028` @ `3456e5e75cf8d4cd558955a5c7638fba2d68f464` (held copy `scratchpad/hold-2202/src/oai`, `git log -1` = that commit, clean) | `PublicWilson.lean` (all, 92 lines), `ChallengeSpec.lean` (all, 190 lines), `Construction.lean` (all), `YM/Source/Construction.lean` L60-100, `YM/Space/Index.lean` L15-45 |
| YM working group | `yang-mills-group/YM` @ `319ecd5274241200b27bb5b143a59133fd670ea6`, `submissions/openai-20261028/checks/` | `AcceptanceSpec.lean` (all, 178), `TwoPointPhysicalObservable.lean` (all, 172) |
| Team record | `~/ym4d-lead/clone/.claude/science/physics-loops/ym4d-hard-route-20261030` | `library/cmte-commonlimit-opus.md` (all; §§3-5 as asked), `library/cmte-stressword-opus.md` (all; §§4-6 as asked), `lean/gapchain/GapChain/Stage3b.lean` (all, 718 lines), `Stage3.lean` L4440-4460, L4575-4600, L4925-4960, L5700-5720 (definitions used by Stage 3b), `library/gap-k2-tool-design-fable.md` L95-125 (seed, Fact PUR), grep hits for 457/625 |

Labels. PROVED = complete written proof here. CHECKED = checked by a named party. CITED = file and
line. ARGUED = reasoned step with a named gap. GUESSED = estimate or recollection. Floating-point runs
are guides only (section 9). Not done: no Lean replay of either Lean project; no reading of OpenAI's
RG history beyond what row 2202 cites; the record's consumer (propagation of the seed) is cited, not
re-derived.

## 1. Setting, as the cited files define it

All CITED from `PublicWilson.lean` (PW) and `ChallengeSpec.lean` (CS) at `3456e5e7`, and the group's
checks at `319ecd5`.

- Torus: `period p * denominator N` sites per side, cubic (PW L45-46). Physical side `P = period p`,
  mesh `a_N = 1/denominator N` (PW L50). Coupling `beta N p` (PW L40), Wilson law (PW L29-33).
- Insertions `insertion N p v x`: continuous, gauge invariant, on a fixed stencil (CS L15-22);
  translation, signed-permutation (time flip included: `Signed` has a `flip : Axis → Bool`,
  `YM/Space/Index.lean` L23-26) and reality covariance (`YM/Source/Construction.lean` L71-89).
  Their coefficients may diverge with N and depend on p (row 2202 §3.3, citing OctoberChain L60-95).
- Smearing `a_N^{4n} Σ_x t(place x) · finiteMoment` (PW L79-81), joint C_c^∞ tests on the separated
  configuration space (PW L59-73), support inside the period box (`suitable`, PW L75-77).
- `Converges order unselected` (PW L85-90): for every word and test, the **full** mesh limit at each
  suitable period, then the limit along `order`. The limit is `correlation none` (CS L178), the
  phase mixture: `∫ correlation (some i) dμ = correlation none` on separated points (CS L133-134),
  μ a probability with full support (CS L124-125), continuity in the character at each point
  (CS L131-132). The reconstruction uses `selected` (CS L137-143).
- Group transfer lemma: positivity of the selected centred-trace reflected value gives positivity
  of the mixture value (TwoPointPhysicalObservable.lean L81-98), from phase-wise nonnegativity
  (L44-56), continuity and averaging (L58-79), full support. CHECKED by the group's Lean build.

Words. A positive-time word with padding δ>0 is `W = Π_{i=1}^k (O(v_i, f_i) − c_i)`, each `f_i`
C_c^∞ with support in times `[δ, δ+s]`, supports pairwise disjoint, `c_i` fixed constants. A
positive-time polynomial is a finite linear combination of such words with a common window. The
mixed scalar–stress word of the brief is `(O(v_D,f) − c_1)(O(v_Θ,h) − c_2)` with `v_D ↦ T_00−T_11`
(Lean indices) and `v_Θ ↦ Θ_c`; both tokens exist (`represents`, CS L123; row 2202 §3.3). Nothing
below uses the field type, the stencil size or the size of the coefficients.

## 2. The seed, and the geometry actually needed

**Seed (as posed).** At `β_{N,p}`, on the auxiliary spatial cube of side `ℓ` (lattice side
`n_ℓ = ℓ/a_N`, `1024 | n_ℓ`), with `u = n_ℓ/512`, `Z_+(v) = Tr(P_0 T^v)` (centre-neutral), the purity
`P = Z_+(2u)/Z_+(u)^2 ≥ 457/625`, for all `N` in an infinite set `𝒩_p`, for each `p` in a cofinal set
`P*` of periods in the range of `order`.

**Fact PUR (on file, row 1468 §3.1, check 1465; reproved).** PROVED. Let `s = Σ_{k≥1} r_k^u`,
`s_2 = Σ r_k^{2u}`, `r_k ∈ [0,1]`. Then `s_2 ≤ min(s, s^2)` and `625(1+s^2) − 457(1+s)^2 = 2(21s−4)(4s−21)`.
If `s ≤ 1`: `625(1+s^2) ≥ 625(1+s_2) ≥ 457(1+s)^2`, so `(21s−4)(4s−21) ≥ 0`; since `4s−21<0`, `s ≤ 4/21`.
If `s > 1`: `625(1+s) ≥ 625(1+s_2) ≥ 457(1+s)^2` gives `1+s ≤ 625/457 < 2`, a contradiction. ∎
The integer identities are kernel-checked (section 9). With the power inequality `s(mv) ≤ s(v)^m`
(row 2202 Lemma S), `s_ℓ(2um) ≤ (4/21)^m` on the ℓ-slice.

**What the argument below consumes is not this.** It needs spectral bounds on the **target** slice
(spatial torus of side `P`, lattice side `P/a_N`) at the same `β_{N,p}`:

- (S1) neutral gap: `r_1(N,p) := ‖T̃|_{P_0 H ⊖ Ω}‖ ≤ e^{−m a_N}` for `N ∈ 𝒩_p`, with one physical
  rate `m > 0` for all `p ∈ P*`;
- (S2) all-sector thermal excess at the full period: `θ_{N,p} := 1 − 1/Z̃_{N,p}`,
  `Z̃ = Tr(T̃^{P/a_N})` over **all** electric-flux sectors, `T̃ = T/λ_0`, satisfies
  `limsup_{N∈𝒩_p} θ_{N,p} ≤ θ(p)` with `θ(p) → 0` along `P*`.

Why the ℓ-seed alone does not give them. A seed posed directly on the side-`P` cube at time `P/512`
gives only `r_1^{P/(512a)} ≤ 4/21`, a physical gap `(512/P) log(21/4) → 0`, and
`s_0(P/a) ≤ (4/21)^{512}`, which is tiny but does not tend to 0 (PROVED, from Fact PUR and the power
inequality). A `p`-independent rate needs the record's consumer: propagation at fixed coupling from
side ℓ to side `B = 2^{j+1}ℓ` (excess `≤ (111/125)^{2^j}(5/111)` at time `B/4`, CITED from
`library/gap-wmix-obstruct-astra62.md` L105, itself citing rows 1161/1355, 1368/1370, 1527(ii); rate
`(2/ℓ) log(2^18/5041)` for the release limit, CITED `library/gap-k2-tool-design-fable.md` L120-121).
Its port to OpenAI's finite cubic torus of period `P` at `β_{N,p}` is not done (row 2202 §5 table:
ARGUED). That port would give (S1) and the **neutral** part of (S2): with `ε_j` the propagated excess,
`s_0(B/a) ≤ ε_j^4` and `r_1^{B/(4a)} ≤ ε_j`, so the physical gap is at least
`(4/B) log(1/ε_j) ≥ (2/ℓ) log(125/111)` (ARGUED from the cited statement; divisibilities:
`1024 | ℓ/a_N`, `P ∈ ℓ·2^ℕ` times the record's shape factor). The **electric-flux** part of (S2) is not
given by any neutral seed (section 5, Example B).

## 3. The cyclic trace with both intervals present

### 3.1 Transfer representation (premise TM, ARGUED, standard)

On the cubic torus of period `P` (lattice period `n = P/a`) at `β_{N,p}`: `H` = gauge-invariant
functions of the spatial links of one slice (all electric-flux sectors `e ∈ Z_2^3`), `T` the Wilson
transfer operator, positive, self-adjoint, `T^k` trace class for `k ≥ 1` (CITED as used in the chain:
`rectSector_positive`, Stage3b L201). The flux projections `P_e` commute with `T` and with every
operator of a local gauge-invariant word (a contractible loop does not see a centre twist). The
neutral top eigenvalue is the global top (`le_top`, Stage3.lean L5618, CITED); normalize it to 1,
unit eigenvector `Ω ∈ P_0 H`. A positive-time polynomial `W` in a slab of `w` time slices has a bounded
operator `X` commuting with all `P_e`, such that, with site reflection `Θ` through time 0 (exact on
OpenAI's lattice by the signed-permutation covariance) and lattice translation `τ_g`:

    ⟨Θ(W) τ_g(W)⟩_{n}                     = Tr(X* T^g X T^{g'}) / Z,          g' = n − 2w − g,
    ⟨W⟩_{n}                              = Tr(X T^{n−w}) / Z,                Z = Tr T^n,
    ⟨Θ(W)τ_g(W) · τ_D(Θ(W)τ_g(W))⟩_{n}     = Tr(X* T^g X T^h X* T^g X T^{h'}) / Z,  h' = n − 4w − 2g − h.

Here `g` counts the slices strictly between the two windows. This is the Lüscher/Osterwalder–Seiler
transfer formalism. For the release's plaquette words the chain has it in Lean (`slabProduct`,
`PairTrace`, Stage3b L157-160, L224-233). For OpenAI's insertions (temporal links in the stencil)
it is standard in temporal gauge, not checked here. Reflection positivity of the Wilson measure
for site reflections is also taken from the literature (ARGUED).

### 3.2 The four contributions

Let `(e_j)` be an eigenbasis of `T`, `T e_j = r_j e_j`, `e_0 = Ω`, `r_0 = 1`. Put `x = ⟨Ω, XΩ⟩`,
`q_j(g) = ⟨e_j, X* T^g X e_j⟩ ≥ 0`, `Φ(g) = Tr(X* T^g X T^{g'})`. Summing over the wrap index `j`
and then the forward index `k`:

    Φ(g) = |x|^2                                     diagonal          (j = k = Ω)
         + Σ_{k≠Ω} r_k^g |⟨e_k, XΩ⟩|^2   =: A(g)        vacuum–excited    (j = Ω: wrap interval in the vacuum)
         + Σ_{j≠Ω} r_j^{g'} |⟨Ω, X e_j⟩|^2 =: B(g')       wrap              (k = Ω: forward interval in the vacuum)
         + Σ_{j,k≠Ω} r_k^g r_j^{g'} |⟨e_k, X e_j⟩|^2 =: E   excited–excited.

All four are nonnegative. `A` is the connected vacuum correlation through the forward interval. `B`
is the same through the wrap interval, for the time-reversed word. `E` is the thermal part. The
mean is `Z⟨W⟩ = x + y`, `y = Σ_{j≠Ω} r_j^{n−w} ⟨e_j, X e_j⟩`. Write `τ = Z − 1 = Σ_{j≠Ω} r_j^n` (all
sectors) and `θ = τ/Z`.

### 3.3 Theorem CT (PROVED)

Let `T` be positive, self-adjoint, compact on a Hilbert space with `T^k` trace class (`k ≥ 1`),
`TΩ = Ω`, `‖T‖ = 1`; let `Π` be a projection commuting with `T` with `Ω ∈ ran Π`, and
`r_1 = ‖T(Π − |Ω⟩⟨Ω|)‖`; let `X` be bounded and commute with `Π`. Let `n, w, g, g_0, h` be integers
with `0 ≤ g_0 ≤ g`, `h ≥ 0`, `h' := n − 4w − 2g − h ≥ 0`, `n ≥ 1`. Put `F(g) = Φ(g)/Z`,
`M = Tr(X T^{n−w})/Z`, `F_4 = Tr(X* T^g X T^h X* T^g X T^{h'})/Z`, `θ = 1 − 1/Z`. Then

    F(g) − |M|^2  ≤  r_1^{g−g_0} F(g_0)  +  θ^{1/2} F_4^{1/2}  +  θ F(g_0)  +  2 θ^{3/4} F(g_0)^{1/2} F_4^{1/4}.

*Proof.* Step 1 (eigenvector inequality). For each `j` and `k ≥ 0`, `e_j` is a unit eigenvector of
the self-adjoint `T^{k/2}`, so for any bounded `Y`,
`‖T^{k/2} Y e_j‖ ≥ |⟨e_j, T^{k/2} Y e_j⟩| = r_j^{k/2} |⟨e_j, Y e_j⟩|`. With `Y = X`, `k = g`:
`r_j^g |X_jj|^2 ≤ q_j(g)`. With `Q = X* T^g X ≥ 0`, `Y = Q`, `k = h`: `r_j^h q_j^2 ≤ ⟨e_j, Q T^h Q e_j⟩`.

Step 2 (decomposition). `Φ(g) = Σ_j r_j^{g'} q_j(g)`. The term `j = Ω` is
`⟨XΩ, T^g XΩ⟩ = |x|^2 + A(g)`. Put `R = Σ_{j≠Ω} r_j^{g'} q_j(g) = B(g') + E`. So
`Φ = |x|^2 + A + R`, and with `Z = 1 + τ`,

    F − |M|^2 = A/Z + R/Z + |x|^2 τ/Z^2 − (2 Re(x̄ y) + |y|^2)/Z^2  ≤  A/Z + R/Z + θ |x|^2/Z + 2|x||y|/Z^2.

Step 3 (vacuum–excited). `XΩ ∈ ran Π` and `T ≤ r_1` on `ran Π ⊖ Ω`, so
`A(g) ≤ r_1^{g−g_0} A(g_0)`. Also `A(g_0) ≤ Φ(g_0)` (one nonnegative piece). So `A(g)/Z ≤ r_1^{g−g_0} F(g_0)`.
Likewise `|x|^2 ≤ ⟨XΩ, T^{g_0} XΩ⟩ ≤ Φ(g_0)`, so `|x|^2/Z ≤ F(g_0)`.

Step 4 (thermal remainder, the 4-copy bound). `2g' − n = n − 4w − 2g = h + h'`. By Cauchy–Schwarz
and Step 1,

    R = Σ_{j≠Ω} r_j^{n/2} · r_j^{g'−n/2} q_j ≤ τ^{1/2} (Σ_{j≠Ω} r_j^{h+h'} q_j^2)^{1/2}
      ≤ τ^{1/2} (Σ_j r_j^{h'} ⟨e_j, Q T^h Q e_j⟩)^{1/2} = τ^{1/2} Tr(T^{h'} Q T^h Q)^{1/2} = τ^{1/2} (Z F_4)^{1/2}.

(Terms with `r_j = 0` vanish on both sides.) Hence `R/Z ≤ θ^{1/2} F_4^{1/2}`.

Step 5 (mean). By Step 1, `|X_jj| ≤ r_j^{−g/2} q_j^{1/2}`, and `n − w − g/2 = n/2 + g'/2`, so
`|y| ≤ Σ_{j≠Ω} r_j^{n/2} (r_j^{g'} q_j)^{1/2} ≤ τ^{1/2} R^{1/2}`. With Step 3,
`2|x||y|/Z^2 ≤ 2 (Z F(g_0))^{1/2} (τ R)^{1/2}/Z^2 = 2 F(g_0)^{1/2} θ^{1/2} (R/Z)^{1/2} Z^{−1/2}
≤ 2 θ^{3/4} F(g_0)^{1/2} F_4^{1/4}`.

Collect Steps 2-5. ∎

Remarks. (i) No operator norm of `X`, no word cost and no coefficient size enters. (ii) Only the
neutral gap enters (Step 3); the flux sectors enter only through `θ`. (iii) The constraint
`h' ≥ 0` is `g + 2w ≤ n/2 − h/2`: the 4-copy configuration must fit on the **same cubic** torus. No
other period is used. This replaces row 2202's (I-2), a reflected norm on a torus of short time
extent (a non-cubic geometry that neither project has), by a cubic separated correlator.
(iv) Centring: `F − |M|^2` is unchanged if `W` is replaced by `W − c` (`X ↦ X − c T^w`), so the
theorem holds with `F(g_0), F_4` of `W − c` for any constant `c`.

### 3.4 Physical units, the allowable wrap error, and the range of t

Take `W` with support in times `[δ, δ+s]`, `t ∈ a_N ℤ`, `g_0 = ` the slice gap of `(Θ W, W)` (physical
gap `2δ`), `g = g_0 + t/a_N`, and the second pair at a fixed physical offset `h_0 ≥ 2δ`. Then
`r_1^{g−g_0} ≤ e^{−mt}` by (S1), and Theorem CT reads

    C_{N,P}(t) := ⟨Θ(W) τ_t W⟩_{N,P} − |⟨W⟩_{N,P}|^2  ≤  e^{−mt} R_{N,P}  +  𝒲_{N,P}(t),
    R_{N,P}   = ⟨Θ(W−c) (W−c)⟩_{N,P}                                         (padded reflected norm),
    𝒲_{N,P}(t) = θ^{1/2} F_4^{1/2} + θ R + 2 θ^{3/4} R^{1/2} F_4^{1/4},
    F_4       = ⟨V_t · τ_D V_t⟩_{N,P},  V_t = Θ(W−c) τ_t(W−c),  D = 2s + 2δ + t + h_0,

valid for `0 ≤ t ≤ P/2 − 2s − 2δ − h_0/2` (the fit condition; it is the brief's `0 < t < P/2` up
to the fixed window and padding). `R_{N,P}` and `F_4` are smeared correlators of fixed separated
tests (all copies disjoint, by the padding), independent of `P` once `P` is large enough for
suitability. So:

- `lim_N R_{N,p}` and `lim_N F_4` exist for every suitable `p` and converge along `order`
  (`Converges`, PW L85-90). No factor diverging as `a_N → 0` appears; the only `N`-dependence besides
  these convergent correlators is `θ_{N,p} ≤ 1`.
- The wrap error is `𝒲 ≤ θ^{1/2}(F_4^{1/2} + R + 2R^{1/2}F_4^{1/4})` (using `θ ≤ 1`). In the order
  N first, then `p → ∞` along `P*`: `limsup_N 𝒲_{N,p}(t) ≤ θ(p)^{1/2}(…)_p → 0`, because the bracket
  converges to a finite limit and `θ(p) → 0` by (S2). This is the allowable wrap error: `O(θ(P)^{1/2})`
  in the mesh-first order, uniformly for `t` in compact subsets of `[0, ∞)`.
- The pure vacuum-wrap piece `B` alone is exponentially small. `B(g')` is a piece of `Φ(g)` read the
  other way round, so the argument of Step 3 gives `B/Z ≤ e^{−m(P − 2s − 4δ − t)} R^{rev}_{N,P}`, with
  `R^{rev}` the padded reflected norm of the time-reversed word. For `0 < t < P/2` this is at most
  `e^{−m(P/2 − 2s − 4δ)} R^{rev}`, which tends to 0 in the same order. It is already contained in the
  `θ`-term above; the separate bound shows that the wrap channel through the vacuum costs only the
  neutral gap, while the excited–excited channel and the centring cost `θ`.

## 4. The finite-window premises of Stage 3b, and why they cannot be used with the mesh first

What `separated_periodic_covariance` (Stage3b L567-598) actually uses, CITED line by line:

| Premise | Line | Role |
|---|---|---|
| word families `F, H` with costs `F.cost x ≤ K`, `H.cost y ≤ M` (sup-norm budgets, `cost = Σ_j ‖x_j‖ Π ‖mark‖`) | L37-38, L574 | every bound is a multiple of `K`, `M` |
| `‖F.value‖ ≤ F.cost` | `norm_value_le` L120-138 | pointwise (sup) bound of the word |
| neutral gap `r ≤ (spectrum hβ Γ).gap` | L575 | vacuum covariance `K M · 2e^{−rg}` (`separated_vacuum` L180-220) |
| cube size `4(u+g+w+1)+6 ≤ side` | L576 | room for the time-average copies |
| `thermal(side/2) ≤ 1` (neutral, `neutralTail_le` Stage3 L5717) | L576 | |
| time averaging over `side/(2(w+1))` copies, with the periodic/neutral comparison `(∫F dμ_per)^2 ≤ 8 μ_neu(F^2)` | `polynomial_periodic` L269-384; Stage3 L4585-4602 | handles the flux sectors; the diagonal copies use `|G| ≤ K` (L307-309) |

The output is `K M 2e^{−rg} + covarianceError(K,M,u,w,g,r) · √(1/side + thermal(side/2))`, with
`meanError(K,w,r) = √(8·18K^2 (1 + 4(w+1) Σ_z e^{−r|z|})) + 2K` (L263-265, L553-554).

On OpenAI's torus put `side = P/a`, `r = m a`, `w ≈ s/a`. Then `Σ_z e^{−r|z|} ≈ 2/(m a)`, so
`meanError ≈ K √(s/m)/a`, and the error term is about `K M (s/m)^{1/2} a^{−1} (a/P + θ_0)^{1/2}`.
The sup budget of a smeared OpenAI insertion is at least `c a^{−4} |coefficient_N| ‖f‖_1` (attained
where all stencil plaquettes are aligned; ARGUED), so `K M ≳ a^{−8}`. At fixed `P` the error term
diverges as `a_N → 0` (ARGUED in size; PROVED that it is not bounded by any `N`-independent quantity
once `K M a^{−1/2} → ∞`). It is a factor diverging at fixed `P`, and the large-`P` decay of
`(a/P)^{1/2}` cannot absorb it, because `N → ∞` is taken first.

The source of the divergence is the diagonal of the time average: the variance of
`(1/N_c) Σ_i (G_i − c)` contains `(1/N_c) ⟨(G−c)^2⟩`, a **coincident** second moment. For a
dimension-four field this moment is not finite in the continuum: by the trace short-distance law
(CS L173-174) `K(r) ~ 3 dim g /(π^4 r^8 log^2(1/r))`, and `∫_0 r^{−8} log^{−2}(1/r) r^3 dr = ∞` (PROVED
for the continuum kernel; the lattice moment is not a separated correlator and `Converges` says
nothing about it). With padded copies `N_c ≤ P/δ` stays bounded at fixed `P`, so the diagonal cannot
be diluted. Theorem CT avoids every coincident moment: Step 1 inserts the gap `h` between the two
copies of `Q`, so the second moment it needs is the separated 4-copy correlator `F_4`.

## 5. Two finite positive-transfer examples

Both are finite matrices: `T` positive diagonal with top 1 at `Ω`, `X` self-adjoint, sectors as
blocks. Each satisfies the neutral gap (S1) with rate `E`, and convergence of every quantity named.

**Example A (moment). PROVED.** `H = span(Ω, e_1, e_2)`, `T = diag(1, r, r)`, `r = e^{−Ea}`,
`X e_1 = c e_2`, `X e_2 = c e_1`, `XΩ = 0`, `n = P/a`, `G = n − 2w`, and `c^2 = κ r^{−G}/2` with `κ > 0`
fixed. Then `XΩ = 0` gives `x = A = B = 0`; `X_jj = 0` gives `M = 0`; `Φ(g) = 2c^2 r^g r^{G−g} = κ`
for every `g`; `Z = 1 + 2e^{−EP}`, so `θ → 0`. Hence

    C(t) = F(g) − |M|^2 = κ/Z → κ ≠ 0        for every t,

while `F(g) = κ/Z` and `M = 0` converge (as `a → 0` at fixed `P`: they are `a`-independent; and as
`P → ∞`). The gap and the thermal excess are as good as one can ask; every two-copy reflected
correlator is bounded; still the centred correlation does not decay. Here
`Q = X T^g X = c^2 r^g (|e_1⟩⟨e_1| + |e_2⟩⟨e_2|)` and `F_4 = 2c^4 r^{n−4w}/Z = κ^2 e^{EP}/(2Z) → ∞`,
and Step 4 is sharp: `θ^{1/2} F_4^{1/2} → κ`. So **the hypotheses "seed + convergence of the
reflected two-copy correlators of W" need another moment bound**: a bound on the two-copy
correlator of the reflected pair, `⟨V_t · τ_D V_t⟩`, uniform in `P`.

*Wilson input that resolves A.* `V_t · τ_D V_t` is itself a word of `4k` tokens with a fixed
separated test (section 3.4). OpenAI's `Converges` applies to it (PW L87: every `n`, every token
list, every separated test), so its limits exist at each suitable period and along `order`, hence
`limsup_N F_4` is finite at each `p` and bounded along `order`. This input is already in the
October construction; it is exactly why all generating words, not one word, are needed.

**Example B (sector). PROVED.** `H = H_0 ⊕ H_1`, `H_0` the neutral sector, `H_1` one electric-flux
sector. `T = diag(1, r) ⊕ diag(1, r)`, `X = (x_0|Ω⟩⟨Ω| + b(|Ω⟩⟨e_1| + h.c.)) ⊕ (x_1|Ω_1⟩⟨Ω_1| + b(|Ω_1⟩⟨f_1| + h.c.))`
with `x_0 ≠ x_1`. Each block is a gapped clustering system; the neutral gap and every neutral seed
hold; the twist inequality `Z_1 ≤ Z_0` holds (with equality); `F_4` and every product word converge.
But `Z → 2(1 + r^n)`, `θ → 1/2`, and as `P → ∞` then `t → ∞`,
`C(t) → |x_0 − x_1|^2/4 ≠ 0`: the torus state is the equal mixture of two clustering states. So
**no neutral seed, on any geometry, and no convergence statement controls (S2)**: the flux part is
a separate input.

*Wilson input that resolves B.* Electric-flux suppression on the target torus (EF):
`η_{N,p} := Σ_{e≠0} Z_e/Z_0 → 0` in the mesh-first order (`limsup_N`, then `p → ∞` along `P*`).
Then `θ ≤ s_0(n) + η` (PROVED: `Z̃ = (1 + s_0)(1 + η)` and `1 − 1/((1+s_0)(1+η)) ≤ s_0 + η`).
In terms of partition functions, with `Z^z = Tr(C_z T^n)` the temporally twisted partition function
(`Z^z ≥ 0`, `Z^z ≤ Z^0`, CITED `electric_untwist` used at Stage3 L4598-4600):
`η = Σ_z (Z^0 − Z^z)/Σ_z Z^z ≤ 7 max_z (1 − Z^z/Z^0)` (PROVED, since `Σ_z Z^z ≥ Z^0`). On the cubic torus
a temporal twist in the plane `(0,i)` is carried by a lattice rotation to a twist in a spatial plane
`(j,i)`, a 't Hooft magnetic flux (ARGUED). So (EF) is: **the free energy of a 't Hooft twist on the
cubic torus `P^4` tends to zero as `P → ∞`, uniformly in the mesh.** This is the vortex free-energy
criterion of confinement (Tomboulis–Yaffe; recalled, not read here: GUESSED as a citation). It is
not a consequence of a neutral gap: a gapped theory with deconfined centre flux has degenerate flux
sectors (B's weights). At fixed `a` the chain's time-averaging (section 4) shows that flux sectors
are locally like the vacuum. That alternative (flux sectors locally equal to the vacuum, uniformly
in `a` at fixed `P`), together with a gap inside each flux sector, would also resolve B. Its proof
in the chain needs the coincident moment of section 4, so it fails in the mesh-first order; and the
flux-sector gaps are not in the seed either.

## 6. The limits in the specified order

**Proposition L (mixture bound). PROVED from Theorem CT, (TM), (S1), (S2), (DT) and `Converges`.**
(DT): there is a dense set `𝒯 ⊂ [0,∞)` such that each `t ∈ 𝒯` lies in `a_N ℤ` for infinitely many
`N ∈ 𝒩_p`, for every `p ∈ P*` (true if `denominator N` divides `denominator N'` for `N ≤ N'`; ARGUED
for OpenAI's block schedule in row 2202 L449, not checked). Then for every positive-time polynomial
`W` and every `t ≥ 0`,

    D_none(t) := F_none(t) − |m_none|^2  ≤  e^{−mt} D_none(0),       D_none(0) = F_none(0) − |m_none|^2,

where `F_none(t)` is the mixture value of `Θ(W) τ_t W` and `m_none` that of `W` (both smeared, read
from `correlation none`).

*Proof.* Fix `t ∈ 𝒯` and put `c = m_none` (a fixed number). Take `p ∈ P*` so large that all tests
below are suitable and `t ≤ P/2 − 2s − 2δ − h_0/2`. For `N ∈ 𝒩_p` with `t ∈ a_N ℤ`, section 3.4 gives
`C_{N,p}(t) ≤ e^{−mt} R_{N,p} + 𝒲_{N,p}(t)`. Let `N → ∞` in this infinite set. Since the mesh limit in
`Converges` is along the full sequence, every subsequence has the same limit: `C_{N,p} → C_p`,
`R_{N,p} → R_p`, `F_4 → F_{4,p}`, and `limsup θ_{N,p} ≤ θ(p)`. So
`C_p(t) ≤ e^{−mt} R_p + θ(p)^{1/2}(F_{4,p}^{1/2} + R_p + 2R_p^{1/2}F_{4,p}^{1/4})`. Now let `p → ∞` along
`P*`, a subsequence of `order`: `C_p(t) → D_none(t)` (centring invariance, 3.3 (iv)),
`R_p → ⟨Θ(W−c)(W−c)⟩_none = D_none(0)`, `F_{4,p}` converges, `θ(p) → 0`. For `t ∉ 𝒯` use continuity of
`t ↦ F_none(t)`: `correlation none` is smooth on the separated set (CS L129-130) and the translated
tests stay in a fixed compact subset of it. ∎

No step took a limit of a quantity that diverges at fixed `P`. The order N-first-then-P is used
twice: the `N`-limit is taken at a fixed suitable period, where `R, F_4` are fixed separated tests;
the `P`-limit kills only `θ(p)`.

**Corollary M (mixture spectrum). PROVED from Proposition L, given the OS reconstruction of
`correlation none` (ARGUED, standard: reflection positivity passes from the lattice to the limit on
padded positive-time words; Proposition L itself gives the contraction `F_none(t) ≤ F_none(0)`).**
For a positive-time polynomial `ψ` put `φ = ψ − ⟨Ω,ψ⟩Ω`. Then `⟨φ, e^{−tH} φ⟩ = D_none(t) ≤ e^{−mt}‖φ‖^2`.
With `ν_φ` the spectral measure of `H` at `φ`: `ν_φ([0, m−ε]) e^{−(m−ε)t} ≤ e^{−mt}‖φ‖^2` for all `t`, so
`ν_φ([0,m)) = 0`, hence `E_{[0,m)} ψ = ⟨Ω,ψ⟩Ω`. Positive-time polynomials are dense in the mixture's
OS space (by construction; product tests approximate joint separated tests, and the pairing is
continuous because the kernel is smooth on the separated set: ARGUED). A bounded operator that
agrees with `|Ω⟩⟨Ω|` on a dense set equals it. So the mixture's reconstruction has a **unique vacuum
and spectrum in `{0} ∪ [m, ∞)`**, for all fields at once.

## 7. Centring and the phase: which implication the bound licenses

Write `F_i(t), m_i` for the smeared values of phase `i` (`correlation (some i)`), and
`D_i(t) = F_i(t) − |m_i|^2`.

Additional premises:
- (R_i) each phase is reflection positive and invariant under time translations and the reflection,
  with an OS reconstruction `H_i ≥ 0`. ARGUED: the construction gives Wightman axioms for every
  actor, `∀ i, (view (L.actors i)).Axioms` (Construction.lean L36, CITED); that actor `i` has Euclidean
  functions `correlation (some i)` is not checked. The group checked phase-wise nonnegativity only
  for the centred trace (`phaseValue_nonneg`, TwoPointPhysicalObservable L44-56).
- (Fub) for each positive-time polynomial, `(i, x) ↦ correlation (some i) x` is jointly measurable
  and bounded on `Character × supp(test)`. This is where a growth assumption enters: with it,
  `characterContinuity` (CS L131-132) gives continuity of `i ↦ F_i(t), m_i` by dominated
  convergence, and `mixture` (CS L133-134) integrates to the smeared mixture values by Fubini. The
  group's lemma avoids this by working at a point configuration (TwoPointPhysicalObservable L35-79).

**Proposition Φ. PROVED from Proposition L, (R_i), (Fub), full support (CS L125).** For every
positive-time polynomial `W`:
(a) `m_i(W) = m_none(W)` for **every** character `i`;
(b) `D_i(t) ≤ e^{−mt} D_i(0)` for every `i` and `t ≥ 0`, in particular for `selected`.

*Proof.* `D_i(t) ≥ 0`: apply reflection positivity of phase `i` to `V = τ_{t/2}W − m_i`, using
`Θ τ_{t/2} = τ_{−t/2} Θ` and the invariances. By Fubini,
`D_none(t) = ∫ D_i(t) dμ + Var_μ(m_i)`, both terms nonnegative. By Proposition L each is at most
`e^{−mt} D_none(0)`. (a) `Var_μ(m_i) ≤ e^{−mt}D_none(0)` for all `t`, so `m_i = m_none` μ-a.e.; the
set where they differ is open (continuity) and μ-null, hence empty (full support).
(b) `D_i(t) = ∫_{[0,∞)} e^{−λt} dν_i(λ)` with `ν_i` the spectral measure of `(1 − P_{Ω_i})ψ_W` in phase
`i`. Then `∫ ν_i([0,m)) dμ = 0` by the same argument as Corollary M applied to `ν̄ = ∫ ν_i dμ`, so
`ν_i([0,m)) = 0` μ-a.e. For each `t ≥ 0`, `i ↦ ∫ e^{−λt} dν_i` is continuous; the functions
`λ ↦ e^{−λt}` span a dense subalgebra of `C([0,∞])` (constants at `t = 0`; they separate points), so
`ν_i → ν_{i*}` weakly on the compact `[0,∞]` as `i → i*`. `[0,m)` is open in `[0,∞]`, so
`ν_{i*}([0,m)) ≤ liminf ν_i([0,m))` along `i → i*` inside the μ-full set, which is dense by full support. So
`ν_{i*}([0,m)) = 0` for every `i*`. ∎

What this licenses, and what it does not:
- The group's lemma moves **positivity** from the selected point up to the mixture (a continuous
  nonnegative function positive at one point has positive integral under a full-support measure).
  The converse fails: a continuous `N(i) ≥ 0` may vanish at `selected` only, with `∫ N dμ > 0`.
  Values do not move down.
- Our bound is an **upper** bound on the mixture. It moves down for two reasons that values lack.
  The variance of phase means is a nonnegative part of the mixture's connected function, so
  decay of the mixture kills it (a). The statement "no spectral weight in `[0,m)`" is lower
  semicontinuous in the phase, because `[0,m)` is open, so a μ-a.e. statement extends to every phase
  by full support (b).
- One word gives (a) and (b) for that word only. The selected **Hamiltonian** needs all generating
  words: positive-time polynomials must be dense in the selected Hilbert space (`dense_words`,
  AcceptanceSpec L124-125; OS-to-Wightman identification by `root` and `boundary`, CS L137-143;
  ARGUED). With density, (b) gives a **unique vacuum and spectrum in `{0} ∪ [m,∞)` for the selected
  Wightman theory**. Applied to all words, (a) gives `correlation (some i) = correlation none` on
  separated points: first on positive-time configurations, then on all of them by translation
  invariance of each phase (ARGUED from (R_i)). So the selected theory is the Wilson limit.
- Centring. The bound is centring-invariant (3.3 (iv)); its natural norm `D_none(0)` uses the mixture
  mean. OpenAI centres `Θ_c` by the selected mean (row 2202 §3.2, citing YM/Trace/Center.lean
  L42-51). Row 2202 noted that `⟨Θ_c⟩_none = ∫(m_i − m_sel) dμ` need not vanish. Under (a) it does
  vanish, so the two centrings agree.
- Test space. Used: product tests with pairwise disjoint supports at times `≥ δ` (padding); the
  reflected two-copy and four-copy tests must be suitable (inside the open period box, PW L75-77),
  which forces `P` large and `t ≤ P/2 − 2s − 2δ − h_0/2`; exact lattice translations (DT) and the exact
  site reflection (signed-permutation covariance) so that the lattice reflected test is the physical
  `f ∘ θ` with no `N`-dependent shift (a link reflection would give tests `f(θx − a_N e_3)`, and
  `Converges` gives no uniformity in the test).

## 8. The conditional theorem, all premises, and the first failed estimate

**Theorem (row 2239, conditional).** Pure SU(2), OpenAI's October family `C`, a requested order with
its refinement, table and phase data as in `JointExistence` (CS L186-188). Assume:

| # | Premise | Status |
|---|---|---|
| O1 | `Converges order (correlation none ∘ project)` | CITED PW L85-90, CS L178 |
| O2 | insertions continuous, gauge invariant, fixed stencil; translation, signed-permutation (time flip) and reality covariance | CITED CS L15-22; `YM/Source/Construction.lean` L71-89; `YM/Space/Index.lean` L23-26 |
| O3 | mixture identity, probability and full support, continuity in the character | CITED CS L124-134 |
| TM | Wilson transfer representation on the cubic torus (3.1), site-reflection positivity, flux projections commute with local words, neutral top = global top | ARGUED (standard); `le_top` CITED Stage3 L5618 |
| DT | dense lattice times on the seed meshes | premise; ARGUED for nested denominators |
| S1 | neutral gap `r_1 ≤ e^{−m a_N}` on the target slice (side `P`) at `β_{N,p}`, `N ∈ 𝒩_p`, `p ∈ P*`, one `m > 0` | **not proved**: output of the record's consumer from the ℓ-seed, port to finite cubic tori not done |
| S2₀ | neutral thermal excess `s_0(P/a_N) ≤ ε(p) → 0` there | **not proved**: same consumer |
| EF | electric-flux suppression `η_{N,p} = Σ_{e≠0} Z_e/Z_0 ≤ η(p) → 0` (equivalently `max_z (1 − Z^z/Z^0) → 0`, the 't Hooft twist free energy on `P^4`) | **not implied by any neutral seed** (Example B) |
| R_i | each phase reflection positive, translation and reflection invariant, OS reconstruction with `H_i ≥ 0` | ARGUED from Construction.lean L36 |
| Fub | joint measurability and boundedness of `(i,x) ↦ correlation (some i) x` on compact separated sets | growth premise, not checked |
| Den | positive-time polynomials dense in the selected Hilbert space; OS-to-Wightman identification | ARGUED (AcceptanceSpec L124-125; CS L137-143) |

Then, with `θ(p) ≤ ε(p) + η(p)`:
1. (PROVED from TM, S1) at each `(N,p)`, for every positive-time polynomial and `0 ≤ t ≤ P/2 − 2s − 2δ − h_0/2`:
   `C_{N,p}(t) ≤ e^{−mt} R_{N,p} + θ_{N,p}^{1/2}(F_4^{1/2} + R_{N,p} + 2R_{N,p}^{1/2}F_4^{1/4})`, with `R` and
   `F_4` padded two- and four-copy separated correlators on the same cubic torus (Theorem CT, 3.4).
2. (PROVED from 1, O1, DT, S1, S2₀, EF) `D_none(t) ≤ e^{−mt} D_none(0)` for all `t ≥ 0` and all
   positive-time polynomials (Proposition L). With the standard OS reconstruction of the mixture:
   unique vacuum and spectrum in `{0} ∪ [m,∞)` (Corollary M).
3. (PROVED from 2, O3, R_i, Fub) every phase has the mixture's means and satisfies
   `D_i(t) ≤ e^{−mt} D_i(0)`; in particular `selected` (Proposition Φ).
4. (ARGUED from 3, Den) the selected Wightman theory, with every registered field (scalar, stress,
   all generating words), has a unique vacuum and spectrum in `{0} ∪ [m,∞)`, and its Schwinger
   functions equal the Wilson limit `correlation none`.

**First unproved step:** S1 and S2₀, i.e. the record's consumer (seed at side ℓ, time ℓ/512, purity
457/625, Fact PUR → `s_ℓ(ℓ/512) ≤ 4/21` → propagation to side `P`) ported to OpenAI's finite cubic
torus of period `P` at the target coupling `β_{N,p}`. No period comparison is needed for it (the
consumer is a fixed-coupling lattice statement), but it has not been written for these tori.

**First failed estimate:** EF. The flux part of the thermal excess, `Σ_{e≠0} Z_e/Z_0 → 0` in the
mesh-first order, does not follow from the seed, from S1-S2₀, or from any of OpenAI's convergence
clauses: Example B satisfies all of them and its torus state is a nontrivial mixture. The Stage 3b
route that shows flux sectors look locally like the vacuum at fixed `a` needs a coincident second
moment and diverges at fixed `P` as `a_N → 0` (section 4). The Wilson input that closes it is a
mesh-uniform bound `max_z (1 − Z^z_{N,p}/Z^0_{N,p}) → 0` for the twisted partition functions of the
cubic torus `P^4` (vanishing 't Hooft twist free energy).

What is not a gap any more. The word cost: the sup-norm budget of Stage 3b (divergent like
`a^{−8}` for two renormalized factors) is replaced by the padded reflected norm `R` and the four-copy
correlator `F_4`, both convergent separated correlators. Example A shows that `F_4`, a second moment
of the reflected pair, is necessary; OpenAI's `Converges` supplies it because it covers all words.
Row 2202's (I-2), a reflected norm on a non-cubic torus, is not needed: everything is read on the
target cubic torus at the target coupling.

## 9. Lean and numerics

**Lean (kernel-checked).** File `…/scratchpad/cmteg-thermal-opus/R2239Pur.lean`, SHA-256
`18749959254af1529d52bbfe0768541eb526b42fc54293539a17693e265fdb7a`, identical copy at
`/Volumes/SANDISK SSD/lean-replay/r2239/R2239Pur.lean` on the Mac mini; Lean 4.36.0 (commit
611c117bfaf7), `lean -j1 -M 4000`, core only, plain `decide`, no `native_decide`, no `sorry`. Free memory
on the Mini before each run: 65%. It checks the integer facts of Fact PUR: the factorization
`625(1+s^2) − 457(1+s)^2 = 2(21s−4)(4s−21)` and the derivative numerator `2(1+s)(s−1)` as coefficient-list
identities, `21^2 + 4^2 = 457`, `25^2 = 625`, `625 < 914`. Verbatim:
```
'pur_factor' does not depend on any axioms
'pur_value' does not depend on any axioms
'pur_large' does not depend on any axioms
'pur_deriv' does not depend on any axioms
```
Deviation reported: the first run had a false statement (`pur_deriv`: the left list carries a zero
cubic coefficient, so list equality failed); `decide` rejected it and `#print axioms` showed
`sorryAx` for that theorem. I corrected the statement (compare with `[-2, 0, 2, 0]`) and reran; the
output above is from the rerun. Theorem CT, Proposition L, Corollary M and Proposition Φ are paper
proofs; their steps are inequalities on traces and measures with no finite computation, so nothing
else went to the kernel. The two examples are symbolic (`Φ = 2c^2 r^G` etc.), proved on paper.

**Numerics (guide only, not a proof step).** `…/scratchpad/cmteg-thermal-opus/check_bound.py`
(`nice`, one BLAS thread). 4000 random finite positive transfers with up to three extra sector
blocks and random complex block-diagonal `X`: `max(C − bound) = −1.5·10^{−11}` (the inequality of
Theorem CT held in every case; near-equality occurs). Example A: `C = 1.0000` at `P = 20, 40` with
`θ = 4·10^{−9}, 0`, and `F_4 = 2.4·10^8, 1.2·10^{17}`. Example B: `C → 0.25` with `θ = 0.5`.

RESULT: PROVED (paper; integer facts of Fact PUR kernel-checked in Lean 4.36.0, axioms: none): on the target cubic torus at the target coupling, the centred reflected correlation of any padded positive-time polynomial (the mixed scalar–stress word and every generating word) obeys C(t) ≤ e^{−mt}R + θ^{1/2}(F_4^{1/2} + R + 2R^{1/2}F_4^{1/4}) for 0 ≤ t ≤ P/2 − 2s − 2δ − h_0/2 (Theorem CT: diagonal, vacuum–excited, wrap and excited–excited terms identified; vacuum–excited priced by the neutral gap and the padded reflected norm R, wrap through the vacuum by e^{−m(P−2s−4δ−t)}, excited–excited and centring by θ^{1/2} times the four-copy correlator F_4); R and F_4 are separated correlators that converge mesh-first, so no factor diverging at fixed P appears, and the wrap error is O(θ(P)^{1/2}) → 0 in the specified order; this gives, for the Wilson mixture, D_none(t) ≤ e^{−mt}D_none(0) for all words, hence unique vacuum and spectrum in {0}∪[m,∞), and (with per-phase RP, a Fubini/growth premise and full support) equal phase means and the same spectral bound at every character including selected (the mixture upper bound moves down because [0,m) is open; positivity values do not). Two finite positive-transfer examples: A shows that two-copy norms plus gap plus small thermal excess do not suffice without the four-copy moment F_4, which OpenAI's convergence of all words supplies; B shows that no neutral seed controls the electric-flux sectors. FAILED: the Stage 3b sup-norm route (its coincident second moment diverges at fixed P as a_N → 0); the implication from the neutral seed to the all-sector thermal excess. FIRST UNPROVED STEP: the consumer port giving the neutral gap and neutral thermal excess on the side-P slice at β_{N,p}; FIRST FAILED ESTIMATE: electric-flux suppression Σ_{e≠0} Z_e/Z_0 → 0 (vanishing 't Hooft twist free energy on P^4, uniform in the mesh), the additional Wilson input that resolves Example B.
