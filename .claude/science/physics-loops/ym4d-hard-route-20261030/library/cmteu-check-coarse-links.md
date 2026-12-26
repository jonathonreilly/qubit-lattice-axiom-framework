# Row 2343 check: two coarse-link statements (A periodic lift, B bond-factor deletion)

Status: complete.

Checker: Claude Opus 5.5 (Claude agent on the laptop, fresh session), from the brief `~/ym4d-lead/prompts/cmteu-check-coarse-links.txt`, carried out as written. No other model checked this note.

## Verdicts

| Claim | Verdict | Basis |
|---|---|---|
| A, periodic lift of a cold field | HOLDS as a pointwise statement for cold V and n >= max(p.n0, 5). It holds only on the Haar-null set of periodic lifts. Nothing follows from it for the independent integral I(2n) | PROVED on paper from the release definitions |
| B, identity I_A(n) = E_pinned[prod over e in A of 1/K_e(W,B;1)] | HOLDS for every k >= 1, every A, including A empty and A all | PROVED on paper from BondKernelProperties and the definition of kernelImage |
| B, one-bond bound exp(-h) <= I_(S+e)/I_S <= exp(2h) | HOLDS. The lower end can be sharpened to exp(-logPartitionGap(h)), about h^(-3/2). Summed over marks it gives only an extensive bound with a per-bond constant of size h >= 2^1600 | PROVED on paper |

Neither claim has a failing line. Neither claim moves the fold 16 log I(n) - log I(2n) below an extensive bound.

## Sources (release 3932084a9b82fc79466b4a2faad9ec032b637445)

I fetched the pin with `git fetch --depth 1` into `cmteu-check-coarse-links/sa-release` (scratch; not copied). `git rev-parse HEAD` returned the pin. All paths begin at `YM4 Lean/YangMills/Construction/`.

- ColdChainAtEveryLevel/LevelsAndFields.lean 36-103: BlockFrame and period 36-42 (period j i = extent i * L^(top-j)); unitStep 49; pathHolonomy 55-57; plaquetteHolonomy 58-60; centredCube 61-62; cellCentre 63-64; refineSite 65-66; sitesOfCells 72-74; innerBonds 75-76; innerPlaquettes 80-82; contourAverage 89-91; blockFit 92-94; wilsonAction 95-96; minimalAction 97-100 (a real iInf over the whole previous field).
- ClusterExpansionOfAStep/FieldsOnATorus.lean 39-101: trivialField 40; siteOfInt 42; holonomy 43-44; curvature 45-46; IsCold 49; perturb 63-65; mixedDeriv 66-68; fieldHaar 78-79 (probability Haar product, haarUnit 32-33); plaquetteEnergy 83-84; plaquettesIn and wilsonAction 86-90; readAtLevel 91-92; cellsOfSites 94-95; torusFrame 96 (= ⟨L, t, n⟩); actionAtLevel 97-101.
- ClusterExpansionOfAStep/EffectiveDensityOfAStep.lean 29-51 and 230-238: weight 12-13; centered 16-17; bondFrom 18; FieldsAgreeNear 19-22; ColdExpansion 29-55 (positive 31, form 38-40, decay 41-43, local_density 44-51); Admissible 211-229 (a_ge 213, L_odd 214, σ_pos 216, E_ge 222, n0_ge 227, depth_lt 223); HasExpansion 230-238 (one f and one Hull witness for the whole TorusFunctional, all n >= n0).
- ClusterExpansionOfAStep/LumpsOnATorus.lean 52-78: partitionFn 52-53; logPartitionGap 54; baseChoices 55-59; bondKernel 60-67; averagedKernel 68-71; kernelImage 73-78; stepBlockFrame 29.
- ClusterExpansionOfAStep/FlowOfTheExpansion.lean 9-12: couplingFlow (t+1) = (expansionCoupling ..., kernelImage p x_t D_t).
- ClusterExpansionOfAStep/TheFlowIsTheLawOfTheChain.lean 9-10 (flowCoupling, flowFunctional), 13 (wilsonPartition), 23 (integral_eq).
- HoleBesideASecondHole/CutsLumpsBasesAndContours.lean 95-100 (usedContours: never empty, it falls back to allContours), 101-104 (contourMean: average of unit quaternions over usedContours), 105-107 (contourFit).
- ClusterExpansionOfAStep/TheKernelOfABond.lean 8 (updateBond), 11-23 (BondKernelProperties: partitionFn s >= 1 and logPartitionGap s >= 0 for s >= 0; K > 0; log K = -(a x) contourFit + logPartitionGap(a x ‖Wbar‖); integral over g of K(updateBond V c g) = 1). Proof file TheKernelOfABondProof.lean 32 (one_le_partitionFn, every real s). Export: TheStatementsProvedTogether/FromGaugeFixingOfTheStepProof.lean 121 (bond_kernel_properties).
- ClusterExpansionOfAStep/BasesExist.lean 7-9 (BaseChoicesNonempty); BasesExistProof.lean 358; export TheStatementsProvedTogether/FromZetaOfAGroundIsBorelProof.lean 116 (base_choice_exists).
- FreeEnergiesOfTheFlow/ExpansionAlongTheFlow.lean 6-9 (expansionAlongFlow: ExpansionHolds p and CouplingsAboveFloor p β t give HasExpansion p t x_t D_t and |x_(j+1) - x_j| <= 2B for j < t); proof ExpansionAlongTheFlowProof.lean 12 (closed theorem); export FromSimilarityCarriesTheInfiniteLatticeProof.lean 109.
- FreeEnergiesOfTheFlow/MassOfTheFlow.lean 7-12 (F measurable, F > 0, F bounded, integral = torusPartition > 0); export FromSimilarity...Proof.lean 107-108.
- FreeEnergiesOfTheFlow/FreeEnergyDefs.lean 15-19 (ExpansionHolds, CouplingsAboveFloor inclusive j <= t).
- ClusterExpansionOfAStep/ParametersOfARenormalizationStep.lean 71-88 (stepParameters: every constant from T, y1 := y at 86), 88 (floorMin = max(yC, 2^1600)), 126 (fits).
- Record: LANE/library/cmter-check-flat-flow.md (Claims 1-3, the common table), LANE/library/gap-k2-tool-design-check-astra62.md section 6 (the row-1469 one-bond bound [e^(-2κ), e^κ] on K).

## Failure criteria recorded before the derivations

- A-sign. Lifting a history gives only S_2n(V^up) <= 16 S_n(V). After multiplication by -x_k this is the right side for an upper bound on 16 log w_n - log w_2n, and the wrong side for a lower bound. If the claim had the reverse orientation (log w_2n - 16 log w_n), it would fail.
- A-domain. ColdExpansion.form and local_density need IsCold, n >= p.n0 and 2m+2 < n. With m = floor(n/4), 2m+2 < n fails at n = 4.
- A-normalization. The large sum has (2n)^4 = 16 n^4 sites. If the infimum in minimalAction were not bounded below, the Lean iInf would be 0 and the lift comparison would be void.
- B-normalization. If partitionFn(a x ‖Wbar‖) were not the Haar integral of the numerator for every Wbar, including Wbar = 0, the integral of K over the bond would differ from 1 by a (W,B)-dependent factor, and the identity would fail.
- B-order. If the factors were deleted after the average over B, the identity fails. Exhibited below with a two-base toy.
- B-domain. The bound needs ‖Wbar‖ <= 1 and a x_(k-1) >= 0.

Of these, only the B-order trap is realized, and only by a wrong reading. The brief's statement deletes inside the B sum, so it avoids the trap.

## A. Periodic lift

Setting. Fix the table, p = T.stepParameters y, β = β_k, and k with CouplingsAboveFloor p β k. Put D = flowFunctional p β k, x = x_k = flowCoupling p β k. ExpansionHolds p comes with the table (row 2338, Claim 3 predicate). expansionAlongFlow gives HasExpansion p k x D, so there is one f with ColdExpansion p k x D f. D is one TorusFunctional, a function of every side. So the same f, with the same constants p.E and p.weight, serves n and 2n. This answers "same witnesses on both tori": the witness is a property of the family n -> D n, not of one torus (EffectiveDensityOfAStep.lean 230-234). E and weight come from p, so they do not depend on k or n.

Let π be reduction modulo n in each coordinate, from side 2n to side n, and V^up = V ∘ π on links. π is a group homomorphism of ZMod(2n)^4 onto ZMod(n)^4. It maps unit steps to unit steps and siteOfInt to siteOfInt. Each fibre has 2^4 = 16 points.

Step A1 (curvature, PROVED). holonomy V^up x μ ν = holonomy V (πx) μ ν (FieldsOnATorus.lean 43-44 and π a homomorphism). So V^up is cold when V is. The trivial field is cold since σ > 0 (Admissible σ_pos), so w_n(1) = 1.

Step A2 (form, PROVED). By ColdExpansion.form at n and 2n (both >= n0):
log w_n(V) = -x S_n(V) + Σ_(y in T_n) centered f n y V, with S_n = actionAtLevel p.coupling L k univ.
Hence 16 log w_n(V) - log w_2n(V^up) = -x [16 S_n(V) - S_2n(V^up)] + [16 Σ_y c_n(y) - Σ_(y') c_2n(y')].

Step A3 (bounded infima, PROVED). 1 - Re q >= 0 for a unit q. blockFit W V c = ‖m‖ - Re(m u^(-1)) >= 0, because |Re(m u^(-1))| <= ‖m u^(-1)‖ = ‖m‖ for unit u. a = p.coupling >= 1 (a_ge). So by induction on the level every minimalAction value is >= 0, and every iInf in LevelsAndFields.lean 99-100 is over a nonempty range bounded below by 0. The Lean iInf is then the true infimum (ciInf_le and le_ciInf apply).

Step A4 (block frames at every depth, PROVED). For k >= 1, actionAtLevel at k uses frame torusFrame L (k-1) n: top = k, period at level j is n L^(k-j). The 2n frame has period 2n L^(k-j). At each level let π_j be reduction mod n L^(k-j). Facts used:
- cellsOfSites (torusFrame ...) univ is all cells, since the period at top is n (resp. 2n) and siteOfCoords top ∘ cast is a bijection.
- sitesOfCells(all cells, j) is all level-j sites. L is odd, so centredCube(L^(k-j)) is L^(k-j) consecutive integers, and the centres L^(k-j) z, z in [0, n), give n L^(k-j) consecutive integers. So innerBonds is all bonds and innerPlaquettes is all plaquettes with μ < ν, on both tori.
- readAtLevel at the top level is the identity on both tori.
- refineSite (multiplication by L, LevelsAndFields.lean 65-66) commutes with π: L·rep_(2m)(c) and L·rep_m(c mod m) agree mod L m. unitStep and stepDisplacement commute with π. So pathHolonomy X^up from z equals pathHolonomy X from π z for every path, and contourAverage X^up c = contourAverage X (π c). Cubes, permutations and the factor 1/(24 L^4) do not depend on the torus.
- Hence blockFit(W^up, V^up, c) = blockFit(W, V, π c) and wilsonAction(U^up) = 16 wilsonAction(U), the sums running over 16-point fibres.

Step A5 (lift by induction on depth; no minimizer needed, PROVED). Claim: for every level j and every small-torus field V at level j, M^(2n)_j(V^up) <= 16 M^n_j(V).
j = 0: equality by A4. j -> j+1: for any small W at level j,
M^(2n)_(j+1)(V^up) <= M^(2n)_j(W^up) + a Σ_c blockFit(W^up, V^up, c)   (ciInf_le, bounded below by A3)
<= 16 M^n_j(W) + 16 a Σ_c blockFit(W, V, c)   (induction, A4).
Take the infimum over W (le_ciInf, nonempty). So M^(2n)_(j+1)(V^up) <= 16 M^n_(j+1)(V). At j = k this is S_2n(V^up) <= 16 S_n(V). At k = 0 the action is wilsonAction on the torus itself, and equality holds. The ε-minimizing-history route gives the same result: nested infima over nonnegative terms equal the infimum over whole histories, and an ε-history lifts with 16 times its cost. Only the one-sided inequality is proved. I did not try to prove the reverse inequality; the claim does not need it.

Step A6 (sign, PROVED). x_k >= y1 = y >= 2^1600 > 0. So -x [16 S_n(V) - S_2n(V^up)] <= 0.

Step A7 (local density, PROVED). mixedDeriv at order 0: iteratedFDeriv of order 0 evaluates the function (iteratedFDeriv_zero_apply), and perturb with an empty family multiplies each link by expUnit 0 = 1. So the order-0 mixedDeriv of G at U is G(U). Apply local_density with k = 0, n, n' = 2n, y = π y', m = floor(n/4):
- 2m+2 < n and 2m+2 < 2n for n >= 5 (Lean-checked, box_condition).
- IsCold V and IsCold V^up (A1).
- FieldsAgreeNear V V^up (π y') y' m: V^up(y' + siteOfInt h, i) = V(π y' + siteOfInt h, i). This holds for every offset, so for every m.
- The bond family is empty, so the box and unit-vector hypotheses are vacuous.
Result: |c_n(π y') - c_2n(y')| <= E/weight(m) for every y'. Sum over the (2n)^4 = 16 n^4 large sites (Lean-checked volume_ratio). Each small y has exactly 16 preimages (Lean-checked on side 6 to side 3, fibre_sixteen_*). So |16 Σ_y c_n(y) - Σ_(y') c_2n(y')| <= 16 n^4 E/weight(floor(n/4)). This is two-sided.

Conclusion (PROVED on paper). For n >= max(p.n0, 5), every cold V on side n, and every late k with the flow above the floor through k:
16 log w_n(V) - log w_2n(V^up) <= 16 n^4 E/weight(floor(n/4)).
weight is increasing in m. Since FieldsAgreeNear holds for every m, the same proof allows any m with 2m+2 < n, for example m = floor((n-3)/2). This is a slightly better constant. It is the same kind of statement.

What follows for the independent integral. Nothing. V^up lies in the set {V' : V'(x + n e_i, μ) = V'(x, μ) for all x, i, μ}. Under fieldHaar(2n) one such equation alone has probability zero, because haarUnit has no atoms. So the claim bounds w_2n only on a Haar-null set. It gives no lower bound on I(2n) = ∫ w_2n, and so nothing for 16 log I(n) - log I(2n). It also says nothing about hot fields. Spreading it to a neighbourhood of the diagonal (ARGUED) costs a factor per free link variable. The per-link derivatives of log w_2n are of order x_k (the action term). The neighbourhood has Haar mass of order x_k^(-3) per each of the 60 n^4 free links, so the loss is of order 180 n^4 log x_k. That loss is extensive. So A answers the brief's question in the affirmative: it is a pointwise estimate on repeated cold fields only.

Guide (floating point, not a proof step): a random SU(2) field on the side-3 torus and its lift to side 6 give a wilsonAction ratio of 16.0 (guide_numerics.out).

## B. Removing last-step bond factors

Setting. k >= 1. F_n = kernelImage p x' D' with x' = x_(k-1), D' = flowFunctional p β (k-1) on the fine side nL (FlowOfTheExpansion.lean 11-12; LumpsOnATorus.lean 73-78). stepBlockFrame L n has period nL at level 0 and n at level 1, so readAtLevel at levels 0 and 1 is the identity. Coarse links of the side-n torus are exactly the bonds c of the kernel. Write s = p.coupling * x' and Wbar_c = contourMean(W, B, c). Then
K_c(W,B;v) = exp(s Re(Wbar_c v^(-1))) / partitionFn(s ‖Wbar_c‖),
F_n(V) = ∫ D'(W) |BC(W)|^(-1) Σ_(B in BC(W)) Π_c K_c(W,B;V_c) dW.
K_c depends on V only through V_c, and its denominator depends on (W,B) only.

Step B1 (one-bond normalization, PROVED and CITED). For fixed (W,B): if Wbar = r u with r > 0 and u a unit, v -> u v^(-1) preserves haarUnit (compact group, so Haar is invariant under inversion and translation). So ∫ exp(s r Re(u v^(-1))) dv = partitionFn(s r). If Wbar = 0, the numerator is 1 and partitionFn 0 = 1. So ∫ K_c dv = 1 in all cases. The release states and proves this as the third conjunct of BondKernelProperties (TheKernelOfABond.lean 23), exported at FromGaugeFixingOfTheStepProof.lean 121. K_c > 0 always.

Step B2 (identity, PROVED). All integrands are nonnegative and measurable, so Tonelli applies. Bounded measurability of F_n and D' is in MassOfTheFlow.lean 9-10. Joint measurability of the kernel is the release's sampler input, which I did not re-derive. Integrate V_A against product Haar with V = 1 off A:
∫ F_n(V_A, 1) dV_A = ∫ D'(W) |BC(W)|^(-1) Σ_B Π_(c not in A) K_c(W,B;1) Π_(c in A) [∫ K_c(W,B;v) dv] dW
= ∫ D'(W) |BC(W)|^(-1) Σ_B Π_(c not in A) K_c(W,B;1) dW.
The product over c in A factorizes because the V_c are independent and K_c reads V_c only. The deletion happens inside the B sum, for each B. Divide by F_n(1) = ∫ D' |BC|^(-1) Σ_B Π_all K_c(W,B;1) dW, which is > 0 by MassOfTheFlow.lean 9. The pinned law P(dW, B) = D'(W) |BC(W)|^(-1) Π_all K_c(W,B;1) dW / F_n(1) is a probability measure. Then
E_P[Π_(c in A) 1/K_c(W,B;1)] = F_n(1)^(-1) ∫ D' |BC|^(-1) Σ_B Π_(c not in A) K_c(W,B;1) dW = I_A(n).
Conventions. Zero norm: covered in B1. Empty base set: averagedKernel would be (1/0)·0 = 0 in Lean, and that W would carry no mass on either side. BaseChoicesNonempty is proved under Admissible (base_choice_exists), so the case does not occur.

Controls (PROVED).
- A empty: I_∅ = w_n(1) = 1 = E_P[1].
- A all: E_P[1] over all bonds deleted = F_n(1)^(-1) ∫ D'(W) dW (BC nonempty). ∫ D' dHaar(nL) = wilsonPartition(fineSide L (k-1) (nL)) = Z(n L^k) (TheFlowIsTheLawOfTheChain.lean 23). So the right side is Z(nL^k)/F_n(1) = I(n), as row 2338 Claim 1 states.
- Order of deletion (toy, PROVED by arithmetic). Take one W, two bonds, two bases with K_e1 = (1, 4) and K_e2 = (4, 1). The correct I_{e1} = Σ_B K_e2 / Σ_B K_e1 K_e2 = 5/8. Deleting e1 after averaging gives 1/avg_B K_e1 = 2/5. So factors must be deleted for each B before the B sum. The brief's formula does so.

Step B3 (one-bond bound, PROVED). With S removed, I_(S+e)/I_S = E_(P_S)[1/K_e(W,B;1)], where P_S ∝ D' |BC|^(-1) Π_(c not in S) K_c(·;1) is a probability measure because I_S > 0. By BondKernelProperties at V = 1, with r = ‖Wbar_e‖ and ρ = Re Wbar_e:
log(1/K_e(W,B;1)) = log partitionFn(s r) - s ρ.
r <= 1 because contourMean averages unit quaternions over a nonempty set (usedContours falls back to allContours). |ρ| <= r. Jensen with Haar mean 0 of Re gives partitionFn >= 1 (release: one_le_partitionFn). logPartitionGap >= 0 gives partitionFn(u) <= e^u. With s = h >= 0:
-h <= -s r <= log(1/K) <= s r + s r <= 2h.
A pointwise bound passes to the expectation under any probability measure. So exp(-h) <= I_(S+e)/I_S <= exp(2h). This matches row 1469's K in [e^(-2κ), e^κ].

Sharper lower end (PROVED). For fixed r, log Z(s r) - s ρ is smallest at ρ = r. The map r -> log Z(s r) - s r has derivative s(E_tilted[Re g] - 1) < 0, so its minimum over r <= 1 is at r = 1. So log(1/K) >= -logPartitionGap(h) = log Z(h) - h. For SU(2), Z(u) = 2 I_1(u)/u, so this is about -(3/2) log h + (1/2) log(2/π) at large h (guide: -8.175 against -8.173 at h = 200). The upper end 2h - O(log h) is attained near ρ = -r = -1, so it cannot be sharpened pointwise.

Size of h (PROVED from the record). CouplingsAboveFloor through k gives x_(k-1) >= y >= floorMin >= 2^1600 and |x_k - x_(k-1)| <= 2B (expansionAlongFlow, j = k-1 < k). Row 2338 Claim 3 gives x_k <= W'(g0) for k >= K0. So 2^1600 <= h <= p.coupling (W'(g0) + 2B), uniformly in k >= K0 at fixed g0. h is bounded, but it is not small.

What is lost on summing over marks (PROVED). Telescoping over the marks of A gives
-|A| logPartitionGap(h) <= log I_A(n) <= 2h |A|.
The pointwise sup/inf discards all correlation in P_S. For A all (4 n^4 bonds), this bounds log I(n) only between about -6 n^4 log h and 8 h n^4. The lower end agrees in form with freeEnergyLowerBound's -(C1 + 6 log x_t) n^4 (consistency, ARGUED). The fold 16 log I(n) - log I(2n) gets only a bound of order h n^4 with h >= 2^1600. A per-bond constant leaves an extensive error, as the brief warns.

Depth-zero control (b >= 2, b | n, n >= 4; PROVED, finite parts Lean-checked at n = 4, b = 2).
- Each direction-four link (x, 4) lies in exactly 6 plaquettes: (x, μ, 4) and (x - e_μ, μ, 4), μ = 1, 2, 3 (six_plaquettes). With one non-identity link u, the holonomy is u or u^(-1), and Re u^(-1) = Re u = Re tr U/2.
- Marked links from sites in (bZ)^4: there are (n/b)^4 of them (marked_number: 16 at n = 4, b = 2). No plaquette holds two of them, since x + e_μ is never ≡ 0 mod b in coordinate μ (marked_separated). Exactly 6·(n/b)^4 plaquettes hold one (marked_plaquettes: 96).
- So the restricted bare integral factorizes: Π over marks of ∫ exp(-6β(1 - Re u)) du = h_β^((n/b)^4). Confirmed.
- Adjacent parallel links e1 = (x, 4), e2 = (x + e_1, 4) share exactly one plaquette, (x, 1, 4), with holonomy u2 u1^(-1). Together they lie in 11 plaquettes (one_shared, eleven_total). d/dβ log I_(e1 e2) at 0 = -E_Haar[Σ_11 (1 - Re hol)] = -11, since Re u1, Re u2 and Re(u2 u1^(-1)) all have Haar mean 0. Each singleton gives -6. The connected log C(β) = log I_(e1 e2) - log I_e1 - log I_e2 has C'(0) = -11 + 6 + 6 = +1 (connected_slope). Products of singleton ratios therefore lose the common plaquette, at first order in β. Identity B does not use such a product: P_S keeps the joint law, so B is not affected. The one-bond bounds, applied one by one, discard exactly this kind of correlation.

## Lean and numerics

No release declaration was built or run. I found no compiled release, and row 2306 records that the release cannot be imported on the Mini. The release statements above are CITED by file and line, and the export lines were read at the pin.

Lean 4.36.0 kernel on the Mini, core Lean only, plain `decide`, `omega` and a proof term. No sorry, no native_decide. File `cmteu-check-coarse-links/CoarseLinksArith.lean`, SHA-256 95f925a03b93b9edb925560ccb68811f31b29a592d3fb897307a639135378835, folder "/Volumes/SANDISK SSD/lean-replay/r2343". Free memory before the runs: 65% and 56%. The first run (SHA-256 0435715c...) failed on the elaborator's default maxRecDepth for the list `decide` goals, and `#print axioms` showed sorryAx for those goals. The second run adds `set_option maxRecDepth 200000` and `maxHeartbeats 0`. Exit 0, 28 s. Verbatim output (`coarselinks.out`):

```text
'CoarseLinks.volume_ratio' depends on axioms: [propext]
'CoarseLinks.box_condition' depends on axioms: [propext, Classical.choice, Quot.sound]
'CoarseLinks.fibre_sixteen_origin' does not depend on any axioms
'CoarseLinks.fibre_sixteen_other' does not depend on any axioms
'CoarseLinks.six_plaquettes' does not depend on any axioms
'CoarseLinks.six_plaquettes'' does not depend on any axioms
'CoarseLinks.one_shared' does not depend on any axioms
'CoarseLinks.eleven_total' does not depend on any axioms
'CoarseLinks.marked_number' does not depend on any axioms
'CoarseLinks.marked_separated' does not depend on any axioms
'CoarseLinks.marked_plaquettes' does not depend on any axioms
'CoarseLinks.connected_slope' does not depend on any axioms
```

Scope of the Lean file. It proves (2n)^4 = 16 n^4 for all n, and 2 floor(n/4) + 2 < n, 2n for all n >= 5. It checks the 16-point fibres of reduction from side 6 to side 3 at two small sites. It checks the plaquette incidences of the depth-zero control on the side-4 torus with the release's plaquette link order, and the integer -11 + 6 + 6 = 1. It does not formalize the lift induction, the deletion identity or the one-bond bound. Those are hand proofs.

Floating point (guide only, `guide_numerics.py`, `guide_numerics.out`). The depth-zero lift ratio is 16.0. The Monte Carlo mean of K over v is 1 within sampling error for s in {0.5, 3, 20} and ‖Wbar‖ in {0, 0.3, 1}. The sampled range of log(1/K(1)) lies inside [-s, 2s], and its aligned value matches -(3/2) log s + (1/2) log(2/π).

## Re-derived here

A1-A7 in full; B1 (also CITED as a release theorem), B2, the A-empty, A-all and order controls, B3 and its sharpening, the size of h, the telescoped bound and the depth-zero control.

RESULT: A HOLDS: for n >= max(p.n0, 5), cold V and late k above the floor, 16 log w_n(V) - log w_2n(V^up) <= 16 n^4 E/weight(floor(n/4)). It is proved by induction on depth (no minimizer needed; the infima are bounded below by 0), with sign fixed by x_k > 0 and the order-0 local_density at every large site. It is a pointwise statement on the Haar-null set of periodic cold lifts, and nothing follows from it for I(2n) or the fold. B HOLDS: I_A(n) = E_pinned[Π_(e in A) 1/K_e(W,B;1)] for every k >= 1 and every A (A empty gives 1, A all gives Z/F_n(1)), from the release's ∫K = 1 with deletion inside the base sum. The one-bond bound exp(-h) <= I_(S+e)/I_S <= exp(2h) holds; its lower end sharpens to exp(-logPartitionGap(h)), about h^(-3/2). h is bounded at fixed g0 but h >= 2^1600, and summing over marks gives only an extensive bound of order h n^4 on the fold. The depth-zero control confirms h_β^((n/b)^4) and a connected slope of +1 for a shared plaquette. Nothing failed. The first unproved step is unchanged: a non-extensive bound on 16 log I(n) - log I(2n) for the independent integral. Neither A, a diagonal-only bound, nor B with per-bond constants supplies it.
