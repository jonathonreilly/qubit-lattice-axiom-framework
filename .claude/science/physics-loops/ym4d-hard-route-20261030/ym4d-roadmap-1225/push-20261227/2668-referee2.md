# Referee report on attack.md, section 2.12 (Theorems 12, 13, Corollary; Theorem 14 added) — referee 2

**Version.** I refereed the file as it stood at 05:08 (132041 bytes, 705 lines). At 05:34 it was changed by somebody else, while I was working (147867 bytes, 755 lines,
md5 a1a523f669e30b4a6770ec7eac78f64b). I changed nothing in it. I compared the new file line by line with the text I had read (version_diff.py): in 2.12 only line 488, line 492,
lines 600–645 (Theorem 14 and its Corollary) and line 675 ((iv)) are new; the statements and proofs of Theorems 12, 13 and of the first Corollary are unchanged. I then read the
new lines of 2.12, 2.0, 2.7, 2.9–2.11 and RESULT and checked Theorem 14 as well. Quotes below are from the 05:34 version.

Read: 2.12 completely, 2.0–2.8 as background, Lemma P (drafts/stress.md A.3), T14 (drafts/one-coupling.md 7.10), Theorem LS
(record/library/gap-select-fable.md 3) and its check. Every step below was derived again by hand. Numerical tests use my own
scripts (list at the end), not the author's.

## 0. Verdicts

- **Theorem 12 (a)–(e): correct.** One argument is missing (Step 5, the transfer operator); I fill it (G1). One hypothesis is missing in the
  label: the (K-unif) clause of (e) is conditional on (K-unif) for Wilson's theory (G2).
- **Theorem 13 (a)–(c): correct.** No gap found.
- **Corollary (to 12, 13): correct as stated, relative to (T14).** Its heading and its use in 2.0 and 2.7 ("(E4) closed as a principle") claim more (E4).
- **Theorem 14 and its Corollary (new, not in my assignment): correct.** No gap found (item F).
- **What is wrong is the text that interprets the theorems.** The first step that does not follow in 2.12 is the last sentence of point 2 of
  "What Theorems 12 and 13 say", for the second list (E1). The PROVED statement in (ii) is false without a hypothesis that is not stated (E2). Point 4 is false
  as stated (E3). "Has to use homogeneity" in RESULT is not shown (E5).

## 1. Errors, by severity

### E1. FALSE INFERENCE. Point 2, "So neither F_v → 0 nor a cold box follows from either list"; RESULT, "none of these lists of properties can prove the gap or centre confinement"
Also: (iv)(2) "refuted by ... 13, 14"; 2.0 item 5, first sentence ("no box is cold at any size", for (13)); 2.9 Test (3) ("for every β ≥ β_0", for (13)).

For list 1 (Theorem 12 (e)) both sentences are right: the bounds hold for every even D ≥ 4 at every β.
*Centre flux, list 2 (Theorem 13): does not follow.* "F_v(n;β) → 0 for n → ∞" and "some box is cold" are statements about ALL n for ONE theory. For one S_λ
nothing is known outside a finite list of (β,D), and nothing at all for D > e^{βJ/3}. No S_λ is shown to violate F_v → 0 or to have no cold box.
(The same range restriction applies to Theorem 12 (d).) Theorem 14 now gives the sentence for list 2 WITHOUT the item "Wilson loops as close to Wilson's as one likes"
(there the frames are locked, so the law is far from Wilson's). So: drop that item and cite Theorem 14. With the item the sentence is not shown.
*The gap, lists (13) and (14): does not follow.* (13) says something about finitely many sizes only. In (14) the author expects massive gluons and "nothing massless".
No cold box is not the same as no gap: the bound p' ≥ log 8 − 10^{-6} is that of the eight flux sectors, and pure Z_2 gauge theory at weak coupling has it too, with a
mass gap. 2.11 item 3 admits that no homogeneous example with a massless particle is proved; RESULT and (iv)(2) do not. For the gap only list (12) is refuted.

*What is proved for list 2:* for every given (β,n), n ≥ 4 even, there is a member of the class with F'_k − F_k ≥ 4.3 and p' ≥ 2.07. So no bound
F_v(n;β) < 4.3 or p(n;β) < 2.07 at a given (β,n) can hold for the whole class.
*A stronger statement that can be had (I checked it).* Drop "one fixed action for all β". For each β with βJ ≥ 1250 choose λ(β) so large that all even n in [4,e^{βJ/3}], all k
and p' are within .05, .005 of their limits (finitely many conditions). If J > 3C_0, then for every physical size x > 0 and β → ∞: n = xξ(β) is in the
range, so F'_v(xξ(β);β) ≥ 4.3 and p' ≥ 2.07 at EVERY physical size, along a sequence of homogeneous theories, positive in all lattice planes, terms
in one hypercube, Wilson loops as close to Wilson's as one likes. This refutes "F_v(x) → 0 for x → ∞" and "a cold box exists" in the continuum limit for list 2
without the item "one β in front of a fixed action".

### E2. FALSE WITHOUT A MISSING HYPOTHESIS. (ii), "For gauge fields there is no such response, also with pinned boundaries (PROVED)"
"A gauge transformation of these pins is undone by extending it by 1 to the other sites" needs that the changed part of the pins has no site in
common with the other pinned links. *Counterexample:* two plaquettes with a common free link, the six boundary links pinned to 1; change one of them
to h = exp(iθσ_3), which is the restriction of the gauge transformation g_x = h, g = 1 elsewhere. Then Z(h) = 2I_1(βr)/(βr), r = 2cos(θ/2): at β = 2
Z = 4.880, 3.569, 1.709, 1.010 for θ = 0, 1, 2, 3 (pins.py, also by direct integration). A continuous parameter with a continuous response.
For disjoint parts (inner and outer layer of an annulus, row 1007) the statement and its proof are right. But the pinned cell of row 1009 is a
square with its whole boundary pinned and with slowly varying rotations; and a pinned gauge cell does answer continuously to changes of the pins that
are not symmetries (Schrödinger functional). So the check of gap-select-fable had reason to leave "pinned responses, background deformations" open, and
(ii) closes only the relative symmetry rotation of disjoint parts. The last clause of RESULT ("has no counterpart for gauge fields") and the end of (iv) lean on it.

### E3. FALSE AS STATED. Point 4, "The same proofs glue any compact group H with a central element of order two"
The recipe is "replace exp(iπ(1+c_h)) by a Haar distributed element of H". The other factor of z_h, the phase ⟦ξ(n_X),R_h,ξ(n_m)⟧, is an element of
U(1). For H = Z_2 (or any H without a U(1) through the central element) the product has no meaning. If H contains such a U(1) but it is not
central, z_P is not gauge invariant: under a gauge transformation z_h picks up phases p_X, p_m that must commute with the Haar elements to cancel.
*Test (point4.py):* H = SU(2), phase embedded as diag(w,w̄): tr z_P changes by .97 (phase on the left) or 2.27 (on the right) under a random
gauge transformation of the U's. The recipe works only if the U(1) is central (H = U(1), U(2), ...).
*Repair (checked: gauge invariant, z_L → −z_L under a flat flip that L crosses).* Read a full frame at X from two plaquettes (planes (2,3), (3,4)) and at
m from two plaquettes inside the wall; lift it to F ∈ SU(2) by a fixed measurable choice, F(gn,gn') = ±gF(n,n'). Put
z_h = sign tr(F_X^{-1}R_hF_m)·η_h, the sign read as the central element, η_h Haar. Signs are central, so everything cancels, and z_P ~ A(A∘θ)^{-1} for a
crossing P. The weight must be a strictly positive CLASS function of positive type ("positive type" alone is not enough for a positive weight,
for gauge invariance and for (K-unif)).

### E4. OVERCLAIM BY QUANTIFIERS. "Exit (E4) is closed for centre flux too, also for homogeneous actions"; 2.0 "closed as a principle"
(D_v) reads "there are A, β_0 with ...". The Corollary proves: for every A there is a J (Theorem 12), and for every A AND β_0 there are J, λ
(Theorem 13). So it refutes a principle with A (and β_0) uniform over the class. It does not give one S' for which (D_v) fails for all A, β_0; "for
every S' there are A(S'), β_0(S')" is not refuted. For the gap Theorem 7's corollary does give one theory for all A, β_0. For homogeneous S_λ this cannot
be repaired here, because λ grows with β_0.
*Partial repair for Theorem 12:* (D_v) with A implies (D_v) with every A' ≥ A. So if liminf_{x→∞} 𝔽_v(x) ≤ 60 (true if Wilson's theory confines centre
flux), one J = 3.5·10⁴ (j = 6: 64·4.2 = 268.8 > 60+198+2) refutes (D_v) for all A and β_0. Say this, or say "uniform".
*Theorem 14 does not fill this hole.* There F'_k ≥ βJn²/200 grows with β, as for U(1). Nothing in it contradicts (D_v); what fails is the other hypothesis of
Theorem 2, a finite vortex cost at a fixed physical size (T14). It refutes "one β in front, homogeneous, positive ⇒ confinement", not the combination of
"one β in front" with asymptotic freedom, for which (E4) stands in Theorem 2. The last paragraph of 2.0 and the end of 2.7 cite it for "closed as a principle".

### E5. NOT SHOWN. RESULT, "a proof has to use homogeneity together with the exact action at the field strengths that occur" (and the three classes in (iv))
No example refutes an argument that uses the regular action quantitatively but NOT homogeneity. The inhomogeneous example with Wilson's short-distance law is 12 (e), and its
weight jumps arbitrarily close to every flat field. (flat12e.py: at distance 10^{-6} from U = 1 arg z_P takes values all over the circle; max p/min p = e^{98} for e² = 1/20,
e^{197} for e² = 1/40.) The smooth example (Corollary to Theorem 14) is homogeneous, and each smooth action there covers only a bounded range of β. For the gap the class "continuous weight, not homogeneous"
is refuted by the twin of Theorem 6, but that twin has Wilson's vortex free energies. So for centre flux (iv) lacks a fourth class, and "What the examples lack" must say that
12 (e) is discontinuous (it names only the unit cell).
*Partial repair (by hand).* For a finite list of (β,D) 12 (e) can be made smooth and equal to Wilson's near the flat fields: replace p_{e²}(arg z_P) by Σ_m e^{-e²m²/2}r_P^{|m|}z_P^m,
r_P = the product over the eight half links of P of smooth gauge invariant cut-offs in [0,1] that vanish near the fields where a plaquette, a staple sum or an overlap (ξ,Rξ') degenerates. It is
positive (p_{e²} convolved with a Poisson kernel), the crossing terms are still Σ c_m f_m conj(f_m∘θ), and it tends to the old weight a.e. and boundedly; Wilson's law on the outer links then
holds only approximately. This covers "qualitative" regularity. The quantitative class without homogeneity stays open.

## 2. Gaps

### G1. Theorem 12 (d), Step 5 (and (e)): the operator behind "p_i" and "splits into the eight sectors" is not given. FILLED
The coarse plaquettes couple the two sides of a wall, so L² of the links in the wall is not enough. Take ℋ = L²(links in the wall) ⊗ ℓ²(indices (a_P,b_P) of
the crossing P), and for the slab between two neighbouring walls the kernel 𝒦 = ∫(inner links) weight × Π c_{ab}^{1/2}f_{ab} at both walls
(c_{ab} = (βJ/2)^{a+b}/(a!b!), |f_{ab}| = 1, so 𝒦 is Hilbert–Schmidt). The next slab is the mirror image and gives 𝒦*. So Z'(KD) = Tr(𝒦𝒦*)^{D/2},
Z'(2KD) = Tr(𝒦𝒦*)^D, and all p_i ≥ 0 since D is even. A flat flip of the space links through x_i = 0 multiplies v by ±1; so C_i = flip ⊗ (±1)^{a+b} commutes
with 𝒦, C_i² = 1, and Tr(C_k(𝒦𝒦*)^{D/2}) = Z'[k] by (c). With this Step 5 is right: Σp_i² ≤ Σw_e² = (1/8)Σ_k(Z'[k]/Z'[0])². Also needed: Z_W[k] ≤ Z_W[0] for
twists in time planes (true). For (e): index m ∈ Z instead of (a,b). For Theorem 13 the kernel between lattice planes is symmetric (not nec. ≥ 0), and D even
gives p_i ≥ 0.

### G2. Theorem 12 (e): "the theories have (K-unif)" under the label PROVED
Theorem 6's argument needs (K-unif) for Wilson's theory (row 2615, "relative to the release", with (E1) for all β only read). The table in 2.8 (iii) says
"PROVED relative to (K-unif)" for Theorem 6; the same must stand here and in point 2, 2.0 item 5 and RESULT.

### G3. Small points
- RESULT puts (14) under "every vortex free energy stays at least 4.3 above Wilson's". Theorem 14 gives F'_k ≥ βJn²/200 and no comparison with F_k. On 4⁴ with k_12 = k_34 = −1
  Wilson's own F_k grows like 9.80 β (classical minimum by cooling, twist_action.py), the bound is .08 βJ. (At a fixed n and large β the comparison is true, because every field with the
  twist has at least n²/81 violated hypercubes: F'_k − F_k ≥ βJn²/81 − n⁴(6 log β + C).) Write "≥ βJn²/200" for (14).
- "What is different from Theorem 13. There the vortex free energy is bounded, uniformly in β and in the size": this is the EXCESS over Wilson's (and proved for a twist in one plane).
- Theorem 14, step (5), "(or +, by the convention for n(·))": the commutator does not see the sign of the exponent (thm14.py). What must carry the sign is t_T, as step (1) says. Harmless.
- "No box is cold" for 12 (e): only sizes n = KD, D ≥ 4 even, are treated (the theory does not exist on other tori; D = 2 is not covered).
- (v): "the fermions [have] the masses put in" is wrong for ψ_1 (lower component) and χ: they mix through yv/√2, and for M_1m = y²v²/2 one of them is
  massless (oneloop.py). "Nothing massless is left" needs M_1m ≠ y²v²/2.

## 3. Item by item

**A1 geometry: holds.** geo12.py for K = 8, 10, 12, 16, D = 2: 32 distinct links per cell, no plaquette with two (also across walls), none among the links of
n_X, n_m, R_h, R_ℓ; everything that a cell reads, staples included, lies in the closed cell; extent K+8 ≤ 2K.
**A2 gauge invariance, centre sign, twist: holds.** By hand and thm12.py (6 seeds, 16⁴): z_P, y_P invariant (≤ 8·10^{-15}); z_L → −z_L exactly for flips that L crosses. Twist with
a generic closed representative (random coboundary added, so that k_p = −1 on 5 to 9 of the 16 plaquettes that define n_X): the spinors are functions of Û and
periodic (n → −n on both sides of the corner), S_Lz_L(Û) periodic, z_P = κ_PΠz̃, κ in the class k.
**A3 positivity: holds.** z_{θh}(U) = z_h(U∘θ), the same for u; crossing term = v·conj(v∘θ) for all four directions and both walls (5·10^{-16}); v unchanged if everything strictly
on the other side is replaced (test not vacuous: the right half link changes). n_m is read in the wall, the same function for both half links.
**A4 Step 1, 2: holds.** Hartman–Watson: the abstract states that I_ν(x) is completely monotone in ν² for x > 0; seven derivatives have the right signs at x = 1, 5, 320. Posterior bound
η/(1−η): right, because Z_τ[0] decreases in τ_P. Constants: η ≤ .0784x^{1/2}e^{197.4−2x} (.081 claimed); at x = 320 the bad set has measure ≤ 8.1·10^{-6}.
**A5 Step 3: holds.** Lemma P derived again (Poisson, a = 24 ≤ 2π²·20/16 = 24.67, T ≤ .1122, (3.3) = 1.7·10^{-26}, clusters ≥ D); it allows variable e_P² in [1/40,1/20] and gives
W_{Q+u}W_{Q−u} ≥ e^{−E}W_Q² for every Q ∈ Z⁶. Even and odd classes for any u with k_u ≠ 0: right. r = 1 on cubes, 1/2 on (D;2D,2D,2D). tanh(E/4) = .01252, F' − F ≥ 4.366.
(2D)⁴ is never needed with a twist.
**A6 Step 4: holds** (20π² = 197.39; Jensen, symmetry, (log p_t)'' ≥ −1/t). **Step 5: holds with G1**; p' ≥ 2.0783.
**A7 (e): holds** (with G2). K/2 boxes: two cells' links differ by ≥ K−6 > K/2 for K ≥ 14; every L has a free end. Odd level: E/(2ND) ≤ .0251/D; no vacuum of the Wilson
factor is needed (w_odd ≥ ½e^{−E/2}w_even).

**B1 cells: hold.** thm13.py (5 seeds): gauge invariant (≤ 6·10^{-14}); each f_m unchanged (exactly) if all links outside its hypercube are replaced; identity (1) (10^{-15}); no scalar product vanishes
identically (31 types). f_1 sees k_P; f_2, f_3, f_4 do not (102 to 117 of 216 plaquettes with k_P = −1).
**B2: holds.** Exact covariance under random lattice symmetries; positivity trivial, since each term lives in one closed hypercube.
**B3: holds.** ortho.py: standard flag against every other flag on 4⁴ (98303 and 49151 pairs, spins 5, 25, 125): always a link that kills the integral; no two flags with
the same three plaquettes. Every spoke variable belongs to exactly two copies ε, which differ in the sign of the missing vector and are the same
function. 31 + 24 types, 9216 terms: right.
**B4: holds.** For F ∈ L¹ and n ≠ 0, ∫F·(phases)·e^{iλψ} → 0, ψ analytic and not constant; this gives stable convergence of (Z_b,Y_f) to uniform variables independent of U, enough for a
bounded function that is continuous a.e. Twist: the φ (integer spins) and the periodic Z̃_b are functions of the periodic U.
**B5: holds.** Theorem 1 (a) needs only non-negative couplings on a finite complex, so shared spokes do no harm; Villain in series with Wilson is covered by (c) (also tested: zn_check.py). In one copy
each spoke lies in two cells and integrates out to ŵ_m⁴. η(1/160) ≤ .0383x^{1/2}e^{789.6−2x}; bad set 2.6·10^{-17} at x = 1250. Upper bound 192·160·π² = 303194.

**C. Corollary: holds** relative to (T14), which covers all n ∈ N⁴ with n/ξ in compact sets, every twist, real β → ∞. Heading: E4. Points 1, 3: hold
(point 3: loops without a link of 𝓗, in all planes and sizes, have Wilson's law; F' ≥ 4.3 on all cubes KD). Point 2: E1, G2. Point 4: E3. (ii): E2.
**D. (v): holds** at one loop: all three beta functions from explicit matrices (oneloop.py), b_0 = 1/2, zeros r = 1/2, x = 1/24, 1/8, exponents 7 and 4, unbroken U(1). See G3.

**E. (not refereed before)**
- *Theorem 1 (c), Z_N:* holds; by hand and by complete summation, N = 2,...,6, 8, 2400 random complexes with shifted classes (zn_check.py, min −2·10^{-15}).
- *Theorem 10:* holds; contour claim, Hölder steps and block parity (4 | r) by hand; 134 and the numbers of step (6) by thm10.py.
- *Proposition 9, all groups, and second part:* hold; averages derived again; list of representations with dim < 1.2D up to rank 11 recomputed (reps.py): max C/C_A = 1.2222, min .375.
- *Proposition 11:* no error found by hand, given the cited theorems (not re-read).

**F. Theorem 14 and its Corollary (added at 05:34): hold.** By hand, every step:
- (1) |y| values as printed; 96 disjoint orbits, smallest distance .193 (chordal), so r < .096; Φ well defined and equivariant (thm14.py).
- (2) each term in one closed hypercube, so positivity in lattice planes is trivial; S'(U;k·δt) = S'(tU;k).
- (3) chains of at most 4 steps (thm14b.py); 18θ_0 = 1.5π < 2π; 4θ_0 = π/3 < π. Test on 6²×4² and 4³×6 (2 seeds) with a unit twist, random signs and a random gauge transformation: t does not depend on the
  3-cube, δt = k on 4280 plaquettes outside V̄ (2175 with k_p = −1), none wrong. The violated set is gauge invariant and covariant under random symmetries.
- (4) k'_i closed, not exact ⇒ flux through a coordinate 2-torus ⇒ ≥ n² hypercubes; |W| ≤ 81|Y|.
- (5) the chessboard estimate is used for closed unit blocks and any even sides (the maximum argument works for every even number of blocks); the untwisted weight cancels; lower bound of Z'[0]: constant field
  has no violated hypercube at β = 10⁸ (with my r = .087, c_0 = .02), βS_W/|Λ| ≈ 52. (At β = 10⁶ nearly all are violated with this r: the threshold β_0 is very large.)
- (6) the last inequalities hold for all n ≥ 4 from βJ = 113; p' ≥ log 8 − 7·10^{-8} (the errors enter squared).
- Corollary: the two closed sets, the invariant smooth f, the twisted version (k is exact on one hypercube), subadditivity of the chessboard norm, images of p = a quarter of the parallel 2-tori (thm14b.py),
  all but one plaquette of a 2-torus independent, choice of η: right.

## 4. Not checked
The November release, (T14), (K-unif) and Theorem 9 of one-coupling.md; the cited theorems beyond the abstract of Hartman–Watson (the chessboard estimate I know and used as stated); section 2.12 (iii);
section 1 of the file; the claims of novelty; the author's scripts.

## 5. Scripts (all in this directory)
geo12.py, thm12.py, t_sanity.py (Theorem 12 a–c); steps12d.py, lemP.py (numbers); flat12e.py (E5); pins.py (E2); point4.py (E3); thm13.py, ortho.py (Theorem 13); thm14.py, thm14b.py (Theorem 14);
twist_action.py (G3); oneloop.py (v); zn_check.py, thm10.py, reps.py (part E); version_diff.py (which lines of attack.md changed; reads my own session log), edit_report.py (wrote this version of the report).
