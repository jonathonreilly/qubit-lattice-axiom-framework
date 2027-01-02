# Check 2531 — the one check of run U (row 2530) of the row 2524 plan

Checker: Claude Fable 5.2 (Anthropic), max effort, laptop session. One check, different model from the author of INPUT (gpt-6.3-astra).
Started and finished 2026-12-21. Lane tip at launch: eb9afba4e63069689f17edd27db627e0c2109ce5 (~/ym4d-lead/clone). Lane tip at the end: a037c412a. INPUT, BRIEF, PLAN, SPLUS, the check of SPLUS, the PLAN check, the test registry and `ym4d-plan-2524/U-2530/` are byte-identical at the two tips (`git diff --quiet`).

Status of this file: FINAL. The last line begins "RESULT:".

Verdict in brief (the sections below carry the detail):

1. BRIEF's question: HOLD, relative to the base. For every cluster of invariant films at separated points, every finite order and every real `y`, the two-leg tensor at zero momentum has the limit zero, with rate `(1+s+|y|)^b e^{−2s}`. I found no false step and no counterexample.
2. Register (section 11): 51 rows; HOLD 46 (16 of them relative to the base, which this check did not replay), OPEN 1, FAIL 0, no verdict 4. The OPEN row is INPUT:404: that the expansion (29) gives the release's `Valid` and `Determined` for the public array. One more row (40) is HOLD with an OPEN part: the three uniformity sentences at the end of INPUT:361. Both are open estimates with no failed inference. Neither is used by the answer to BRIEF's question.
3. Least verified load-bearing step: INPUT:93, the interchange of two operations at nonzero regulator. HOLD at depth B only: re-derived on INPUT's route, no second route. Its conclusion, the master identities (6), is used from section 4 of INPUT on at the physical level only. There the release states the same identities (`climate`, `whereM`; section 4.3; CITED at statement level, build not replayed).
4. Kind of result: identities and bounds between coefficients of formal power series, in one scheme. An ingredient of (S). No estimate at a named coupling, no movement on (G), no band endpoint.
5. Rules (section 13): no K label on U; U earns no repair; the return triggers no stop by itself; no test failed and no rejection is reopened. "The free-background shortcut fails at order three" is a failed style of one earlier argument, not an exclusion of a method class.
6. Lean (section 10): three files of my own, 32 theorems, plain `decide` and `omega`, all exit 0 under Lean 4.36.0. They check finite algebra and bookkeeping only.

## 0. What this file is

- INPUT: LANE/library/plan-2524-U-astra63.md (row 2530 return) and LANE/ym4d-plan-2524/U-2530/.
- BRIEF: LANE/committee-Y/BRIEF-2530.txt.
- Task text: plan text C (LANE/ym4d-plan-2524/C.txt), unchanged, plus the lead's process appendix and logistics footer (row 2531).

Layout. Sections 2 to 9: the mathematics, in INPUT's order. Section 10: my Lean record. Section 11: the register. Section 12: verdict, first unsupported step, facts not verified. Section 13: the rules (FINISH 12–14, PLAN section 3). Section 14: other verdicts, opened last.

LANE is `~/ym4d-lead/clone/.claude/science/physics-loops/ym4d-hard-route-20261030`. S or SPLUS is `LANE/library/plan-2514-S-plus-astra63.md`. "The row 2521 check" is `LANE/library/plan-2514-S-plus-astra63-check.md`. PLAN is `LANE/library/next-plan-2524-astra63.md`. R0 is the `lean/` directory of the November release.

Quotations are verbatim. One exception: a formula inside a quotation is written in the plain notation of this file (for example `u³λ²`).

Scratch files: `~/ym4d-lead/check-2531/work/` (guides, Lean sources, logs, the snapshot of section 14). Lean runs: `~/ym4d-runs/check-2531/` on the Mac mini. I edited no repository and I committed, pushed and posted nothing.

## 1. Reading log (what I read, and what I did not)

Labels used below, as the appendix requires: PROVED (a complete written proof is given here or cited at its lines), CHECKED (by me, with the method stated), ARGUED, GUESSED, CITED (file and line).

Read in full by me (Claude Fable 5.2, this session):

- BRIEF: `LANE/committee-Y/BRIEF-2530.txt` (36 lines).
- INPUT: `LANE/library/plan-2524-U-astra63.md` (488 lines), and in `LANE/ym4d-plan-2524/U-2530/`: `Ward.lean`, `Contract.lean`, `Reflect.lean`, `checkpoint.md`, the three kernel logs, the lead's rerun logs and the memory records.
- SPLUS: `LANE/library/plan-2514-S-plus-astra63.md` (887 lines).
- The check of SPLUS (row 2521): `LANE/library/plan-2514-S-plus-astra63-check.md`, lines 1–135 and 353–476 (its register and limits). That check was written by an earlier session of the same model family as me. I use it only as a pointer to which SPLUS items were graded HOLD and which were left OPEN. It is not evidence here.
- PLAN: `LANE/library/next-plan-2524-astra63.md` lines 1–110 and 160–223 (texts 0, U, C, P; §3; §4), and the staged files `0.txt`, `P.txt`, `U.txt`, `C.txt`, `checkpoint.md` in `LANE/ym4d-plan-2524/`.
- FINISH rules 12, 13, 14 (`LANE/FINISH.md` lines 69–71).
- Primary definitions in the November release (N's parent tree; read-only on the Mac mini): `YM/MS/Landau.lean`, `YM/MS/City/Lines.lean`, `YM/MS/Graphical/Lines.lean`, `YM/MS/Properties.lean`, `YM/MS/Heat/{Build,Signal}.lean`, `YM/MS/Image/{Seat,Seal}.lean`, `YM/MS/Garment/Wick.lean`, `YM/MS/Vibe/Post.lean`, all eleven files of `YM/FVA2/O/Ward/`, and `YM/FVA2/O/Lives/Resp.lean`. More release files are listed where they are used below.

Not read, or read only in part (stated so that no one takes silence for a check):

- The PLAN's own check (row 2525) was not consulted before my verdict was formed. See §14 for when I opened it, and for the lines read.
- The checks of runs I and D (rows 2527, 2529) landed while I worked. INPUT did not see them. I did not read the two check files; I read their FINISH rows after my verdict was written (§14).
- The release build was not replayed. Every release lemma named below is CITED at statement level. My task text says: "Do not replay or verify the base."
- The target contract (`library/cmtev-contract-r8.md`) and `GOAL.md` were not read. I use the labels (S) and (G) as PLAN:212 and the row 2521 check use them.
- Release files not read: see 8.2 (last paragraph) and 12.5.

Read later in this check, for the register, the rules section and the late checks:

- INPUT again, line by line, for the line numbers of the register (an earlier draft of the register had line numbers that were off by two to sixteen lines; they are corrected).
- BRIEF again in full. SPLUS lines 33–62, 183–239, 326–369, 427–452, 633–650, 733–743, 796–798, 877–887. The row 2521 check lines 55–69, 278–280, 384, 415–438.
- PLAN lines 194–223 again. `LANE/library/test-registry.md` in full (long lines cut at 900 characters). `LANE/FINISH.md:69–71` again.
- Release: `YM/MS/Graphical/{Diagram, Enumeration, Ladder, Block}.lean` in full, `Graphical/Lines.lean:12–46`, `YM/MS/Dock/Recipes.lean:6–7` (3.5); the files of the table in 8.2.
- The author's `Ward.lean` and `Reflect.lean` again in full, and `Contract.lean:56–100` (10.6).

## 2. The question, and the shape of INPUT's answer

BRIEF asks: for a nonempty labelled cluster `a` of invariant films at separated unit positions, is `lim_{s→∞} F_{a,n}(s,y;(A_μ^c,0),(A_ν^e,0)) = 0` at every order `n`, with the first author-open case `n=3`? It asks for "a direct cancellation theorem or an explicit surviving tensor", a cheap falsifier with a predeclared criterion, a control without gauge invariance, and an account of what would separate a nonzero tensor from a scheme or basis artifact.

INPUT answers: the limit is zero at every order, with rate `poly(s,y)·e^{-2s}`. Its route is a regulated master (Slavnov–Taylor) identity at finite scale `s`:

1. an odd derivation `D_s = Q + Δ_s` on functionals of `(A, c, K, c*)` with `D_s² = 0` and `∂_s D_s = [J_s, D_s]` (INPUT (1)–(2));
2. the master identities `𝒲 = D_s B + ½Δ_s(B,B) = 0` for the renormalized bulk and `𝒟U = D_s U + Δ_s(B,U) = 0` for each renormalized invariant mark, on germs at every dimensional level (INPUT (6)), proved by a page expansion and a holomorphy argument (INPUT (7)–(8));
3. the same identity for the connected product `F_a` at the physical level: `∂_s F_a = ℒF_a` and `𝒟F_a = 0` (INPUT (9));
4. two bootstrap passes on low words. Flow power counting gives exponent `d−3`, then (9) on the word `(A_μ(0), c(e^{-s}Q'))` upgrades the two-gluon word, and so on, down to `e^{-2s}` (INPUT (10)–(14)).

INPUT then adds an extension (§§6–11): exterior spectator estimates, an "exact exterior nullity" statement, a local `Q`-cohomology statement, and an identification with the release's OPE reader. BRIEF did not ask for §§8–11. I grade them separately.

## 3. The operator algebra: INPUT §2, eqs. (1)–(5)

Notation as in INPUT: `P = q²`, `M_ij = Pδ_ij − q_i q_j`, `b = 2r⁴e^{−r²P}`, `l = (1+r²P)e^{−r²P}`, `r = e^s`. R0 is the release's `lean/` directory.

### 3.1 Eq. (1) against the release source (CHECKED by me, by reading the files)

| INPUT (1) | Release definition | Result |
|---|---|---|
| `QA = ∂c`, `QK = −MA`, `Qc* = −∂·K`, `Qc = 0`, `∂ = iq` | `R0/YM/MS/Landau.lean:41–46`, `bare`: `(ghost, gauge j) ↦ I·q_j`; `(gauge j, anti a) ↦ −precision a j q`; `(anti j, gaugeC) ↦ −(I·q_j)`; else 0. `precision` (line 27) is `M`. | match |
| `J^{AA} = bM`, `J^{cK} = J^{Kc} = b·i·P·q` | `R0/YM/MS/City/Lines.lean:12–17`: `brush r p = r³·exp(−r²p²)`; `L0`: `(gauge i, gauge j) ↦ brush·precision`, `(anti i, ghost)` and `(ghost, anti i) ↦ I·brush·(p²·p_i)`. `R0/YM/MS/Graphical/Lines.lean:18–35`: `halfD s = exp s • L0(exp s)`, and the bridge uses `2 * halfD`. So the full line is `2r·r³e^{−r²P}·(…) = b·(…)`. | match |
| `Δ^{AK} = Δ^{KA} = lδ`, `Δ^{cc*} = Δ^{c*c} = −l` | `Landau.lean:61–66`, `laplace w`: `(anti, gauge)` and `(gauge, anti) ↦ δ·w/2`; `(gaugeC, ghost)` and `(ghost, gaugeC) ↦ −w/2`. The comment on `line` (53) says the pair is already halved. `low` (68) is `l`. | match |
| `l̇ = −bP²` | `dotLow` (69): `coat 0 r (−2 p⁴)`. Direct differentiation: `d/ds[(1+r²P)e^{−r²P}] = −2r⁴P²e^{−r²P}`. | match |

INPUT cites `M/{City/Lines:11–17, Landau:41–75}` and `Gph/Lines:17–45` for these (INPUT:51). The citations are right.

### 3.2 Eq. (2), first by hand (PROVED here; my derivation, valid in every dimension)

A constant-coefficient pair operator `L = ½Σ l^{ij}(q) D_{j,−q} D_{i,q}` and a linear derivation `Q` have a commutator that is again a constant-coefficient pair operator. It is fixed by its values on quadratic monomials. On an ordered pair, with `(Qφ_a)(q) = Σ_k T_{ak}(q) φ_k(q)`:

`(LQ)(φ_a(q)φ_b(−q)) = Σ_k T_{ak}(q) L^{kb}(q) + (−1)^{|a|} Σ_k T_{bk}(−q) L^{ak}(q)`, and `QL` of a pair is zero.

- `A_i(q)K_j(−q)`, `L = J`: `(iq_i)(b·iPq_j) + Σ_ν(−M_{jν})(bM_{iν}) = −b(Pq_iq_j + (M²)_{ij}) = −bP(q_iq_j + M_ij) = −bP²δ_ij = l̇·δ_ij`. I used `M² = PM`.
- `c(q)c*(−q)`, `L = J`: `0 + (−1)·Σ_ν(−i(−q_ν))(b·iPq_ν) = +bP² = −l̇`. 
- `L = Δ`: on `A_i(q)c*(−q)`: `(iq_i)(−l) + (−i(−q_i))(l)·(…)` gives `−iq_i l + iq_i l = 0`. On `K_i(q)K_j(−q)`: `−lM_ij + lM_ji = 0`. All other pairs have no term.
- `Q² = 0`: `M q = 0`.
- `Δ² = 0`: `Δ` is odd with constant coefficients.

So `∂_s D_s = [J_s, D_s]` and `D_s² = 0` for `D_s = Q + Δ_s`. This agrees with INPUT:55–57 term by term.

### 3.3 Eq. (2) in the Lean kernel, in my own encoding

See §10 (my Lean record). The file builds the actual 10×10 matrices of `Q`, `J/b`, `Δ/l` from the release tables and checks the three identities, the graded symmetry of the two multipliers and two sign controls. This is a different encoding from the author's `Ward.changed_coeff` and `Contract.derive`, which add coefficient tables reduced by hand.

### 3.4 The release states the same two identities (CITED; statements read, build not replayed)

- `R0/YM/MS/Landau.lean:74`, `identity`: `(stamp id).change (line r) a e q = laplace (dotLow r) a e q`. This is `[J,Q] = Δ̇` on pairs.
- `R0/YM/FVA2/O/Ward/Inputs.lean:13`, `partner`: `(stamp id).change (laplace f) i j p = 0`. This is `QΔ + ΔQ = 0`.
- `Inputs.lean:25`, `no_raise`: `Q.raise (Q.raise f) = 0`.

INPUT does not cite these lemmas. They give a second data path for (2).

### 3.5 Eqs. (3)–(5) (PROVED at the formal level here; the analytic interchange is graded in 4.1, P3–P4, and in §11, rows 13–14)

I rederived (4)–(5) from (2) and (3) with the exponential identities:

- `e^{−B} D_s (e^B U) = 𝒲·U + 𝒟U`, because `Q` is a derivation and `Δ_s(e^B U) = e^B[(Δ_s B + ½Δ_s(B,B))U + Δ_s U + Δ_s(B,U)]` for even `B`.
- `e^{−B}(∂_s − J)(e^B U) = (Ḃ − JB − ½J(B,B))U + (∂_s − ℒ)U = (∂_s − ℒ)U` by (3).
- Hence `(∂_s − ℒ)𝒲 = e^{−B}(∂_s − J)D_s e^B = e^{−B}[D_s(∂_s − J) + (Ḋ_s − [J,D_s])]e^B = 0`.
- If `𝒲 = 0`: `𝒟²U = e^{−B}D_s²(e^B U) = 0` and `[(∂_s − ℒ), 𝒟]U = e^{−B}(Ḋ_s − [J_s,D_s])(e^B U) = 0`.

This is INPUT:72–84. I found no error.

The flow (3) itself. INPUT:64 gives two reasons.

- The analytic one is base. S:215 says that the difference of the renormalized sum between two upper lengths is the integral of the last edge acting on the full renormalized children, and that the pole part does not depend on the upper length. I did not replay it.
- The combinatorial one I checked against the release source (CHECKED by me, by reading; done late, after section 13 was written; it changed no verdict):
  - `R0/YM/MS/Graphical/Diagram.lean:17–38`. A diagram is a literal, a close or a merge. `fee b` is `1/2` for the bulk and `1` for a mark. A merge is `fee b • bridgeForce` of a bulk child and a child of mode `b`. A close is `closeForce` of the child. Each of the two is wrapped in `integrateRen`; a literal is not.
  - `Enumeration.lean:11–24` with `R0/YM/MS/Dock/Recipes.lean:6–7`. `ambient n` is the literal of order `n` and all merges over the ordered pairs `(p_1, p_2)` with `p_1 + p_2 = n`, both positive. `insertions h n` is the literal and all merges of a bulk diagram of order `p_1 ≥ 1` with a marked one of order `n − p_1`. Each of these is followed by its ladder of closes.
  - `Ladder.lean:14–17`, and `rankRoom` at `Diagram.lean:42`: the ladder has `2·order + 2` closes for the bulk and `2·order + h` for a mark.
  - `Lines.lean:22–45`. `bridgeTerm` uses the full shell `2 * halfD` in one orientation, with no fee. `closeForce` uses `halfD` over all ordered ends and adds one page. `bridgeForce` adds the pages.
  - `Block.lean:33–36`. `integrateRen` is the integrated shell plus its own counterterm on page zero.

  `Lines.lean:23–27` also shows the last three sentences of INPUT:64. The bridge momentum is `q = −net u`: the other slots of the first child fix it, so the first child is sampled on conservation and the bridge has no free integral. A constant has no slot, so no cross term reaches it.

  Sum the last edges over these multisets. The ordered pairs with the fee one half give `½J(B,B)`. The bulk-first merges with fee one give `J(B,U)`. The diagrams whose last edge is a close are the closes of all diagrams of the list except the tops of the ladders. They give `JB` and `JU`, because the close of a ladder top is zero: the rank at order `n` is at most `2n + 2` (or `2n + h`), each close removes two slots, and the ladder has that many closes. This is INPUT:64's sentence on padding. I checked the count; the rank bound itself I take from INPUT:64 and from the name and comment of `rankRoom` (ARGUED: a tree of order `n` built from the cubic and quartic vertices has `n + 2` slots, a mark adds its own, a counterterm adds none). So (3) is the right reading of the release's recursion.

## 4. The master identities (6): INPUT §3

Claim (INPUT:99–102): `𝒲 = 0` and `𝒟U = 0` for each invariant mark, as germs at every level and all finite `s, y`.

### 4.1 My reconstruction of the argument (CHECKED by me, step by step; the base inputs are named)

Let `Z` be the defect (`𝒲` or `𝒟U`). `H = 4` for the bulk, `H = h` for a mark.

1. `Ż = ℒZ` by §3.5. Induction on the order (up) and the rank (down): `JZ` needs a rank two higher at the same order, and `J(B,Z)` needs a lower order of `Z`. So each entry of `Z` is constant in `s` at fixed momenta, once the earlier entries vanish. The rank of `Z` is bounded at each order.
2. Page form (7). I checked the three exponents from (K)–(M) of `S:198–229` and (1):
   - `Q`: a slot of dimension `a` replaced by one of dimension `a′` costs `a+1−a′` momentum powers; with the kernel on a word of dimension `d+a−a′` this gives `r^{d−H−1}`.
   - `Δ` close: the word has dimension `d+3`, the multiplier has degree 0, the free integral gives `r^{−D}` and one more page: `r^{d−H−1−2z(ℓ+1)}`.
   - `Δ(B,·)` bridge: `(a+i−4) + (b+j−H)` with `i+j = 3`, no integral: `r^{d−H−1}`.
   The root counterterm is homogeneous of degree `H−d`, so it sits on page 0 with the same form.
3. `s`-independence holds for every `y`. At fixed small `z ≠ 0` the factors `e^{−2zℓy}` separate the finitely many pages. So each `r^{d−H−1−2zℓ} Z_ℓ(z; rp)` is constant in `s`. Then `Z_ℓ(z;·)` is homogeneous of degree `H+1−d+2zℓ` and smooth at `p = 0`. For `ℓ > 0` and small generic real `z` the degree is not an integer, so `Z_ℓ = 0`. Vanishing on a real interval gives vanishing of the meromorphic germ.
4. Page 0 is constant in `s`, so it equals its limit `r ↓ 0`. Every tree edge carries `∫_0^r 2r_e⁴(…)dr_e/r_e = O(r⁴)`, and `l → 1`. The limit is (8): `Q(V+C_B) + ½(V+C_B, V+C_B)_0` for the bulk and `Q(I+C_I) + (V+C_B, I+C_I)_0` for a mark.
5. Every term of (8) with a counterterm is a strict pole polynomial: the counterterms are minus strict negative Laurent parts, and `Q` and the one-edge bracket do not produce a factor of `D` (one index per side, no free circuit). `Z` is holomorphic at `z = 0`. So the strict pole part of (8) is zero and `Z` equals the classical part.
6. Classical part: `QV + ½(V,V)_0 = 0` and `QI + (V,I)_0 = 0`. I checked the sign bookkeeping of INPUT:125–138: with `T = −¼(dA)² + K·∂c`, the bracket with the signs of (1) gives `(T,·)_0 = Q`; `T + V = −¼F² + K·s_gA − c*·s_g c` agrees with the bulk literal of `S:33–37`; then the two identities are `s_g`-invariance of `F²` and of the mark.

Premises this uses, and their status:

- P1. The flow (3) for the renormalized bulk and one mark, as germs at all levels and all `y` (analytic part base: `S:196–229`; graded HOLD at depth A in the row 2521 check, rows 2–18; not replayed here. The assembly from the release's recursion is checked in 3.5).
- P2. The page form (K), the scale rule (M) and holomorphy with the page-zero counterterm (`S:198–229`, claim 3; same status).
- P3. Holomorphy and bounds for a close with the multiplier `l` on the full regular child (INPUT:92, part 1). This is new in INPUT. It is the radial rule (H) of `S:153–181` with a different Gaussian polynomial and the tensor `δ` in place of `M`. I checked that the argument needs only Gaussian decay, polynomial tensor structure and the reflection in the fresh axis. I did not replay (H).
- P4. The interchange of two operations at `z ≠ 0` (INPUT:93, part 2), which makes (2)–(5) identities of germs. It rests on the Gaussian moment rule (A) of `S:57–62` and the remainder bounds (F), (G). Not replayed.
- P5. Smoothness of the page coefficients at `p = 0`, and a common punctured disc.
- P6. The marks are finite sums of products of covariant curvature jets (axes in the first four) contracted with invariant colour arrays, at every coupling (INPUT:27; `S:45`).

I found no failed step. The step that would break under a different subtraction is step 5: it needs a pure pole counterterm with open tensor slots. INPUT says so (INPUT:123).

### 4.2 A small exact case (my own, ARGUED: signs not tracked to the end)

Take one mark with order-zero literal `I_0` quadratic in `A` and transverse, and look at `𝒟U = 0` at order one on the word `(A, A, c)`. The terms are `Q` of the literal `I_1`, `Q` of the tree `V_1·C_{≤r}·I_0`, the `K → A` term, and `Δ_s(B_1, U_0)`, which carries the factor `l(k)`. With `C_{≤r}(k) = ∫_{−∞}^s bM = M(1−l)/P²` one gets `M·C_{≤r} = (1−l)·Π_T`. The identity `QV_1 = 0` moves `Q` from the external legs of the cubic vertex to its internal leg. The internal `K → A` piece then produces `(1−l(k))·V_1(A,c,K)·I_0`, which combines with the `l(k)` term to the classical `1·(V_1, I_0)_0`. The ghost piece vanishes by transversality of the Landau line. What is left is the classical identity `QI_1 + (V_1,I_0)_0 = 0`. So the multiplier `l` of `Δ_s` is exactly what the cutoff propagator needs. This is the content of `l̇ = −bP²` in (2), seen in one diagram.

### 4.3 The release states (6) at the physical level (CITED; statements read, build not replayed)

- `R0/YM/FVA2/O/Ward/Atoms.lean:42`, `climate`: `Agrees ((Φ G s).matCont (Pulse M y s) n) 0`. Here `Φ G s = rack (A0 G s 0) (B0 G s 0) (Wick.Q G 0) planeF` (line 15), `rack` is `R0/YM/MS/Heat/Build.lean:50`, `matCont K F = promote K.J F + ½ pairW K.C F F` (`R0/YM/MS/Heat/Signal.lean:29`), `K.J = Q.raise + orbit(B0)`, `K.C = boulevard(B0)`, `B0 = laplace(low(exp s))`, and `Pulse` is the renormalized bulk at `(y,s)` at level 0. So `climate` is `𝒲 = 0` on conserved words at `z = m = 0`.
- `Atoms.lean:47`, `whereM`: `(Φ G s).res (Pulse M y s) (readM M i y s) = 0`, with `res K F H = promote K.J H + pairW K.C F H`. This is `𝒟U = 0` for each Booked mark.
- `Atoms.lean:54, 56`, `square_full` and `derivative_identity`: `𝒟² = 0` and the commutation (5).
- The classical inputs are `wisdom : Council (pulseX G)` (`R0/YangMills/WilsonProof/NativeSupport/YM/MS/Motif/Alpha.lean:31`) and `moodQ : Emit.Trill (pulseX G) (linear (Mob G) V)` for a mark in the Gallery (`…/YM/MS/Mach/Pick.lean:48`).

These statements are at the physical level only. INPUT's (6) is at all levels. From §4 of INPUT on, only the physical level is used. INPUT does not cite these lemmas.

## 5. The product identity (9): INPUT §4

Claim (INPUT:143–146): at `z = m = 0`, `Ḟ_a = ℒF_a` and `𝒟F_a = 0`.

### 5.1 The flow (PROVED here from the three last-edge operations of `S:328–336`)

The row 2521 check left SPLUS (AH) OPEN (its row 39). INPUT rederives it (INPUT:148). My derivation: for a connected block, `∂_s K_S = JK_S + J(B,K_S) + Σ_{unordered splits} J(K_V, K_{S∖V})`. For `F_a = Σ_π Π_{S∈π} K_S`:

- `J(Π K_S) = Σ_S (JK_S)Π′ + Σ_{pairs} J(K_S,K_{S′})Π′`, because `J` is of second order and all blocks are even.
- A partition `π` with a chosen pair of blocks corresponds to exactly one partition `π′` (the pair merged) with a chosen unordered split of one block. So the split terms of the blocks are the pair terms of `J` on the product.
- `J(B, ΠK_S) = Σ_S J(B,K_S)Π′`.

So `∂_s F_a = JF_a + J(B,F_a)`. The normalization of the three block operations (half fees, orientation at a marked split, the phase) is base (`S:316–369`, HOLD at depth B in the row 2521 check, rows 19–25). Not replayed.

### 5.2 The Ward identity (CHECKED by me; logic complete given 5.1, (5), (6) and the short-end bounds)

`Z = 𝒟F_a` solves `Ż = ℒZ` by (5). By the order/rank induction each entry is constant in `s`. So it is enough that each entry tends to 0 as `s → −∞` at fixed momenta. `𝒟(ΠK_S) = Σ_S ±(𝒟K_S)Π′ + Σ_{pairs} Δ_s(K_S,K_{S′})Π′`.

- A partition with a block of two or more marks decays faster than any power of `r` (`S:358–367`), also after a free contraction with `q = X/r`.
- In the all-singleton partition `𝒟K_i = 0` by (6).
- The cross terms `Δ_s(K_i,K_j)` between two marks carry the phase `exp(i(x_i−x_j)·X/r)` against a Gaussian in `X` and factors with a power loss that does not grow with the number of `X`-derivatives. Integration by parts gives every power of `r`.

I found no failed step. The separation `x_i ≠ x_j` is used exactly here.

### 5.3 The release states (9) (CITED; statements read, build not replayed)

- `R0/YM/FVA2/O/Lives/Resp.lean:19–22, 37–41`: `nav` is `promote J + pairW C (gather M η)` (this is `𝒟`), `helm` is `promote P + pairW X (gather M η)` (this is `ℒ`), `Response X M η q` contains `vital n : Velocity (X n) (helm M η X n)` (the flow), and `Certified X M η q := Response X M η q ∧ nav M η X = 0`.
- `R0/YM/FVA2/O/Dust/Point.lean:29, 39`: `forget` (a `Response` that tends to 0 at `−∞` is 0) and `safe_Ward : Certified (plenum x U s) M P.η 0`. The file header says: "Full products satisfy the Ward condition exactly … a response tending to zero at t → -∞ actually vanishes identically. Prove the Ward closure by this argument".
- `R0/YM/FVA2/O/Seam/Timber.lean:34`, `firm (h : separable x) : Certified (thicket P M x R s) M P.η 0`, where `thicket` is the "full products (`plenum`), including correlations between marks".

This is the same statement and the same proof idea as INPUT §4. I did not check that `plenum` and the lane's `F_a` are the same object beyond their descriptions; SPLUS (W) and (21) are the lane's bridge, at the scope of the row 2521 check.

## 6. The direct tensor theorem: INPUT §5, eqs. (10)–(14)

### 6.1 The claimed tensor at order three, written out (my derivation; PROVED given (9), slot parity and the rank-one zero)

BRIEF asks for the tensor "at the stated order including earlier terms, projection and subtractions". INPUT states the order-three structure in words (INPUT:185). I wrote the identity out.

Read `𝒟F_a = 0` at order three on the word `(A_μ^b(0), c^e(q))`. It has ghost number one. The three kinds of term are:

1. `Q`. Only the replacement `A_ν(q) → i q_ν c(q)` reaches this word. The replacement `K(0) → −M(0)A(0)` is zero. So the term is `i q_ν F_3(A_μ^b(0), A_ν^e(q))`. This is (12).
2. The `Δ_s` close of `F_3`. The pairs of `Δ` are `(A,K)` and `(c,c*)`. So the close uses `F_3` on `(A, c, A, K)` and on `(A, c, c, c*)`. Both words have ghost number zero, rank four and dimension five (kernel: `W2531.close_words`).
3. `Δ_s(B_k, F_{3−k})`, `k = 1, 2, 3`. One line joins a bulk kernel and the marked kernel. The two outer slots are `A(0)` and `c(q)`. A rank-one kernel is zero by colour, for the bulk and for an invariant cluster. So each side keeps exactly one outer slot, and each side has rank two. A connected bulk kernel of order `k` has rank of the parity of `k` (kernel: `W2531.slot_parity`). So `k = 2`. There are two ways to place the outer slots:
   - bulk keeps `c(q)`: the bulk word is `(c(q), K_ν(−q))` and the marked word is `(A_μ(0), A_ν(q))`;
   - bulk keeps `A(0)`: the bulk word is `(A, A)` at zero momentum and the marked word is `(K(0), c(q))` at order one. `F_1(K, c)` is zero: both slots sit on the single vertex `K·[A,c]`, and its `A` line then ends on an order-zero cluster kernel of rank one, which is zero by colour.

So, with `B_2(c^e(q), K_ν^f(−q)) = i q_ν δ^{ef} β_2(q², s, y)` by covariance, the exact identity is

`i q_ν [ F_3(A_μ^b(0), A_ν^e(q)) + σ_1 β_2 · l(q) · F_1(A_μ^b(0), A_ν^e(q)) ] + σ_2 (Δ_s close of F_3)(A_μ^b(0), c^e(q)) = 0`.

Here `σ_1, σ_2 ∈ {+1, −1}` are fixed by the pair convention of INPUT:31–35. I did not track them; they do not matter below. Take `∂/∂q_ν` at `q = 0` and use `l(0) = 1`:

`F_3(A_μ^b(0), A_ν^e(0)) = −σ_1 β_2(0,s,y) F_1(A_μ^b(0), A_ν^e(0)) + i σ_2 ∂_{q_ν}[(Δ_s close of F_3)(A_μ^b(0), c^e(q))]_{q=0}`.

Reading:

- Earlier orders enter only through `β_2 · F_1`. `β_2` is the order-two `cK` kernel of the bulk. It is a polynomial in `s + y` and does not decay. `F_1(AA)(0)` decays by the order-one case of the same theorem. So no order-one or order-two constant can feed the order-three limit. Orders zero to two need no separate cancellation.
- The fluctuation interactions sit in `F_3` on the two rank-four words. INPUT bounds them by the same-order induction in decreasing rank.
- There is no projection in this statement. The MS subtractions are inside `B_2`, `F_1`, `F_3`.
- By slot parity the two-leg entry at order `n` is zero unless the total grade of the cluster has the parity of `n`. So order three is a real case only for odd total grade. INPUT's theorem has "no restriction on total grade parity" (INPUT:159); for its example INPUT notes "Their total grade is odd and order three is allowed by slot parity" (INPUT:413).

### 6.2 The first pass (CHECKED by me, every exponent re-derived)

Bound of exponent `γ` on a word of dimension `d`: (11). Claim: exponent `d − 3` on every nonempty word.

- Force, `d ≥ 3`. `J` close: kernel at rank two higher, exponent `(d+i+j) − 3`; multiplier `4 − i − j` (for `AA`: `b M` is `2r² e^{−X²} M(X)` in `X = rq`; for `cK`: `2r e^{−X²} i X² X`); measure `−4`. Sum `d − 3`. `J` bridge: `(a+i−4) + (b+j−3) + (4−i−j) = d − 3` with `a + b = d`. Kernel: `W2531.exponent_sums`.
- The bridged marked kernel has rank at least two (rank one is zero), so the bound for nonempty words applies to it. At lower orders the `AA` entry already has exponent `−1 = d − 3` by the induction.
- Integration from `0` to `s` at fixed physical momentum `e^{−s}P`: the force at time `v` is taken at the normalized argument `e^{v−s}P`. For `d > 3` this gives `e^{(d−3)s}`. For `d = 3` it gives one more power of `s`.
- `d = 2`: only `AA` (kernel: `W2531.dimension_two`). The force has exponent `−1`, so the limit exists. Whether it is zero is the question. Read (9) on `(A_μ^b(0), c^e(e^{−s}Q′))`. The `Q` term is (12), of size `e^{−s}|Q′|·|F_n(AA)|`. The `Δ_s` close has exponent `(2+3−3) − 4 = −2`. The cross term has exponent `(a+i−4) + (b+j−3) = −2` with `i + j = 3` (kernel: `W2531.ward_at_two`). Both bounds hold with one derivative in `Q′`. Differentiate at `Q′ = 0`: `e^{−s} F_n(A_μ(0), A_ν(0)) = O(poly · e^{−2s})`. So `F_n(A_μ^b(0), A_ν^e(0)) = O(poly(s,|y|) · e^{−s})`. This is (10).

This is the whole proof of (10). It uses: the flow, (9) at order `n` on one word, the bounds (11) at `s = 0`, the bulk exponent `d − 4`, and the rank-one zero.

### 6.3 The second pass (CHECKED by me)

Claim: exponent `d − 4` on every nonempty word.

- Ranks at least four have `d ≥ 4` (kernel: `W2531.dim_ge_rank`) and integrate as before with force exponent `d − 4`.
- Low words: ghost number zero, rank two or three, `d < 4`: `AA` (`d = 2`), `cK` (`d = 3`), `AAA` (`d = 3`). Kernel: `W2531.low_ghost_zero`.
- For these, the Taylor coefficients in the physical momentum up to degree `3 − d` converge as `s → ∞`: each physical derivative costs `e^{v}`, and `d − 4 + |α| ≤ −1` (kernel: `W2531.taylor_cut`). This defines a polynomial `L`. I checked that `F_n − L` has exponent `d − 4` with all normalized derivatives: the tail of each coefficient gives `e^{(d−4+|α|)s} · e^{−|α|s}`, and the derivatives of order `4 − d` are handled by integrating to `s` with the factor `e^{|α|(v−s)}`.
- By (10) the constant of `L` on `AA` is zero. So `L` is: a part linear in the two momenta on `AA`, a constant on `cK`, a constant on `AAA`.
- `QL = 0`. Read (9) on the ghost-number-one words of dimension `d′ ≤ 3`. These are `(A,c)` and `(A,A,c)` (kernel: `W2531.reading_words`). `QL` has exponent `d′ − 4`. The other terms have exponent `d′ − 5`: `Q` of the error, the `Δ_s` close, the `Δ_s` bridge (kernel: `W2531.exponent_sums`, last line). `L` does not depend on `s`. Divide by `e^{(d′−4)s}` and let `s → ∞` at fixed normalized momenta. So `QL = 0` as a polynomial identity at unrestricted momenta.
- On `(A_μ(p), c(q))`: `i q_ν L^{AA}_{μν}(p,q) − M_{μν}(p) L^{cK}_ν = 0`. At `q = 0`: `L^{cK} ∈ ker M(p)` for all `p`, so `L^{cK} = 0`. Then `q_ν L^{AA}_{μν}(p,q) = 0` for all `p, q`. The part linear in `p` is zero. The part linear in `q` is zero by the exchange symmetry of the two gauge slots. On `(A,A,c)`: `i q_ρ L^{AAA}_{μνρ} = 0`, so `L^{AAA} = 0`.

So (14) holds: `|F_{a,n}(s,y; A_μ^b(0), A_ν^e(0))| ≤ C(1+s+|y|)^b e^{−2s}`. On the empty word the force has exponent `−4`, so `F_n(∅) → m_{a,n}(y,x)` with error exponent `−4`.

### 6.4 Verdict on §5

HOLD. I found no failed step. Conditions: (9); the bounds (11) at `s = 0` (base, `S:106–181, 196–229, 338–369`); the bulk exponent `d − 4` (base, (P)); invariant films of a simple nonabelian algebra at separated points.

## 7. Exterior readings: INPUT §6 and §7

### 7.1 Transport (16) and reading (17) (CHECKED by me)

- (16) follows from the same last-edge argument as 5.1, applied to `a ∪ C`: a split where both sides meet `a` is a pair term of `J` on the finer partition; a split with one side inside the spectators gives `J(K_D, V_{C∖D})`. I checked it for `|C| = 1` and `|C| = 2` by writing the partitions.
- Zero short boundary: with a spectator present, every term has a block that joins two groups at separation of order one. It is rapidly small as `s → −∞`.
- Uniqueness of (16): induction on `|C|`, the order, then decreasing rank.
- (17): the blocks not used by `V_C` are exactly the partitions of `b∖C`. With `V = F_a` the sum is the full moment `A_y(a,b)`.

### 7.2 The shift rule (19) and the lemma (20) (CHECKED by me)

- (19): I checked the powers on one mark and on a product. Lengths scale by `ρ`, momenta by `1/ρ`, each free integral gives `ρ^{−2z}`, which moves `y` to `y − t`.
- With `E^ρ(s,y;e^{−s}P) = ρ^{d−e} E(s+t, y−t; e^{−(s+t)}P)`, the bound of exponent `d − H − 1` on `E` gives (20): `ρ^{d−e} · ρ^{−(d−H−1)} · e^{(d−H−1)s} = ρ^{H+1−e} e^{(d−H−1)s}`. For a comparison solution of weight `w` the same shift gives the factor `ρ^{w−e}` in front of its coefficient.
- The three ranges of `s`. `s < −t`: both scales are short, all terms are rapidly small after the phases are stripped block by block. `−t ≤ s ≤ 0`: keep `E^ρ` whole and integrate the phase `e^{±iξ·X/r}` of the first join by parts. `s ≥ 0`: every force has exponent at most `d − 1`, so nonempty words keep `d − 1 ≥ 0` and the empty word has the integrable exponent `−1`. At the empty word the first join itself is zero (it would need two rank-one kernels); only the close contributes.
- Result: `[ℛ_b[E^ρ]]_n = O((1+t)^L ρ^{H+1−e})`.

### 7.3 Eq. (15) (HOLD)

With `H = 3` and `E = F_x − m_a·1` (6.3), the lemma gives (15): `[u^n]{A_y(a,b;ρx,ξ) − A_y(a;ρx)A_y(b;ξ)} = O((1+t)^L ρ^{4−e})`. In the release's notation (`R0/MSOrdinaryOPE.lean:56–64`) this is the `exterior` inequality at horizon `h = 3` with `p(0,j,t,x) = [u^j]m_a(y−t,x)·1` and `p(w,·,·,·) = 0` for `w = 1, 2, 3`. The error there is `exp((e−h−1)t) = ρ^{4−e}`. The match is CHECKED by me against the source.

Sanity (ARGUED): this is the expected statement. The lowest gauge-invariant local operator after the unit has dimension four. A term at weight two would be an `A·A` output. (15) says there is none in this formal array.

### 7.4 The diagnostic of §7 (CHECKED by me; a conditional statement)

- If a first nonzero weight-two constant `C^{ab}_{μν}` existed at order `j`, the spectator `Σ conj(C^{ab}_{μν}) F^a_{τμ}F^b_{τν}` at `R e_τ` (`τ ≠ μ, ν`) would read `G′(R)² Σ|C^{ab}_{μν}|²`. I checked the three facts used: the curl kills the longitudinal part of the line; the two cross assignments cancel the factor `½`; `G′(R) ≠ 0`.
- So a nonzero constant would be seen by an invariant exterior spectator. It could not be a basis artifact inside the fixed scheme. INPUT states that a claim across schemes needs more (INPUT:277). I agree with that limit.
- By (10) no such constant exists on the allowed inputs. The control `½A_μ·A_μ` is seen by the same spectator. Its response `i q_μ` on `(A(0), c(q))` is CHECKED by me.

## 8. The extension: INPUT §§8–11

BRIEF's question is answered by §§1–7. §§8–11 go beyond it. INPUT labels the choice to continue ARGUED (INPUT:281). I checked them as claims of INPUT's RESULT line.

### 8.1 What I re-derived (depth B: each step in place, no second route)

- (21). The equation is right: for `V(s,y;p) = e^{(d−w)s} v(s+y, e^s p)`, `∂_s` at fixed `p` gives `(∂_v + P·∇_P + d − w)v`. The two solution formulas are right. For `c = j − m ≠ 0`: `(∂_v + c)Σ_l (−1)^l f^{(l)}/c^{l+1} = f`. For the remainder: `(∂_v + P·∇_P − m)h_> = −∫_0^∞ ∂_τ[e^{mτ} f_>(v−τ, e^{−τ}P)]dτ = f_>`, because `f_>` vanishes to order `m + 1` at `P = 0`.
- (22). `X_T = 𝒟H_T` solves the flow by (5), has weight `w_0 + 1`, has `𝒟X_T = 0`, and starts with `QT` at the top rank.
- (23), (24). With `K = Σ η_D K_D`, (9) for all spectator subsets gives the two identities for `B + K`. `𝒟_K` applied to the transported `H_T` solves (16) with first term `X_T` and zero short boundary. Uniqueness gives (24). At the empty word: `Q` gives zero; each cross term needs a rank-one bulk or spectator kernel, which is zero; the `Δ` close has exponent at most `−2`. So the reading of `X_T` is zero.
- (25), (26). The complex `R → R⁴ → R⁴ → R` with maps `p`, `p²I − pp^T`, `p^T` has: injective first map; middle kernel `= R·p` (if `Ma = 0` then `P a = p(p·a)`, and `P` is irreducible and does not divide `p`); cohomology at `A` = functionals on closed, divergence-free curvature jets; cohomology at `c` = the constant. The contracting homotopy on the free graded algebra then gives `L = I_0[p] + QT` at ghost number zero. This is the standard local cohomology of the free theory. My re-derivation found no gap.
- (28). The residual keeps both identities after each subtraction. The subtractions change no entry already treated: at order `n` they add `I_0[p]` and `QT` at the rank in hand, lower ranks at order `n`, and higher orders.
- `QL = 0` for each weight part of `L`: `Q` of the weight-`w` part has exponent `d′ − w − 1`, the other terms have `d′ − h − 2 < d′ − w − 1` for `w ≤ h`.
- (29) from (20) at `H = h`, (23), and the shift of the coefficients.
- §11, spanning. I re-derived the divisibility step: from `q_i a_j − q_j a_i ∈ (P)` and `q·a = 0` one gets `a = Mb`. Detection by polarization and the first-difference argument for uniqueness follow.

### 8.2 The interface readings (CHECKED by me against the release source)

I read the cited definitions. They say what INPUT says.

| INPUT statement | Release source read | Result |
|---|---|---|
| Vertices (INPUT:27, 125–135): `F = dA + u[A,A]`, `−¼F²`, `K·s_gA − c*·s_gc`, `s_gA = ∂c + u[A,c]`, `s_gc = −u[c,c]/2`, scalar source term positive | `R0/YM/MS/Motif/Pulp.lean:10–22` (`δ`, `F₀`, `cur`, `Sc`, `applyS`), `Receipt.lean:13–22` (`top3`, `top4`, `blazeV`, `χ`), `Channel.lean:13` (`phase`: −1 on the scalar channel), `Beat.lean:20` (`cape`) | match |
| A mark is a real combination of products of ordered covariant jets of curvature, contracted with a group-averaged colour array, at every coupling; jets on the first four axes | `R0/YM/MS/Mach/Plate.lean:18–21` (`Pole`, `Pole_leaf`), `Mark.lean:14, 27` (`wing`, `saint`), `Lifting/Brand.lean:11–13` (`ink`, `group`), `Pick.lean:11–13` (`Sentence`, `Gallery`, `Ele`), `Land.lean:12–14` (`Booked`) | match |
| `s_g` of a covariant jet is `u[jet, c]` | `Plate.lean:30`, `secret` | match (a release lemma) |
| Classical master equation for the bulk and each Gallery mark | `R0/YangMills/WilsonProof/NativeSupport/YM/MS/Motif/Alpha.lean:31` (`wisdom : Council (pulseX G)`), `…/Mach/Pick.lean:48` (`Ele.moodQ : Trill (pulseX G) (linear (Mob G) V)`), with `Council`, `Trill` at `R0/YM/MS/Vibe/Post.lean:27–28` and `BasisC` at `Vibe/Morse.lean:20` | release lemmas; statements read |
| Shell: symmetric Taylor tensors, antisymmetric, closed, divergence-free | `R0/YangMills/FreeFields.lean:20–27` (`OnShell`), `R0/YM/Maxwell/Shell.lean:18–52` | match |
| Radial potential `A_b(x) = Σ_a x_a f_{ab}(x)/(j+2)` and its inverse the curl | `R0/YM/Maxwell/Exterior.lean:130–161, 218–225` (`contracted`, `contracted_diag`, `curl_inverse`, `potential`) | match |
| Free evaluation: numerator `Σ_a x_a (x·∂)^j (dA)_{ab}`, denominator `(j+2) j!` | `R0/YM/FVA2/Position/Echo.lean:18–27` (`graft`, `slotDen`, `Ray`), `60–73` (`Prong`, `ramp_Jrad`, `many`) | match |
| Lift of a label polynomial; its order-zero value; the shell restriction | `Position/Browse.lean:49–63` (`Feed`, `seed`, `seed_p`, `stake`), `R0/YM/Maxwell/Equation.lean:46–67` (`reduceEq`, `jet_value`) | match |
| Basis films, bidegree, the basis of the sector | `R0/YM/MS/Theater/DataK.lean:12–41` (`Film0`, `cinema`, `stageM`, `Studio`, `film`), `Horizon.lean:18–38, 65–70` (`Indigo`, `Letters`, `bias_C`, `Daylight`), `R0/YM/FVA2/Press/Deck.lean:26–57` (`refineF`, `born`, `portDeck`) | match |
| The marks used by the public array; the reference `y` | `R0/YM/FVA2/Position/Table.lean:54–63` (`invoice`, `priceR`, `invoiceC`, `Plot`), `R0/YangMills/PerturbativeMatching/GraphCoefficients.lean:19–33, 43–49` (`msbarCorrelationForm`: `msbarLogScale = log 1 + (γ − log 4π)/2`; `graphCorrelation`) | match |
| Free covariance and Wick rule | `FreeFields.lean:58–75` (`green`, `rightCurl`, `curvatureKernel`, `taylor`, `covariance` with `(−1)^{q.1}`), `77–88` (`Pairing`, `wickMonomial`) | match |
| The exterior convention | `R0/MSOrdinaryOPE.lean:20–86` (`truncation`, `ExteriorExpansion`, `Valid`, `Determined`) | (29) has the form of `exterior`: `ρ^{w−e} = exp((e−w)t)`, error `exp((e−h−1)t)`, `p(w,j,t,x) = p_{w,j}(y−t,x)` |

Not read by me: `fullGraph` and the evaluator (`R0/YM/MS/Graphical/Panels` and below), `Theater.orbit`, `On.lifting`, `Labels` beyond what the files above show, `N/Geometry`, `N/MatrixGauge`, `Gauge/Colors`, `N/PerturbativeMatching/{Correlations, OperatorProducts}`.

### 8.3 What I did not verify to proof standard in §§8–11

- The uniformity claims that the release's `ExteriorExpansion` needs: one bound `D` on the degree in `t` for all `x` (`polynomial`), continuity in `x` (`continuous`), the compact bounds (`bound`), and the uniform constants in `exterior`. INPUT argues them in a few sentences (INPUT:361, 404). I checked the mechanism. I did not track the constants.
- The equality of the lane's moment series `A_y(a;x)` with the release's `graphCorrelation`. This is SPLUS (21) and (W), base, at the scope of the row 2521 check.
- That the construction (16) exists "for any individual origin solution (18) of positive integer weight" (INPUT:259). I checked the estimate that gives it. I did not write the induction out.

### 8.4 The release has formal counterparts of §§8–11 (CITED by name; not read)

`R0/YM/FVA2/O/Tune/Winner.lean:47` (`X_closed`: for a `Certified` family the leading coefficient is `Q`-closed), `R0/YM/FVA2/O/Hue/Steps.lean:60` (`convert_x`), `R0/YM/FVA2/O/Hue/Hill.lean` (`PH_C`, `usesC`: a total output is a physical part plus `nav` of a response). I saw these by search only. I did not read them. They show that the extension follows a route the release also takes. I make no claim about what they prove.

### 8.5 Verdict on §§8–11

- §8 (21)–(24): HOLD at depth B, given §§2–6.
- §9 (25)–(26) and the compatibility paragraph: HOLD at depth B. The interface statements are premises of INPUT (INPUT:23); the cited definitions match.
- §10 (27)–(29): HOLD at depth B for the construction and the form of (29), given §§2–9. The uniformity bookkeeping is at depth C (8.3).
- §11: the free rule, spanning, detection and the uniqueness of the physical polynomials HOLD at depth B. The last paragraph (INPUT:404), which states that (29) and uniqueness give the release's `Valid` and `Determined` for the public array, is OPEN at my depth: no failed step; it rests on 8.3. One check at this depth should not make it a base for later proofs.

## 9. Section 12 of INPUT, and the links to the physical field claim

### 9.1 The symmetry example (CHECKED by me)

- Marks `F_{01}·F_{01}` at `0` and `F_{01}·[F_{02},F_{03}]` at `e_0`. Reflect an axis `k ∈ {1,2,3}` that the two outer axes miss. `F_{0k}` changes sign and the other `F_{0j}` do not. Each of `1, 2, 3` occurs once in the triple. So the second mark changes sign and the first does not. The positions and the two outer components are fixed. So the component is its own negative at every finite `s`.
- This is a second derivation of a zero, at every order, for one cluster and for outer axes that leave one of `1, 2, 3` free. It is independent of the Ward chain. It is weak: it does not test a generic cancellation, and INPUT says so (INPUT:415).
- INPUT did not evaluate any order-three coefficient exactly on a small case. BRIEF asked for "a cheap falsifier". The falsifier that ran is structural: the noninvariant control and this example. That meets the letter of BRIEF. It is not a numerical or exact test of the theorem.

### 9.2 The links from the formal coefficient to a physical field claim

| Link | Status |
|---|---|
| (a) Renormalized kernels of the release at finite `s`, all levels: flows, pages, scale rule | Base. Used at the scope of the row 2521 check. Not replayed (task). |
| (b) Master identities (6) and product identity (9) | HOLD here (sections 4, 5), given (a). Statement-level second path: release `climate`, `whereM`, `safe_Ward`, `firm`. |
| (c) Two-leg tensor zero, (10) and (14) | HOLD here, given (a), (b). This answers BRIEF. |
| (d) Exterior bound (15): no output at weights one to three in the formal array | HOLD here, given (a)–(c). |
| (e) All finite horizons, (29), and the release's `Determined` | 8.5: (29) HOLD at depth B; `Determined` OPEN at my depth. |
| (f) Formal coefficient `→` measured correlations of one nontrivial theory | Not addressed by INPUT. INPUT says so (INPUT:424). OPEN, and outside this run. |
| (g) Other schemes | Not addressed. INPUT says so (INPUT:277, 424, 488). |
| (h) Mass gap, band endpoint, named-coupling lemma | None. INPUT says so (INPUT:424). |

So the result is an identity of formal coefficients in one fixed scheme. It is an ingredient of (S) in the sense in which the row 2521 check uses the word (its lines 55–69, item 5: "identities between coefficients of formal series. An ingredient of (S)"). It bears on a constructed theory only through link (f), which is open. It says nothing on (G). I did not read the contract text that defines (S) and (G).

## 10. Lean record (FINISH 13 (e): what the kernel checked, and nothing more)

Place: the Mac mini, my own folder `~/ym4d-runs/check-2531/`. Copies of the sources and logs: `~/ym4d-lead/check-2531/work/lean/` (`Pair.lean`, `Words.lean`, `Extra.lean`, `run.sh`, `logs/`, `author-rerun/`). Lean 4.36.0, commit `611c117…` as printed by the toolchain. Command, through the guard script `run.sh`:

```sh
ELAN_TOOLCHAIN=leanprover/lean4:v4.36.0 nice ~/.elan/bin/lean -j1 -M 4000 <file>
```

`run.sh` reads `memory_pressure` first and refuses to start under 40 percent free. It stops the job above 2.5 GB resident memory or above a time cap. No `native_decide`, no `sorry`, no `decide +kernel` in my three files. Every theorem is followed by `#print axioms`.

| File | sha256 | Free memory before the run | Result |
|---|---|---|---|
| `Pair.lean` | `9725eed86eee91906a5f4dc3e6369664dc6dec4483b2974aac09fe1a8f1be690` | 71% | exit 0, 11 s, peak 0.89 GB |
| `Words.lean` | `929ca40537bbbf5103bf267092b03e9769593f6a463b2f42e90d8205721c12ad` | 73% | exit 0, 1 s |
| `Extra.lean` | `d2da5c202858e6874f23725c75240bcaf5b36d5a823159a4360d6768e5620fe2` | 75% | exit 0, 1 s |

### 10.1 `Pair.lean`: the algebra of eq. (2) in dimension four

Encoding. This is not the author's encoding. `Ward.changed_coeff` and `Contract.derive` add coefficient tables that the author reduced by hand ("after `M² = PM`"). My file holds the three 10×10 matrices themselves, with the entries of the release tables (section 3.1): `T` for `Q`, `Jh` for `J/b`, `Dh` for `Δ/l`. Index 0–3 = `A`, 4 = `c`, 5–8 = `K`, 9 = `c*`. Numbers are Gaussian integers. A signed integer is a pair of naturals `(p, n)` with value `p − n`, so that plain `decide` can evaluate. `LQ L q a b` is the value of `L∘Q` on the ordered pair `φ_a(q)φ_b(−q)`: `Σ_k T(q,a,k)L(q,k,b) + (−1)^{|a|}Σ_k T(−q,b,k)L(q,a,k)`.

Statements the kernel checked. Each is an equality of booleans computed from these definitions, at three fixed momenta: `ptA = (B, B⁶, B³⁶, B²¹⁶)` with `B = 1000`; `ptB = (B, B⁷, B⁴⁹, B³⁴³)` with `B = 10007`; `ptC = (3, −5, 7, −11)`.

- `pair_JQ`: at the three points, for all 100 ordered pairs `(a,b)`: `LQ Jh q a b = −P²·Dh q a b`. This is `[J,Q] = Δ̇` after division by `b`, with `l̇ = −bP²`.
- `pair_DQ`: at the three points, for all pairs: `LQ Dh q a b = 0`. This is `QΔ + ΔQ = 0`.
- `Q_square`: at the three points, for all `(a,b)`: `Σ_j T(q,a,j)T(q,j,b) = 0`.
- `pair_symmetry`: at the three points: `L^{ab}(q) = (−1)^{|a||b|}L^{ba}(−q)` for `L = Jh` and `L = Dh`.
- `control_ghost_line`: with the sign of the two ghost lines of `J` reversed, the equality of `pair_JQ` is false at each of the three points.
- `control_source_sign`: with the `(c,c*)` entries of `Δ` set to `+1`, the equality of `pair_DQ` is false at each of the three points.

Verbatim output (`logs/Pair.log`):

```text
'C2531.pair_JQ' does not depend on any axioms
'C2531.pair_DQ' does not depend on any axioms
'C2531.Q_square' does not depend on any axioms
'C2531.pair_symmetry' does not depend on any axioms
'C2531.control_ghost_line' does not depend on any axioms
'C2531.control_source_sign' does not depend on any axioms
exit=0 seconds=11 peak_rss_kb=885808
```

From the points to the polynomial identities (PROVED here on paper; not in Lean).

Lemma K. Let `F ∈ ℤ[q_0,…,q_3]` have degree at most `g − 1` in each variable and coefficients of absolute value at most `H`. Let `B ≥ H + 1` be an integer. If `F(B, B^g, B^{g²}, B^{g³}) = 0` then `F = 0`.

Proof. The monomial `q^e` goes to `B^{N(e)}`, `N(e) = Σ e_k g^k`. The digits `e_k < g` make `N` injective. If `F ≠ 0`, let `N*` be the largest exponent with a nonzero coefficient. Then `|F(…)| ≥ B^{N*} − H·(B^{N*} − 1)/(B − 1) ≥ B^{N*} − (B^{N*} − 1) > 0`. ∎

Bounds for the four identities. The entries of `T` have degree at most 2 in each variable and at most 3 monomials, with coefficients `±1`. The entries of `Jh` have degree at most 3 and at most 4 monomials, with coefficients `±1`. A row of `T` has at most 4 nonzero entries. So each entry of `LQ Jh + P²·Dh` has degree at most 5 in each variable and coefficients of absolute value at most `4·3·4 + 4·3·4 + 16 = 112`. The other three identities have smaller bounds. The real and imaginary parts are integer polynomials. Lemma K with `g = 6`, `H = 112`, `B = 1000` applies at `ptA`.

So: `pair_JQ`, `pair_DQ`, `Q_square` and `pair_symmetry` at `ptA`, with Lemma K, give the four identities as polynomial identities in dimension four. `ptB` and `ptC` are redundant. The two controls need no lemma: one nonzero value shows that the altered identity fails.

What this does not cover. Dimension `D ≠ 4`: there the proof is the hand derivation of 3.2, which holds in every dimension. The reading of a pair of naturals as a signed integer and of `LQ` as the commutator on pairs is by inspection of the definitions. The scalars `b`, `l` and the relation `l̇ = −bP²` are outside the file (3.1).

Guides (not proof steps): `~/ym4d-lead/check-2531/work/pair_algebra_guide.py` checks the same four identities with exact integers on full grids in dimensions 2 to 6 (`n=4`, grid `{−2..2}⁴`: 62500 entries, 0 failures; `n=2`: 900, 0; `n=3`: 8000, 0; `n=5`, grid `{−1,0,1}⁵`: 34992, 0; `n=6`, grid `{0,1}⁶`: 12544, 0; log `work/pair_algebra_guide.log`). `work/kron_guide.py` evaluates the three points of the Lean file (identities true, both controls false; log `work/kron_guide.log`).

### 10.2 `Words.lean`: the species table, the low words, the exponent sums

Statements the kernel checked (letters `0 = A, 1 = c, 2 = K, 3 = c*`; dimensions `1,1,2,2`; ghost numbers `0,1,−1,−2`; a word is a nondecreasing list):

- `word_counts`: there are 10, 20, 35 words of rank 2, 3, 4.
- `dim_ge_rank`: every word of rank 2, 3, 4 has dimension at least 2, 3, 4.
- `low_ghost_zero`: the words of ghost number 0, rank 2 to 4 and dimension at most 3 are exactly `AA`, `cK`, `AAA`.
- `dimension_two`: the words of ghost number 0 and dimension 2 (rank 2 or 3) are exactly `AA`.
- `reading_words`: the words of ghost number 1, rank 2 to 4 and dimension at most 3 are exactly `Ac`, `AAc`.
- `pair_table`: `AA` and `cK` have ghost number 0 and dimensions 2, 3; `AK` and `cc*` have ghost number −1 and dimension 3.
- `close_words`: `(A,A,c,K)` and `(A,c,c,c*)` have ghost number 0 and dimension 5.
- `charge_table`: `Q` raises the ghost number by one on `A→c`, `K→A`, `c*→K`; `dim(source) + 1 − dim(target)` is 1, 2, 1.
- `exponent_sums`: for all integers `d, a, b, i, j`: the four sums of 6.2 and 6.3 equal `d−3`, `a+b−3`, `d−4`, `a+b−4`; and for `i + j = 3` the `Δ` sums equal `d−4`, `a+b−4` (first pass) and `d−5`, `a+b−5` (second pass).
- `ward_at_two`: `(2+3−3)−4 = −2`, and `(a+i−4)+(b+j−3) = −2` when `a+b = 2`, `i+j = 3`.
- `taylor_cut`: `k ≤ 3−d → d−4+k ≤ −1`.
- `splits_at_three`: the pairs `(n_B, n_F)` with `n_B ≥ 1`, `n_B + n_F = 3`, both under 4, are exactly `(1,2), (2,1), (3,0)`.
- `slot_parity`: if `r + 2E = 3n_1 + 4n_2` then `r ≡ n_1 + 2n_2 (mod 2)`.

Ranks above four need no enumeration: each letter has dimension at least one, so a word of rank `k` has dimension at least `k > 3`. That sentence is on paper.

Verbatim output (`logs/Words.log`):

```text
'W2531.word_counts' does not depend on any axioms
'W2531.dim_ge_rank' does not depend on any axioms
'W2531.low_ghost_zero' does not depend on any axioms
'W2531.dimension_two' does not depend on any axioms
'W2531.reading_words' does not depend on any axioms
'W2531.pair_table' does not depend on any axioms
'W2531.close_words' does not depend on any axioms
'W2531.charge_table' does not depend on any axioms
'W2531.exponent_sums' depends on axioms: [propext, Classical.choice, Quot.sound]
'W2531.ward_at_two' depends on axioms: [propext, Classical.choice, Quot.sound]
'W2531.taylor_cut' depends on axioms: [propext, Quot.sound]
'W2531.splits_at_three' does not depend on any axioms
'W2531.slot_parity' depends on axioms: [propext, Quot.sound]
exit=0 seconds=1 peak_rss_kb=112
```

These are bookkeeping facts. They decide nothing about kernels, limits or integrals.

### 10.3 Failures in my own Lean work

1. First design of `Pair.lean`: the identities by plain `decide` over the grid `{−2,…,2}⁴` (625 momenta) with `Int` arithmetic. The elaboration did not finish. I stopped the job after about 4.5 minutes. Its resident memory was then about 7.2 GB: the flag `-M 4000` did not hold it. Free memory read 70 percent after the stop. The run gave no result and no log lines. I then wrote the guard script and the present design (three points and Lemma K).
2. The first guarded run of the present `Pair.lean` passed but printed a warning for each theorem: the exponent 343 was over the elaborator's folding threshold. I added `set_option exponentiation.threshold 512` and ran again. The record above is the second run.
3. The first run of `Words.lean` failed at one theorem: `omega` did not accept a goal with a quantifier inside a conjunction. Lean's error recovery printed `'W2531.ward_at_two' depends on axioms: [propext, sorryAx, Classical.choice, Quot.sound]` and exit 1 (`logs/words-error.log`). That run supplies no proof. I restated the theorem with the variables as hypotheses and ran the whole file again. The record above is that run.

### 10.4 The author's three files, run again (a second execution; not an independent check)

Copies of `Ward.lean`, `Contract.lean`, `Reflect.lean` from `LANE/ym4d-plan-2524/U-2530/` (sha256 `e97b4712…`, `63c175a1…`, `cfc42bbc…`), run in `~/ym4d-runs/check-2531/author/` with 73 percent free memory. Each exits 0. The 22 axiom lines are identical to INPUT:462–483 (`work/lean/author-rerun/*.log`). Five of the 22 use `decide +kernel` (`Ward.changed_coeff`, `Contract.derive`, `Contract.wrong_ghost`, `Reflect.test`, `Reflect.insensitive`). BRIEF-2530's footer allows that form. By `diff`: INPUT:462–483, the author's three logs, the lead's three rerun logs and my rerun have the same 22 axiom lines. Also as INPUT:444–450 says: `ward1.log` equals `ward.log` byte for byte, and `contract-error.log` has the two `sorryAx` lines. The author's memory records read 79 percent free. INPUT's own description of the scope of these files (INPUT:438–442) is accurate: they check finite tables and arithmetic, and "None of the Lean files formalizes the analytic estimates, the Lie and jet arguments, or the full cancellation theorem."

### 10.5 `Extra.lean`: the reflection example and the bookkeeping of the extension

I added this file after the register was written, so that every finite check of the author has a counterpart in my own encoding (10.6). It changed no verdict. The headers of `Pair.lean` and `Words.lean` still say "file 1 of 2" and "file 2 of 2"; I left them, so that their hashes stay those of the runs recorded above.

Statements the kernel checked. A mark is a list of index pairs: `mark1 = F_{01}·F_{01}`, `mark2 = F_{01}·[F_{02},F_{03}]`, `mark3 = F_{01}·[F_{12},F_{20}]`. `occ k m` counts the index slots of `m` equal to the axis `k`. A reflection of the axis `k` multiplies the product by `(−1)^{occ k m}`. An axis `k` is admissible for the outer axes `μ, ν` if `k ≠ 0`, `k ≠ μ`, `k ≠ ν`.

- `reflection_test`: for each of the 16 pairs `(μ, ν)` there is an admissible `k` with `occ k mark1` even and `occ k mark2` odd.
- `reflection_blind`: for `k = 1, 2, 3`: `occ k mark1` and `occ k mark3` are both even.
- `occurrences`: the counts for `k = 1, 2, 3` are `(2,0,0)` for `mark1`, `(1,1,1)` for `mark2`, `(2,2,0)` for `mark3`.
- `grades`: `mark1` has 2 factors and `mark2` has 3; the sum is odd; twice the numbers are 4 and 6.
- `control_value`: `2 / 2 = 1` in the naturals.
- `empty_force`: `(0+i+j−4)+(4−i−j)−4 = −4`.
- `shift_powers`: `(d−e)−(d−H−1) = H+1−e`, `−(w−e) = e−w`, `−(H+1−e) = e−H−1`.
- `horizon_force`: for `i+j = 3`, `a+b = d`, `w ≤ h`: the close and bridge sums with saving `h+1` equal `d−h−1`; the three terms of the Ward reading equal `d−h−2`; and `d−h−2 < d−w−1`.
- `taylor_h`: `k ≤ h−d → d−h−1+k ≤ −1`, and `h−d < k → 0 ≤ d−h−1+k`.
- `q_cost`: `(d+a−w)−(a+1−a′) = (d+a′)−w−1`.
- `rank_bridge`: for `i ≤ n`: `(r+2(n−i))+(2+2i)−2 = r+2n`.
- `long_range`: for `w ≥ 1`, `d ≥ 1`: `d−w ≤ d−1`, `0 ≤ d−1`, `(0+3−1)−4 = −2`.
- `empty_long`: `(0+i+j−1)+(4−i−j)−4 = −1`.

What the first two say about the example is by inspection: the positions `0, e_0` are fixed when `k ≠ 0`, the outer components are fixed when `k ∉ {μ, ν}`, and the whole diagram then changes by the product of the two mark signs. That reading is my 9.1. It is not in Lean.

Verbatim output (`logs/Extra.log`; the file ran twice, the first time without the last theorem, log `logs/extra-run1.log`, exit 0):

```text
'X2531.reflection_test' does not depend on any axioms
'X2531.reflection_blind' does not depend on any axioms
'X2531.occurrences' does not depend on any axioms
'X2531.grades' does not depend on any axioms
'X2531.control_value' does not depend on any axioms
'X2531.empty_force' depends on axioms: [propext, Quot.sound]
'X2531.shift_powers' depends on axioms: [propext, Classical.choice, Quot.sound]
'X2531.horizon_force' depends on axioms: [propext, Classical.choice, Quot.sound]
'X2531.taylor_h' depends on axioms: [propext, Classical.choice, Quot.sound]
'X2531.q_cost' depends on axioms: [propext, Quot.sound]
'X2531.rank_bridge' depends on axioms: [propext, Quot.sound]
'X2531.long_range' depends on axioms: [propext, Classical.choice, Quot.sound]
'X2531.empty_long' depends on axioms: [propext, Quot.sound]
exit=0 seconds=1 peak_rss_kb=112
```

### 10.6 The author's 22 theorems against my own checks

| Author's theorem | What it states | My counterpart |
|---|---|---|
| `Ward.charge_degree` | `Q` raises ghost number by one, changes parity, and has the right momentum degree on `A`, `K`, `c*` | `W2531.charge_table` |
| `Ward.pair_degree` | ghost number and dimension of the pairs of `J` and `Δ` | `W2531.pair_table`; the parity of each field is by inspection of the species table |
| `Ward.changed_support`, `Ward.changed_coeff`, `Ward.lap_charge`, `Contract.derive` | support and coefficients of `[J,Q]` and of `QΔ + ΔQ` on pairs, from tables reduced by hand | `C2531.pair_JQ`, `C2531.pair_DQ`, on the full matrices, with Lemma K |
| `Contract.wrong_ghost` | the identity fails with the ghost sign reversed | `C2531.control_ghost_line` (and `control_source_sign`, which the author has no counterpart of) |
| `Ward.low_pairs`, `Ward.low_triples` | the ghost-number-zero words of dimension at most three | `W2531.low_ghost_zero`, `dimension_two` |
| `Ward.scale_table`, `Ward.two_slots` | exponent sums of the two passes | `W2531.exponent_sums`, `ward_at_two`, `X2531.empty_force` |
| `Ward.earlier_at_three` | the splits at order three | `W2531.splits_at_three` |
| `Ward.control` | `1 + 1 = 2`, `1 ≠ 0` | `X2531.control_value` |
| `Contract.q_shift`, `odd_force`, `taylor_cut`, `homotopy_decay`, `rank_step`, `short_and_long` | degree separations of §§6, 8 to 10 | `X2531.q_cost`, `horizon_force`, `taylor_h`, `rank_bridge`, `long_range`, `empty_long`; `W2531.taylor_cut`. `homotopy_decay` (`w−d−k−(w−d+1−k) = −1`; `w−d < k → w−d−k ≤ −1`) I checked by hand only |
| `Reflect.test`, `Reflect.insensitive`, `Reflect.odd_grade` | the example of §12 | `X2531.reflection_test`, `reflection_blind`, `occurrences`, `grades` |

A caution on what this table is worth. The arithmetic statements are simple, and two encodings of a simple statement do not differ much. The independent content is in two places: `Pair.lean` works on the full matrices of the release's tables, where the author's files work on tables reduced by hand; and each statement was matched by me to the step of the proof that uses it (sections 3, 6, 8, 9).

## 11. Register

Verdicts. HOLD: I verified the claim at its stated scope under the listed premises. OPEN: not verified to that standard; no failed step found. FAIL: a step is wrong. There is no FAIL row.

Depth. I read INPUT in full before I derived anything, so no derivation here is blind. A: re-derived by me in full, and in addition one independent element: a second derivation, a kernel computation in my own encoding, or a second data path (the release's own source or its own statement of the same fact). B: re-derived by me step by step on INPUT's route; no independent element. C: read and partly tested. "read": a statement about the record, verified by reading the cited files. HOLD is given only at depth A or B, or for a "read" row.

"Base" means: a statement of SPLUS or of the release that INPUT imports. I did not replay any base statement (the task forbids it). Its status is that of the row 2521 check, which a model of my own family wrote; I use it as a pointer to status, not as evidence. A HOLD that rests on the base says "rel. base".

The line numbers are those of `LANE/library/plan-2524-U-astra63.md` at sha256 `3f5818b2…c737b5` (488 lines).

| # | INPUT lines | Claim | Verdict | Depth | Premises, reasons, strongest statement that survives |
|---|---|---|---|---|---|
| 1 | 7 | Keep question U; a zero in a gauge-fixed coefficient gives no positivity or gap | — | — | A judgment (ARGUED), not a mathematical claim. The scope sentence is correct. |
| 2 | 9 | Predeclared falsifier and its criterion | HOLD | B | The criterion was fixed before the proof and it is sound: only a nonzero limit on admissible data after all subtractions refutes. It ran as an analysis (rows 4–6), not as an evaluation. True and weak. |
| 3 | 11 | Summary: yes at every finite order; `O((1+s+\|y\|)^L e^{−2s})` | HOLD (rel. base) | B | Rows 9–27. |
| 4 | 17 | At `u³λ²` the free-background argument drops one fluctuation interaction | HOLD | B | Counting verified (12.2). Scope: the argument of S:745–798 as written. S:798 and S:883 already say it. Not a counterexample. Not a statement about background-field methods in general. |
| 5 | 19 | Diagonal tests suffice for an invariant colour tensor | HOLD | B | `ad_{TX} = T ad_X` is skew and symmetric, so zero; the centre is zero. |
| 6 | 21 | Control `½A_μ·A_μ`: two-leg value 1 at every `s`; response `i q_μ` on `(A(0), c(q))`; no odd close available | HOLD | B | The control has no ghost or antifield slot. "Neither control is a counterexample": correct. |
| 7 | 15, 23 | Imports: S ranges "at C's HOLD scope"; interface names as premises; "PROVED" means relative to these inputs | HOLD | read | I matched the cited S ranges with rows 2–26 of the row 2521 check: all are HOLD there (A or B). INPUT uses none of that check's OPEN rows 27–30, 34, 37–44. One omission in the list: INPUT:273 and INPUT:386 also use S:435–451 ((X), row 26 of that check); the list at INPUT:23 stops at S:425. (X) is elementary and I recomputed it (12.5). The release build is certified by nobody here. |
| 8 | 25–27 | Conventions: order of limits (`z → 0` at fixed `s, y`, then `s → ∞`); species table; vertices; marks | HOLD | A | Vertices and marks compared with the release (8.2). Colour and group files not read. |
| 9 | 31–57 | Pair conventions; (1); (2) | HOLD | A | 3.1–3.4, 10.1. Source match, hand derivation in every dimension, kernel in dimension four, release lemmas `identity`, `partner`, `no_raise`. |
| 10 | 59–64 | (3): flows of the renormalized bulk and one mark, as germs at all levels | HOLD (rel. base) | B for the assembly; the strip statement is base | 3.5. The analytic statement is base (S:215: the last edge acts on the full renormalized children; the pole part does not depend on the upper length). Not replayed. The assembly with its fees I checked against the release's `Graphical/{Diagram, Enumeration, Ladder, Lines, Block}` and `Dock/Recipes`. The rank bounds `2+2n`, `h+2n` are those of `rankRoom`. |
| 11 | 66–84 | (4), (5) and the exponential identities | HOLD | A | 3.5. Formal algebra. |
| 12 | 86 | The exponential notation as coefficient identities; unit pivots | HOLD | B | Bookkeeping of momentum constraints; no failed step. |
| 13 | 90–92 | Part 1: a close with multiplier `l` on the full regular child is holomorphic with polynomial bounds | HOLD (rel. base) | B | It is the base's rule (H), (I) (S:153–181) with another Gaussian polynomial and the tensor `δ`. The base states (H) for any holomorphic, smooth, polynomially bounded child of the reflection type. (H), (I) not replayed. |
| 14 | 93–95 | Part 2: two operations at nonzero regulator commute on germs | HOLD (rel. base) | B | The least verified load-bearing step of the U chain. My reading: each close equals the continued Gaussian contraction passed through the child functionals (base method); the Gaussian rule (A) is symmetric in the order; positive lengths of the new lines give absolute bounds. I built no second route. Second path at statement level only: release `climate`, `whereM`, `derivative_identity`. |
| 15 | 99–110 | (6) stated; induction on order and rank; page form (7) | HOLD (rel. base) | B | 4.1 steps 1–2. Exponents re-derived. Premises P1–P6 of 4.1. |
| 16 | 112 | Pages separate in `y`; a nonzero page `ℓ > 0` would be homogeneous of non-integer degree | HOLD | B | 4.1 step 3. Elementary. Needs the regulator present: at `z = 0` the argument is empty, as INPUT:420 says. |
| 17 | 114 | Page zero equals its limit `r ↓ 0`; only literals and root counterterms survive; `l → 1` | HOLD (rel. base) | B | 4.1 step 4. `C_{≤r} = M(1−l)/P² = O(r⁴)` at fixed momentum. |
| 18 | 116–123 | (8); every counterterm term is a strict pole polynomial; holomorphy kills it | HOLD (rel. base) | B | 4.1 step 5. Uses the open-slot pole prescription and one index per side in the bracket. Would fail for a self-trace; INPUT:123 says so. |
| 19 | 125–138 | Classical part, with signs; `s_g`; the mark identity at arbitrary momenta | HOLD | A | 4.1 step 6; vertices read in the release; release lemmas `wisdom`, `moodQ`, `secret` state the same. |
| 20 | 142–148 | (9), first identity: `Ḟ_a = ℒF_a` | HOLD (rel. base) | A | 5.1: partition combinatorics derived by me. The three block operations are base (S:316–369; depth B in the row 2521 check). This replaces SPLUS (AH), which that check left OPEN. |
| 21 | 150 | (9), second identity: `𝒟F_a = 0` | HOLD (rel. base) | B | 5.2. Uses separation of the points exactly once. Release `safe_Ward`, `firm` state the same. |
| 22 | 154–166 | (10) stated; bound (11) at `s = 0`; bulk exponent `d−4`; rank one zero; rank bound | HOLD (rel. base) | B | (11) at `s = 0` and the bulk exponent are base. Rank-one zero and the rank bound verified. |
| 23 | 168–172 | First pass, `d ≥ 3` | HOLD | B; finite parts A | 6.2; kernel `exponent_sums`. |
| 24 | 174–183 | `d = 2`: (12); exponents `−2`; (10) | HOLD | B; finite parts A | 6.2; kernel `dimension_two`, `ward_at_two`. |
| 25 | 185 | Order three: splits `(1,2), (2,1), (3,0)`; the close acts on the interacting rank-four answer; no earlier weight-two subtraction survives | HOLD | A | 6.1. Sharper: on the reading word only `(2,1)` contributes, through `β_2 · F_1`. |
| 26 | 187–202 | Second pass; (13); `QL = 0`; `L = 0`; (14) | HOLD | B; finite parts A | 6.3; kernel `low_ghost_zero`, `reading_words`, `taylor_cut`. |
| 27 | 204 | Empty word: `F_n → m_{a,n}`, error exponent `−4` | HOLD (rel. base) | B | The identification with the separated moment is base (S:371–418). |
| 28 | 208–214 | (15) | HOLD (rel. base) | B | 7.3. Form matches `MSOrdinaryOPE.lean:56–64` at `h = 3`. |
| 29 | 216–230 | (16), (17) | HOLD | B | 7.1. |
| 30 | 232–253 | (18), (19), (20); statement of the lemma | HOLD | B | 7.2. |
| 31 | 255–259 | Proof of the lemma in three ranges of `s` | HOLD (rel. base) | B | 7.2. Constants not tracked. Uses (T), (P), (U) of the base. |
| 32 | 261 | Application with `H = 3` | HOLD | B | 7.3. |
| 33 | 263–277 | §7: a nonzero weight-two constant would be read as `G′(R)²Σ\|C\|²`; scheme changes need more | HOLD | B | 7.4. Conditional statement. Uses (X) (S:435–451), recomputed in 12.5. The same spectator as S:738. |
| 34 | 281 | Reason to continue past U | — | — | ARGUED judgment. |
| 35 | 283–294 | Auxiliary solutions; (21) | HOLD | B | 8.1: both solution formulas verified by direct computation. |
| 36 | 296–300 | (22) | HOLD | B | 8.1. |
| 37 | 302–318 | (23), (24): exact terms have zero exterior reading | HOLD (rel. base) | B | 8.1. |
| 38 | 322–343 | (25), (26): local cohomology of the free complex | HOLD | B | 8.1. |
| 39 | 345–347 | Compatibility with the release's shell, radial section, lifts and basis | HOLD | B | 8.2: the cited definitions read and matched. The lift and basis lemmas of the release are premises (INPUT:23). |
| 40 | 351–361 | (27), (28); the induction; uniform degree in `y`, smoothness in `x` | HOLD (rel. base) / OPEN | B / C | Construction and (28): HOLD at B. Uniformity sentences (INPUT:361, last three sentences): depth C, OPEN. |
| 41 | 363–376 | `QL = 0` per weight; subtraction changes no treated entry; (29) | HOLD (rel. base) | B | 8.1. |
| 42 | 380–386 | Free rule at order zero; equals `FreeFields:58–88` | HOLD | B | 8.1; definitions matched (8.2). Does not use the OPEN row 27 of the row 2521 check. |
| 43 | 388–400 | Spanning; divisibility; detection by one averaged spectator | HOLD | B | 8.1. |
| 44 | 402 | Uniqueness of the physical polynomials | HOLD | B | 8.1. |
| 45 | 404 | (29) and uniqueness give the release's `Valid` and `Determined` for the public array | OPEN | C | 8.3, 8.5. No failed step. Not to be used as established. |
| 46 | 408–415 | §12 example: a zero at every finite `s` by reflection | HOLD | B | 9.1. One cluster, restricted outer axes. |
| 47 | 417–422 | Author's list of places where a term could be lost | HOLD | B | Each item is consistent with what I found. My control `control_ghost_line` confirms the remark on the `cK` sign (INPUT:419). |
| 48 | 424 | Scope of the remaining physical problem | HOLD | read | The sentence "No result here selects a state, controls all energies, proves a mass, changes a band endpoint, or transfers the comparison to arbitrary schemes" is about INPUT's own content, and it is correct. INPUT's description of `N/PerturbativeMatching/{Correlations, OperatorProducts}` is a citation; I did not read those two files. |
| 49 | 426–484 | Execution record | HOLD | rerun | 10.4. Reproduced. The record claims no more than the files check. |
| 50 | 486 | Review priority: the two-edge interchange in §2 and the absence of a free trace in (8); for the extension the short boundary in (24) and the rank order in (28) | — | — | ARGUED judgment. It names the same steps as my 12.4. |
| 51 | 488 | RESULT line | see 12.3 | | Clause by clause. |

Counts, by script over the table: 51 rows. HOLD 46, of which 16 are "rel. base" (rows 3, 10, 13, 14, 15, 17, 18, 20, 21, 22, 27, 28, 31, 37, 40, 41; row 40 also has an OPEN part). OPEN 1 (row 45). FAIL 0. No verdict 4 (rows 1, 34 and 50 are judgments; row 51 is graded in 12.3). The counts are for navigation only.

## 12. Verdict, first unsupported step, and what I did not verify

### 12.1 Verdict on BRIEF's question

BRIEF asks: for every nonempty labelled cluster `a` of invariant films at separated unit positions, every order `n`, every `y` and all indices, is `lim_{s→∞} F_{a,n}(s,y;(A_μ^c,0),(A_ν^e,0)) = 0`?

INPUT answers yes, at every finite order, with the bound (14). My verdict: HOLD, relative to the base. In words:

- Given the renormalized kernels of the November release with the properties that SPLUS states and the row 2521 check confirmed (flows, pages, scale rule, holomorphy, locality of counterterms, separated blocks and their bounds), the limit exists and is zero, for every simple nonabelian compact group in scope, every cluster of Booked invariant films at pairwise distinct points, every finite order and every real `y`. The rate is `(1+s+|y|)^b e^{−2s}`.
- The regulator is removed first, at fixed `s` and `y`. The long limit is second. No box size enters.
- The first author-open case, order three, is covered. Section 6.1 gives its explicit form.
- The weight-two output of such a cluster is zero in this formal array, at every order. So are weights one and three. The exterior error through weight three is `O((1+t)^L ρ^{4−e})`.

I found no false step and no counterexample. I did not find a step that INPUT leaves without an argument.

### 12.2 The one negative finding of INPUT, at its exact scope

Text (INPUT:17): "Already at `u³λ²` one can spend two powers on background attachments and one on a fluctuation interaction. Replacing only the quadratic propagator by its shifted inverse and the marks by linear covariant curls would discard that interaction. … There is no inference that this individual contribution survives integration. Thus the free-background argument stops before the desired test." RESULT line: "The free-background shortcut fails at order three."

My check of the counting. With the background `α + λvX`, each background attachment carries `uλ`: the curvature gains `uλ(v_μ[X,α_ν] − v_ν[X,α_μ])` and a covariant derivative gains `uλ v_μ ad_X`; the term `u λ²[vX, vX]` is zero. Two background legs cost `u²`. At `u³` one power of `u` is left. It must sit on a vertex with three or four fluctuation fields, or on the nonlinear part of a mark. The argument of S:745–798 keeps only the quadratic form and the linear marks. So it covers `u²λ²` and does not cover `u³λ²`. Correct.

Scope:

- It is a statement about one proof style: the argument of SPLUS §13 as written. Kind: a failed style, not a counterexample and not a false step.
- It is not new. S:798 says "At higher coupling orders interacting fluctuation vertices remain", and S:883 says "The shifted free covariance argument alone does not decide them."
- It excludes no class of methods. A background-field argument that keeps the fluctuation interactions is not addressed.
- Nothing was rejected with it, and nothing should be. The target it could not reach is proved in INPUT by another route.

### 12.3 The RESULT line of INPUT, clause by clause

| Clause | My reading |
|---|---|
| "PROVED on paper under the stated germ and lift premises that the two-zero-momentum gauge tensor vanishes in the long limit at every finite order for all the specified simple groups, separated clusters and real y, with polynomial times exp(-2s) decay." | HOLD (rel. base). "PROVED" is in INPUT's own sense (INPUT:15): "a written mathematical argument in this report, relative to the specified inputs". |
| "Weights two and three vanish and the exterior error through weight three is O(poly(t) rho^(4-e))." | HOLD (rel. base). |
| "Sections 8–11 extend the physical exterior determination to every finite horizon in the same formal array." | (29): HOLD at depth B. The word "determination" in the release's sense (`Determined`): OPEN at my depth (row 45). |
| "The free-background shortcut fails at order three." | HOLD at the scope of 12.2 only. |
| "One shell wrapper and one Lean elaboration failed and were corrected." | Matches the files (`ward1.log`, `contract-error.log`). |
| "All 22 final finite Lean checks pass." | Reproduced (10.4). They are finite tables and integer arithmetic. They carry none of the analytic steps. |
| "The first missing physical step is to control the remainders between measurements of the same nontrivial theory and the converted formal coefficients." | Correct as a scope statement (link (f) of 9.2). |
| "Neither identification across arbitrary schemes nor a mass gap is proved." | Correct. |

### 12.4 The first unsupported step

- Inside INPUT's own argument for U (§§1–7): none found.
- The first statement that INPUT uses and does not prove: the analytic half of eq. (3) at INPUT:59–64: at all levels and all `y`, the derivative in the upper length of a renormalized sum is the last edge acting on the full renormalized children, and the counterterm does not move. It is imported from S:196–229. The base is not to be replayed here. The other half of (3), the assembly with its fees, I checked against the release's recursion (3.5).
- The first step of INPUT's own argument where my check has no second route, and where an error would break INPUT's proof of (6): INPUT:93, the interchange of two operations at nonzero regulator (register row 14). Then INPUT:116–123, the strict-pole argument for (8) (row 18). INPUT names the same two steps as its review priority (INPUT:486). A second data path exists for the conclusion only: the release states (6) at the physical level (4.3), and INPUT uses (6) at that level only from its section 4 on. That path is CITED; the build was not replayed.
- For the extension: the three uniformity sentences at the end of INPUT:361 (row 40) are the first statements I leave OPEN. INPUT:404 (row 45) is the next.

### 12.5 Claimed facts that I did not verify

1. Every base statement but one: the analytic half of the flows (3) (the assembly from the release's recursion is checked in 3.5; the rank bound in it is ARGUED only); the page form (K), the counterterm locality (L), (M), the regular value (P); the radial rule (H), (I) and the bounds (E)–(G); the block operations and bounds (Q)–(W); the long limits (U), (V). I used them as INPUT does. The one exception is the free potential (X) of S:435–451, which INPUT:273 and INPUT:386 use. I recomputed it: with `u = r²` the `AA` line `bM ds` is `u e^{−uP} M du`; the transverse multiplier is `∫ uP e^{−uP} du = ε²e^{−ε²P} − R²e^{−R²P} + ∫ e^{−uP} du`; and `∫_0^∞ (4πu)^{−2} e^{−|x|²/4u} du = 1/(4π²|x|²)` by the substitution `w = |x|²/4u`. The same integral gives `C_{≤r} = M(1−l)/P²`, which I used in 4.1 and 4.2.
2. The release build. Every release lemma named in this file is CITED at the level of its statement. Nobody here has certified the build.
3. The identification of the lane's `F_a` with the release's `plenum`/`thicket`, and of `A_y(a;x)` with `graphCorrelation`.
4. The interface lemmas `priceR`, `Plot`, `portDeck` beyond reading their statements; `fullGraph`; `Theater.orbit`; `On.lifting`; the colour and group files (`N/Geometry`, `N/MatrixGauge`, `Gauge/Colors`).
5. `N/PerturbativeMatching/{Correlations, OperatorProducts}` (INPUT:424).
6. The constants and uniformity claims in the lemma of §6 and in §10 (the mechanism is checked; the constants are not tracked).
7. The signs `σ_1, σ_2` in my identity of 6.1, and the individual signs in my tree-level check of 4.2.
8. No coefficient at order three was evaluated numerically or exactly, by INPUT or by me.

## 13. Rules: FINISH 12–14 and PLAN §3 applied to this return

### 13.1 Pins

| Text | File and lines | Revision |
|---|---|---|
| INPUT | `LANE/library/plan-2524-U-astra63.md`, 488 lines | sha256 `3f5818b28a919f714d9bcf1b7fda65341cb6f683caf714b26836918b84c737b5`; identical at lane tips `eb9afba4e` and `a037c412a` |
| BRIEF (the assignment) | `LANE/committee-Y/BRIEF-2530.txt`; interface lines G1′, G2, G3 at lines 15–17; the question at lines 19–21; the limits on reliance at line 25; the falsifier and control clause at line 27 | sha256 `346ee54487693a9d1f4c61ae688c7970ade1746969f9ecef88a38f5307419f75` |
| FINISH rules 12, 13, 14 | `LANE/FINISH.md:69–71` | byte-identical at `5f602db41` (the tip INPUT saw), `eb9afba4e` (launch of this check) and `a037c412a` (now); sha256 of the three lines begins `9cb25fa4d7ec2654` |
| PLAN §3, items 1–8 | `LANE/library/next-plan-2524-astra63.md:206–217` (items at 210–217) | sha256 `94050741f35e31d0948723365f71cb7db7062519b1d8c566570eae33db5afdc5`; identical at the three tips |
| Test registry | `LANE/library/test-registry.md` (tests T-01 to T-13; 15 rejection entries; redo list) | sha256 `6b2eb934e5bbc74d11d3ed849196a3b58522d08eb58b598bf25c3fd7eef9ae42`; identical at the three tips |

In this section "PLAN §3.k" is item k of PLAN section 3: §3.1 = PLAN:210, §3.2 = PLAN:211, §3.3 = PLAN:212, §3.4 = PLAN:213, §3.5 = PLAN:214, §3.6 = PLAN:215, §3.7 = PLAN:216, §3.8 = PLAN:217.

INPUT is a proof return. It is not a stand-alone test. It rejects no work, and it says so: "No counterexample was found and no adverse verdict on a line is issued" (INPUT:424).

The test inside INPUT (BRIEF line 27 asks for "a cheap falsifier and predeclared criterion" and for "a control where the inputs lack gauge invariance"):

- Text: INPUT:9. Criterion: "A nonzero limit on admissible data in the fixed scheme after all required subtractions would refute the proposed zero. A nonzero diagram, an unmatched finite-cutoff boundary, or a noninvariant input will not count."
- Source revision: the INPUT hash above.
- Scope: the two-leg tensor of BRIEF's question, first on a constant connection in one colour direction with the same polarization on both legs. INPUT:19 shows that these diagonal tests suffice for an invariant colour tensor (register row 5). The proof then uses independent colours and axes.
- Control: INPUT:21, the mark `½A_μ·A_μ` with fixed `μ`. Its two-leg value is 1 at every upper length. Its response on one gauge slot at momentum zero and one ghost of momentum `q` is `i q_μ`. It is outside the input class (register row 6; checked by hand).
- Application: none adverse. The test ran as an analysis, not as an evaluation of a coefficient (INPUT:17; register rows 2 and 4; 12.5, item 8). It refuted nothing and it rejected nothing. It is not in the registry, and PLAN:211 says "No registry edit here".

### 13.2 Did INPUT answer its BRIEF? (CHECKED by me, clause by clause)

| BRIEF clause | INPUT | Result |
|---|---|---|
| Expert prompt at the top; judgment on the question | INPUT:3–7 | present |
| G1′: "settle the weight-two output of a cluster of invariant insertions after renormalization" | (10), (14), (15) | settled in the formal array, rel. base |
| G2: "short-distance identification only. No pressure, low-block or spectral conclusion" | INPUT:7, 424, 488 | kept; INPUT draws no such conclusion |
| G3: "use the reference scales of the comparison, with no physical box size prescribed" | INPUT:25: "No box size enters" | kept |
| "a direct cancellation theorem or an explicit surviving tensor" | theorem (10)/(14) | theorem |
| The object: `F_a(s,y)` of SPLUS:635–648 | INPUT:142; I compared the two definitions | same object |
| "A result at every finite order"; "all y"; "each simple gauge group" | INPUT:154, 25–26 | every order, every real `y`, every simple nonabelian compact matrix group in the release's scope |
| "Establish existence where used" | INPUT:159, 183 | the limit is shown to exist |
| "include any earlier subtractions that actually survive" | INPUT:185; my 6.1 | none survives; shown |
| "Derive any needed unconfirmed statements independently"; no use of earlier claimed cancellations or of the projected determination | INPUT:23, 148, 185 | (AH) is re-derived; (AK)–(AR) are not used |
| "Start with a cheap falsifier and predeclared criterion" | INPUT:9, 17 | criterion predeclared; the falsifier is an analysis, not an evaluation (9.1) |
| "Include a control where the inputs lack gauge invariance" | INPUT:21 | present and correct |
| "what would actually distinguish a nonzero tensor from a scheme or basis artifact" | INPUT §7 | present, conditional |
| "Report the regulator and limit order and the outstanding physical identification" | INPUT:25, 424 | present |
| Lean rules of the appendix and footer | INPUT:426–484; 10.4 | met; `decide +kernel` is allowed by the footer |

### 13.3 Old premise and replacement, in both directions

The old open statement. SPLUS names it at S:877–883 and in its RESULT line (S:887): "The first unproved direct projection is the weight-two zero-momentum tensor at coupling order three for odd total internal grade." As a formula:

`P_old`: `lim_{s→∞} F_{a,3}(s,y;(A_μ^a,0),(A_ν^b,0)) = 0` for every admissible cluster at separated unit positions.

BRIEF's question `Q_U` is the same limit at every order `n` and all `y`.

INPUT does not replace `P_old` by another premise. It proves `Q_U`, with a rate: (14).

- (14) ⟹ `Q_U` ⟹ `P_old`. Each is a specialization.
- `P_old` ⟹ (14): no. `P_old` is one order and has no rate.

So this is not a reduction in the sense of FINISH 13 (d). Nothing is traded for an equivalent or weaker residual. INPUT claims no strict weakening, and none is needed (PLAN §3.3: "This packet declares no new Wilson discriminator or strict weakening").

The route also changed. SPLUS §§12–13 worked through (AH)–(AR): an enlarged output space, the criterion (AN), a direct argument at orders zero and one (S:741) and a free-background argument at order two (S:745–798). The row 2521 check left (AH)–(AR) OPEN. INPUT uses none of them. It re-derives (AH) as the first half of (9), and it proves the weight-two zero at all orders through the cutoff master identity. So the status of SPLUS (AI)–(AR) is unchanged by this return: still unverified, not refuted, and no longer needed for the weight-two statement.

The residual. INPUT names: "to control the remainders between measurements of the same nontrivial theory and the converted formal coefficients" (INPUT:488). SPLUS already named the same link: "even accepting the whole formal comparison leaves the link to actual measurements of the **same** nontrivial theory" (S:885). The two are the same statement. So the list of open obligations is the old list minus `P_old`, and nothing new is added.

### 13.4 New input that survives this check (PLAN §3.3: input, proof, consumer, scope)

All of it is conditional on the base at the scope of the row 2521 check, and on the release's interface statements as premises.

| Input | Where proved | Grade here | Consumer |
|---|---|---|---|
| `[J_s, D_s] = Ḋ_s`, `D_s² = 0` for the release's lines | INPUT:31–57 | HOLD, depth A, with kernel check in dimension four | (5), (6) |
| Master identities (6) for the MS-renormalized bulk and for each Booked mark, as germs at all levels and all `y` | INPUT:88–138 | HOLD, depth B (interchange at INPUT:93 is the least verified step) | (9) |
| Product identities (9): `Ḟ_a = ℒF_a`, `𝒟F_a = 0` at distinct points | INPUT:142–150 | HOLD, depth A for the flow, B for the Ward identity | (10), (14), §§6–10 |
| Two-leg zero (10), (14), every order, rate `e^{−2s}` | INPUT:154–204 | HOLD, depth B given (9); the finite parts in the kernel; the order-three identity written out (6.1) | SPLUS criterion at weight two; (15) |
| Exterior estimate (15): no output at weights one to three | INPUT:208–261 | HOLD, depth B | the `exterior` clause of `R0/MSOrdinaryOPE.lean` at horizon three |
| Exact terms read as zero, (23); free local cohomology, (25); expansion (29); uniqueness of the physical polynomials | INPUT:283–402 | HOLD, depth B; uniformity at depth C | identification of the OPE output fields at every finite horizon |
| `Valid` and `Determined` for the public array | INPUT:404 | OPEN at my depth | the same |

Kind of result: identities and bounds between coefficients of formal power series in the coupling, in one fixed scheme, after the regulator is removed at fixed `s`. It is an ingredient of (S). It contains no estimate at a named coupling. It does not move (G). No band endpoint moves.

What remains open after INPUT: row 45 of the register; the links (f), (g), (h) of 9.2; and everything in the base that the row 2521 check left uncertified (the release build and the lemmas behind the marks).

### 13.5 Decisions that could use this return adversely

1. A method exclusion from "The free-background shortcut fails at order three". Not authorized by the facts. The exact scope is in 12.2: the argument of S:745–798 as written does not reach `u³λ²`. Kind: a failed style. It is a remark that SPLUS already made about itself (S:798, S:883). It excludes no class of methods. FINISH 12 (g) names scope inflation as the common failure; a brief must not list background-field arguments under 'must avoid' (the rule's words) on this basis. No registry entry is needed, because nothing was rejected with it.
2. K labels on U. None applies. K1: there is no counterexample to the target; the two controls are outside the input class by design. K2: I found no wrong inference. K3: the method of the run did not fail. "An open estimate with no failed inference is neither" (PLAN §3.5): this is the case for row 45 and for the uniformity part of row 40.
3. K4 and counts. PLAN §3.6 records U as "one projection allocation with no automatic repeat" and says "An identification equality is outside the named-coupling crux stop". The return is at no named coupling: it is about formal coefficients. So it is not "a proved lemma at a named coupling in the band", and it cannot be used to reset or to satisfy the two-round clause on any line. It also gives no ground to end a line: U has no second round to end. The counts on I, D, R, T and S+ are untouched by this return.
4. The repair slot P. PLAN §3.7 requires "a checked K2 or K3 …, a named surviving bound, consumer and a concrete change". U supplies none. U does not earn P.
5. Stops. PLAN §3.8 stops new dispatches for "a checked physical or in-band discriminator with a consumer, a checked path, a selection contradiction or obstruction that changes the decision, a row 2340 trigger …, exhaustion or the reset". This return is none of the first four: it is formal and perturbative, it is not a path through the crux, and it is no obstruction. It is a "planned return by an already participating model" (PLAN:217), so it is no row 2340 event. Whether the plan is now exhausted depends on I and D and is the lead's count (see 14).
6. The trigger "A nonzero formal output triggers review of projection and allowed scheme changes" (PLAN §3.4). The output is zero. The trigger does not fire. No discrepancy bears on the identification of the theory.
7. Use of the positive result beyond its scope. Four uses are not supported: (a) as a statement about measured correlations of a constructed theory (link (f)); (b) as a statement in another scheme (link (g)); (c) as movement on (G) or on a band endpoint; (d) as a reason to start base work. On (d) PLAN §3.4 is explicit: "No base work in this allocation, even after an apparent success. The owner's hold needs a checked path through the crux." This return is not such a path.
8. Use against SPLUS. The return does not show that SPLUS §§12–13 are wrong. It leaves them unverified. No one should record them as failed.
9. The diagnostic of INPUT §7 as a future test. If it is ever used to reject or to accept something, its pinned text is INPUT:263–277 at the sha above. Scope: one fixed scheme; invertible changes of basis; inputs in the Booked class. Control: the mark `½A_μ·A_μ` is seen by the same spectator (INPUT:277; 7.4). It was applied to nothing here, because the tensor is zero. My check of it is at depth B and is one check in the sense of FINISH 14 (b).

### 13.6 Tests and rejections (FINISH 14)

- No test failed in this check. So no rejection is reopened.
- I looked at each of the fifteen rejection entries of the registry. None rests on a statement that INPUT changes. The nearest items are the lines F, R and T of the earlier plans; they concern other assertions.
- INPUT's predeclared falsifier rejected nothing.
- PLAN §3.2 says "No registry edit here". I propose none.

### 13.7 The four kinds, kept apart

- Counterexample to a target: none. The noninvariant control has a nonzero limit by design and is outside the input class.
- False step: none found in INPUT. (My own two Lean failures are in 10.3. INPUT's two tool failures are at INPUT:444 and are recorded there correctly.)
- Failed style: the free-background shift at order three (12.2).
- Unresolved estimate: the uniform constants and degrees that the release's `ExteriorExpansion` needs for the public array (rows 40 and 45); the equality of the lane's moment series with `graphCorrelation` (base); the remainder between measured correlations and formal coefficients (outside the run).

### 13.8 Corrections to the record, and the next branch

Corrections. None changes a dispatch.

1. Record the result with its condition: "relative to the base at the scope of the row 2521 check", and with its kind: formal coefficients, one scheme.
2. Record "Sections 8–11 extend the physical exterior determination to every finite horizon" as: (29) HOLD at depth B in this check; `Determined` for the public array OPEN in this check.
3. Record the free-background sentence with the scope of 12.2.
4. The import list at INPUT:23 omits S:435–451, which INPUT:273 and INPUT:386 use. That range is row 26 of the row 2521 check (HOLD there). The omission changes nothing.

The next branch. Of the branches of PLAN §3.4 the facts of this return select only these: "finish U" is done with this check; the nonzero-output review is not triggered; base work stays excluded. U has no automatic repeat (PLAN §3.6) and earns no repair (13.5, item 4). This return by itself authorizes no new dispatch. What it leaves available for a later plan is the list of 13.4 at its grades, and the open link (f). A check of row 45 would be base-side identification work; PLAN §3.4 does not open it in this allocation.

### 13.9 My own derivations (kept distinct; not approved for use)

These were made to check INPUT. PLAN §3.2 requires a check by another model (Astra at max effort for a Claude author) before anyone builds on them.

1. The hand derivation of (2) in every dimension (3.2).
2. Lemma K and `Pair.lean` (10.1).
3. The order-three identity of 6.1, with the signs `σ_1, σ_2` not tracked.
4. The tree-level instance of (6) in 4.2 (ARGUED only).
5. The partition bijection for the flow of `F_a` (5.1).
6. The recomputation of (X) in 12.5.

None of them is needed for INPUT's statements to stand at the grades of the register. I assign no credit and no novelty to any party.

## 14. Other verdicts, opened after sections 11 to 13 were written

Order of work. Sections 3 to 13 were written before I opened any other verdict on INPUT or on the plan. The file as it stood at that moment is kept as `~/ym4d-lead/check-2531/work/check-before-other-verdicts.md` (sha256 `0ab6ff97b78a0afd8ae59c0cf2887baa2d6bfc0e2a8f4e734ba10bb880d90164`; two occurrences of a home-directory path in it were shortened to `~` afterwards, nothing else). Only then did I read:

- the PLAN check, row 2525 (Claude Opus 5.5): `LANE/library/next-plan-2524-astra63-check.md`, lines 61–83, 425–500, 566–625, 700–775;
- `LANE/FINISH.md:2632–2639`, the rows 2524 to 2531 in full.

I did not read the check files of runs I and D (rows 2527, 2529). I read only their FINISH rows. A FINISH row is the lead's summary. It says where the evidence is; it is not the evidence.

What I had seen before the verdict, for completeness: the row 2521 check of SPLUS, which BRIEF names as the limit on reliance (it is a check of the base, not of INPUT); the first sixty characters of the FINISH rows 2514 to 2530 (names and dates); the commit subjects of rows 2527 and 2529 (their counts of HOLD, OPEN and FAIL, which concern I and D); and the registry's pointer to lines 619–624 of the PLAN check about the wording of G3.

After this reading I changed no verdict (no HOLD, OPEN or FAIL moved) and no conclusion of sections 12 and 13. I did make these later edits, none of them caused by that reading; the snapshot shows the earlier text:

1. Depth labels. I had defined depth A as a derivation made before I compared it with INPUT. That was not true of my work: I read INPUT in full first. I rewrote the definition (section 11) and lowered rows 2, 4, 5, 6, 16, 23, 24, 26, 33, 35 and 46 from A to B; rows 7 and 48 became "read" and row 49 "rerun". The matching words in 13.4 and 13.5 changed with them.
2. The line map of PLAN section 3 in 13.1.
3. `Extra.lean` and sections 10.5 and 10.6.
4. The check of the assembly of the flow (3) against the release's recursion (3.5), with the matching words in 4.1 (P1), register row 10 and 12.4.
5. The count line under the register, the header, section 0 and the reading log.

### 14.1 The PLAN check (row 2525) on U

That check is earlier than INPUT. It could not check INPUT's mathematics, and it does not. It says three things about U.

| Row 2525 check | This check |
|---|---|
| "U's object is F_a(s, y) of SPLUS:635-648 … U's limit is S+'s own first open obligation (SPLUS:877-883, order three) taken at every order n" (its 6.5) | The same reading (13.2, 13.3). |
| The order-three limit's existence rested on the unconfirmed claims at orders zero to two (SPLUS:883); "For U: the order-three coefficient, and an independent proof of orders 0-2 where the argument uses them" (its 8.4) | INPUT's induction starts at order zero and uses no earlier cancellation (INPUT:185: "In order zero the positive bulk sum is empty and the finite descending induction starts unaided"). The limit's existence is proved inside the first pass (INPUT:159, 183). I confirmed both (6.1, 6.2). |
| U is not a third round on (14)/(21); "Either way U is safe to send"; "U: independent of I, D and the implication" | Nothing in INPUT uses I, D or the implication. Agreed. |

Its rule pins (its 6.1) agree with 13.1. It adds one item that I did not read at its source: the contract text r8:55 and r8:87 still asks for two providers before an adverse use, and whether row 2491 overrides that wording is open on record (row 2499). I make no adverse use of INPUT, and INPUT makes none. So the question does not arise here. It would arise if someone used the free-background sentence, or my OPEN on row 45, to reject work.

### 14.2 FINISH rows 2526 to 2530

- Row 2530 records that the lead ran the author's three Lean files again on the Mac mini: exit 0 and 22 axiom lines. My run agrees (10.4). Three executions of the same files are one data path.
- Row 2530 quotes INPUT's RESULT line "unchecked". Section 12.3 is the check of it.
- Rows 2527 and 2529 record: I is OPEN and D is OPEN on the Wilson witness; no repair is earned on I ("no concrete change named") and none is eligible on D. I did not verify these rows against the two check files.

### 14.3 What this adds to 13.8

On the record as the lead has summarized it, the branch of PLAN:213 that applies is "If both remain open, finish U and at most the earned repair". U is finished with this check. U earns no repair (13.5). If rows 2527 and 2529 stand as summarized, no repair is earned in this allocation, and the allocation is exhausted in the sense of PLAN:217. PLAN:217 then says: "Resume after a decision about the changed evidence" and "Do not automatically renew these jobs or a committee." That decision is not mine. The changed evidence from U is the list of 13.4 at its grades.

RESULT: CHECKED by Claude Fable 5.2 (the one check, max effort, not the author's model). PROVED in INPUT and confirmed here relative to the base at the scope of the row 2521 check (which this check did not replay): for every cluster of invariant films at separated points, every finite order and every real y, the two-gauge-leg tensor of F_a at zero momentum has the limit zero with rate poly·exp(-2s) ((10), (14)), through the regulated master identities (6) and the product identity (9); the exterior output at weights one to three is zero ((15)); register 51 rows, HOLD 46 (16 relative to the base), OPEN 1, FAIL 0, no verdict 4. Own derivations, distinct and not approved for use before their own check: eq. (2) in every dimension, Lemma K, the order-three identity, the partition form of the product flow; 32 finite statements kernel-checked in my own encoding (algebra of (2) in dimension four, word lists, exponent sums, the reflection example), all exit 0. FAILED: nothing in INPUT's argument for U; INPUT's negative finding stands only as a failed style of SPLUS section 13 (the free-background shift does not reach order three), not as a method exclusion; in my own work two Lean runs failed and were replaced. OPEN: INPUT:404 (that (29) gives the release's Valid and Determined for the public array) and the uniformity sentences at the end of INPUT:361; no failed step in either; not to be used as established; the answer to BRIEF's question uses neither. FIRST UNPROVED STEP: in the formal array none inside INPUT's own chain; the first imported statement is the analytic half of the flow (3) (S:196–229, base), and the least verified new step is the interchange of two operations at nonzero regulator (INPUT:93, re-derived on INPUT's route only); toward the physical claim the first unproved step is the control of the remainders between measured correlations of one nontrivial theory and these formal coefficients, which INPUT does not attempt. No estimate at a named coupling, no movement on (G), no band endpoint, no K label, no earned repair, no test found wrong, no dispatch-changing correction.
