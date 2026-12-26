# Check of row 2245 (cmteh-thermalport-astra62): full pressure entrance to the October continuum gap

FINISH row 2260. Checker: Claude Opus 5.5 (laptop subagent), 2026-12-06. This is a cross-provider check (the author of row 2245 is Codex gpt-6.2-astra). It is one check. I read no other review of row 2245.

Object: LANE/library/cmteh-thermalport-astra62.md (341 lines), where LANE = ~/ym4d-lead/clone/.claude/science/physics-loops/ym4d-hard-route-20261030. The lead clone is at d6286d10002c.

Sources opened at the pins the note gives:
- yang-mills-group/OpenAI-YM-20261028 at 3456e5e75cf8 (the "October release"). Local clone: cmtei-checkthermalport-opus/src/oai.
- yang-mills-group/YM at 319ecd527424, submissions/openai-20261028/checks only. Local clone: cmtei-checkthermalport-opus/src/ymrepo.

Files: scripts, Lean and logs are in <tmp>

## 0. Hypotheses: row 2245 L7 compared with the entrance in this brief

**The brief's entrance.** Take one integer r >= 1. A_r = {k : 16 log Z_{beta_k}((rL^k)^4) - log Z_{beta_k}((2rL^k)^4) <= 1/100} is infinite, with beta_k = betaAt(L,M,k,g0).

The cited sources for this definition are cmte-pressure-opus.md L111-130 and GapChain/Stage0.lean L151. Both place it in the Sussman-Alpoge release ("SA family"):
- `betaAt` is the inverse square of `renormalizedBareCoupling L M K g0`.
- Stage0 imports `Formulation.FixedObservableContinuum` from ethanwsussman/Yang--Mills-LLM-experiment (RECEIPT-0.md L18).
- The mesh is `PeriodicLattice.meshSize L K` (Stage0.lean L224-230), and L is odd with L >= 13.

**Row 2245 L7.** The seed is assumed on the October family:
- The coupling is `WilsonFamily.beta N p` (PublicWilson.lean L35-57). In the concrete family, `Family.beta N p := C.path.β N p N` (YM/Source/Construction.lean L38).
- The mesh is a_N = 1/d_N, with d_{k+1} = d_k b_k and odd blocks b_k >= 3 (YM/Lattice/Scale.lean L28-41, L99).
- The period P is divisible by 4.

The October bare coupling is RG-tuned separately for each period. `History.Selected.reaches` gives β N p 0 = clock.bar (YM/RG/History.lean L239). AcceptanceSpec L51-52 states the common value at level 0 only. Nothing makes the bare coupling at level N independent of p. Row 2245 says this itself ("No identification of different P's bare couplings is needed", L7).

**Verdict on the match: L7 is NOT what the entrance gives.** CHECKED by me against the primary files. L7 asks for more in four ways:
1. **A different lattice family and coupling.** L7 needs Phi_2(D) <= 1/100 at the October coupling beta_{N,P}, on the October meshes 1/d_N. A_r is a statement at the SA coupling betaAt(L,M,k,g0) on the meshes L^{-k}.
   - Moving the inequality from one family to the other would need three things, and no cited source supplies any of them:
     - a comparison of the two coupling schedules at matched spacings;
     - monotonicity or continuity of Phi_2(D, beta) in beta;
     - matching of the discrete mesh sets.
2. **One entrance per period.** L7 needs a cofinal set of periods P in the refined order that the October construction chooses existentially. For each such P it needs an unbounded set of good N. Since beta_{N,P} depends on P, this is a family of entrances indexed by P. A_r is a single sequence.
3. **A free side.** L7 allows any integer D with 3 <= D <= r d_N. This is weaker than fixing D = r L^k, but it lives on the October mesh.
4. **The refined order.** L7 refers to the refinement fixed by `YangMills.constructed` (Construction.lean L15-31). Stating the seed for all large P would remove this dependence.

The SA entrance A_r feeds the SA chain: row 2214's reduction R-E feeds the SA Offset theorem. It does not feed the October theorem of row 2245.

## 1. Item table

| Item | Row 2245 lines checked | Verdict | Label | Correction |
|---|---|---|---|---|
| 0. Hypotheses (L7) against the brief's entrance | L5, L7, L256, L341 | **FAILS as an identification.** L7 is a per-period seed on the October family at beta_{N,P}. A_r is a seed on the SA family at betaAt. Neither implies the other by any cited declaration (Section 0). | CHECKED (me, against PublicWilson.lean L35-57, YM/Source/Construction.lean L38, YM/RG/History.lean L204-239, Stage0.lean L151-160) | Read "the entrance" in row 2245 and in FINISH row 2245 as the **October-family per-period seed of L7**, not A_r. |
| 1. Section 1: cubic defect to every target slice | L11-56 | **HOLDS.** Every constant re-derived (details in 2.1). Inputs are used within row 2206's scope: beta >= 0, integer sides >= 3, full untwisted Z. beta_{N,P} > 0 on the fine tail by `WilsonRegularity.running` (ChallengeSpec L13-14). | PROVED (re-derived by me, partly by a different route); constants Lean-checked (Section 4) | None to the mathematics. It applies under L7, not under A_r. |
| 2. Sections 2-3: slab word and centered trace estimate (1); four-copy control | L58-153 | **HOLDS.** (1) re-derived term by term. The two-copy insufficiency is explained and the two-state control is recomputed. | PROVED (re-derived by me); floating-point guide only (2.2) | None. |
| 3. Section 4: mesh limit at fixed period, limit order | L155-187 | **HOLDS.** The order is: full mesh limit at each fixed suitable P (PublicWilson L85-90, `∀ p, suitable p t → Tendsto ... atTop`), then P along the good cofinal part of the same refined order. The Banach-Steinhaus step on D_K is correct. | PROVED (checked by me); CITED convergence checked at source | None (conditional on L7). |
| 4. Section 5: same separated readings in every phase, variance zero | L189-214 | **HOLDS.** Variance identity re-derived. Phase RP, translation, mirror and reality come from `Certificate.states i : (ensemble i).Hierarchy` (YM/Phase/Mixture.lean L141; YM/Euclid/Table.lean L141-148). I confirmed the conclusion by a second route (2.4). | PROVED (checked by me); CITED declarations confirmed | None. |
| 5. Section 6: dense domain and the October time generator | L216-250 | **HOLDS given the cited declarations.** The Gram space has dense span (Kolmogorov.lean L34-38). E(t)[w] = [τ_t w] (Dynamics.lean L57-61). The attachment is an isometry with vacuum to Ω and intertwines translations (Fields/Spectrum.lean L103-106; Next/BOUNDARY/Core.lean L156-161). It is onto (Projection.lean L20-25), and `bHeat_pair` holds (Projection.lean L97-100). At the selected point, `baseC` and `baseR` hold (Pack.lean L129-132). | PROVED (spectral step re-derived by me); CITED | Precise reading: on Ω^⊥ the time generator has spectrum in [m, ∞), and the vacuum is simple. "Mass gap" in the Lorentz sense also needs the October Poincaré covariance and `forward` (HeadlineSpec L66-69). That last step is ARGUED, not written in row 2245. |
| 6. Section 7 premise table and the cited declarations | L252-268 and the 57 link targets | **HOLDS WITH CORRECTION.** Of the 57 cited ranges I opened 51 in full and 4 in part at the pins. I did not open 2. Each one I read says what the note uses. The gaps in my reading are listed in Section 3. | CHECKED (me, source-level reading; no build) | Premises beyond the entrance: see Section 3. P1 is the major one. |
| 7. Collision and growth boundaries | L264-266 | **They do not limit the gap conclusion. They do limit what is supplied for the full Jaffe-Witten Euclidean content.** | ARGUED (me) | Details in 2.7. |

## 2. Derivations behind the verdicts

### 2.1 Section 1 (item 1)

**Period comparison.** Write s_k = Phi_2(Y) with Y = 2^k D <= X < 2Y. Then s_k = 16 Y^4 (p_Y - p_{2Y}) and s_{k+1} = 256 Y^4 (p_{2Y} - p_{4Y}).

The pressure p is decreasing in each side, because p = V_3^{-1} log ||λ||_u and l^u norms decrease in u. That needs the rectangular positive trace for u >= 3. Hence:
- p_X <= p_Y;
- p_{2X} >= p_{4Y}, since 2X < 4Y.

So Phi_2(X) = 16 X^4 (p_X - p_{2X}) <= 16 (X/Y)^4 Y^4 (p_Y - p_{4Y}) < 256 (s_k/16 + s_{k+1}/256) <= (256/15) s_k. This uses s_{k+1} <= 0.7 s_k and 17/256 <= 1/15. HOLDS.

**Contraction.** 70 s_0 <= 7/10. Row 2206's (2), A(2x) <= 70 A(x)^2 on the sublevel A <= 1/100, then gives 70 s_{k+1} <= (70 s_k)^2. By induction, 70 s_k <= (7/10)^{2^k}, and the sublevel is invariant. HOLDS.

**Target purity, by my own route.** I bound d_t directly instead of going through Phi_2(X) = 8 d_t + 4 d_1 + 2 d_2 + d_3.
- d_t = 2F(X^4) - F(X^3 x 2X) = 2X^4 [p(X^4) - p(X^3 x 2X)].
- p(X^4) <= p_Y and p(X^3 x 2X) >= p((2X)^4) >= p_{4Y}.
- So d_t <= 2X^4 (p_Y - p_{4Y}) < 32 Y^4 (p_Y - p_{4Y}) <= (32/15) s_k <= (32/1050)(7/10)^{2^k}.

This is the same constant as the note's 8 d_t <= Phi_2(X) route. I also checked the note's telescoping identity 8 d_t + 4 d_1 + 2 d_2 + d_3 = 16F(x_0) - F(x_4) term by term.

**Excited sum.** Put p_j = λ_j^X / Σ λ^X. Then Σ p_j^2 <= p_0, so S_X = 1/p_0 - 1 <= e^{d_t} - 1 <= 2 d_t when d_t <= 1/2 (64 <= 1050). From 2^k > X/(2D) we get S_X <= (64/1050) e^{-cX/D} with c = log(10/7)/2. HOLDS.

**Physical units.** m = c/r. Because aD <= r, we have c/D >= m a, which gives ρ <= C^{1/n} e^{-c/D} <= e^{-ma}, and cX/D >= mP, which gives θ <= S_X <= C e^{-mP}. HOLDS.

**Simple top.** S_X < 1 forces a simple top eigenvalue. HOLDS. The neutrality of the top vector (Perron argument and cut symmetry) is consistent with the positive kernel. The sections do not use it.

**Comparison with row 2214** (cmte-pressure-opus.md L127-130). Row 2214 goes from thermal to pressure: max_j θ_j <= 1/3000 at period D gives Phi_2(D) <= 2·15/3000 = 1/100. Row 2245 Section 1 goes the other way, from pressure to thermal, for every X >= D. At X = D its bound is only S_D <= (64/1050)(7/10) ≈ 0.043, so the two directions close up only after a fixed change of side, as in row 2206. The constants are consistent. No endpoint moves.

### 2.2 Sections 2-3 (item 2)

**Proof of (1).** In an eigenbasis of the normalized transfer T (r_0 = 1, all r_i >= 0, since the Wilson transfer is M P_G with M a positive convolution for beta >= 0):
- Z_* F(g) = Σ_i r_i^{g'} q_i, with q_i = Σ_k r_k^g |B_{ki}|^2. This splits as |B_00|^2 + A(g) + L.
- A(g) <= ρ^j A(g_0) <= ρ^j Z_* R_0.
- L^2 <= S_X Σ_{i>0} r_i^{2g'-n} q_i^2 by Cauchy-Schwarz. Here 2g' - n = h_0 + h'. Lean checks this identity on a grid.
- Σ_{i>0} r_i^{h_0+h'} q_i^2 <= Σ_i r_i^{h'} (Q T^{h_0} Q)_{ii} = Z_* F_4, because Q = B^* T^g B >= 0.
- Centering gives B_00 = -Σ_{i>0} r_i^{n-w} B_ii. Then |B_00|^2 <= S_X Σ_{i>0} r_i^{n-2w} |B_ii|^2 <= S_X L, using n - 2w = g + g' and r_i^g |B_ii|^2 <= q_i.
- So F(g) <= ρ^j R_0 + (1 + S_X) L/Z_* and L/Z_* <= sqrt(θ F_4). That is (1). HOLDS.

**Why two copies are not enough.** The wrap term L, with excited states on both arcs, is bounded only through Σ r_i^{h_0+h'} q_i^2. That is a four-copy quantity. Two-copy readings bound Σ r_i^{g'} q_i but not its weighted square. The two-state control makes this concrete: T = diag(1,q), B_W = diag(0, q^{w-n/2}). I recomputed it exactly. The raw two-copy reading is 1/Z_*, the mean is sqrt(u_*)/Z_*, the connected reading is 1/Z_*^2 for every g, and F_4 = (u_*^2 + u_*^{-1})/Z_*^5. So θ -> 0 with bounded two-copy data and no decay, while θ F_4 stays of order one. The RESULT line's claim HOLDS.

**Guide only (floating point, not a proof step).**
- trace_check.py tests (1) on 3 x 20000 random positive-transfer models with arbitrary complex B_W. The worst ratio is F(g)/RHS = 1.0000000000000004, which is saturation at rounding (trace_check.out).
- A first run reported ratio 821. That was my bug: I computed S = Z - 1 and lost S to cancellation. With S computed as Σ_{i>0} r_i^n the violation disappears. trace_debug.py keeps the record.
- The two-state control was reproduced numerically.

**Slab facts.** These are CHECKED at source; my own derivations are standard:
- local support with both link endpoints in the stencil: ChallengeSpec L19-22 and Local.lean L92, L114, L128;
- signed-stable stencil: Local.lean L142;
- reflected token: Extraction/Pairs.lean L17-19 `reflectedK`, from `rotated` and `reality` in Source/Construction.lean L74-98;
- time axis Fin.last 3: PublicTheory.lean L53.

The site-reflection identity k(V,U;s^{-1}) = k(U,V;s) and B_{ΘW} = B_W^* follow from Haar inversion invariance. Re-derived.

### 2.3 Section 4 (item 3)

- On the Fréchet space D_K, each L_{N,p} is continuous because it is a finite sum of evaluations, and the family converges pointwise. Banach-Steinhaus (Baire) then gives equicontinuity. So f_N -> f in D_K implies L_{N,p} f_N -> L_p f. Correct.
- Lattice translation equals sampling the translated test, given the margin to the valMinAbs seam. PublicWilson L51-52.
- Centering: E[ΘU τU] = E[ΘW τW] - |M|^2 uses translation and reflection invariance of the periodic law. Re-derived.
- The full UV sequence is kept under refinement: Construction.lean L23, `Order.mk Sequence.full`.
- The volume limit along the refined order gives finite F_{4,p}(t) limits at fixed shapes. The error (1 + ε_P) sqrt(ε_P F_{4,p}) tends to 0.

(2) HOLDS under L7.

### 2.4 Section 5 (item 4)

**Variance identity.** D_ω(A,t) = ∫ D_i(t) dμ + ∫ |m_i - m_A|^2 dμ. Re-derived from the point mixture (ChallengeSpec L133-134; source `barycenter`, Mixture.lean L113-117) and m_A = ∫ m_i.
- D_i(t) >= 0 is phase RP (Table.lean L119-124) applied to {τ_{t/2}A, empty word}.
- The reflected cross term is star(m_i) by `twice_expect` (Schwinger.lean L52-66).
- The half-shift is `Homogeneous` (Table.lean L86).

So variance <= e^{-mt} D_ω(A,0) -> 0. Continuity in the character (ChallengeSpec L131-132) and full support (`Out.support`, Mixture.lean L82) then give m_i = m_A at every i. HOLDS.

**Second route (different derivation).** (2) for the mixed table and density of Future words in the mixed chamber `room` give a ground subspace (`ground`, OS/Core.lean L14) equal to C·Ω: a fixed v ⊥ Ω has ||v||^2 = <v, E(t) v> <= e^{-mt} ||v||^2. So the compression algebra (Mixture.lean L46-54) is scalar and has exactly one unital star character. `Out.onto` (bijective, L83) then makes the character space a single point, and `barycenter` gives ω_pt = ω. This agrees with the variance route.

### 2.5 Section 6 (item 5)

For v ⊥ Ω: e^{-b't} ||1_{[0,b']}(H) v||^2 <= <v, e^{-tH} v> <= e^{-mt} ||v||^2. With b' < m and t -> ∞, this forces 1_{[0,m)}(H) = P_Ω.

Transport by the isometry J (vacuum to Ω, so x ⊥ Ω_W implies Jx ⊥ Ω) and `bHeat_pair` gives μ_x({p_0 < m}) = 0 for x ⊥ Ω_W. So the PVM region {0 <= p_0 < m} equals P_{Ω_W}. HOLDS.

The selected Wightman theory is F.action through `baseR`, and its momentum PVM is the public one (PublicView.lean L40-49).

### 2.6 Lean (exact constants used in Sections 1 and 3)

File R2260.lean (sha256 3330a8ed3ba0bf54eac6055b29ca7527dbea30bc35b91238acca3ae3774f25ea), run on the Mac mini in /Volumes/SANDISK SSD/lean-replay/r2260. Lean 4.36.0, commit 611c117bfaf7. Command: `lean -j1 -M 4000`. Free memory before the run: 67 percent. Plain `decide`, exit 0. Complete output:

```
'R2260.sumTwoDiffs' does not depend on any axioms
'R2260.periodFactor' does not depend on any axioms
'R2260.dtConstant' does not depend on any axioms
'R2260.dtOwnRoute' does not depend on any axioms
'R2260.dtSmall' does not depend on any axioms
'R2260.cBelowOne' does not depend on any axioms
'R2260.sublevel' does not depend on any axioms
'R2260.ratioBelowOne' does not depend on any axioms
'R2260.gapIdentity' does not depend on any axioms
'R2260.meanIdentity' does not depend on any axioms
```

The file checks:
- 17·15 <= 256;
- 256·1050 = 32·(15·8·70), the note's route;
- 32·1050 = 32·(15·70), my route;
- 64 <= 1050 and 64 < 1050;
- 70·10 = 7·100;
- the gap bookkeeping 2g' - n = h_0 + h' and 2(n-w) - g = n + g' on a grid of naturals (w, g, h_0, h' < 6).

I did not replay R2245.lean. This file is my own.

### 2.7 Item 7: collision and growth boundaries

**Collision.** Osterwalder-Schrader (OS-I) state the Euclidean axioms on test functions that vanish to infinite order on coincidences (ZeroDiagonalSchwartz, ZeroDiagonal.lean L139-169). Separated kernels with power blow-up near the diagonals (Table.Capped, Table.lean L97-99) define such functionals. So the undetermined contact terms (ContactSpec.lean L12-14 gives existence only) are not a requirement of Jaffe-Witten or OS, and they do not touch the gap. ARGUED.

**Growth.** The October group's OS axioms and arity-linear growth (AcceptanceSpec L68-70) cover only the repeated selected centered scalar. For the other fields, the Jaffe-Witten "Euclidean QFT with OS axioms" content (all-field E0' growth, O(4)) comes only from October's direct Wightman construction (`view_axioms`, HeadlineSpec L52-71) and analytic continuation. Row 2245 neither adds to this nor needs it for the gap.

**Consequence.** The gap theorem's scope is the October selected Wightman theory. Whether that theory meets every Jaffe-Witten clause is a separate premise (P2 below). Row 2245 does not check it and does not claim it.

## 3. Premises beyond the entrance

- **P1 (physical, open; the major correction).** The October-family per-period seed of L7. For cofinally many periods P of the refined order fixed by `constructed`, and arbitrarily fine N, there must be an integer D in [3, r d_N] with Phi_2(D) <= 1/100 at beta_{N,P}, on the full untwisted periodic torus. It is not supplied by A_r (Section 0). It is the first unproved input of row 2245 as written.
- **P2 (cited, not replayed).** The October Lean development is correct. Row 2245 cites these declarations (my spot reading confirmed each statement says what the note uses):
  - `constructed`, `Final`, `Selection.Certificate` (states, decomposition, chosen);
  - `Almanac` (links, J, baseC, baseR, baseB), `reaches`, `bHeat_pair`;
  - `Converges` through `wilsonLimit` and `fromWilson`;
  - `Makes.places`, `rotated`, `reality`, `reflectedK`.

  The release's own log claims kernel replay with only propext, Classical.choice and Quot.sound (README "Verification"; verification/joint-check.log). Neither row 2245 (its L281) nor this check rebuilt it.
- **P3 (bridge, ARGUED).** The finite inputs of Section 1 are gapchain `torusData_weight` (Assembly.lean L33-38) and row 2206's contraction. They are stated for the gapchain's Wilson definitions. The October law is the same SU(2) Wilson action (1 - Re tr/2 per plaquette i < j, Haar probability; PublicWilson L20-33). At most beta is rescaled by a positive constant (AcceptanceSpec L38-42), and Phi_2 and the contraction hold for every beta >= 0. No Lean bridge was checked. This is not a new physical input.
- **Supplied, no gap.** beta_{N,P} > 0 on the fine tail, uniformly in P (ChallengeSpec L13-14). a_0 = 1 and a_N · side = P (AcceptanceSpec L49-50).

Cited ranges I opened only in part:
- CUT: L21-40 of L21-72;
- PAIR: L17-45 of L17-98;
- COMB: L20-40 and L105-120 of L22-118;
- TP2: L125-137 of L100-137.

Cited ranges I did not open (declaration names only):
- TP L35-98;
- ARITY L19-97.

All six sit in the Section 2 geometry and the Section 6-7 side remarks (nontriviality, growth). They are not in the gap chain.

## 4. Provenance

Checked by Claude Opus 5.5 (one run). The author of row 2245 is Codex gpt-6.2-astra. I read only primary files, the brief, row 2245's brief (~/ym4d-lead/committee/codex-H/brief-thermal-port.txt) and the notes it builds on (rows 2206 and 2214). The analytic steps are hand proofs. The Lean file covers integer arithmetic only. The floating-point runs are guides.

RESULT: Row 2245's conditional theorem HOLDS as row 2245 itself states it. Its hypothesis is the October-family seed of L7: Phi_2(D) <= 1/100 at the October coupling beta_{N,P}, D <= r/a_N, for cofinally many P of the constructed refinement, at arbitrarily fine N for each such P. Under that hypothesis I re-derived every step: the Section 1 constants (one by my own route; constants Lean-checked, no axioms), the centered four-copy trace bound (1), the mesh-first limits (2), the vanishing phase variance (confirmed by a second, single-character route), and the transport to the October Wightman time generator (spectrum {0} ∪ [m,∞) with m = log(10/7)/(2r) and a simple vacuum). The two-copy insufficiency claim is confirmed. The theorem FAILS as a consequence of the brief's entrance. The first failing step is the identification of row 2245 L7 (and its L256 premise row) with A_r. A_r is on the Sussman-Alpoge family at betaAt(L,M,k,g0) with mesh L^{-k}. L7 is on the October family with P-dependent RG-tuned beta_{N,P} and mesh 1/d_N. No cited declaration links the two, so the October seed is needed separately for each period. Correction for downstream use: the only physical input of row 2245 is the October per-period seed (P1), not A_r. A_r feeds the SA chain (row 2214, R-E) only. Briefs that cite row 2245 as "entrance A_r implies October gap" must be revised. Further premises: the October release's Lean development is correct (P2: cited, not rebuilt by anyone here), and the gapchain finite inputs carry over to the October action (P3: argued). The collision and growth boundaries do not restrict the gap. They leave the October theory's full Jaffe-Witten Euclidean content (all-field OS growth, contact terms) to October's own claims, which this check did not examine. First unproved step: P1, the October-family per-period pressure seed.
