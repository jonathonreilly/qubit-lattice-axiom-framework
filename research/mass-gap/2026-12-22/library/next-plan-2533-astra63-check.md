# Check 0 of the row 2533 plan (FINISH row 2536)

Checker: Claude Opus 5.6, maximum effort, fresh session, not the author (author: gpt-6.3-astra).
Status: COMPLETE. The claim register is §12, the dispatch decision §13, and the result line is last.

**Short answer.**
- **J can start now.** H follows when J files, and M when H files. J, H, M and C go out as written. P is not earned.
- No claim of PLAN fails, including §5. Everything that holds on the matched phase is conditional on the November statements, which I took as hypotheses.
- First unproved step: the sign (13), 2U₂ + 3(V₂−F₂) < 0. A direct entry, H and M are also open. The gap is not proved.
- Two records are needed, with no change to any text. Before J, the lead notes that rows 2534 and 2535 were considered (§10.5). Before M, its count names line B beside line D (§10.3).

Labels: PROVED (complete written proof here or in the cited lines, read by me), CHECKED (by whom), ARGUED, GUESSED, CITED (file and line).
"HOLD / FAIL / OPEN" are used only in the claim register.
Short names: LANE, PLAN, N, PM as in PLAN §1.1. M0 = `_releases/OpenAI-YM-20261104/lean/YM/`. Line numbers of PLAN are those of `LANE/library/next-plan-2533-astra63.md`.

## 1. What was checked, and in what order

- PROVED (byte comparison) · The PLAN file in LANE has SHA-256 `21b00c1e…1392`. The author's own integrity log (`audit3.log`) pins `0b2af2ca…db5c`. Undoing the link prefix `../ym4d-plan-2533/` → `ym4d-plan-2533/` reproduces the author's hash exactly, so the library copy differs from the author's text only in those link prefixes. The six run texts embedded in PLAN §2 equal `0/J/H/M/C/P.txt` byte for byte, and both embedded Lean logs equal `job1.log` and `job2.log`.
- PROVED (hash) · `cmtev-contract-r8.md` matches the pin in `GOAL.md:24`; §0 runs from line 32 to line 230.
- NOT AVAILABLE · `ym4d-plan-2533/public/` (`clay.pdf`, `shear.pdf`), which PLAN cites, is not in the staged folder. PLAN names LANE at `968a26ff1`; the staged lane tip is `fc70cb538`.
- Order of work: primary files and my own derivations first (§§2–7 below), then my own Lean and numerics, and only after that the earlier assessments that PLAN leans on. The point where I opened them is marked.
- The November statements are used as hypotheses only. Nothing in the construction was replayed or verified.
- Continuity. My working context was condensed once during this run, after the source readings and before §§10–13 were written in final form. I then re-read PLAN in full, and reopened the sources in §10.1 and the rule, gate and ledger lines of §10 at the cited places.

## 2. Reconstruction: field, phase, time units, limits

CITED (N) and re-derived where a computation is shown.

- **Witness.** One simple matrix group g (N/Geometry:16–45), one `Wilson.Construction`, one `MatchedRun` for it, one strictly increasing period sequence, its returned refinement and the selected character c_* of that hierarchy. Every quantity below belongs to that one tuple.
- **Stress.** Time is N's last axis, written 0. N/VacuumReconstruction:37–40 has T^M_ab = −ζ_aζ_b T^E_ab with ζ_time = −i, ζ_space = 1, so T^M_0j = i T^E_0j and T^M_00 = T^E_00. With N/FreeFields:91–95 (stress = −(F_al·F_bl − δ_ab F²/4)) the free T^M_00 is +(E²+B²)/2, so the sign is the physical one.
- **Curl.** W_ij = ∂_iT_0j − ∂_jT_0i. The two factors i give W^M W^M = −W^E W^E, so C(t) = −Σ_{i<j}⟨W^E_ij(t) W^E_ij(0)⟩ ≥ 0, as PLAN line 42 says.
- **Spin-two formula (4).** PROVED again: at momentum k along axis 1 and rest mass √s, conservation removes the rest time row, the boost gives T_0j = (|k|/√s) T'_1j for transverse j, and the curl multiplies by |k|. So W_1j = i(|k|²/√s) T'_1j, W_23 = 0. The rest covariance s²‖B‖² dρ with ‖B‖² = 1/2 for each of the two shears gives dν = s|k|⁴ dρ₂(s) d³k/(2E). The rest trace and the null pp part give longitudinal rows and drop out.
- **Units.** Time is the physical time of the matched run: N/PM/Measurement:22–25 gives g_r √(2b₀ log(1/r)) → 1 in the same r. A change of unit shifts log(1/t) by a constant, which moves a/log(1/t) only at order 1/log², so the sign and value of a in J do not depend on the unit. d, A, h_k and M are invariant under a change of unit.
- **Limits.** Mesh at fixed period, then the refined period sequence, then train separation and character localization, then the spatial displacement of the difference quotient, and only then any motion of the physical time t. PLAN line 29 states this order; (3), H and M need no other.
- **Two facts I use later.** (a) t⁶C(t) is strictly decreasing, by (4) with z = tk, so d(t) > 6 log 2 ≈ 4.1589 for every t. Hence the levels k = 0 and k = 1 of (H) are always empty on this detector, and d_* = 10 log 2 ≈ 6.9315 lies inside level k = 2. (b) C is not identically zero on this witness, because Y₀ = 72p > 0 (§7).

## 3. The detector, at exactly its imported scope

The imported statement is `next-plan-2524-astra63.md:398–453`: if the curl measures have no weight on (0, a/2], the whole phase has no spectrum on (0, a/16]. I re-derived it from its hypotheses, before opening its check.

PROVED (re-derivation) · Units with a/16 = 1, so curl vectors have energy ≥ 8 (there is no zero-energy part). Let ψ be a vector in the band 0 < H ≤ 1 and A a compactly smeared word.
1. B(t,x) = ⟨ψ,[W_I(t,x),A]Ω⟩ is supported in |x| ≤ |t|+D by locality. The term with W_I on the vacuum has frequency ≥ 8. The other has ω = p⁰−q⁰ with p in the band and q in the forward cone, so ω ≤ 1−|q| ≤ 2−|k|. So supp B̂ ⊂ {ω ≤ 2−|k|} ∪ {ω ≥ 8}.
2. Smooth in frequency, insert cos(y√(t²−|x|²)) and get a solution U(ω,k,y) of a wave equation with one more space dimension and zero jet on y = 0, 9/4−|k| < ω < 31/4.
3. Tips (15/2, k, 0) and (5/2−20, k+20n, 0) are in that region: 5/2−20 > 9/4−|k|−20 and 5/2−20 < 31/4. Their separation is timelike: 25 > 20. The observation point (3,k,y), |y| ≤ 4, is inside the double cone: 4 < 9/2 and 20²+4² = 416 < (41/2)² = 420.25. The backward cone from (ω,k,0), |ω| < 1/2, meets time 3 in a ball of radius 3−ω < 7/2 < 4. So B̂ = 0 on |ω| < 1/2 for all k. (These inequalities are in my Lean file, §8.)
4. The rotation generator is a spatial moment of the curl. That moment vanishes for time tests with frequency in (−1/2,1/2); for all compact time tests it equals a constant distribution times the rotation matrix element, and the constant extends to a test of integral one inside that frequency window. So the matrix element is zero, for all words A.
5. So all rotations act trivially on the band, hence U(x) = U(−x) there, so translations are trivial and the band has momentum zero. A nonzero boost moves strictly positive energy off momentum zero, so strong continuity forces the band to be {0}.

What the implication uses, and PLAN must not lose: rotations implemented by the integrated stress on **all** letters, locality, covariance, spectrum condition, cyclicity, and the positive trace amplitude (N/CorrelationHierarchy:177–197) for a nontrivial space. It uses no statement about which states the three curls create from the vacuum.

PROVED · With every a < 2m_W, m_W = inf supp ν: m_phys ≥ m_W/8. The constant in PLAN line 92 is right.

**Test: an invisible light state.** Suppose a light scalar of mass m₀ is not created from the vacuum by any curl. Then ν does not see it. The theorem still bounds it, through the matrix elements ⟨m₀|T|m₀⟩: these are nonzero because T rotates that state. The size of the constant is sensible: since T has a nonzero two-particle form factor, one expects m_W ≤ 2m₀, and the theorem gives the weaker m_W ≤ 8m₀. If the state is invisible also to the rotation charge (a hidden translating spectator, or a stress blind to it), a premise fails and nothing is concluded. PLAN lines 44 and 131 say this. No error found.

## 4. PLAN §1.3, claim by claim

Write f = log C, μ = −f′. All statements were re-derived; every one is a finite or monotone argument.

- PROVED · v₁ = e^{−tE/2}, v₂ = e^{−3tE/2} in ⊕L²(ν_ij) have ‖v₁‖² = C(t), ‖v₂‖² = C(3t), ⟨v₁,v₂⟩ = C(2t). So A(t) = −log(squared normalized overlap) = log(1 + relative variance of e^{−tE}) under e^{−tE}dν/C(t).
- PROVED · d(t) = ∫_t^{2t} μ, d(ct) ≤ c·d(t) for c ≥ 1, d(t)/t ↓ m_W. (μ(t) ≤ [f(t₀)−f(t)]/(t−t₀) because μ decreases, and f(t) ≥ log ν([m_W,m_W+ε)) − (m_W+ε)t.)
- PROVED · Entry. log(Y(t)/Y(2t)) = d(t) − d_*, so Σ_{j≥1}(d(2^{−j}t) − d_*) = log(Y₀/Y(t)). If Y(t) < Y₀ at one t, some earlier dyadic time has d > d_*. J's asymptotic sign with a > 0 gives this.
- PROVED (1) · B = 2d(t)−d(2t) = 2f(t)−3f(2t)+f(4t) = 2A(t) + [f(2t)+f(4t)−2f(3t)]. Second differences are ∫(h−|u−x|)₊ f″(u)du, increasing in h at fixed centre x = 3t; t ≤ 3t/2 gives the bound by A(3t/2). Also A(t) = d(t) − [f(2t)−f(3t)] ≤ d(t).
- PROVED · e_k. d(3t/2) ≤ (3/2)d(t) < 3·2^k < 2^{k+2}. If d(3t/2) is in level i ≤ k+1 then A(3t/2)/d(t) < 2^{i+1−k}h_i; if d(3t/2) < 1 the ratio is < 2^{−k}. So B/d ≤ e_k. Column sums are 8 (i ≥ 1) and 4 (i = 0), so Σe_k ≤ 10Σh_k + 2.
- PROVED (2) · With e_k ≤ 1/2 for k ≥ K and d(t₀) ≥ 2^K: d(t_{j+1}) = 2d(t_j) − B(t_j) ≥ (3/2)d(t_j). Three visits to one level would need (3/2)² < 2, so there are at most two. d(t_{j+1})/t_{j+1} = (d(t_j)/t_j)(1−z_j), z_j = B/(2d) ≤ e_k/2 ≤ 1/4, and log(1−z) ≥ −2z gives Σ log(1−z_j) ≥ −Σ_j e_{k(j)} ≥ −2Σ_{k≥K}e_k. This is (2) with its constant.
- PROVED, converse · A gap gives m_W > 0, d(t) ≥ m_W t. For large t, m_W ≤ μ ≤ 2m_W, so a visit to level k has t ∈ [2^{k−1}/m_W, 2^{k+1}/m_W], and A(t) = ∫_t^{2t}[μ(u)−μ(u+t)]du ≤ t(μ(t)−μ(3t)) gives A/d ≤ [μ(2^{k−1}/m_W)−μ(3·2^{k+1}/m_W)]/m_W. Since 3·2^{k+1} < 2^{k+3} the interval lies in four consecutive dyadic ones, so the sum is at most 4μ(T)/m_W plus finitely many terms ≤ 1. No regularity of the edge is used.
- PROVED · M and entry give unbounded d: each use of M raises the reading by at least δ, so at most ⌈(L−l)/δ⌉ uses leave [l,L] through the top. A gap gives M: visits have τ ≤ t ≤ L/m_W, and one n with 2^nτm_W ≥ L+1 works with δ = 1.
- PROVED · The spike remark: for u ∈ [s/2,s], d(s) ≤ 2d(u). So a single spike serves all earlier visits and says nothing about later ones. PLAN draws only the forward implication. **No false converse was found.**

Summary of the logic, all on one witness with a nonzero detector: H ⟺ (d bounded, or gap). H and d unbounded ⟺ gap. Entry and M ⟹ d unbounded. Gap ⟹ entry, M, H. So entry ∧ M ∧ H ⟺ gap, which PLAN states and which earns no progress as a reduction.

## 5. PLAN §1.4, claim by claim

- PROVED, conditional on the cited train argument (3) · Reflection about the fixed cut X = (0,L) and conditional independence of the two halves give (p_r,p_s) = E[ΘQ_r·Q_s]: one reflected word with central tokens at heights −r and s. Unequal heights cost nothing, since only the central pair changes. The train polynomial P is the same for all heights, so each pair gets the same weight |P(χ)|² on the phases, and the central two-point function at χ is translation invariant with separation r+s. Localizing at c_* and then taking the displacement limit gives C(r+s). The rounding of r and s can be made consistent for a finite list. This is the equal-height argument of `plan-2524-D-astra63.md:226–255` with one more index, not a new hypothesis.
- PROVED · J₂(p,q) = ‖p‖²‖q‖² − |(p,q)|² (Lagrange), and log(1+J₂/|(p,q)|²) → A(t). d(t)−B(t) = d(2t)−d(t).
- PROVED, examples in (4) · dρ₂ = ds: C ∝ t^{−10} exactly, d ≡ d_*; H holds, M is vacuous, entry fails. With g(s) = 1−c/log(e+√s): Y/Y₀ = 1 − c/log(1/t) + o, so a = c; 1−c ≤ g ≤ 1 gives d ≤ d_* + log(1/(1−c)), so H holds and M fails. With g·e^{−1/s}: the exponent after s = t^{−2/3}u, k = t^{−1/3}z is −t^{2/3}(√(u+|z|²)+1/u), with minimum b = 3·2^{−2/3} ≈ 1.8899 at u = 2^{2/3}, z = 0. So log C ~ −b t^{2/3}, d → ∞, d/t → 0: M holds, no hole. H fails, and directly: A/d → (2^{5/3}−1−3^{2/3})/(2^{2/3}−1) ≈ 0.161, so h_k does not tend to zero. With g·1_{s≥s₀}: a = c, and all three hold.
- ARGUED · PLAN line 133 (U(1), thin slab, five dimensions, coexistence) is labelled as expectation and is used for nothing.

## 6. The three requested stress tests and the search for a hidden I or D

- **Smoothed threshold with no first atom.** PROVED by the converse above, which needs no atom. For density e^{−1/(s−s₀)} above s₀ > 0: A/d is of order t^{−1/2}, so h_k is of order 2^{−k/2}, summable.
- **Long but temporary decline.** For a massive spectrum plus a radiative tail of small weight ε, d rises to a finite maximum of order log(1/ε) and then returns to a bounded value. H holds (finitely many levels), M fails. So "H plus one large observed loss" proves nothing until the loss passes the threshold 2^K computed from the same h_k. PLAN says this (lines 66, 88). Formula (2) then makes a prediction that can fail: for every such spectrum, max d < 2^K for every K with e_k ≤ 1/2 for all k ≥ K. Tested numerically in §9.
- **Light state of tiny weight in the curl itself.** This is the same test with the tail replaced by a light massive component: m_W is then small and (2) must return a small number, not the heavy mass. Tested in §9.
- **Hidden form of D?** D (`plan-2524-D-astra63.md:18,37`) concerns the size of low spectral weight, equivalently readings Y(t). Put r_n = d(2^n t₀) − d_* and R_n = Σ_{j<n} r_j, so Y(2^n t₀) = Y(t₀)e^{−R_n}. The late dip (E) is limsup R_n = ∞. M asks that r_n escape every bounded positive window, in one dyadic ladder step count uniform over visits. The density min(s,1)ds has C ~ t^{−12} at large t, so Y → 0 and d → 12 log 2: (E) and D hold and M fails. The density ds has H without (E) or D. So neither M nor H is a relabeling of D or of (E). In the other direction, entry and M do not give (E) either: that is C1 in §11, my own example, and the conclusion does not need it.
- **Hidden form of I?** I is a three-point statement about a soft response. H and M are determined by the vacuum two-point function of one field. Neither contains a three-point quantity. H is an upper bound that a radiative phase satisfies, which I is not.
- **Overlap that does exist.** M's unpaid step, an actual lower bound for the growth of the loss per doubling on the Wilson law, is the same kind of dynamical input that D's own row estimate lacked. This matters for the count of rounds and is treated in §10.

## 7. PLAN §5, claim by claim

All statements here are conditional on the November declarations as hypotheses. I read those declarations, not their proofs.

**7.1 One Ward action.** N/PM/Measurement:29–34 gives one W with ∀d ∀ᶠr equivariance under signed permutations. That W carries its own translation law, tensor law, divergence law and covariance (N/StressTensor:59–91). PLAN uses this same W throughout (line 290). Only cutoff d = 4 is used for labels; derivatives are taken in shape coordinates, so no frame at cutoff 5 is needed. HOLDS.

**7.2 Sector four.** PROVED again. Weight ≤ 4 allows constants, one linear jet (no color-invariant functional, since a fixed adjoint vector is central) and two undifferentiated curvatures. An invariant real bilinear form on a compact simple algebra is a multiple of the metric: the symmetric part has ideals as eigenspaces; for the skew part, K ad_X is both symmetric and skew. So sector 4 = span{1} ⊕ Sym²(two-forms).

**7.3 Formula (5).** The map (a,b) ↦ J_r^{-1}(r⁴T_ab), a ≠ b, is equivariant under the 384 signed permutations. My character count (kernel, `Perm.lean`): Sym² of the six faces contains the trivial representation once, and the off-diagonal symmetric tensors once; that family is irreducible. So r⁴T_ab = u_rJ_rS_ab with one scalar, and u_r → 1 by N/ScalingLimits:108–110. HOLDS. Second path: N/PM/Correlations:65–71 expands the same coordinates in g_r, so u_r itself has an expansion Σc_kg_r^k, c₀ = 1. PLAN does not need this.

**7.4 J_r1 and J_rP are invariant under all rotations.** PROVED again. Finitely many spectator readings separate free sector 4 (N/FreeFields:108–110), and by the all-radii limit they still separate T.Field 4 for small r. A rotated unit deletes its slot, so it is the unit. The trace ΣT_aa is invariant by the tensor law. Both lie in the two-dimensional signed-axis fixed space, and they are independent, since otherwise the centered trace would vanish against amplitude 3·dim/π⁴ > 0 (N/CorrelationHierarchy:194–196). HOLDS. This step is needed, because the frame is equivariant only on signed axes while the probe uses 45° rotations.

**7.5 Formula (6) and its signs.** PROVED again. The translation law at (0,re) with window χ(·/r) gives, after multiplying by r, V(G_r) = −Σ_ab∫∂_aχ_b(y)⟨r⁴T_ab(ry)J_rP(0)J_rP(re)⟩dy with χ_b = e_bχ. The powers are r·r^{−1}·r⁴ against r⁴T. Replacing e_bχ by the divergence-free v_b changes a function vanishing near both insertions, so the change is a divergence and costs nothing. ΣD_abT_ab = Σq_α act_{R_α}T_{a_αb_α}, and covariance pulls the positions back by R_α^{-1}. So V = u_rF. Two curls give r²·(r⁴)² = r^{10}, so Y(cr) = u_r²U_c. HOLDS.
- **Different data path for the sign.** I evaluated the free stress flux directly from Wick contractions, without the Ward law: ∮_{|y|=r} n_a⟨T_a0(y)P(0)P(e)⟩dS = **+96p**, equal to V₀. Exact in the kernel (`Flux.lean`), and numerically through PLAN's own shell probe −∫D_ab⟨T_abPP⟩ (§9). So N's stress sign, PLAN's minus sign in F and the value F₀ agree.

**7.6 Formula (7).** V₀ = F₀ = 96p, U_{c,0} = Y₀ = 72p. HOLDS. PLAN's Hessian, reflection form, multiplicities and shear jet were re-derived by hand. Independent path for 72p: the free ⟨T₁₂T₁₂⟩ at time distance t is 2p/t⁸, which fixes the constant spin-two density c = p/(640π) through (4); the curl of that same density is 46080πc/t^{10} = 72p/t^{10}. This also shows that (4) and (7) use the same normalization.

**7.7 Formula (8).** PROVED again. N/PM/Correlations:39–55 bounds the value and every shape derivative on compact separated sets by A|g_r|^{N+1}, uniformly over phases. `reference.coefficients.correlation` is `graphCorrelation` by definition (N/PM/Reference:18–21,44–45), so the partial sums are the converted graph sums. N/FormalConversion:41–64 has Z starting at the identity, preserving weight and signed axes, so Z P = z_PP, Z S = z_SS with no unit mixing at weight four. The three readings scale by z_S², z_P², z_Sz_P² and U(V/F)² is unchanged (kernel). f(0) = 0, f′(0) = 1. Denominators tend to 96p ≠ 0. HOLDS.

**7.8 Parity and color.** HOLDS, conditional on (W) and (P) of `plan-2514-S-plus-astra63.md:308–310,412–418` and on the label premises PLAN names.
- A quadratic mark of interaction order a has 2+a slots, cubic vertices have order 1, quartic order 2 (`…S-plus…:33–37,45`). Closed pairings force total order even (kernel, for any number of marks). S-plus line 883 states the same parity.
- At order two the connected color diagram has two brackets: a theta graph (±D_gC_A) or a tadpole f_aab = 0. No detached color circle can occur, because each vertex and each dot product is color connected. Disconnected parts contain a singleton of positive height, which (P) sends to zero.
- PLAN does not use S-plus's open items, and I found no place where §5 needs one.
- The S-plus check held (W) with the colour convention "as cited (not read by me)". I read those definitions: `M0`Gauge/Colors:136–154, `M0`MS/Wilson/LieWords:11–17, N/FreeFields:29–35. They use one matrix commutator in one trace-normalized frame. FormalConversion:15–20 builds b₀ from the same bracket and metric, so the C_A in D_gC_A and the C_A in b₀ are the same number. The slope 11C_A/(24π²) elsewhere in the release is 2b₀.

**7.9 Formula (9).** a = −η/(2b₀) = −(π⁶/66)·[2U₂+3(V₂−F₂)]/(D_gC_A). HOLDS (kernel arithmetic). b₀ = 11C_A/(48π²) is N/FormalConversion:15–20. In defining SU(2), N's normalization has C_A = 8 and b₀ = 11/(6π²) (kernel). Independence of the simple group and invariance under S → (1+σx²)S follow.

**7.10 Formula (10) and the tail argument.** PROVED again. The point that makes it legitimate is (11): the frame and u_t are frozen at t, and only the shape c moves, so every derivative φ^{(j)}(L) has its own finite-order expansion in the one number g_t. Nothing is differentiated through g_t or through a little-oh. The four cases (first nonzero order j with j/2 ≤ 1; between; equal; none) are complete. L²φ′ → a and L³φ″ → −2a give the three limits, with signs t d′ = φ′(L−h)−φ′(L). HOLDS, including a = 0. The energy identities tE_tE = 10+φ′ and tE_tE−t²Var_tE = −φ″ hold.

**7.11 Formula (12).** HOLDS, by a second derivation: 1/g² runs by 2b₀ log c, so g_{cr}² = g_r²(1+2b₀g_r² log c+…); then the g²-coefficient cannot depend on c and the g⁴-coefficient changes by 2b₀η log c (kernel). This agrees with PLAN's sign.

**7.12 Limit on use.** HOLDS. Removing s < s₀ from the spin-two density changes Y by O(t⁴): the removed part is at most a constant times t^{10}∫|k|³e^{−t|k|}d³k. So no finite or all-order short-distance reading of this observable decides the gap.

**7.13 The first missing coefficient (13).** OPEN, and correctly identified. 2U₂+3(V₂−F₂) < 0 is equivalent to a > 0; it is sufficient, and not claimed necessary, for one entry d(t) > d_*. If the combination were zero, a later order could still pay the entry.

**7.14 The published sign.** CITED · I read the shear paper (arXiv 1109.6548, PDF as served on 2026-12-21, SHA-256 `13007e2f…`, the same file the author pinned). Eq. (4.9)–(4.10), PDF page 9: the vacuum shear spectral density is multiplied by 1 − (20/9)g²N_c/(4π)² + O(g⁴), with stress (2.2) = δF²/4 − FF, the same form as N's. PLAN line 157 reads it correctly.
GUESSED (mine, conversion arithmetic in the kernel, identification not proved) · **If** that number is the Ward-normalized one, then 2U₂+3(V₂−F₂) = −20·D_gC_A/π⁶ and a = 10/33 ≈ 0.303, for every compact simple group. The missing step is exactly the one PLAN names in line 452: relating the paper's D-dimensional stress to the raw four-axis mark S, including finite evanescent parts, or evaluating V₂−F₂. A citation is not a computed coefficient, so this pays nothing. It is a sharp number that J can be tested against.

**7.15 The guide.** PLAN's synthetic test does what it claims. It tests normalization bookkeeping only.

## 8. My Lean recomputation (4.36.0 kernel, own encodings)

Folder `check-2536/lean/`. All files exit 0; no `native_decide`, `sorry` or axiom declarations; memory free 57–71% before the runs, one job at a time. What each file proves is finite algebra, arithmetic or decision logic. No file states a fact about a field theory. At the end I reran all five of my files: exit 0, with the same axiom lines as below.
- `Scales.lean`: tips and cones of the hole theorem for all |k|; (1); tent comparison; level bound; the geometric column for every length; at most two visits and the resulting factor 2 **for every series and every walk** (`twoVisits`); the polynomial part of log(1−z) ≥ −2z; empty levels 0 and 1; the thin-tail ratio > 0.15.
- `Flux.lean`: F₀ = +96p from Wick contractions, exact over ℤ[√3] to first order in the radius; exact sphere moments; the spectral route to 72p.
- `Perm.lean`: multiplicities behind (5).
- `Order.lean`: parity, conversion cancellation, second and fourth coefficients, running-coupling derivation of (12), growth ratio, prefactor 1/66, SU(2) color sum.
- `author/`: the author's `Angles.lean` and `Free.lean`, rerun. Output identical to `job1.log` and `job2.log`, byte for byte.
- `Gates.lean`, **added after the marker in §10**: the logic of the package and of the adverse uses, round counts as arithmetic, PLAN rule 7 read literally, and the integer facts behind C1. The truth values in `table` and the numbers in `onFile` are inputs from §§5, 10.3 and 11. The kernel checks what follows from them, not the inputs themselves.

~~~text
'Scales2536.tips' depends on axioms: [propext, Classical.choice, Quot.sound]
'Scales2536.balance' depends on axioms: [propext, Classical.choice, Quot.sound]
'Scales2536.tents' depends on axioms: [propext, Quot.sound]
'Scales2536.levelAbove' depends on axioms: [propext, Quot.sound]
'Scales2536.geoSum' depends on axioms: [propext, Quot.sound]
'Scales2536.columns' depends on axioms: [propext, Classical.choice, Quot.sound]
'Scales2536.step' depends on axioms: [propext, Quot.sound]
'Scales2536.thirdVisit' depends on axioms: [propext, Quot.sound]
'Scales2536.sum_mono' depends on axioms: [propext, Quot.sound]
'Scales2536.strictSub' depends on axioms: [propext, Quot.sound]
'Scales2536.twoVisits' depends on axioms: [propext, Quot.sound]
'Scales2536.logPart' depends on axioms: [propext, Classical.choice, Quot.sound]
'Scales2536.logPartSign' depends on axioms: [propext, Classical.choice, Quot.sound]
'Scales2536.fourIntervals' depends on axioms: [propext, Classical.choice, Quot.sound]
'Scales2536.levels' depends on axioms: [propext, Classical.choice, Quot.sound]
'Scales2536.thinTail' depends on axioms: [propext, Classical.choice, Quot.sound]
'Scales2536.eighth' depends on axioms: [propext, Classical.choice, Quot.sound]
'Flux2536.moments' does not depend on any axioms
'Flux2536.inverse' does not depend on any axioms
'Flux2536.flux' does not depend on any axioms
'Flux2536.wardMatches' does not depend on any axioms
'Flux2536.spectral' does not depend on any axioms
nice -n 10 ~/.elan/bin/lean -j1 -M 4000 $f.lean  1.04s user 0.15s system 98% cpu 1.202 total
'Perm2536.size' does not depend on any axioms
'Perm2536.multiplicities' depends on axioms: [propext]
nice -n 10 ~/.elan/bin/lean -j1 -M 4000 $f.lean  1.14s user 0.16s system 98% cpu 1.314 total
'Order2536.ranks_eq' depends on axioms: [propext, Quot.sound]
'Order2536.parity' depends on axioms: [propext, Quot.sound]
'Order2536.conversionCancels' depends on axioms: [propext, Classical.choice, Quot.sound]
'Order2536.second' depends on axioms: [propext, Classical.choice, Quot.sound]
'Order2536.fourth' depends on axioms: [propext, Classical.choice, Quot.sound]
'Order2536.running' depends on axioms: [propext, Classical.choice, Quot.sound]
'Order2536.growth' depends on axioms: [propext, Classical.choice, Quot.sound]
'Order2536.prefactor' depends on axioms: [propext, Classical.choice, Quot.sound]
'Order2536.prediction' depends on axioms: [propext, Classical.choice, Quot.sound]
'Order2536.su2' depends on axioms: [propext, Classical.choice, Quot.sound]
~~~

Log of `Gates.lean` (added later, exit 0, 66% memory free, no other Lean job):

~~~text
'Gates2536.package' does not depend on any axioms
'Gates2536.equivalentNotWeaker' does not depend on any axioms
'Gates2536.adverse' does not depend on any axioms
'Gates2536.oneWaitRefutesNothing' does not depend on any axioms
'Gates2536.tableLawful' does not depend on any axioms
'Gates2536.eachNeeded' does not depend on any axioms
'Gates2536.mIndependent' does not depend on any axioms
'Gates2536.hIndependent' does not depend on any axioms
'Gates2536.entryWeakerThanDip' does not depend on any axioms
'Gates2536.alone' depends on axioms: [propext, Classical.choice, Quot.sound]
'Gates2536.mWithOne' depends on axioms: [propext, Classical.choice, Quot.sound]
'Gates2536.mWithTwo' depends on axioms: [propext, Classical.choice, Quot.sound]
'Gates2536.openEarnsNoP' depends on axioms: [propext]
'Gates2536.k4LeavesOpen' depends on axioms: [propext]
'Gates2536.interrupt' does not depend on any axioms
'Gates2536.v_le' depends on axioms: [propext, Quot.sound]
'Gates2536.legendre' depends on axioms: [propext, Quot.sound]
'Gates2536.ones_le' depends on axioms: [propext, Quot.sound]
'Gates2536.rulerSumIsV' depends on axioms: [propext, Quot.sound]
'Gates2536.ladderArithmetic' does not depend on any axioms
~~~

## 9. Numerical guides (never a proof step)

Pure Python, nice 10, one thread, small memory, folder `check-2536/num/`. Criteria were written into the scripts before the runs.
- **(2) as a falsifier** (`run1.py`). 14 spectra: massive plus radiation of weight 10⁻² to 10⁻⁴⁸, massive plus light atoms of weight 10⁻⁸ to 10⁻⁴⁰, a three-step cascade, a sharp edge, the g-control. No violation of (1), of B/d ≤ e_k, or of (2). In every radiative case max d stayed below 2^K (for example weight 10⁻⁴⁸: max d = 68.1, 2^K = 128). My K ignores levels above the top one, which makes the test harsher than PLAN's statement.
- **Thin tail** (`run2.py`). A/d = 0.16211 at t = 2¹⁷ against the limit 0.16125; h_k stays above 0.16 through level 11.
- **Smoothed threshold** e^{−1/(s−1)} (`run2.py`). h_k·2^{k/2} falls from 0.289 to 0.172 over levels 6–10; (2) holds.
- **First version of my ladder example** (`run3.py`), superseded by C1 in §11.
- **Free Ward flux** (`ward.py`, `ward2.py`). Sphere flux 96.000000000000p at four radii. PLAN's shell probe: 96.0000226p on the first grid, which missed my 10⁻⁵ criterion; 96.0000014p and 96.00000009p on finer grids.
- **Curl constant in position space** (`ward2.py`, `ward3.py`). 72.0017 at the first step size, which missed my 10⁻³ criterion; the error falls by 4.000 per halving and extrapolates to 72.0000000.
- **(3) with unequal heights** (`mixed.py`). In a four-state reversible chain on a circle with a train letter, the identity (p_r,p_s) = reflected word at separation r+s holds exactly in rational arithmetic for all 25 height pairs.
- **Ladder example C1 of §11** (`run4.py`, `run5.py`, added after the marker in §10). 140 atoms over 1192 doublings. Four of the five preset criteria passed: d ≥ z + 0.69 at the peaks and on all of 8 ≤ z ≤ L_n/2 (smallest value of d − z: 1.77), average growth of Y, and a worst wait of 99 doublings over 2705 visits against the proved bound 507.9 for the window [d_*+0.5, 20]. **The fifth missed its criterion by 0.023.** It compared the weights near s = 0 with a straight line plus an allowance of 20, and that allowance was my guess. `run5.py` tests instead the bound that the proof gives, with the criterion fixed before that run. It holds for all n < 400, with largest excess −1.909.
- **Constants of §11** (`constants.py`), in 40-digit arithmetic. They agree with the values quoted there.

## 10. Dispatch: source readings, gates, counts, return tests, interrupts

**Marker.** Sections 2–9 were derived and written before I opened any named check file of the lane. What I had read of earlier assessments up to this point: the FINISH ledger rows (their summary text), the registry, and single lines that appeared in search output. The named check files are opened from here on.

So §§2–9 use no earlier assessment as an input, but I was not blind: the verdict words in the ledger rows were already known to me. The items added to §§8 and 9 after this point are marked there, or belong to §11.

### 10.1 Source readings that affect dispatch

I opened every source below at the staged tip `fc70cb538`. In each case the source says what PLAN reports.

| PLAN line | What PLAN takes from it | Source opened | Finding |
|---|---|---|---|
| 29, 44, 124–125 | positive curl reading, C(2t) ≤ 2⁻⁶C(t), formula (4) | `plan-2524-D-astra63-check.md:249–264,337–353,458` | Right. I re-derived the content in §2. |
| 44, 92 | no curl weight up to a/2 gives a gap ≥ a/16 | `next-plan-2524-astra63-check.md:253–320` | Right. It agrees with my derivation in §3. |
| 157 | the all-order zero of the two-zero-momentum tensor is formal | `plan-2524-U-astra63-check.md:728–745,837` | Right. |
| 158 | a late dip does not give D; bound (22)–(23) of I is conditional; its single-link test fails | `plan-2524-D-astra63-check.md:82–91`, `plan-2524-I-astra63-check.md:592` | Right. |
| 159 | R and T need further operator input; a scalar gap needs the full-field step | `next-plan-2514-astra63-check.md:88–110,295`, `plan-2514-repair-T-fable-check.md:207–225,293–303`, `test-registry.md:52–53`, `cmtev-skeleton-r1.md:97` | Right. |
| 159 | exact blocking still needs an energy estimate for the discarded sectors | abstract of arXiv 2612.30552v1; `prior/arxiv-scan-2026-12-21-astra63.md:41–69,413–455` | Right. The scan reports no crossover estimate of its own. |
| 160 | the two endpoints, the conditional Φ₂ bound, no handover | `FINISH.md:73,2603–2604` | Right. |
| 160 | the sign after bond moving and the ultraviolet carry are open | `opus56-attempt.md:25–52,61–68,123–143` | Right: open and unchecked. The note is by my own model, so I say nothing about its truth. |
| 161 | A, B, F and the method comparison leave their targets open | `plan-A-astra63-check.md:251`, `plan-B-astra63-check.md:756`, `plan-F-reopened-astra63-check.md:444`, `prior/openai-dec-methods-astra63-check.md:474` | Right. |
| 162 | the outside notes are proposals | `out145`, `ten145`, `theta145`, `ten146`, `heat144` at the cited lines | Right: all unchecked. `ten145` uses the same three-length combination for the **trace**, and PLAN says so. |
| 371 | (W) at depth B; open items unused | `plan-2514-S-plus-astra63-check.md:353–362,375–385` | Right. (W) is row 24, HOLD at depth B for these marks, at separated points, with the colour convention as cited (I read it, §7.8). Rows 27, 37, 38 are OPEN, and §5 uses none of them. |
| 250, 252 | rules, gates, registry, the reversal remark | `FINISH.md:69–71,2426,2431,2599,2607,2633–2640`, `cmteq-owner-decisions-neon.md:65–71`, `test-registry.md:25–27,51–53`, `next-plan-2524-astra63-check.md:450–504,839–849` | Right. The reversal trigger was not adopted and never checked, and cannot park a line (same check, 471–474). |

NOT AVAILABLE · The staged ledger ends at row 2535. I know row 2536 only from my footer.

### 10.2 Gates

Text: `cmteq-owner-decisions-neon.md:65–70`. The gates apply to current-model proof briefs. Checks are exempt. The gates themselves have no rule 14(b) check on file (`test-registry.md:27`; row 2499, `FINISH.md:2607`), so they can defer a run and cannot reject one. I apply them here. I do not certify them.

- **G1′, J and H.** An interface brief must "name the exact format/handover gap it closes". J names the transfer "from the calibrated stress coefficients to this actual reading". H names the handover "from one finite large loss to a positive lower spectral edge". Both pass.
- **G1′, M.** The header says what each of the four comparators does to the claim. It names no mechanism. It passes the lead's mechanical test (header present, G2 list, G3), and it passes as an interface brief, because its task is to carry a reading from the entry d_* to the threshold 2^K. No change of text is needed.
- **G1′, a word match to avoid.** The excluded "bare-graph projections" are the lattice bare-graph trace bounds of row 2330 (`cmteq…:63`, `FINISH.md:2417,2422`). J's continuum graph coefficients are a different object.
- **G2.** The inequality to screen for J is the entry, as PLAN line 252 says. Entry, H and M are each implied by a gap (§4), so none is stronger than the target in a comparator. PLAN's own examples show that none can be dropped (`eachNeeded`, §8). All three concern ratios of one two-point function, while the listed items are absolute bounds on finite boxes, low blocks or covariances. The sign a > 0 is **not** implied by a gap: constant density with s < s₀ removed has a positive edge and a = 0. So a > 0 cannot be the screened inequality, and failing to prove it cannot count against the entry.
- **G3.** J, H and M fix no physical length, coupling or crossover point.
- **Cap.** One proof author at a time, with checks overlapping. Met.
- **Rules inside the texts.** J, H and M each have a preset falsifier and guide first (12(e), 13(b)), a stop rule (13(c)), the 20 percent cap (12(f)) and one named inequality (13(a)). For H the "scale" in 13(a) is the attenuation level 2^k; that is my reading of the rule.
- **C and P.** C is a check. P is a template, so its gates have to be applied when FINDING is filled in.

### 10.3 Old counts

| Line | Rounds on file | In-band lemma | Consequence |
|---|---|---|---|
| J | 1 (PLAN §5) | none | the J run is round two, the last ordinary one |
| H | 0 | none | its one run is round one |
| M | 0 of its own | none | its one run is round one, or round two if one older line is charged to it |

**A relative of M that PLAN does not name.** PLAN rule 5 (line 258) names D as the line that might be charged to M. By content the nearest earlier line is **B** of the row 2498 plan (`ym4d-plan-2498/B.txt:1,9,15`; row 2502, `FINISH.md:2610`; check, row 2503, `FINISH.md:2611`). B asks that sup over 0<l<M<∞ of limsup_J ρ_J([l,M]) be < 1 for a thermal coefficient on dyadic scales, and says that a positive constant radiative coefficient must fail. That is M's discriminating step.
- It is not the same inequality. B is about the thermal pressure of the full spectrum and the *frequency* of visits. M is about one vacuum two-point function and *uniform escape* after every visit.
- B has one round, no kill label, and is OPEN.
- Consequence. M keeps its one run if it is merged with any one of B, D or H (`mWithOne`). It would lose the run only if two older lines were charged to it together (`mWithTwo`). I found no basis for that. The record counts B and D as separate lines, H has no earlier round, and spectral data separate M from both D and H (`mIndependent`).
- Least correction: the lead's log entry for M names B and D and the reading used. PLAN's text for M stays unchanged.

Older relatives in kind only are (Z-UNB) in row 720, (STEP) in row 1386 and (IR-LOSS)/(MON-L) in row 1553. They are finite-box statements from before rule 13(c) and are not counted rounds.

**Does any text reopen a spent line?** Ordinary attempts have ended on I (row 2527) and R (row 2517). T (row 2523) and F (row 2509) were closed for the allocation by a failed repair.
- J asks for a finite physical sign of a hard two-point coefficient. U concerned a formal relation at zero momentum. S+ enters §5 only through (W) at its checked depth. No.
- H is a two-point *upper* bound that free radiation satisfies. I is a three-point statement. R and H separate in both directions on PLAN's own examples: ds has H without R, g·e^{−1/s} has R without H. No.
- M separates from D, the late dip and R on the density min(s,1)ds, which has all three and not M. This is PLAN's power tail (line 106) made explicit; see C2 in §11. No.

### 10.4 Return tests and repair

- **Progress.** PLAN rule 2 agrees with `cmtev-contract-r8.md:49–54`. Entry, M and H together are *equivalent* to the gap, so the package earns no progress as a reduction (`equivalentNotWeaker`). A proved estimate is credited at its own scope.
- **After J.** If J returns without an in-band lemma, rule 13(c) applies to J's exact text. That record must not remove M's clause "including an actual entry", nor rule 3's "including direct entry" (PLAN line 256).
- **Repair.** P needs a checked K2 or K3, or a K4 end whose last failure was K2 or K3, plus a concrete change, a surviving estimate and a consumer. An open estimate earns none (`openEarnsNoP`).
- **One P only.** This is a limit on spending. A second line with an eligible kill stays eligible under rule 13(g) and is recorded as waiting, not closed.
- **OPEN, a conflict of texts.** `cmtev-contract-r8.md:55,87` still asks for two providers before an adverse use. Row 2491 later replaced this by one check, and PLAN follows row 2491. Row 2499 (`FINISH.md:2607`) records the question as open. It bears only on adverse uses, and starting J, H or M needs none.

### 10.5 Interrupt

PLAN rule 7 (line 260) stops new authors at "a row 2340 trigger (new top-model crux return, …)" and exempts "ordinary planned returns". Rows 2534 and 2535 are crux work by a new top model, were not planned returns, and landed after PLAN's snapshot. **Read literally, the interrupt is met** (`interrupt`).

What they contain, from `FINISH.md:2642–2643`: a large-N one-box route whose own stop rule is met, whose ranking is withdrawn, with no row queued and no check. Neither says anything about the curl two-point function, H or M.

Decision: **the order stands.** Least correction: before releasing J the lead records one line saying that rows 2534 and 2535 were considered and change nothing.

Disclosure: rows 2532, 2534 and 2535 are by Claude Opus 5.6, my own model. I am not an independent check of them and give no verdict on their truth. My decision uses only their subject, their status and their lack of a queued row.

### 10.6 Proposed adverse uses

Kernel names are theorems of `Gates.lean` unless another file is named. They verify the logic. The premises are the evidence column.

| # | Exact predicate | Scope | Evidence | Kernel statement | Ruling |
|---|---|---|---|---|---|
| 1 | "No new round on I, R, T, F, S+ or U" (PLAN:258) | this allocation | I: `plan-2524-I-…check.md` §8.3. R: `plan-2514-R-…check.md` §9.3. T: `plan-2514-repair-T-fable-check.md` §8. F: `plan-repair-F-fable-check.md` §7. Registry 51–53. The checks of I and R flag open questions on what counts as a round and as an in-band lemma. S+ (`next-plan-2514-astra63-check.md:207–216`) and U: a choice of spending, no kill on file. | `alone`, `k4LeavesOpen` | Allowed as a limit on spending. All six targets stay open as mathematics. A and B are not on the list and stay live. |
| 2 | Bounded d, or an exact failure of entry, M or H, excludes a gap | the one matched witness, nonzero detector, full quantifiers | §4 | `adverse` | Allowed after a checked return. It excludes no other witness and does not refute the Clay statement. |
| 3 | One failed waiting time refutes M; one large ratio refutes H | none | ∃n in M; H is a statement about a tail | `oneWaitRefutesNothing` | **Not allowed.** The H and M texts say so. |
| 4 | No inference to the edge from short-distance readings of this observable alone, to all logarithmic orders | that inference, on positive spin-two data | §7.12 | none: analytic | Allowed at that scope. It cannot be used against J's entry. |
| 5 | Order-two shear coefficients at two separations cannot show the sign of a | that one method, on the matched family | U_{c,2} = U_{1,2}, §7.11 | `Order2536.running`, `Order2536.fourth` | Allowed at that scope. |
| 6 | The published shear sign fails for this observable | none | the identification is unproved, not refuted | none | **Not allowed.** No kill label. PLAN:452 says the attempt "fails at the identification". "Stops at" is the more exact word, since nothing was refuted. |
| 7 | A gate parks or closes J, H or M | none | `cmtev-contract-r8.md:55`: a deferral "never parks a route"; the gates are unchecked (§10.2) | none | **Not allowed.** All three pass anyway. |
| 8 | Rule 13(c) ends line J after its run | J's exact text on the matched witness | needs the return and its own rule 14(b) check | `alone` | Not yet available. Check 1c can carry it, limited as in §10.4. |
| 9 | An open estimate earns P | none | rule 13(g) | `openEarnsNoP` | **Not allowed.** |
| 10 | Entry, M and H together count as progress | none | equivalence, §4 | `package`, `equivalentNotWeaker` | **Not allowed.** |
| 11 | M repeats D or B, so omit it | none | §10.3 | `mWithOne`, `mWithTwo`, `mIndependent` | **Not allowed.** |
| 12 | Rows 2534 and 2535 cancel the allocation | none | §10.5 | `interrupt` | **Not allowed.** They call for a recorded decision, which §10.5 gives. |

No adverse use is needed to start J, H or M.

## 11. New arguments of mine, kept separate

**Status.** C1, C2 and C3 are new and unchecked. Before any use each needs its own check. Under PLAN rule 4 that is gpt-6.3-astra at maximum effort, since I am a Claude model. **No verdict in §12 depends on C1 or C3.** C2 only makes PLAN's power tail explicit.

My second derivations of PLAN's own statements are confirmations and need no further check under the same rule: the flux +96p, the spectral route to 72p, the running-coupling route to (12), and §3. None of this section should go into the prompt of J, H or M.

### C1. Entry and M, without H, do not give even a late dip

**Claim (PROVED here, unchecked).** There is a positive spin-two measure ρ₂, finite near s = 0 and with Y(0+) in (0,∞), such that entry holds, d is unbounded, and (M) holds for every window d_* < l < L with δ = 1. Yet m_W = 0, H fails, and Y(t) → ∞ as t → ∞. So (E) fails, D fails for every exponent, and R fails with no trace channel.

This is spectral data for formula (4). It is not a field theory, and it does not count against M or H. It shows that H cannot be dropped, and that M is not D, (E) or R in another form.

**Notation.** u(z) = z³K₃(z)/8, so u(0) = 1. The spatial integral in (4) at rest mass m is 30πm⁶K₃(tm)/(tm)³. So an atom c·δ(s−m²) adds w·u(tm) to t⁶C(t), with w = 240πcm². From (z³K₃)′ = −z³K₂, K₃ = K₁+(4/z)K₂ and K₁ ≤ K₂ ≤ K₃:

- z/(z+4) ≤ −(log u)′(z) = K₂/K₃ ≤ 1. Hence z − 4 log(1+z/4) ≤ −log u(z) ≤ z, and log[u(z)/u(2z)] ≥ z − 4 log 2.
- −log u(x) ≥ x/2 for x ≥ 14, and u(14) < 1/2900.

**Data.** θ = 2^{−8}. r(n) is the exponent of 2 in n, and L_n = 14(1+r(n)). Start with m₁ = w₁ = 1 and T₀ = θ. Then T_n = L_n/m_n, w_{n+1} = w_n u(L_n), m_{n+1} = θ/T_n, and

ρ₂ = Σ_n c_n δ(s−m_n²) + 1_{s≥1}ds, c_n = w_n/(240πm_n²).

Epoch n is [T_{n−1},T_n]. In it z = tm_n runs from θ to L_n, and T_n/T_{n−1} = L_n/θ ≥ 3584.

**Step 1: finite near zero.** With x = 1+r(n),

log(c_{n+1}/c_n) = log u(L_n) + 2 log(L_n/θ) ≤ f(x), f(x) = −14x + 4 log(1+3.5x) + 2 log(14x) + 16 log 2.

f is concave, f(2) < −1.927 and f′(2) = −11.25. Also Σ_{i≤n} r(i) = n − s₂(n), where s₂ counts binary ones (`rulerSumIsV` for n < 300, `legendre` for all n; the identity itself is Legendre's formula for n!). The tangent line at x = 2 gives log(c_{n+1}/c₁) ≤ −1.927n + 11.25 s₂(n), and s₂(n) ≤ 1+log₂ n. So Σc_n < ∞. The w_n are summable because w_{n+1} ≤ w_n/2900, so the atoms add O(t⁴) to Y at short times. Therefore Y(0+) = 46080π and d(0+) = d_*.

**Step 2: one atom dominates.** For n ≥ 2 and 1 ≤ z ≤ L_n/2,

t⁶C(t) ≥ w_n u(z), (2t)⁶C(2t) ≤ 2.002 w_n u(2z). (∗)

- *Later atoms* add at most w_{n+1}(1+u(14)+u(14)²+…) ≤ 1.001 w_n u(L_n) ≤ 1.001 w_n u(2z), since 2z ≤ L_n.
- *An earlier atom* j = n−N has 2tm_j = 2zP·256^N with P = ΠL_i over j ≤ i < n, and w_n = w_jΠu(L_i). As P ≥ ΣL_i, the log of its share relative to w_n u(2z) is at most −256^N zP + 2z + P ≤ −(256^N−1)P + 2 ≤ −3500 for z ≥ 1. Summed over N this is below 10^{−4}.
- *The part s ≥ 1.* Its energies are ≥ 1, so at 2t it adds at most (2t)⁶e^{−(2t−1)}·46080π. Here t = zP·256^{n−1} ≥ 3584 with P = Π_{i<n}L_i, and w_n u(2z) ≥ e^{−P−2z}. The share is below 10^{−4}.

So d(t) = 6 log 2 + log[t⁶C(t)/((2t)⁶C(2t))] ≥ z + 2 log 2 − log 2.002 ≥ z + 0.69.

**Step 3: entry and unbounded d.** Take n = 2 and z = 7: d ≥ 7.69 > d_*. Take z = L_n/2: d ≥ 7(1+r(n)) + 0.69, which is unbounded.

**Step 4: M.** Fix d_* < l < L. Put z₀ = L+1, let k be the least integer with 14(1+k) ≥ 4z₀, and put Λ = log₂(4z₀/θ). Visits have t ≥ τ for some τ > 0, because d(0+) = d_* < l. A bounded number of doublings, at most log₂(T₁/τ)+1, brings any visit to an epoch n ≥ 2. Call n good if 2^k divides n. Then L_n ≥ 4z₀ for good n, and L_n < 4z₀ for the others. Follow the doublings from a time in epoch n.

- n good, z < z₀: some doubling lands in [z₀,2z₀) ⊂ [1,L_n/2] within log₂(z₀/θ)+1 steps. There (∗) gives d ≥ L+1.69.
- n good, z₀ ≤ z ≤ L_n/2: (∗) already gives d ≥ L+1.69. So this time is not the visit itself but a later one.
- n good, z > L_n/2: one doubling enters the next epoch.
- n not good: at most Λ+1 doublings enter the next epoch.

A doubling that enters an epoch lands at z < 2θ < z₀, so the first case applies on reaching the next good epoch, at most 2^k epochs later. In all, at most log₂(T₁/τ)+1+(2^k+1)(Λ+1) doublings give a reading ≥ L+1. So (M) holds with δ = 1.

**Step 5: no edge, no H.** m_n → 0, so m_W = 0. If H held, unbounded d would give m_W > 0 by (2). So H fails.

**Step 6: no late dip.** Let y_n = T_n⁴w_{n+1}. Then log(y_n/y_{n−1}) = 4 log(L_n/θ) + log u(L_n) ≥ 4 log(14·256) − L_n, and Σ_{i≤n}L_i ≤ 28n. So log(y_n/y₀) ≥ (4 log 14 + 32 log 2 − 28)n ≥ 4.7n. On epoch n, t⁶C(t) is decreasing and is ≥ w_{n+1} at T_n. So Y(t) ≥ T_{n−1}⁴w_{n+1} = y_n(θ/L_n)⁴. Since L_n ≤ 14(1+log₂ n), this tends to infinity, and (E) fails. D implies (E) (`plan-2524-D-astra63-check.md:458`), so D fails.

*R.* With Z_D = 0, K = −Z_X/6 (`plan-2514-R-astra63.md:291–293`), so R says that M_T(Z_X) = (log T)^{−1}∫₁^T t⁴Z_X dt tends to 0. Atom n gives Z_X ≥ c_nm_n³e^{−tm_n}. Its integral over epoch n is at least a constant times c_n/m_n², which is a constant times y_{n−1}. That is exponentially large in n, while log T_n = O(n). So R fails. ∎

### C2. The power tail made explicit

dρ₂ = min(s,1)ds. At short times it differs from ds by O(t⁴) in Y. At long times C ~ const·t^{−12}, so Y ~ const·t^{−2} and d → 12 log 2 > d_*. So entry holds, d is bounded, H holds, and M fails. (E) holds. D holds, since ν((0,b]) ~ const·b^{12}. R holds, since Z_X ~ const·t^{−7}.

Truth table for the data used in this check. The first, second, fourth and sixth rows are PLAN's.

| ρ₂ | entry | M | H | (E) | D | R | gap |
|---|---|---|---|---|---|---|---|
| ds | no | yes (vacuous) | yes | no | no | no | no |
| g ds | yes | no | yes | no | no | no | no |
| min(s,1) ds | yes | no | yes | yes | yes | yes | no |
| g e^{−1/s} ds | yes | yes | no | yes | yes | yes | no |
| C1 | yes | yes | no | no | no | no | no |
| g·1_{s≥s₀} ds | yes | yes | yes | yes | yes | yes | yes |

Rows one, two and four already show that none of entry, M, H can be dropped (`eachNeeded`).

### C3. A number that J can be tested against

GUESSED. If the relative correction 1 − (20/9)g²N_c/(4π)² of the shear paper is the one for N's Ward-normalized stress, then

2U₂ + 3(V₂−F₂) = −20·D_gC_A/π⁶ and a = 10/33.

The conversion is exact arithmetic (`Order2536.prediction`). The identification is not proved, so this is not evidence for (13). Its use is as a comparison value for check 1c **after** J has returned its own number. A different value from J would call for a comparison of the two stress definitions, and would refute nothing by itself.

## 12. Claim register

HOLD means that I derived or reproduced the statement myself, at the stated scope. Every HOLD about the matched phase is conditional on the November statements as hypotheses. "None" in the last column means that the text can stand unchanged. **No row is FAIL.**

### 12.1 Detector, scale argument, examples

| # | PLAN lines | Claim | Verdict | First unsupported line | Least justified correction |
|---|---|---|---|---|---|
| 1 | 17–29 | contract, witness, selected phase, order of limits | HOLD | none | none |
| 2 | 33–44 | C ≥ 0 with the minus sign; d ≥ 6 log 2; short-distance value d_* = 10 log 2 | HOLD | none | none |
| 3 | 44, 92 | no curl weight up to a/2 gives a whole-space gap ≥ a/16, so m_phys ≥ m_W/8 | HOLD, only with stress rotations on all letters, locality, covariance and cyclicity | none | none |
| 4 | 46–50 | A as overlap and as relative variance | HOLD | none | none |
| 5 | 72–82 | d(t)/t decreases to m_W; (1) | HOLD | none | none |
| 6 | 84–92 | bound e_k, summability, two visits per level, (2) | HOLD | none | none |
| 7 | 94–102 | a gap implies H, with no regularity of the edge | HOLD | none | none |
| 8 | 66, 104 | entry and M force unbounded d; a gap implies M; no converse from spikes | HOLD | none | none |
| 9 | 68, 106 | H holds exactly when d is bounded or there is a gap; entry, M and H together are equivalent to the gap and earn no progress | HOLD | none | line 106: "stay positive" should read "stay bounded away from zero", since Y is always positive |
| 10 | 110–114 | (3) at unequal heights on one fixed cut | HOLD, conditional on the cited train argument | none | none |
| 11 | 116–120 | J₂ as a test with two independent cuts | HOLD, for the iterated limit only | none | none |
| 12 | 122–131 | (4) and the four spin-two examples | HOLD, as spectral data | none | none |
| 13 | 133 | expected behaviour of U(1), a thin slab, five dimensions, coexistence | OPEN | 133 | none: labelled ARGUED and used nowhere |
| 14 | 54 | an entry d(t) > d_* on the matched law | OPEN | 54 | none |
| 15 | 55–60 | H on the matched law | OPEN | 58 | none |
| 16 | 61–66 | M on the matched law | OPEN | 64 | none |

### 12.2 PLAN §5

| # | PLAN lines | Claim | Verdict | First unsupported line | Least justified correction |
|---|---|---|---|---|---|
| 17 | 271–278 | synthetic guide | HOLD, as a test of normalization bookkeeping | none | none |
| 18 | 286–298 | one Ward action, sector four, (5) | HOLD | none | none |
| 19 | 300 | J_r1 and J_rP are fixed by every Ward rotation | HOLD | none | none |
| 20 | 302–331 | compact probe and (6), with signs and powers of r | HOLD | none | none |
| 21 | 334–352 | (7): 96p and 72p | HOLD | none | none |
| 22 | 354–369 | (8): from raw graph coefficients to the measured phase | HOLD | none | none |
| 23 | 371–386 | even raw series; one common factor D_gC_A | HOLD, conditional on (W), (P) and the label premises | none | none |
| 24 | 388–399 | (9), and one sign for every simple group | HOLD | none | none |
| 25 | 402–426 | (10) and (11), including a = 0 | HOLD | none | none |
| 26 | 426–435 | growth ratio and the two energy identities | HOLD | none | none |
| 27 | 437–442 | (12) | HOLD | none | none |
| 28 | 444 | no inference to the edge from this observable's short times alone | HOLD, for that inference only | none | none |
| 29 | 448–450 | **(13): 2U₂ + 3(V₂−F₂) < 0** | **OPEN** | 450 | none: evaluate it, or prove one entry directly |
| 30 | 454 | (13) is equivalent to a > 0, and sufficient for one entry | HOLD | none | none |
| 31 | 157 | the published vacuum shear correction is negative in its own conventions | HOLD, as a reading | none | none |
| 32 | 157, 452 | that sign is the sign in (13) | OPEN | 452 | "fails at" should read "stops at" |
| 33 | 457–491 | what the author's Lean files prove, and what they do not | HOLD, output reproduced | none | none |

### 12.3 Dispatch

| # | PLAN lines | Claim | Verdict | First unsupported line | Least justified correction |
|---|---|---|---|---|---|
| 34 | 135–151 | order, models, one author per wave, one check per return | HOLD | none | none |
| 35 | 153–162 | source readings | HOLD, as readings (§10.1) | none | none |
| 36 | 178–192 | text J | HOLD: can be sent as written | none | none |
| 37 | 194–208 | text H | HOLD: can be sent as written | none | none |
| 38 | 210–224 | text M | HOLD: can be sent as written | none | none |
| 39 | 226–234 | text C | HOLD: can be sent as written | none | none |
| 40 | 236–246 | text P | HOLD as a template; not earned now | none | none |
| 41 | 252 | entry governs the screen for J; a screen may defer and cannot close | HOLD | none | none |
| 42 | 254–257 | rules 1–4 | HOLD | none | none |
| 43 | 258 | rule 5, counts | HOLD | none | the lead's log entry for M names B beside D (§10.3) |
| 44 | 259 | rule 6, repair | HOLD | none | a second eligible kill is logged as waiting, not closed |
| 45 | 260 | rule 7, interrupts | HOLD | none | the lead records that rows 2534 and 2535 were considered (§10.5) |
| 46 | 264 | no owner action needed | HOLD | none | none |
| 47 | 257 | one check replaces the older two-provider wording of r8 | OPEN as a conflict of texts | `cmtev-contract-r8.md:55` | none needed here |

### 12.4 What stands if something else falls

- **(13) false, a ≤ 0.** Then J's asymptotic form is refuted. An entry at a later time, H and M stand as written.
- **An error in (5)–(12).** H and M do not use §5. J's target stands, but the list of confirmed inputs for J must be corrected first.
- **An error in (3).** H and M keep their statements and their consumer. Only the test with two independent cuts is lost.
- **An error in (1)–(2).** J stands. H and M lose their consumer and should wait.
- **An error in the a/16 step.** J stands. (2) still gives an edge for the curl measure, but no gap for the whole phase, so H and M should wait.
- **H refuted at its exact quantifiers.** There is no gap on that witness, and PLAN rule 7 calls for a new decision before M.
- **J, H or M returns open.** The other two are unaffected.

## 13. Decision

**J can start now. H and M can follow in PLAN's order. All texts go out unchanged.**

1. *Before J*, the lead records that rows 2534 and 2535 were considered and that the order stands.
2. *J* is round two of its line, its last ordinary attempt. For its sentence "Use only what check 0 confirmed", the confirmed inputs are (5)–(12) and the equivalence of (13) with a > 0.
3. *H* starts when J files and overlaps check 1c. It uses nothing from J.
4. *M* starts when H files, in its unconditional window form. The finite version is only for a checked entry and a checked K on the same witness. Before M, the lead's count names lines B and D (§10.3).
5. *C* goes out once per return. Check 1c can also carry the rule 14(b) check of a K4 on J, limited as in §10.4.
6. *P* is not earned.
7. C1–C3 of §11 stay out of all three prompts.

If quota shortens, PLAN §4 (M alone, or H then M) fits the gates and the counts.

**Scope.** These runs address the mass gap clause on one matched family. Existence, the full field content, the remaining groups and the short-distance clause stay open (PLAN lines 25 and 260).

**Not verified.**
- The November construction and its proofs, as instructed.
- (W), (P) and the label premises, beyond reading them.
- The value of (13). I evaluated no order-two graph.
- Rows 2532, 2534 and 2535, and the outside notes.
- The calculations inside the shear paper and arXiv 2612.30552. I read (2.2) and (4.9)–(4.10) of the first and the abstract of the second.
- Whether entry, H or M is true on the matched law.

**One slip in procedure.** During the last Lean rerun I wrote small comparison files to `/tmp`, outside this folder, and deleted them at once. I know of no other write outside it. I edited no repository and no staged source.

RESULT: Check 0 by Claude Opus 5.6, not the author. J, H, M and C can be sent as written, J first; P is not earned. PROVED in writing, conditional on the November statements as hypotheses: the detector step (gap ≥ a/16), (1)–(4), that a gap implies H and M, that entry, M and H together are equivalent to the gap, and (5)–(12) of §5 with a = −(π⁶/66)·[2U₂+3(V₂−F₂)]/(D_gC_A). Lean 4.36.0 checked finite algebra, arithmetic and decision logic only. FAILED: no claim of PLAN; three preset criteria of my own guides were missed and are reported in §9. Two records are needed, with no change of text: rows 2534 and 2535 were considered, and line B stands beside D in the count for M. First unproved step: the sign 2U₂+3(V₂−F₂) < 0, (13), PLAN line 450; a direct entry d(t) > 10 log 2 is also open. H and M are open after it. No endpoint moved and the mass gap is not proved. My new arguments C1–C3 need their own check before any use.
