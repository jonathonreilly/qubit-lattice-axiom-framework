# Referee report on Theorem B and Theorem 4 (Appendix B)

Text: `referee5/text.md` (read completely; all line numbers refer to it). Scripts and outputs: `referee5/scratch/`.
No other file of the project was read, and nothing outside `referee5/` was changed.

---

## (A) Verdict

**Survives with minor points.** I tried to refute the statement and to break the proof, and did neither.

- FATAL: none. GAP: none. MINOR: 8 points, of which 1 to 4 correct remarks (mostly in B.7) and 5 to 8 are matters of wording.
- I re-derived every step of B.2 to B.6. The list is in (C), together with what I did not check.
- The only correction with consequences concerns prior work, not the proof (point 1). The statement "I found no earlier proof of that" (line 242) is out of date: an unrefereed preprint claims the same exponential decay without (W2), for couplings of either sign and arbitrary boundary values, and with a much better rate. (It does assume smooth manifolds and smooth interactions.)
- So the premise that the literature treats this as open is also out of date. I did not check the proof of that preprint, so it is no confirmation of Theorem B. It only weakens the argument that a proof of such a statement must contain a hole.

---

## (B) Points

### Statements that need a correction

**1. MINOR for the proof, but to be corrected before any claim of novelty. B.7, lines 241-243.**

*What is wrong.* "I found no earlier proof of that" and the list of new ingredients in line 243.

*Why.*

- D. Z. Liu, "Exponential decay of charged correlations at all temperatures in two-dimensional lattice sigma models with non-Abelian symmetry", Zenodo 23849842 (record created 1 November 2026, publication date entered as 1 October 2026), Theorem 2.1: |<FH>| <= C|A| ‖F‖‖H‖ exp(-c dist/s(β)) for charged F, with log s(β) = (4πκ_2/Γ_K)β + C((1+β)log(2+β))^{1/2}.
  - Hypotheses: K compact connected semisimple, acting smoothly on a compact manifold; smooth K-invariant nearest neighbour interactions, which may depend on the edge and need not be symmetric; |b_e| <= β with either sign; arbitrary boundary data; finite subgraphs of Z². Reflection positivity is not assumed.
  - Its examples contain RP^{n-1}, CP^{N-1} and the principal chiral models.
  - It is unrefereed and rests on OpenAI's unrefereed manuscript on the O(4) model.
- D. Z. Liu, Zenodo 23849551 (decay faster than any power). Its Proposition 3.3 is Lemma A.4 for general K-invariant interactions and arbitrary pinned values, with the same constant 6x²+4x^{3/2}+x. Its Theorem 2.1 is the annulus estimate, uniform in arbitrary boundary values and in t. So "uniformity in the boundary values and in t" is not new as such. Oshikawa's paper also allows arbitrary pinned boundaries.
- D. Z. Liu, Zenodo 23845613, states the RP² case separately (nematics, ln ξ <= 12πJ/T + ...).
- For O(n) there is now also Ding, Huang and Yang, arXiv:2611.04908 (3 November 2026).

*What still seems to be new, as far as I could find.*

- Proposition B.3 itself: a bound C(1+b)²/log s, directly from the fourth order inequality, for twists that are **not constant** on the connected pinned boundary of a square. Liu's 23849551 says explicitly (Section 6) that the annulus estimate does not cover this case. 23849842 gets a stronger stiffness bound, but by a long iteration over scales (its Theorem 6.1).
- Its use with the chessboard estimate ("rotate all cells at once", step (5)), and the expansion with positive terms in place of disagreement percolation.
- Compact metric spin spaces with only C⁴ along the orbits.
- The form of the conclusion: a norm bound for t on periodic slices and for all charged ψ. That is not literally contained in Liu's Theorem 2.1 and Corollary 2.2. They cover tori only for dist <= min(n)/3, and the proof of the corollary embeds a neighbourhood of A in Z², which is impossible if A is a whole periodic slice.

*Consequence for Theorem 4.* If Liu's Theorem 2.1 is right, it applies to the face model with K = SU(2) acting at one y (κ_2 = 𝖽/2, Γ_K = 1 in the norm |J_k| = 1). Then (b) holds for T <= min(n_0,n_1)/3 with log s = 2π𝖽β_M + O((β_M log β_M)^{1/2}) instead of exp(C(1+β_M)). This should be mentioned next to line 247.

*Also.* Line 35 names one OpenAI manuscript ("Exponential decay in two-dimensional classical O(n) models"), and lines 36 and 242 cite "[OA]", Sections 3.12 and 3.10. According to Liu's citations, coarse orientation variables and disagreement percolation are in Section 3.10 of the **other** manuscript, "Sharp mass bounds for the two-dimensional O(4) model". Make sure that [OA] is that one. I have not seen either manuscript.

The description of Oshikawa's result (arXiv:2610.41256) in line 242 is correct.

**2. MINOR. B.7, line 239: for U(1) "the other steps have analogues" is not correct.**

The unwinding identity (B.2), line 184, has no analogue either. It needs a second axis J_1, that is, π_1(SU(2)) = 0. For U(1), the function exp((θ_β+4πwϖ_ι)J_3) with w ≠ 0 has winding number w around ∂Q. It has no continuous extension to the cell, so it cannot be reached from 1 by profiles in 𝓕. Steps (1) and (2) of Proposition B.4 then fail for w ≠ 0. So does step (6), because no c* with increments O(1/s) exists.

Correct statement: "For U(1) the first step that fails is Proposition B.3. The unwinding (B.2) has no analogue either." The rest of the remark (the conclusion is false for U(1)) is right.

**3. MINOR. B.7, line 241 (and line 115): scope.**

- "Every two-dimensional nearest neighbour model on a torus with a non-abelian internal symmetry" is too wide. The XY model has the non-abelian symmetry group O(2), and finite non-abelian groups are not covered. Correct: a compact symmetry group whose identity component is non-abelian, so that it contains a non-trivial image of SU(2).
- The torus must have sides in 2s(b)N and the same w on all edges. Two different weights w_0, w_1 satisfying (W1) - (W3) in the two directions would work with the same proof. "Uniformly in the volume" in line 115 means n_1 ∈ 2sN and every Y.
- The conclusion concerns only states not invariant under the chosen SU(2). For O(n) the determinant representation (trivial on SO(n)) is not covered, and for U(N) the characters det^k are not covered. The argument in the parenthesis for simple groups is right: a non-trivial irreducible representation contains some spin j' > 0 of the SU(2), and t = 1⊗t' on its isotypic component.

**4. MINOR. B.7, line 245.** (W2) for the weights exp(β((1+q·q')/2)^p) is clear only for integers p >= 1 (power series with positive coefficients). Add "p an integer". Then b is of order βp², because the fourth derivative of cos^{2p}(θ/2) is of order p².

### Statements that are true but should be said more explicitly

**5. MINOR. "s larger than an absolute constant" and "a small" are used implicitly.** All three conditions hold for the final choice of constants, so one sentence is enough.

- Line 168: h_e = 0 on edges with an end on ∂Q needs 1/s <= 1/10. This is covered by line 160.
- Line 197: |log ratio| <= 2a+δ needs a+δ/2 <= 1/2.
- Lines 205-206: |A_e| <= C/s needs c*_x(c*_y)^{-1} near 1.

**6. MINOR. Line 216.** The strict inequality |4πw'| < 6π+2π is needed for |w'| <= 1. It is true because ℓ takes values in the half-open interval [-2π,2π): the sum ℓ_12+ℓ_23-ℓ_14-ℓ_43 lies in the open interval (-8π,8π). Half a sentence would help.

**7. MINOR. Notation.** j' means min(j,N_0-j) in line 225, a spin in lines 229-230, and a distance again in line 237. t is both the transfer operator and the interpolation parameter. a is both the drift threshold in B.4 and a colour index in line 236.

**8. MINOR. Line 133.** "In all four directions" presupposes d = 4, and for the directions 2, 3 also n_0, n_1 >= 2 (these sides then play the role of the M_i). In line 247, "see the log" refers to something the reader does not have.

---

## (C) What I re-derived and what I did not check

### Re-derived completely

**Appendix A, as far as B uses it**

- Lemma A.3 for general (w,ν), arbitrary pinned values and complex f, h.
- Lemma A.4.
  - The second derivative of B(F) is S(f,g)J_3. The fourth derivative vanishes in the directions used, both by the two conjugations and by writing out the brackets.
  - The three pairings and all signs in R(Q,Q̄) = ΣR(S_ij,S̄_ij) - ΣD⁴𝖶.
  - All 15 partitions: 4 form the square, and the rest are 4+2+4+1 with the stated bounds.
- Positivity and reality of w enter at |Σ_i(...)|² >= 0, and again in B.1 and B.2. The sign of the coupling, (W2) and the pinned values do not enter A.4.
- Proposition A.5 (i) - (viii), Lemma A.2 (not used in B), and the positivity in 2.1 that is used for (W2).

**B.2**

- Lemma B.1: the order of the factors in the trace, Hölder in both directions, and the constants e^{b‖A‖²/2} and e^{3b‖A‖²}.
- Lemma B.2: the spins on the lines shared by two cells cause no problem. The edge weights on these lines are split into square roots, the functions F depend on ω and ω' and multiply the kernel, and reflection gives the transposed kernel. N_μ = 2 is allowed.

**B.3**

- 𝖰 = -iλh holds exactly on all of E_Q.
- |k_e| <= Cs^{-1}min(1,d_e^{-2}) holds for **all** edges. Near ∂Q, where no square is used, k_e = h_e = O(1/s) and d_e is bounded.
- k_e = 0 on edges with an end on ∂Q, so every f_e vanishes on ∂Q.
- Both sums in (iv), ‖T‖² <= Cλ, and the three kinds of pair sums.
- No constant depends on ω or t, because only "f_i = 0 on ∂Q" is used.
- (B.1), including the positivity of y on the interval used.

**B.4**

- (B.2) on all four sides; all profiles lie in 𝓕; 𝒫 is invariant under reflections.
- The density ρ: each edge of Γ lies in exactly two cells, hence the exponents 1/2.
- (1), (2): the grid {-24π,...,24π} covers |β_X| <= 12π by the convexity argument. All sides ι and all |w| <= 2 are covered, which is exactly what (B.3) needs. (E1) for both signs controls the edges in ∂Q.
- (3): the sum over assignments gives (Σ_iP_i^{1/N})^N.
- (4): L_{(y,x)}(A) = L_{(x,y)}(-A), so the same event in all cells adds up to one linear functional X(A) with |g_e| = 2|(dη)_e|.
- (5): F* is well defined, E[ρ(cσ)/ρ(σ)] = 1 holds exactly, and v <= -a for F gives the gain ½aK per cell for the rotation by -KF. The factor from Γ is e^{-K𝖦+O(bK²N/s)}.
- (6): c* is smooth in the interior of the cells; Jensen and Schwarz.
- (7): the order of the choices is a, ε_1, then K, then s. The strongest condition is log s >= C(1+b)²K² with K = e^{O(b)}, which gives exp(exp(Cb)).

**B.5**

- (B.3), with |β'_X-β_X| at most 4π, 8π, 8π, 12π at X_1, X_2, X_4, X_3.
- u_k depends only on the four corners, also for N_1 = 2, where two cells have the same four corners but different sides.
- Measurability of m_k: the four differences ℓ can be approached from the right at the same time, because the four oriented sides form no directed cycle.
- The terms of the expansion are the weights of a probability law. The shift argument kills every term without a chain. Given (α,ω) the events are independent, so 𝐏(k_1,...,k_l ∈ S) <= (ε+ζ)^l = 32^{-l}.
- The number of chains is at most 2N_1·8^{l-1}, and the sum is (N_1/3)4^{-j'}.
- The limits: first N_0 → ∞, then all j >= 1. This removes the factor N_1.
- Density of the vectors OΩ, and the isotypic argument. The latter also handles vectors of charge 0 in integer spin.

**B.6 and B.1**

- (W1) - (W3) with b = max(1,𝖽β_M) for every Y with M_i >= 2, since the 2𝖽 links at y are distinct also for M_i = 2.
- (a), including the decomposition by the projections 𝖯_y. (b), with a constant <= 32.
- Lines 132-133: the exchange of the planes corresponds to φ → φ^{-1}.

### Not checked

- Theorems 1 to 3, Theorem A, the omitted sections A.5 and A.6, Sections 1 and 8, "the log": not in the text or not used in B.
- The classical inequalities of A.1, Whitney's decomposition, Mercer's theorem and Hölder's inequality for traces: taken as known.
- The proofs in the manuscripts of OpenAI, Liu, Oshikawa, and Ding-Huang-Yang. For the last one I saw only the abstract. For Oshikawa I relied on a summary of the online version. I read both long manuscripts of Liu for their statements, not to check them.
- The theorem of van Enter and Shlosman, which I know only from memory.

---

## (D) Attempted counterexamples and what excludes them

| Candidate | Outcome |
|---|---|
| Critical points of WZW type with on-site SU(2) (spin-½ chain and six-vertex model, Takhtajan-Babujian, O(3) at θ = π, CP¹ loop models) | Excluded. In the known representations in which SU(2) acts on classical spins, the weights are complex. In the S^z or loop basis the weights are positive, but SU(2) does not act by maps of the finite spin set, and a connected group acts trivially there, so the theorem is empty. In the proof, positivity enters at the square in A.4, Step 3. |
| Loop models built from S² spins on loops | A positive, positive semidefinite invariant kernel gives a loop of length l the weight Σ_j(2j+1)λ_j^l, which behaves like λ_0^l for long loops. So the fugacity tends to 1 and there is no critical n = 3 loop gas. |
| Several coupled species, critical invariant fields (Ising ⊗ O(3), dilution, tricritical points) | Allowed by the hypotheses. Only invariant states become gapless, and nothing is claimed about them. A.3 and A.4 hold for every law of the invariant variables. |
| Deep narrow wells, first order transitions | Allowed. b ~ βp² is large but finite, and the coexisting phases differ in invariant observables only. |
| Three-dimensional order in a slab, 𝒮 = (S²)^L | Allowed with b ~ βL. The expected length exp(cL) is far below exp(exp(CβL)). Uniformity in L would be false and is not claimed. The uniformity in Y in Theorem 4 is of a different kind: the rotation at one y touches only 2𝖽 links. |
| 𝒮 disconnected, finite or with fixed points; ν with atoms or without full support; actions with stabilizers (S², RP²) | Allowed. The proof uses only invariance of ν and w, never a free or transitive action. |
| n_1 = 2s exactly | Fine. N_1 = 2 is even, each cell has four different corners, and each edge of Γ is in two different cells. |
| Functions invariant under simultaneous but not under site-wise rotations, such as q_x·q_y | They count as invariant in the statement. No claim is made. |
| Integer and half-integer spin | Covered. κ runs over R/4πZ, and odd and even charges M ≠ 0 are treated alike. |
| Weights that are not positive semidefinite (antiferromagnetic RP²) | Excluded by (W2), which is used in Lemma B.1 and for t >= 0 at the end of B.5, and nowhere else. |
| Backgrounds or anisotropies that reduce SU(2) to U(1) | Excluded by (W1). Power laws do occur there (Garban and de Montgolfier, arXiv:2610.16824, according to the abstract). This is consistent. |
| U(1), or three dimensions | No commutator in the first case, no logarithm in the second. |
| Comparison with asymptotic freedom | The expected ξ ~ e^{cb} is compatible with s <= exp(exp(Cb)). |

---

## (E) Numerical tests

Plain python3, one process, small memory. All tests agree with the text.

| Test (file `t*.py`) | What was tested | Result |
|---|---|---|
| T1, T1b | Identity in Lemma A.4 by quadrature: 2 free and 6 pinned S² spins, random pinned values and complex f_i; O(3) of both signs, RP² of both signs, mixed weights | Defect 2e-15 to 2e-14 (O(3)); 2e-12 to 8e-12 (RP² and one mixed weight, fine grid); 8e-7 (the other mixed weight, coarse grid only) |
| T1c | Search for the largest ratio of the two sides of (A.2) | 5e-4, far from violation |
| T2 | Lemma B.1 exactly, 2×2 torus, icosahedral group, 60 random non-abelian twists per weight | max Z(u)/Z(1) = 0.47 (O(3), β = 1.5), 0.36 and 0.10 (RP², β = 3 and 8). Two weights that are not positive semidefinite also stayed below 1 |
| T2 | Lemma B.2 exactly, s = 2, F_k random functions of all 9 spins of the closed cell | max ratio left/right 0.17 for N = (2,2), 0.945 for N = (4,2) |
| T3 | (B.2); support condition for 𝓕; (B.3) for 3000 random and adversarial pairs α, α'; reflections of 𝒫 | Defects <= 4e-15; max \|β'-β\| = 10.02π (bound 12π); max \|w'-w\| = 2; max \|w\| = 1 |
| T4 | Expansion of B.5 enumerated exactly in a Z_3/Z_4 analogue with a neutral component, s = 2, N = (4,2) | The 49 of 256 sets S without a chain contribute at most 2e-17 of the total mass; the sum over S is reproduced to 1e-15; u_k depends only on the four corners |
| T5 | Monte Carlo of R(h,h)/(β_eff‖h‖²) in one cell for five kinds of boundary values, s = 4 to 64 | See below. The curvature decreases with s once s is large enough, for every kind that was run at large s. No contradiction with B.3 |
| T6 | The field k_e of B.3 for real Whitney families, s = 64 to 512, all three kinds of profiles | k_e = 0 on edges touching ∂Q; s·max\|k_e\| <= 20, s·max\|k_e\|d_e² <= 4800, s·Σk_e² <= 540 and Σ\|k_e\|d_e/(1+log s) <= 110, none of them growing systematically with s; Σ_q𝖺_q²(1+log j_q)/log s = 0.32, 0.75, 1.03, 1.16 |
| T7b, T7c | One-loop flow for β_T = ∞ | log ξ/β_M = 10.6, 11.1, 11.1, 11.1, 11.1 for M = 2, 3, 4, 6, 8. This agrees with "e^{-11β_M}, nearly independent of Y" in line 247 |
| T8 | Signs and reflections in steps (4) - (6): derivative of log[ρ(e^{-KF*J}σ)/ρ(σ)] against -Σ_kv-𝖦; (E1) summed over cells against X(A); E[ρ(cσ)/ρ(σ)]; Z''/Z against -R(h,h) | Agreement to 7-8 digits; to 10 digits; 0.927 ± 0.075 (exact value 1); -0.7376870 against -0.7376872 |
| T9 | The logarithmic bounds in B.3 (iv) for one square of side j = 8 to 256 (exact up to 32, importance sampling above) | ‖T_q‖²/(𝖺_q²(1+log j)) between 3.9e3 and 8.0e3 without a trend beyond j = 64; pair sum/(1+log j) between 151 and 207; λ_q/log j >= 1.29 (the text needs 0.5) |

T5 in detail: R(h,h)/(β_eff‖h‖²) with the statistical error in the last digits. β_eff = β for O(3) and 2β for RP² is the stiffness of an aligned pair. "Spiral" means boundary values that make one full turn in the plane of e_1 and e_3 along the direction perpendicular to the twist. Two further kinds (a spiral along the twist, and a mixture) always gave smaller values than constant ω; they are in the output files.

| Model | s | constant ω | spiral | random ω |
|---|---|---|---|---|
| O(3), β = 1.0 | 4, 8, 16, 32 | .333(2), .155(3), .051(8), .027(1) | .042(2), .073(4), .066(8), .026(1) | -.029(3), .003(4), -.016(7), - |
| O(3), β = 1.4 | 8, 16, 32, 64 | .345(2), .247(4), .134(4), .070(6) | .103(3), .112(10), .092(4), .055(5) | - |
| RP², β = 2.0 | 4, 8, 16 | .397(3), .233(5), .110(9) | .195(3), .157(7), .069(12) | .012(2), -.011(7), .028(10) |
| RP², β = 2.5 | 8, 16, 32 | .400(3), .332(4), .231(26) | .307(4), .254(8), .235(37) | - |

**What the tests do not show**

- T5 reaches only s = 64 and only the listed boundary values. It cannot test the law 1/log s, or the supremum over ω. For the O(3) spiral at β = 1.4 the decrease is visible only beyond s = 16. A first, shorter run at s = 32 gave .156(10) and .116(16) for the two entries .134(4) and .092(4); the difference is 2.1 and 1.5 standard errors.
- T2 was run on 2×2 tori only, although the docstring of the script also mentions 2×3.
- T4 is an abelian finite analogue. It tests the combinatorics and the shift argument, not Proposition B.4.
- The large constants in T6 and T9 come from my choice of cut-off functions with a transition layer of width j/16.
- Proposition B.4 itself needs s >= exp(exp(Cb)) and is out of reach of a simulation. For it I rely on the re-derivation in (C).

---

## Sources used for B.7

- https://zenodo.org/records/23849842
- https://zenodo.org/records/23849551
- https://zenodo.org/records/23845613
- https://arxiv.org/abs/2610.41256
- https://arxiv.org/abs/2611.04908
- https://arxiv.org/abs/2610.16824
