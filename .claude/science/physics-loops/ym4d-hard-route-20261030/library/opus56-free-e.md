> Row 2594. Author: Claude Opus 5.6 at max effort (one full round and most of a second, 2026-12-23 to 12-24 UTC; stopped by the safeguard at 04:41Z). NOT CHECKED by another model yet: its referees are subagents of the same model; sections 3 and 4 are with Carbon as row 2607. It does not prove the gap and does not move the crux. Files named work/... are in ym4d-opus56-free/e/.

# Attack on the Yang-Mills mass gap (free run e)

Author: Claude (Opus 5.6), working alone. Started 2026-12-23.

Marks: **PROVED** = complete argument in this file. **CITED** = somebody else's statement, used as they state it.
**ARGUED** = reasons, not a proof. **GUESS**. **FAILS**. **GUIDE** = a number from a simulation or from remembered data, for
orientation only. "The record" is the folder record/ of this project.

## 0. Bottom line

**The mass gap is not proved here.** I found no way to control four-dimensional SU(2) at order-one coupling at a fixed physical size, and that is still the whole difficulty. What the file does contain:

1. **A smaller lattice target.** Take one box with time 2d and spatial side 3d. If the excited states together carry at most 0.0086 of the weight of the vacuum there, then every larger box has a gap, uniformly (Proposition G, section 4.4; complete proof, explicit numbers). This is weaker than Phi(D) <= 1/100 at the same largest box. No method of this
   kind can raise the threshold to 0.030 (Proposition W2, section 4.1). In a simple model with remembered masses that leaves about ten percent to gain in the size of the box (GUIDE).
2. **A continuum target that is one number.** In the theory constructed in October, there is a gap if the shear part of the two-point function of the stress tensor lies below a fixed constant at **one** distance; for SU(2) the pressure at **one** temperature will do as well (section 3.7, rows 10 and 20). Both statements are conditional: they need the inputs (H1) to (H6) listed in 3.7. They are results of run 2456 that FINISH.md does not mention.
   A referee followed the whole deduction and found no failing step (Report E), and another compared its inputs with the Lean release (Report H). The part on null energy is hand work of run 2456. Two more referees recomputed it (Reports I and J): no failing step either, a few misprints. It has no machine check, and it leans on earlier hand sections of that run, which were read but not re-proved.
3. **A few light states do no harm.** It is enough that on one box of time n and side 2n all but a small fraction of the partition function is carried by m levels, for any fixed m and one n above a bound N_m (Theorem FL, section 4.3; the bound and the fraction are not computed; the theorem is run 2456's, unrefereed until now; checked, shortened and refereed here).
4. **The strong-coupling end is 0.85, not 0.816.** Run 2456 has a proof of the gap for all 0 <= beta <= 17/20 that nobody had reviewed. It is about 1,400 lines long, and I cite it here. One of its inequalities is false as printed. A referee found the correct version, and with it the proof stands (section 4.5); a second referee has gone through all of it again. (The 0.816 on file is for a stronger kind of statement, a convergent expansion.) This does not touch the crux, which is at large beta.

So the weak-coupling side, where the crux sits, has not moved: **none of these targets is reached for SU(2) at any large beta.**

**What a proof still needs.** Every form of the crux that I know, in the record or here, asks for the same thing: a reason why the correlations of pure SU(2) theory fade at some physical scale, by a fixed factor below those of a free or scale-invariant theory. The reason has to fail for a photon and for a Banks-Zaks theory. No symmetry, positivity or anomaly argument
that I tried can supply it (6.15), and the Gribov horizon, which looks like such a reason, is not one (6.18). There is also a more concrete way to see the difficulty (GUIDE). Perturbation theory
describes SU(2) in boxes with a side of up to a few tenths of 1/sqrt(sigma), where sigma is the string tension. The criteria above can hold only from a side of about 3.3 on. In between lies a factor of about ten in the length, in which the coupling is of order one. Every route has to cross it. I know only two kinds of argument that could: an inequality that holds at all couplings, like
the comparison of section 5, or a computation with controlled errors. Neither exists today.

**Results, section by section**

| Section | Result | Mark | Whose, and who checked it |
|---|---|---|---|
| 3.1-3.5 | Theorem VT. In a relativistic theory with a stress tensor and polynomial energy bounds, let S(t) be the vacuum two-point function of the momentum density at distance t. There is a gap if and only if t^8 S(t) -> 0. One distance is enough if S(t) is small there by a power more than t^{-8}. The Yang-Mills theory constructed in November satisfies the hypotheses | PROVED from the hypotheses in 3.1. For Yang-Mills these were read in the statements of the Lean release, not compiled | The theorem is the record's (runs 2467 and 2456, unrefereed there); the method is Kai Xu's. Mine: the check, a shorter proof, a stability corollary. Report C: no failing step |
| 3.6 | Theorem TP. A small pressure at one low temperature, by a power, gives a gap in more than half of the vacuum sectors | PROVED from two cited results of run 2467 | A variant of mine with fewer inputs; the record has stronger criteria of this kind. Report D: right after one repair, which is made |
| 3.7 | A map of 23 one-scale criteria for the continuum theory, with their losses and who checked them | a compilation | Mine. The sharpest ones are run 2456's; Reports E and H found no failing step in the deduction, given its inputs, and Reports I and J found none in the null-energy part |
| 4.1, 4.2 | Propositions W and W2. A free Weyl fermion, and a sixteenth of it, limit every one-box criterion that uses only torus data | PROVED | W: mine, a small addition to row 705. W2, which is much sharper: Referee F |
| 4.3 | Theorem FL and Corollaries N and C: finitely many light levels are allowed, on the lattice and in the continuum limit | PROVED (Corollary C given the November construction) | The theorem and most ideas are run 2456's; for cubes it also follows from run 2453. Mine: the check and a shorter proof. Report F: no failing step |
| 4.4 | Proposition G, the smaller lattice target, with a table for six kinds of box; also a sharper test with two partition functions | PROVED; both have a finite part done by computer, checked by two programs each | The method is run 2456's, and so is the sharper test; its last step has a new proof, by Referee L. Mine: the thresholds for the other shapes, the version without the top eigenvalue, the comparison with Phi. Reports G, K and L: no failing step, all numbers confirmed |
| 4.5 | The gap for 0 <= beta <= 17/20 | CITED from run 2456, where it is proved by hand, with one repair that is proved here | Reports G and L went through the whole proof, each with its own programs; the repair was also checked by me and by Report K |
| 2.2 | Lemma P. Tools that test the purity of a transfer operator may aim at 1/59 on one box shape, instead of about 1/1500 on four | PROVED (short) | The idea and the two-line proof are in critic141.md. Constants only |
| 5 | The comparison "4D gauge theory against the 2D chiral model", (DF2) of row 669. New tests: U(1) forces a change of coupling c >= 1.108; the finite subgroups of SU(2) show no obstruction; a hard-constraint weight shows that the comparison is false for general weights | GUIDE (simulations, planned in advance, partly repeated by a referee) | Mine; Report B. One of the record's two reasons for setting it aside has gone, since the 2D gap is now a posted theorem. The key inequality still has no proof idea |
| 10 | A version of the bootstrap that uses translations only | PROVED; superseded by section 3 | Report A |

## 1. Attacks considered, and the choice

| # | Attack | Verdict | Reason |
|---|---|---|---|
| A1 | Prove the speed limit (R) of row 2583 along the Wilson axis, from the strong-coupling side | not chosen | SU(N) with N >= 5 has a first-order bulk transition on that axis (recalled numerics), and (R) fails there. So a proof needs numbers special to SU(2) near beta = 2.2, where no method works |
| A2 | Structural facts only: reflection positivity, convexity, twists | cannot reach the gap alone | free fields with twisted periods satisfy all these facts at every scale (free-b, section 7). Section 4 makes the limit quantitative |
| A3 | Copy the engine that proved the 2D O(4) gap | FAILS as it stands | see 6.5. SU(2) has the commutator but no symmetric twist, U(1) has the twist but no commutator (row 1011) |
| A4 | Compare 4D gauge theory with the 2D chiral model of the same group | open; no proof idea | section 5 |
| A5 | Continue analytically in the coupling (no zeros of Z near the real axis) | not pursued | on record, rows 677-696 |
| A6 | Commutator bootstrap: use the local generator of a symmetry on its own density, so that a small number becomes zero | **chosen**, carried to Theorem VT | section 3 |
| A7 | Cheaper one-box criteria | done, small gains only | Sections 2.2 and 4. Proposition W2 limits the thresholds; in a simple model that leaves about ten percent of the box size to gain (GUIDE) |
| A8 | Raise the strong-coupling end | an overlooked proof in the record, up to beta = 17/20; refereed here, holds after one repair | Section 4.5. It does not touch the crux, which is at large beta |

**Why A6.** It is the only recent method I found that turns an approximate statement at one energy into an exact gap, and in its original
setting (N = 1 super Yang-Mills) the smallness is supplied by an operator identity. I wanted to know how much of it survives without
supersymmetry. Answer: the whole bootstrap, and it can be driven by the vacuum two-point function alone. What does not survive is the source of
the smallness. There the attack stops; section 3.5 says exactly where. I first believed that the record had not tried this. That was wrong: three runs of December did, and the present plans of the project use criteria of this kind (3.0, 3.7).
So the second half of the work went into finding, checking and comparing what these runs contain. That turned out to be worth more than my own variants (Section 0).

## 2. The five suggested tools

### 2.1 What happened with each

I worked with them on paper. For none of them did I find the missing Wilson estimate. All five are blind to the gauge group: a
weakly coupled photon violates the inequality that each of the four box tools needs, by a fixed factor at every scale.

| Tool | What it needs for Wilson SU(2) | What I found (ARGUED unless marked) |
|---|---|---|
| window-energy | one variance inequality with constant m^2/12, on four box shapes | A slow mode of frequency w has heat-bath constant about 2/w^2. With m < D/4 the route through the full Poincare inequality needs wD >= 19.6 (the tested conclusion itself only needs wD >= 8.0 for one oscillator). A free photon has wD = 2 pi, and pi on the shapes with a doubled spatial side. With the remembered SU(2) glueball mass 19.6 means a short side of about 5.2/sqrt(sigma) (GUIDE), a larger box than the criteria on file need |
| return-direction | 18024008 LQ <= 1 or 3002 Q~ <= 1 on four shapes | By the tool's own inequality each of these implies purity within about 1/1500, so it is at least as strong as the brief's criterion at the same box. It changes what has to be estimated, not how hard it is |
| slab-purity | a rank-one fit of the half-slab kernel to relative accuracy 1/55, on four shapes | same remark. Of the five it has the most concrete remaining inequality |
| commuting-twist-square | a bound on twisted traces, plus a separate purity test in the invariant sector | the twist part alone is blind to a slow invariant state, as the tool says itself. The invariant part is again a purity test |
| saturation-entropy | a positive weighted drift of v_i (E_i(2D) - 2E_i(D)) as beta decreases | This is a lower bound on the speed of the flow, i.e. "no plateau", with only a weighted mean over four shapes required. It is the only one of the five that is a statement about the flow and not about one box. A weakly coupled photon has a positive drift too, 3v/(2 beta), the same at every D. So "drift > 0" separates nothing. What is needed is a lower bound that does not go to zero with 1/beta, at the scale where the defect is of order one |

### 2.2 Lemma P: a cheaper target for the purity tools (PROVED)

The tool notes aim at Phi <= 1/100 with weights 8, 4, 2, 1. The record has a cheaper criterion, (E4) in opus56-free-b.md:
(3/2) F(2u, (3u)^3) - F((3u)^4) <= 1/120 for one integer u >= 2, where F = log Z. A purity test can be fed into that one.

*Credit.* The idea of a purity test on one box shape, and the two-line proof below, are in critic141.md, section 2 (in _astra-thread; target 1/25.8 on the shape
(M; (2M)^3), even M >= 64). New here are the ratio 3/2 with target 1/91 and the validity for every u >= 2.

**Lemma P.** Let T be the transfer operator on the slice (3u)^3, u >= 2, and P = Tr T^{4u} / (Tr T^{2u})^2. If -log P <= 1/91,
then (E4) holds at u.

*Proof.* Divide T by its top eigenvalue, which is simple. Let 1, q_1, q_2, ... be the eigenvalues of T^{2u}, all in [0,1], and
a = sum q_r. The normalisation cancels in (E4), and its left side is (3/2) log(1+a) - log Tr T^{3u} <= (3/2) log(1+a). Put
p_r = q_r/(1+a) and p_0 = 1/(1+a), so P = p_0^2 + sum p_r^2. First, P <= p_0 because p_0 is the largest weight and the weights
sum to 1; so p_0 >= P > 1/2. Second, P <= p_0^2 + (1-p_0)^2 = 1 - 2x(1-x) with x = 1 - p_0 < 1/2. Hence
2x(1-x) <= 1 - e^{-1/91} < 0.010930, which gives x < 0.005496 and (3/2) log(1+a) = -(3/2) log(1-x) < 0.00827 < 1/120. QED

(With Proposition G of Section 4.4 in place of (E4), -log P <= 1/59 is enough, for every u >= 1: it gives x(1-x) <= 0.00841 and a = x/(1-x) <= 0.0086, where a is the excited sum of time 2u on (3u)^3. The table below was computed with 1/91.)

*What it changes.* One transfer operator (time 2u on the slice (3u)^3) and target 1/91, instead of four shapes and about 1/1500:

| Tool | Condition in its note | Condition that suffices now | Side condition |
|---|---|---|---|
| slab-purity | relative error eps + delta <= 1/54.8 | eps + delta <= 1/13.6 | the tail bound delta <= 1/131072 quoted in the note needs long half paths and beta at most about (1/2) log(2u) |
| return-direction | 3002 Q~ <= 1, or 18024008 LQ <= 1 | 184 Q~ <= 1, or 66980 LQ <= 1 | u even |
| window-energy | constant m^2/12, which needs wD >= 19.6 | constant m^2/4.6, which needs wD >= 12.2, with D = 2u and the note's d defined by (m^2/4.6)(1+d)d = 1 | m >= 11 and m + 1 < u/2, so u >= 25 |

This is a gain in constants. It leaves the difficulty where it was.

## 3. The commutator bootstrap with the stress tensor (attack A6)

### 3.0 Who did what

**As a kind of statement, almost nothing here is new. The record has criteria of this kind many times, partly in stronger forms, and I found most of them only after my proof was
written. Three earlier versions of this file claimed too much.** Section 3.7 lists them side by side.

- *The idea* is Section 7 and Appendix E of Kai Xu, arXiv:2612.20720, written for N = 1 super Yang-Mills: apply the local generator of
  a symmetry to its own density, let the energy band shrink to a positive limit, and turn "small" into "zero". The last step, from "the density vanishes below e" to "no
  spectrum below e" on the whole Hilbert space, is also in his Section 7.
- *The version without supersymmetry* is in the record three times: Theorem J (record/ym4d-fresh-attack-b-astra63/build.md, lines 795-908), Theorem 1019
  (record/ym4d-fresh-attack-astra63/build.md, section 576) and part CXXVII of record/ym4d-method-transfer-astra63/transfer.md (from line 15759). They do not come from Xu: the first run says that it
  found his paper later (its line 4623), and the other two files do not cite it.
- *The step from operator norms to one vacuum two-point function* (Theorem VT below) is in the record at least three times: Theorem AQ of run 2467 (first of these files, lines 3427-4026); parts CCXLI to CCXLIII of run
  2456 (transfer.md, lines 29437-29700), which use the spin-two part alone and give a gap 1/(4R) from one window of distances up to R; and sections 585 to 595 of run 2453 with Theorems 1048 and 1049 (lines 34604, 34656). None
  of them had been refereed. The proof below follows AQ.
- *One distance or one temperature* is also on record: (1713), (1718), (1730), (1803), (2410) and (2411) in run 2456, and Theorems 1022, 1662 and 1731 in run 2453. The last two have been checked by a second model (row 2480 of
  FINISH.md). Several of the plans of 18 to 23 December (for example rows 2498, 2528 and 2569) use criteria of this kind as their targets.
- *The stability statement* (Corollary 4) is new here only in its continuum form. Its lattice form, for any family of models with a parameter, is on record and checked: Theorem CRIT (a) (gap-mid-max.md, line 193; row 709) and Proposition CB (gap-outside-box-max.md, line 122; row 1008).
- *Mine:* the check of the chain AL-AQ, by me and by a referee (section 11); a shorter proof in one piece, from hypotheses that are listed in 3.1; the continuum form of Corollary 4; Theorem TP in 3.6, a variant that is weaker than the record's (1730) but has other inputs; the table in 3.7;
  the version of section 10. The interval (0, 1/(2R)), where AQ has (0, 1/(4R)), comes from
  Xu's last step with the momentum in place of the energy. It has a price: (N) is needed for p_j on the whole Hilbert space and (G) for all fields, while the record needs them only
  on the closed span of the polynomials in the p_j applied to Omega. (With that weaker input the factor 2 cannot be avoided: for a free scalar field of mass m this span contains only even
  numbers of particles, so it starts at 2m.)

### 3.1 Setting

**(S) Spectrum.** U(x) = exp i(x^0 H - x.P) is a strongly continuous unitary representation of the translations of R^4 on a Hilbert space
HH, with |P| <= H in the joint spectrum. P_E is the spectral projection of H for [0,E]. DD is the intersection of the domains of the powers of
H, with the norms ||(1+H)^k psi||. Omega is a translation-invariant unit vector, and (clustering)
<phi, U(0,rn) psi> -> <phi,Omega><Omega,psi> as r -> infinity, for all phi, psi and every unit vector n in R^3. (In a relativistic theory clustering follows if Omega is
the only translation-invariant vector up to a factor and there is a strongly continuous unitary representation of the Lorentz group that acts on U(x) in the usual way:
averaging over the group shows that n.P has absolutely continuous spectrum on the complement of Omega. Boosts are not used anywhere else.)

**(G) Fields.** There is a family of local fields, closed under adjoints, that contains three Hermitian fields p_1, p_2, p_3. For each field phi and
each f in C_c^infty(R^4), phi(f) maps DD into DD continuously, its adjoint on DD is phi*(conj f), U(x) phi(f) U(x)^{-1} = phi(f(. - x)), and
two smeared fields commute on DD when their supports are spacelike. Polynomials in the smeared fields applied to Omega are dense in HH.

**(N) Point corners.** For every E there is a bounded operator p_j^E on the range of P_E, with P_E p_j^{E'} P_E = p_j^E for E < E' and
P_E p_j(f) P_E = int f(x) U(x) p_j^E U(x)^{-1} d^4x. Read p_j^E as P_E p_j(0) P_E. Put

  N(E) = max_j ||p_j^E||,  W(E) = max_j ||p_j^E Omega||.

There are C, d with N(E) <= C (1+E)^d, and <Omega, p_j^E Omega> = 0.

**(Q) Charges.** Fix real alpha in C_c^infty(-1,1) with integral 1 and a real, rotation-invariant chi in C_c^infty(R^3) with chi = 1 on |x| <= 3. Put
f(t,x) = alpha(t) chi(x), f_S(x) = S^{-1} f(x/S), P_j^S = p_j(f_S) and, for i != j, B_ij^S = int f_S(x) (x_i p_j - x_j p_i)(x) d^4x.
- (Q1) If h in C_c^infty(R^4) is real, invariant under spatial rotations and supported in |t|+|x| <= S, then i[B_ij^S, p_i(h)] = p_j(h) on DD, up
  to one sign that depends on conventions.
- (Q2) For every polynomial A in the smeared fields there is S(A) such that i[P_j^S, A] = +- (d/ds) U(0,s e_j) A U(0,s e_j)^{-1} at s = 0,
  on DD, for S >= S(A).

(Q) says that p_j = T_{0j} is a conserved local density whose charges generate rotations and translations: for |t| <= S the region where chi(x/S) is
not 1 is spacelike to the region where the other operator lives. The orbital part of the rotation drops out in (Q1) because h is rotation invariant.
All this holds for the bosonic gauge-invariant local fields, on the closed span of their polynomials applied to Omega, of a Poincare covariant theory with a unique vacuum, if every field
of the family obeys polynomial energy bounds and the stress tensor is a symmetric conserved local field whose charges generate translations and rotations on the family. The free scalar field and
the free Maxwell field are examples without a gap.

### 3.2 The theorem

**Theorem VT.** For each integer L > max(4,d) there is eps_L > 0, depending only on L (and on alpha, chi), such that: if

  (V)  R^4 sup_{E>0} W(E)/(1+RE)^L <= eps_L

for **one** R > 0, then H has no spectrum in (0, 1/(2R)).

(V) is not a reduction of the gap. In this setting it is equivalent to it: a gap gives (V) for large R (Corollary 3), and by Lemma 6 condition (V) is, up to constants, the operator condition of Lemma 7.
What is gained is that only the vacuum two-point function of one field enters.

Let S(t) = max_j <Omega, p_j(0) e^{-tH} p_j(0) Omega>. This is the vacuum two-point function of the momentum density at Euclidean time distance t. (In every application here Omega is also invariant under spatial rotations. Then the three functions are equal.)

**Corollary 1 (the record's (AQ.2)).** (V) follows from R^4 sup_{t>0} S(t)^{1/2}/(1+R/t)^L <= eps_L/e.

*Proof.* ||P_E p_j(0) Omega||^2 <= e^2 <p_j(0) Omega, e^{-2H/E} p_j(0) Omega>, so W(E) <= e S(2/E)^{1/2}; and 1+RE >= 1+R/t for t = 2/E. QED

**Corollary 2 (one distance is enough).** By (N) there is C >= 1, a function of the two constants in (N), with S(t) <= C(1+t^{-2d}). Put a = L/(L-4). There are c, c' > 0, depending only on C and L (and on alpha,
chi), such that: if S(t_0) <= c t_0^{-8a} for **one** t_0 >= 1, then H has no spectrum in (0, c' t_0^{-a}). If moreover t^8 S(t) <= C_0 for all t <= t_0, then S(t_0) <= c_0 t_0^{-8}
is enough, for any t_0 > 0, and the interval is (0, c_0'/t_0), with c_0, c_0' > 0 depending only on C_0 and L (and on alpha, chi).

*Proof.* S is nonincreasing. Put R = b t_0^a with b = (2e C^{1/2}/eps_L)^{1/(L-4)}. For t <= t_0 use (1+R/t)^{-L} <= (t/R)^L and S(t)^{1/2} <= C^{1/2}(1+t^{-d}): as L > d and t_0 >= 1, the
quotient in Corollary 1, with its factor R^4, is at most 2 C^{1/2} R^{4-L} t_0^L = 2 C^{1/2} b^{4-L} = eps_L/e. For t >= t_0 it is at most R^4 S(t_0)^{1/2}, and this is at most eps_L/e when
c = (eps_L/e)^2 b^{-8}. So c' = 1/(2b). In the second case put lam = min(1, (eps_L/(e C_0^{1/2}))^{1/(L-4)}) and R = t_0/lam. For t <= t_0 the bound is C_0^{1/2} (t/R)^{L-4} <= C_0^{1/2} lam^{L-4} <= eps_L/e, and
for t >= t_0 it is lam^{-4} t_0^4 S(t_0)^{1/2}. So c_0 = lam^8 (eps_L/e)^2 and c_0' = lam/2. QED

(The power t_0^{-8a} instead of t_0^{-8} is a real loss of this proof. It comes from distances shorter than t_0, where t^8 S(t) might be large. The record's (2411) claims the statement without any loss, for the October construction and with the positivity of null energy; (1713) and (1803) come close to it without null energy. See 3.7.)

**Corollary 3 (a power law decides; the record's (AQ.1)).** H has a gap if and only if t^8 S(t) -> 0 as t -> infinity.

*Proof.* A gap m gives S(t) <= S(1) e^{-m(t-1)} for t >= 1. Conversely, let t^4 S(t)^{1/2} <= eta for t >= t_0 >= 1. For t >= t_0,
R^4 S(t)^{1/2}/(1+R/t)^L <= eta (R/t)^4/(1+R/t)^L <= eta. For t < t_0 it is at most 2 C^{1/2} R^{4-L} t_0^L, which tends to 0 as R -> infinity. So with eta = eps_L/e the left side of Corollary 1 is at most eps_L/e for large R. QED

So if one two-point function decays faster than in a conformal theory, then everything decays exponentially.

**Corollary 4 (stability).** Let a family of theories satisfy the setting with the same C and d. Let the parameter live in a topological space, and let S_s(t) be upper semicontinuous at s = s_0 for each fixed
t > 0. If the theory at s_0 has a gap, then there are m > 0 and a neighbourhood of s_0 in which every theory has no spectrum in (0,m).

*Proof.* S_{s_0}(t) decays exponentially, so S_{s_0}(t_0) < c t_0^{-8a} for some t_0 >= 1. This strict inequality persists for s near s_0. Use Corollary 2. QED

**Corollary 5 (mixtures; compare the record's (AS.3)).** Let theories i satisfy the setting with the same C and d, let mu be a probability measure on them for which i -> S_i(t) is measurable, and S'(t) = int S_i(t) dmu(i) (the maximum over j in S_i is taken before the integral; when every Omega is rotation invariant, S' is the mean of the two-point function of one p_j).
If S'(t_0) <= (c/2) t_0^{-8a} for one t_0 >= 1, then a set of measure at least 1/2 of these theories has no spectrum in (0, c' t_0^{-a}).

*Proof.* By Markov's inequality S_i(t_0) <= c t_0^{-8a} on a set of measure at least 1/2. Use Corollary 2. QED

**Corollary 6 (the record's (AS.1); compare (2229) of run 2453).** If there is no gap, then int_1^T t^8 S(t) dt/t >= c_1 log T - C_1 for all T >= 1, with c_1 > 0 depending only on L, alpha, chi, and C_1 depending on the theory.

*Proof.* Put Z(t) = t^8 S(t). For t >= R the quotient R^8 S(t)/(1+R/t)^{2L} is at most Z(R). For t in [R 2^{-k-1}, R 2^{-k}] it is at most 2^8 2^{-(2L-8)k} Z(R 2^{-k-1}). By Corollary 1 the sum
of these bounds exceeds (eps_L/e)^2 for every R. Integrate with dR/R over [1,T]. The arguments below 1 cost O(1), since Z(t) <= C t^{8-2d} there up to a constant and L > d. QED

### 3.3 Proof, part 1: the vacuum vector controls the operator

**Lemma 1 (a smooth inverse; the record's AM.1 to AM.3).** Let F_1,...,F_n map DD into DD continuously, with formal adjoints F_l* that do the same. Let w(t) = c_a exp(-1/(a^2-t^2)) for
|t| < a and 0 elsewhere, with integral 1, F_l(t) = e^{itH} F_l e^{-itH}, tau > 0 and

  Lambda = tau + sum_l int w(t) F_l(t)* F_l(t) dt  on DD.

Then Lambda maps DD onto DD, and its inverse B is continuous on DD and bounded, with 0 <= B <= 1/tau. If a continuous map G of DD into itself commutes on DD with F_l(t) and F_l(t)* for
all l and |t| <= a, then G commutes with B on DD.

*Proof.* (i) *An interpolation bound.* For smooth y on [-a,a] with values in a Hilbert space, 1 <= j <= m and eta > 0,

  int (|w^{(j)}|^2/w) ||y^{(m-j)}||^2 dt <= eta^2 int w ||y^{(m)}||^2 dt + C int ||y||^2 dt.

Indeed |w^{(j)}| <= C w^{1-e} for every e > 0. Put gamma = 1/(8m), e = gamma/2 and l(t) = lam w(t)^gamma. The function w^gamma is Lipschitz and vanishes at the ends. So for small lam the interval
I_t of radius l(t) around t lies in (-a,a), and on it w and l stay within fixed factors of w(t) and l(t), uniformly in lam. The usual interpolation on I_t gives, for k = m-j < m,
||y^{(k)}(t)||^2 <= (C/l(t)) int_{I_t} (l^{-2k} ||y||^2 + l^{2j} ||y^{(m)}||^2). Multiply by w(t)^{1-2e} and integrate. In front of ||y^{(m)}||^2 this leaves at most
C lam^{2j} w^{1-2e+2 gamma j} <= C lam^{2j} w, and in front of ||y||^2 at most C(lam) w^{1-2e-2 gamma k} <= C(lam). Take lam small.

(ii) *A bound uniform in a cutoff.* By continuity there is p with ||F_l psi|| <= C ||(1+H)^p psi||. Integration by parts gives, for the j-fold commutator, ad_H^j(Lambda) = i^j sum_l int w^{(j)}(t) F_l(t)* F_l(t) dt.
Let zeta be in DD. For M >= 1 let u in the range of P_M solve P_M Lambda u = P_M zeta. It exists, with ||u|| <= ||zeta||/tau, because P_M Lambda P_M is bounded and at least tau there. Let m > p and
X^2 = tau ||H^m u||^2 + sum_l int w ||F_l(t) H^m u||^2 dt. Pair the equation with H^{2m} u and move H^m through Lambda:

  X^2 <= ||H^m u|| ||H^m zeta|| + sum_{j=1}^m binom(m,j) X ( sum_l int (|w^{(j)}|^2/w) ||F_l(t) H^{m-j} u||^2 dt )^{1/2}.

The function y_l(t) = F_l e^{-itH} u has ||y_l^{(k)}(t)|| = ||F_l(t) H^k u||. So by (i) the last factor is at most eta X + C ||(1+H)^p u||, and ||(1+H)^p u|| <= eta' ||H^m u|| + C ||u||. With eta and
then eta' small, ||H^m u|| <= C(||H^m zeta|| + ||zeta||) with C independent of M.

(iii) *The limit.* Along a subsequence the u converge weakly in every graph norm to some u in DD, and <Lambda psi, u> = <psi, zeta> for every psi of bounded energy. So Lambda u = zeta. Since Lambda >= tau, the solution
is unique and ||u|| <= ||zeta||/tau. The bounds pass to B. If G commutes with the F_l(t) and F_l(t)*, then G Lambda = Lambda G on DD, hence BG = GB. QED

Put **D = 1 - tau B**. Then 0 <= D <= 1, and (the record's AL.3 with Theorem AM, (AN.10) and AM.3):

(D1) If u_l are in DD and g = int w(t) e^{itH} (sum_l F_l* u_l) dt, then ||(1-D) g|| <= (sqrt(tau)/2) (sum_l ||u_l||^2)^{1/2}.
(D2) <Omega, D Omega> <= (1/tau) sum_l ||F_l Omega||^2.
(D3) If two operators D, D' are built in this way and the F_l(t), F_l(t)* commute on DD with the F'_k(s), F'_k(s)*, then D and D' commute.

*Proof.* (D1): g = sum_l int w F_l(t)* e^{itH} u_l dt, so for zeta in DD, |<zeta,(1-D)g>| <= tau (sum_l int w ||F_l(t) B zeta||^2)^{1/2} (sum ||u_l||^2)^{1/2}, and
sum_l int w ||F_l(t) B zeta||^2 = <B zeta, (Lambda - tau) B zeta> = <zeta, B zeta> - tau ||B zeta||^2 <= ||zeta||^2/(4 tau). (D2): by the Cauchy-Schwarz inequality for the form of Lambda,
1 = |<B Omega, Lambda Omega>|^2 <= <Omega, B Omega> q with q = <Omega, Lambda Omega> = tau + sum ||F_l Omega||^2. So <Omega, D Omega> <= 1 - tau/q <= (q-tau)/tau. (D3): B' commutes with the F_l(t), F_l(t)* by Lemma 1 for
Lambda'. It is continuous on DD, so it commutes with B by Lemma 1 for Lambda. QED

**Lemma 2 (a state of finite energy looks like the vacuum somewhere on a large sphere; the record's AO).** Let D be self-adjoint, 0 <= D <= 1, and let D_x = U(x) D U(x)^{-1} and D_y commute whenever the unit
diamonds {|t|+|x| < 1} around x and y are spacelike to each other. Fix h >= 0 in C_c^infty with integral 1 and support in |t|+|x| < 1/16. Put D^h = int h(y) D_y d^4y. Let v be a unit vector in the domain
of H, E = <v,Hv>, and p(x) = <v, U(0,x) D^h U(0,x)^{-1} v> for x in R^3. Then int |grad p|^2 d^3x <= C E. If p(rn) -> p_infty for every direction n, then the mean of p over the sphere |x| = X differs from
p_infty by at most C (E/X)^{1/2}. C depends only on h.

*Proof.* Let G be H + P_i or H - P_i; both are nonnegative. Take finitely many points x_k of a grid of spacing 3, A_k = the translate of D^h by x_k and B_k = i[G, A_k]. Differentiating h shows that B_k is bounded, by some b.
For k != l, A_k commutes with A_l and with B_l, since small translations keep the diamonds spacelike. For real s_k let V = prod_k e^{i s_k A_k}. On the domain of G,

  V* G V = G + sum_k int_0^{s_k} e^{-ir A_k} B_k e^{ir A_k} dr,

and each integral differs from s_k B_k by at most b s_k^2 in norm. Since V* G V >= 0, 0 <= <G>_v + sum_k s_k <B_k>_v + b sum_k s_k^2. With s_k = -<B_k>_v/(2b): sum_k <B_k>_v^2 <= 4b <G>_v. The two choices of G
differ by the spatial derivative, so sum_k |d_i p(x_k)|^2 <= 4bE. Average over the position of the grid in its cell and sum over i. For the second claim, the derivative of the spherical mean is at most the
square root of the spherical mean of |grad p|^2, and int_X^infty |m'(r)| dr <= (int r^2 m'(r)^2 dr)^{1/2} X^{-1/2}. QED

**Lemma 3 (far translates from near ones; the record's AN.2 with (AP.3)).** Let v be a unit vector with ||Hv|| <= K, K >= 1, n a unit vector in R^3, X >= 1. There are finitely many c_j, t_j, z_j with |t_j|, |z_j| <= 1/16 and
sum |c_j| <= exp(C K X^2 log(2+X)) such that ||U(0,Xn) v - sum_j c_j U(t_j, z_j n) v|| <= 1/16. C is a universal constant.

*Proof.* For a unit vector xi put F(t,z) = <xi, U(t,zn) v>. It is continuous for Im t >= |Im z|, holomorphic inside and bounded by 1. Let delta be the maximum of |F| for real |t|, |z| <= b = 1/16, and B = 8(X+1). Use the
two-constants theorem three times. (1) For real |z| <= b and s in [B,2B], the interval [-b,b] has harmonic measure (2/pi) arctan(b/s) >= c/B at the point is of the upper half plane, so |F(is,z)| <= delta^{c/B}. (2) For fixed t = is
the function is holomorphic and bounded by 1 in |z| < B/2. The slit [-b,b] has harmonic measure at least c/log(2+B) at z = X, by comparison with its Green potential: the Green function at (X,y), |y| <= b, is at least 1, and
the potential is at most 2b (log B + C). So |F(is,X)| <= delta^{c/(B log(2+B))} for s in [B,2B]. (3) For fixed z = X the function is holomorphic in the upper half t-plane. The potential int_B^{2B} log|(t+is)/(t-is)| ds is at most
CB, and at t = i eta it is at least 2 eta log 2. So |F(i eta, X)| <= delta^kappa with kappa = c eta/(B^2 log(2+B)).
Finally |F(0,X) - F(i eta,X)| <= ||(1-e^{-eta H}) v|| <= eta K. Take eta = 1/(128K) and M = e^{5/kappa}. If delta <= 1/M then |F(0,X)| <= 1/128 + e^{-5} <= 1/64; otherwise |F(0,X)| <= 1 <= M delta. So |<xi, U(0,Xn)v>| <= 1/64 + M delta(xi) for
every xi. By the separation theorem U(0,Xn) v has distance at most 1/64 from the closed absolutely convex hull of the vectors M U(t,zn) v, |t|, |z| <= b. QED

**Lemma 4 (local preparation; the record's AP.1).** Let F be a polynomial in fields smeared with functions supported in |t|+|x| < 1/8. Let xi be a unit vector in DD, d = ||F xi|| > 0 and ||H F xi|| <= K d with K >= 1. Then

  ||F xi|| <= exp(C K^3 log(2+K)) ||F* Omega||,

with a universal constant C. Nothing else about the theory or about F enters.

*Proof.* Put v = F xi/d, and X = C_0 K, with C_0 so large that the bound C(K/X)^{1/2} of Lemma 2 is at most 1/8. I build one operator D as in Lemma 1 that nearly fixes every vector

  zeta = U(-s, -y - Xn) v,  n in S^2, (s,y) in the support of h.

Two such vectors differ by at most K times the distance of the translations. So a net of N <= C(1+KX)^4 of them is 1/64-dense. For each net vector use Lemma 3 (direction -n) and translate by (-s,-y): up to 1/16 it is
sum_j c_j U(x_j) v = sum_j c_j F_{x_j} U(x_j) xi/d, with F_x = U(x) F U(x)^{-1}, |x_j^0| + |x_j| <= 3/16 and sum |c_j| <= M = exp(C K X^2 log(2+X)). Take as the F_l of Lemma 1 all the operators |c_j|^{1/2} (F_{x_j})*, over all j and
the whole net. Their supports lie in |t|+|x| < 5/16. Take the time width a <= 1/(64K), and tau = d^2/(256M). For a given net vector let u have the entries (c_j/|c_j|^{1/2}) U(x_j) xi/d for its own terms and 0 otherwise. Then
sum ||u_l||^2 <= M/d^2, and the vector g of (D1) is within 1/16 + aK <= 1/16 + 1/64 of zeta. By (D1), ||(1-D) zeta|| <= 5/64 + 1/32. With the net error this gives ||(1-D) zeta|| <= 1/8 for all the vectors zeta. So
<zeta, D zeta> >= 7/8, and p(Xn) >= 7/8 for every n, where p belongs to D and v in Lemma 2.

D satisfies the hypothesis of Lemma 2 by (D3) and locality. The limit of p is <Omega, D Omega>: for v replaced by A Omega, A a polynomial in smeared fields, D_{(0,rn)+y} commutes with A on DD for large r, by Lemma 1, so
<A Omega, D_{(0,rn)+y} A Omega> = <A*A Omega, U((0,rn)+y) D Omega> -> ||A Omega||^2 <Omega, D Omega> by (S); such vectors are dense and D is bounded. Lemma 2 gives <Omega, D Omega> >= 7/8 - 1/8 = 3/4. By (D2)

  3/4 <= (1/tau) sum_l ||F_l Omega||^2 <= (256M/d^2) N M ||F* Omega||^2.

So d <= C N^{1/2} M ||F* Omega||, and X = C_0 K gives the claim. QED

**Lemma 5 (filter; the record's J.2).** Let 0 <= E < F < F', f in C_c^infty(R^4) and k >= 2. Then ||P_E p_j(f) (P_{F'} - P_F)|| <= C_k (F-E)^{-k} ||d_t^k f||_1 N(F'). On the vacuum, ||(P_{F'} - P_F) p_j(f) Omega|| <= C_k F^{-k} ||d_t^k f||_1 W(F').
The same bounds hold with x_i f in place of f and in the reversed order.

*Proof.* Let g be smooth on R, 0 on |w| <= 1/2 and 1 on |w| >= 1. The function g(w/D)/(iw)^k, D = F-E, has an inverse Fourier transform of L^1 norm C_k D^{-k}, by scaling. Convolving d_t^k f in time with it gives f~ with
||f~||_1 <= C_k D^{-k} ||d_t^k f||_1, whose Fourier transform is that of f times g(k^0/D). Between the two projections the energy changes by at least D. So f may be replaced by f~, and int |f~(x)| ||p_j^{F'}|| d^4x bounds the norm. On the
vacuum use ||p_j^{F'} Omega||. QED

**Lemma 6 (envelopes; the record's AP.2).** For L > d and R > 0: sup_E N(E)/(1+RE)^L <= C_L sup_E W(E)/(1+RE)^L, with C_L depending only on L.

*Proof.* Call the two suprema NN and WW, and let NN > 0. It is finite. Choose u > 0 with n_0 = N(u) >= (1/2) NN (1+Ru)^L > 0. Measure energies in units of u: H' = H/u, and p'_j(x) = p_j(x/u)/n_0 as a point field. As
1+Rsu <= (1+s)(1+Ru), the corners of p'_j obey

  N'(s) <= 2(1+s)^L,  W'(s) <= 2(1+s)^L WW/NN,  N'(1) = 1.

Let j attain N'(1), let rho >= 0 be a fixed smooth function with integral 1 and support in |t|+|x| < 1/8, and F = p'_j(rho). On the range of P'_1, ||(U'(x)-1)|| <= |t|+|x| <= 1/8, so P'_1 F P'_1 differs from the point corner by at most 1/4. Hence there is
a unit vector xi in the range of P'_1 with ||F xi|| >= 1/2. By Lemma 5 with k > L+3, summed over the unit bands of the output energy, ||H' F xi|| <= K_L, and in the same way ||F Omega|| <= K_L WW/NN. Lemma 4 with K = max(1, 2K_L) gives
1/2 <= ||F xi|| <= K'_L ||F* Omega|| = K'_L ||F Omega|| <= K'_L K_L WW/NN. So C_L = 2 K'_L K_L will do. QED

### 3.4 Proof, part 2: the bootstrap (the record's Theorem J)

**Lemma 7.** For each integer L > max(4,d) there is kappa_L > 0, depending only on L, alpha, chi, such that a := R^4 sup_E N(E)/(1+RE)^L <= kappa_L implies N(1/(2R)) = 0.

*Proof.* Let E, delta, S > 0. Apply (Q1) with h = h_r >= 0, rotation invariant, integral 1, support shrinking to 0, between two projections P_E. Between the two factors insert 1 = P_{E+delta} + sum_{l>=0} (P_{E+2^{l+1}delta} - P_{E+2^l delta}). The first term costs at most
4 ||x_i f_S||_1 N(E+delta)^2 = 4 S^4 ||x_i f||_1 N(E+delta)^2. In the others use Lemma 5 for B_ij^S, with ||d_t^k (x_i f_S)||_1 = S^{4-k} ||d_t^k (x_i f)||_1, and N(E+2^{l+1}delta) for the other factor. With r -> 0,

  N(E) <= C S^4 N(E+delta)^2 + C_k S^4 sum_{l>=0} (S 2^l delta)^{-k} N(E+2^{l+1}delta)^2.

Put E_n = (1+2^{-n})/(2R), delta_n = E_n - E_{n+1} = 2^{-n-2}/R, S_n = 4^n R and x_n = R^4 N(E_n). Then S_n delta_n = 2^{n-2}, and R^4 N(E_{n+1} + 2^{l+1} delta_n) <= a (3 * 2^l)^L. With k = 2L+20 the sum over l converges and

  x_{n+1} <= A 4^{4n} (x_n^2 + a^2 4^{-10n}),  x_0 <= 2^L a,

with A depending only on L, alpha, chi. If x_n <= 2^L a 4^{-5n}, then x_{n+1} <= A (4^L+1) a^2 4^{-6n}, and this is at most 2^L a 4^{-5(n+1)} as soon as a <= kappa_L := 2^L 4^{-5}/(A(4^L+1)). So x_n -> 0, and N(1/(2R)) <= N(E_n) -> 0. QED

*Proof of Theorem VT.* Put eps_L = kappa_L/C_L. By Lemmas 6 and 7, N(e) = 0 for e = 1/(2R). Let 0 < c < e and psi in the range of P_c. Then P_e P_j^S psi = 0, and by Lemma 5 with shells starting at e, the rest of P_j^S psi has norm at most
C sum_l (2^l e - c)^{-k} S^{3-k} (1+2^{l+1}e)^d -> 0 as S -> infinity, for k > d+3. The same holds for Omega. By (Q2), for every polynomial A in the fields, <psi, P_j A Omega> is up to a factor of modulus 1 equal to
<P_j^S psi, A Omega> - <A* psi, P_j^S Omega> -> 0. So P_j psi = 0 for j = 1, 2, 3, that is U(0,x) psi = psi for all x. By clustering <phi,psi> = <phi,Omega><Omega,psi> for all phi, so psi is a multiple of Omega. So for every c < e the range of P_c is spanned by Omega, and H has no
spectrum in (0,e). QED

### 3.5 What it gives for Yang-Mills, and where the attack stops

*Does Yang-Mills satisfy the setting?* Yes, if the release of 4 November 2026 is correct (_releases/OpenAI-YM-20261104/lean, below "lean/"). I read the statements and the way they are put
together. I did not compile the code, and I did not read the proofs of its renormalization-group estimates. The polynomial bound (N) is not in the public theorem, whose growth
constants depend on the number of fields. It is in the internal record from which the public theory is built, as the record's section AR says.

| Hypothesis | Where |
|---|---|
| (S): spectrum in the cone, unique vacuum, Poincare group | YangMills/Wightman.lean, W0 and W2; for every vacuum sector: YangMills/VacuumReconstruction.lean, line 94 |
| (G): adjoints, common dense domain, locality | Wightman.lean, W1 and W3. The common domain is invariant under translations, hence a core for every power of H, and with (N) for every field all relations extend to DD |
| (N): ||e^{-rH} phi(0) e^{-rH}|| <= C r^{-A} for 0 < r <= 1, for every field phi | YM/OS/Slabs.lean, line 111 (AllCopy, with one insertion); proved in YM/OS/Halves.lean, line 122, from the cell bounds (YM/Next/PHASE/Seats.lean, line 119); carried by the selected sector in YM/Phase/Mixture.lean, line 144; for **every** sector with the same constants in YM/EveryPhase/Pack.lean, lines 95 and 196 |
| (Q): charges of translations and rotations, with the cutoffs used here | VacuumReconstruction.lean, line 65 (implements) |
| the public theory is made from this record | Comparators/Existence/Solution.lean, line 60 for the selected sector, line 62 for every sector |
| along each increasing sequence of volumes there is a refinement with its own limit | YangMills/Existence.lean, lines 39 to 46 |
| the two-point function used in the crux below is a limit of Wilson lattice expectation values at two points, first in the lattice spacing, then in the volume, and it is the mean over the vacuum sectors | public theorem: YangMills/FiniteVolume.lean, line 37 (fixedPeriod); Existence.lean, line 24 (pointwise); CorrelationHierarchy.lean, line 133 (mixture) |

*The crux in this form.* The infinite-volume limit of the construction is a mixture of vacuum sectors. Let S'(t) be its two-point function of T_{0j} at Euclidean time distance t; by rotation invariance of the sectors it does not depend on j. Fix one integer
L > max(4,d) and put a = L/(L-4). By Corollary 5 a mass gap in at least half of the sectors follows from one inequality for one number:

> **(VT-crux)** For one infinite-volume limit of the construction there is one distance t_0 >= 1 with S'(t_0) <= (c/2) t_0^{-8a}.

Compared with the crux in the brief: it asks nothing about the number of states in a box, it keeps the separation in time, no vacuum sector has to be selected, and it lives in the continuum, so the cutoff is gone. (The record's sharpest
forms, with a fixed threshold and without any loss, are in 3.7. They would replace the right side by a constant times t_0^{-8}. They were written for another construction, the October one. According to Report H their short-distance inputs are in the November release as well, though not in its public statement.) It has three
costs. It needs the two-point function for all large volumes, where Phi needs one box. It needs the continuum theory as input. And the threshold is absurdly small. The proof gives eps_L of the size exp(-C K^3 log K) with the
constant K = 2K_L of Lemma 6. The third referee counted: for L = 5 this is less than exp(-2*10^27). That count uses only the two lowest energy bands in K; with all bands Referee L finds exp(-4*10^56). So if the gap is m, the inequality starts to hold only at a distance of at least 10^56/m, and the interval that the theorem then gives
is much smaller than m. The criterion is a statement of principle and not a numerical test.

*Tests.* The proof works word for word for the free Maxwell field and for a product with a massless factor, and it would work for a Coulomb phase of an adjoint Higgs theory. There t^8 S(t) tends to a positive constant (proved for Maxwell, where it is
2/pi^4; expected for the Coulomb phase), and the condition fails at every distance. In SU(2) Yang-Mills t^8 S(t) starts, at short distance, near its value for three free gluons, 6/pi^4 = 0.062, and that is above the threshold. Perturbation theory says
that it starts to decrease: c = B(1 - (5 C_A/9) a_s + ...), from Anselmi, hep-th/9702056, and a second source, checked in record/library/opus56-exercise-2537-check-astra63.md, lines 50-66. Nothing I know, in the record or outside, bounds it at
order-one coupling. **I do not have that input, so the attack stops here.** If the release is right, the whole remaining difficulty is the statement that t^8 S(t) becomes small enough at some distance. The input is weaker on its face than what the versions J, 1019
and CXXVII need (an operator norm on all low-energy states). But it is not a reduction. For one sector it is equivalent to the gap, by Corollary 3. For the mean over the sectors I know this much: the crux gives a gap in at least half of the sectors, and a common gap of all sectors gives the crux.

*How to read it (ARGUED).* Theorem VT is for relativistic theories what the inequalities of Simon and Lieb are for Ising-type models: once one correlation function lies below a fixed fraction of its scale-invariant value, in the weighted sense of (V), it decays exponentially.
Also, t^8 S(t) is a stiffness, the response of the vacuum to a slow local rotation. The proof of the sharp mass bounds in the 2D O(4) model ([OpenAI preprint of 23 September 2026](https://github.com/openai/math/tree/main/preprints/Sharp-mass-bounds-for-the-two-dimensional-O4-model-September-23-2026); known to me through the record, which says that it did not check every line, cmtei-littools-luna.md, line 23) has two halves: a one-loop term makes the stiffness against a twist fall from scale to scale, and a small stiffness implies decay.
Theorem VT is the four-dimensional analogue of the second half. The first half is missing. The stiffness here is of order one and constant for free fields, and its perturbative decrease stays of order one.

*What a finite computation could do (ARGUED).* If all sectors have a common gap m, the inequality holds strictly at a finite t_0. So one lattice together with an effective bound on its distance to the limit would prove the gap. I saw no such effective
bound, and the distance t_0 is out of reach.

*What Corollary 4 adds.* The set of parameters with a gap is open, in any family of theories in the setting with one exponent d, a common ultraviolet bound and a continuous two-point function. For example: suppose that N = 1 super Yang-Mills has a gap, that the
theories with small gluino mass fit the setting (for their bosonic fields, in the vacuum that the mass selects) with one d and one bound S <= C(1+t^{-2d}), and that S is upper semicontinuous at mass zero for each t. Then a gap survives for small gluino mass. To
reach pure Yang-Mills by such a path one also needs that the set is closed, and that is the crux again.

*Remarks.*
1. No bound on the number of low states is needed. For given L the constant eps_L does not depend on N(E), C or d. The number of particle species enters only through the size of S and W.
2. A gapless theory in this setting cannot have a stress tensor that fades out in the infrared (Corollary 6). This is the contrapositive and is PROVED here in the setting.
3. On a lattice with continuous time only time translations have a local generator. On the Wilson lattice the generator is minus the log of the transfer matrix, which has no known local density. So neither the theorem nor its proof applies there directly.
4. *Sharper forms (sections AT and AU of the same run, not refereed).* Corollary 3 holds with the curl of p in place of p and 10 in place of 8, and the gap is equivalent to t^5 G(t) -> 0, where G(t) is the integral over x of the vacuum two-point function of T_12 at time
   distance t. This G is what lattice groups measure for the mass of the tensor glueball. (One distance is enough for the curl, by the proof of Corollary 2. For G it is not: a very small mass can hide from G at one time.)
5. Run 2467 continues from AQ to GD (another 11,000 lines, unrefereed; I read AR to AY, BC, BD, BN to BR, the end of GC and GD, parts of BS to CF, the headings and the checkpoint file). Under further assumptions it derives what a gapless alternative must look
   like on long windows of scales: either a limit with divergent normalisation or a four-dimensional conformal theory with a stress tensor. Its own verdict is that nothing in the reconstruction excludes either. Runs 2453 and 2456 come to
   the same end by other ways.

### 3.6 One low temperature: a variant with fewer inputs

This puts the crux into the language of the brief, the partition functions of the original Wilson lattices. A bound that grows like the volume of the box is good enough, if its coefficient is small at one low temperature.

*Credit.* That one temperature is enough is on record several times, partly in stronger forms.

- Theorem 1731 of run 2453 derives a gap in every vacuum sector from Pi(t) <= eps at one t together with a condition on the pressure at shorter times. Row 2480 reports a second-provider check of it, conditional on the package of averaged null energy inequalities in sections 859-908 of that run and on its other
  inputs, and also the statement that this hypothesis is strictly weaker than Phi <= 1/100. (Pi(t) = t^4 p_1(t) there is t^3 f(t) here.)
- Without null energy: (1730) with (1743) of run 2456 (lines 30051 and 30232) loses only (log T)^4 and gives a common gap with a lower bound. It is for SU(2) and the October construction, and it uses estimates of Sussman and Alpöge. Theorem 1022 of run 2453 (line 33743) loses (log t)^3 and has a condition at a second time. I know
  of no check of either.
- (2410) of run 2456 loses nothing. It uses null energy, SU(2), the October construction and the estimates of Sussman and Alpöge (3.7).

Earlier versions of this file presented first "one temperature is enough" and then "a power saving at one temperature, without null energy" as new. Both claims were wrong. Theorem TP below is weaker than (1730) in its loss and in its conclusion. What is left for it: it covers every group of the November construction, it needs
one temperature and no second condition, and it rests on other sections, AT to AW and BN to BR of run 2467 (lines 4119-4470 and 6006-6333 of its build file). These use A.2, F, I, J.1, X.3, AM, AP.5, AR, AX.1, AY of the same run and a bound for centred cells from the Lean release. I re-derived AV (an exact inequality on the
lattice) and AW (a local test for a gapless sector), and I read AT, AU and BN to BR. Referee D followed the proof of (C) below step by step and saw no failing step (refD.md, 2.1); it took AM to AP as given and only read A.2, F, I.2, J.1, AR and AY.

*Definitions.* Fix one infinite-volume limit of the construction: one run, one increasing sequence of physical sides of the spatial torus, and the refinement P_1 < P_2 < ... along which the limit, and so the probability measure mu on the vacuum sectors, is taken, with its spacings a. All limits below run through these sequences, and the vacuum sectors are those of this limit. (This matters. Nothing excludes that another
sequence of volumes has another limit, and (C) below is proved only along the volumes of the limit whose sectors are counted.) The bare coupling is beta(a,P), and the transfer operator is T = M Pi/||M||, where Pi projects on gauge-invariant functions. Put, with t/a rounded up,

  Z_{a,P}(t) = Tr T^{t/a},   f(t) = liminf_{P -> infinity} liminf_{a -> 0} P^{-3} log Z_{a,P}(t).

So log Z_{a,P}(t) is the logarithm of the Wilson partition function of the box t x P^3, without the ground state energy of the spatial box, and f(t) is the pressure at temperature 1/t divided by the temperature. f does not increase with t. For free photons
t^3 f(t) = pi^2/45 at every t.

*The inequality behind it (AV.1).* Divide the spatial torus into n equal cells, an even number in each direction, and let A_i be operators on the links strictly inside one cell with sum_i A_i A_i* <= 1. Then ( sum_i Tr(T^{L-r} A_i* T^r A_i)/Tr T^L )^n <= Tr T^r/Tr T^L. Read (ARGUED): a local operation that
does not lower the entropy and creates an excitation of energy below 1/r forces a pressure at temperature 1/r. The proof is reflection positivity in the walls of the cells.

*Cited result (C) (BR.3 with AW.8).* In a vacuum sector let W(v) = ||P_v L_12(0) Omega|| with L_12 = d_1 p_2 - d_2 p_1. For an integer D call j >= 1 good if W(2^{-j}) > 0 and W(2^{-k}) <= 2^{D(j-k)} W(2^{-j}) for all 0 <= k < j. Let mu be the probability measure on the
sectors, and g_j the measure of the set of sectors that have no gap and in which j is good. There are numbers b, C_1, and for each large D numbers c_D in (0,1] and j_D, such that for 0 < sigma <= 1 and j >= j_D

  c_D g_j - C_1 sigma >= 2q > 0 with q <= 1 implies (b 2^j)^3 f(sigma 2^j/8) >= log(1 + q^2/4).

**Theorem TP (PROVED from (C) and (AW.1)).** For each theta > 0 there are c > 0 and t_* such that: if

  (P)  t^3 f(t) <= c t^{-theta} for **one** t >= t_*,

then more than half of the vacuum sectors of this limit, in the measure mu, have a gap. c and t_* depend only on theta and on the common ultraviolet constants of the construction. The theorem gives no lower bound for the size of the gap.

*Proof.* Suppose that the sectors without a gap have measure g >= 1/2. In such a sector put a_j = log_2(2^{-3j} W(1)/W(2^{-j})). Then a_0 = 0. a_j does not decrease with j, because W(v)/v^3 does not decrease with v (the paragraph after (AW.1), from (AU.2)). By (AW.1), a_j <= 3j + C with a common C, because W(1) is bounded and
W(v) >= c v^6 for small v (this is the curl form of Theorem VT, read backwards). The index j is good if and only if h_j = a_j - (D-3) j is at most h_k for every k < j. So the running minimum of h falls only at good indices, each time by at most D - 3. At an index I it is at
least -(D-3) I, since a_j >= 0. At J > I it is at most h_J <= 3J + C - (D-3) J. Hence at most (3J + C)/(D-3) of the indices in (I,J] are not good.

For I >= 1 let J be the smallest integer with J >= (1 + theta/3) I. Then J - I >= theta I/3 and J <= (1 + theta/3) I + 1, so (3J + C)/(J - I) is bounded in terms of theta and C. Choose D so large that at most a quarter of the indices in (I,J] are not good, for every I >= 1 and every sector
without a gap. Averaging over the sectors and over the window, there is j in (I,J] with g_j >= (3/4) g >= 3/8. Put sigma = min(1, c_D/(8 C_1)). Then c_D g_j - C_1 sigma >= c_D/4, and (C) with q = c_D/8 gives (b 2^j)^3 f(sigma 2^j/8) >= eta := log(1 + c_D^2/256), if I >= j_D.
As f does not increase and j <= J,

  f(sigma 2^I/8) >= f(sigma 2^j/8) >= eta b^{-3} 2^{-3J} >= (eta b^{-3}/8) 2^{-(3+theta) I}.

Now let (P) hold at t, and let I be the smallest integer with s := sigma 2^I/8 >= t. Then s < 2t, and f(s) <= f(t) <= c t^{-3-theta} <= c (2/s)^{3+theta} = c (16/sigma)^{3+theta} 2^{-(3+theta) I}. If c is small enough this contradicts the lower bound, for every t so large that I >= max(1, j_D). So g < 1/2. QED

**Lemma B (PROVED; a bound on f from one box and the free energy per site).** This is (541) of run 2453 (line 9005), and check-november-pressure-carbon.md, section 2.1, uses it in the same way. Fix the lattice spacing and the coupling. Let Z(t;P^3) be the plain Wilson partition function of the periodic box with sides t, P, P, P, phi the free energy log Z per site in the limit of large boxes, and F(t;P^3) = log Z(t;P^3) - (number of sites) phi.
Then P^{-3} F(t;P^3) >= 0 does not increase with P, and P'^{-3} log Tr T^{t/a} for the spatial box P'^3 is at most P^{-3} F(t;P^3) for every P <= P'. Hence f(t) <= P^{-3} liminf_{P'} liminf_a F(t;P^3), for every P, with F taken at the coupling beta(a,P').

*Proof.* In each of the four directions the partition function is the trace of the n-th power of a nonnegative trace-class operator, where n is the number of sites in that direction, and (Tr tau^n)^{1/n} does not increase with n. So log Z per site does not increase when a side grows; its limit is phi, and
F >= 0. This gives the first claim. For the second, log ||M|| for the spatial box P'^3 is the limit of (1/n) log Z(n a;P'^3), so it is at least phi (P'/a)^3, and log Tr T^{t/a} = log Z(t;P'^3) - (t/a) log ||M|| <= F(t;P'^3). QED

*The same without phi (PROVED; Lemma 451, (967), of run 2453).* Lemma B needs phi, a quantity of the infinite lattice. One spatial box alone gives a slightly weaker bound. Let g(t;L_1,L_2,L_3) = log Tr T^{t/a} for the spatial box with these sides. For L > t the number g/(L - t) does not increase when the side L = L_i grows. Hence
f(t) <= (B - t)^{-3} liminf_{P'} liminf_a log Tr T_B^{t/a} for every B > t, where T_B is the operator of the box B^3 at the coupling beta(a,P'). With B = 2t: t^3 f(t) <= log Tr T_{2t}^{t/a} in the same limits. *Proof.* Fix the other two spatial sides. Let zeta(s,L) = log Z for the sides s (time) and L. It is symmetric in s and L and convex in each, and
zeta(s,L)/L does not increase with L. Let Lam(L) = lim_s zeta(s,L)/s be the log of the top eigenvalue, in units a = 1; it is convex, and Lam(t) <= x := zeta(t,B)/B by symmetry. For t < B <= L convexity gives Lam(L) >= Lam(B) + (L-B)(Lam(B) - x)/(B-t). So
g(L)/L = zeta(t,L)/L - t Lam(L)/L <= x - (t/L)[Lam(B) + (L-B)(Lam(B) - x)/(B-t)] = (1 - t/L)(B x - t Lam(B))/(B-t) = (1 - t/L) g(B)/(B-t). QED
(work/scripts/companion_bound_check.py: no violation in 18,278 exact cases on the 2D Ising torus.)

*In the notation of the brief* F(D;D^3) = log Z(D) - D^4 phi, and Phi(D) = 16 F(D;D^3) - F(2D;(2D)^3). So the crux of the brief implies (P): if Phi(D) <= 1/100 at one physical size for all small a, at the couplings beta(a,P') for arbitrarily large P' of the sequence, then Phi(2D) <= 70 Phi(D)^2 makes F(t;t^3) fall to zero exponentially along t = 2^k D, and Lemma B with P = t gives (P). In the other
direction (P) allows much more. For one t and one P it asks for

  F(t;P^3) <= c t^{-theta} (P/t)^3 for all small a, at the couplings beta(a,P') for arbitrarily large P',

and the right side grows like the volume. So (P) is a weaker input than the inequality in the brief, and it still gives a gap if the construction and the cited sections are right. (Row 2480 of the record makes the same comparison for Theorem 1731. FINISH.md calls this part of the check "not independent", because the checker's own committee had made the claim. And the comparison holds on a common family of couplings only: the 1/100 criterion of the record is an October statement, and no bridge between the two releases is proved, check-november-pressure-carbon.md, line 254.) The second test in the brief ("a bound that
grows with the box does not count, however slowly it grows") is right for Phi. For a criterion on the density it is too strict: the total number of excitations in the box may be large, only their density must be small. *U(1) test:* photons have
F(t;P^3) >= (pi^2/45)(P/t)^3 at every t, so (P) fails there. The step that uses this is (C), the lower bound for the pressure of a gapless sector.

*What it does not do.* c is as small as eps_L, for the same reason. (P) concerns the lattices at a very low temperature, where one expects t^3 f(t) to be exponentially small. I have no way to bound the pressure of the Wilson theory from above at order-one coupling, and the attack stops at the same place.

### 3.7 Map of the one-scale criteria, and which one to use

I found no file that puts these criteria side by side across the three big runs of December, and FINISH.md names only some of them. (Run 2456 has a table of this kind for its own criteria, transfer.md, line 333.) "Run 2453, 2456, 2467" are the files record/ym4d-fresh-attack-astra63/build.md, record/ym4d-method-transfer-astra63/transfer.md and
record/ym4d-fresh-attack-b-astra63/build.md. **N** means: about the November construction (release OpenAI-YM-20261104). **O** means: about the October construction (OpenAI-YM-20261028). Report H compared the inputs of run 2456 (its CXII.4 and CXIV.1) with the statements proved in Lean. They match the October release. For the November release the bounds of the stress tensor between energy cuts are in the proofs, but not in the public statement (details below the tables). The pressure rows marked O are for SU(2) and use estimates of Sussman and Alpöge as well.

The loss is measured against the scale-invariant law: t^{-8} for the two-point functions, t^{-3} for f(t). Except in row 22 the thresholds exist but are not computed. The criteria on correlations hold at large scales if the vacuum sectors have a common gap; for the pressure rows this is expected, not proved. So none of them is a reduction in the sense of making the gap a
consequence of something known. X and Z denote the shear two-point function (of T_12, or of T_11 - T_22), and Y_2 its spin-two part.

**(a) One vacuum correlation function**

| # | Where | What has to be small | Conclusion | Loss | | Checked by |
|---|---|---|---|---|---|---|
| 1 | Run 2467, AQ (lines 3427-4026); Theorem VT | S at all distances, with weight, at one scale R | gap 1/(4R); 1/(2R) here | none | N | me, Referee C: no failing step |
| 2 | Corollary 2 above | S at **one** distance t_0 | gap of order t_0^{-a} | a power | N | me, Referee D |
| 3 | Row 2576, (8.1) to (8.8) | y(t) = t^5 (two-point function of the curl at distance 2t)^{1/2} at one late t; SU(2), the selected sector | gap | exp(-C (log t)^{1/2}) | N | Carbon, row 2578: HOLD. The constants depend on the run |
| 4 | Row 2569, theorem (1) (next-plan-2569-astra63.md, lines 61-64) | l(t), the growth per insertion of two parallel rows of curls, at **one** spacing t; the selected sector | gap at least eta/t | none | N | row 2571: HOLD |
| 5 | Run 2453, Theorems 1048 and 1049 (lines 34604, 34656); Corollary 6 above | t^8 X(t) in the mean over log t along a sequence of late times, or on a set of scales of positive upper logarithmic density; also for the mixture of sectors | gap; for the mixture in almost every sector | none, but no scale is named | N | Corollary 6: me, Referee D. The theorems: no check found |
| 6 | Run 2456, (940) and (953) (lines 17216, 17382) | the operator norm t^4 \|\|e^{-tH} T_01 e^{-tH}\|\| at one t | gap 1/(8t) | none | O | nobody |
| 7 | Run 2456, (1698) to (1704) (lines 29437-29650) | the mean R^{-2} int_0^R t^9 Z(t) dt at one R; also for the mixture | gap 1/(4R) | none | O | me, Referee E: read, no failing step |
| 8 | Run 2456, (1713) (line 29787) | T^8 Z(T) or T^8 Y_2(T) at **one** late T | gap in that sector, with a lower bound | exp(-C (x log(e+x))^{2/3}) with x = log T, less than any power | O | nobody |
| 9 | Run 2456, (1803) and (1804) (lines 31267, 31274) | the same at one late T; or ratios of plaquette correlations along a sequence of distances | gap in that sector; from the ratios in almost every sector | L^{-2} for Z, L^{-4} for Y_2, with L = 1 + log(1 + log T) | O | Referee E re-derived (1796) to (1802); the rest nobody |
| 10 | Run 2456, (2405) and (2411) (lines 42870, 42934) | t^8 Z(t) or t^8 Y_2(t), at most c_2, at **one** t, in one sector; c_2 is common to all sectors of the construction | gap c_1/t in that sector | none | O | **Referees E, I, J: HOLDS, given its inputs** (below) |
| 11 | Run 2456, (2412) (line 42944) | liminf k^8 r_k = 0 for ratios r_k of ordinary plaquette correlations, averaged over the sectors | a positive gap in almost every sector. Finer: a gap below c_1/(sqrt(10)(k+1)) has probability at most C k^8 r_k | none | O | Referees E, I, J: HOLDS, given the same inputs and the lattice limits |

**(b) The pressure at a low temperature** (f as in 3.6; t^3 f(t) is t^4 times the pressure)

| # | Where | What has to be small | Conclusion | Loss | | Checked by |
|---|---|---|---|---|---|---|
| 12 | Theorem TP in 3.6 | t^3 f(t) at **one** t | gap in more than half of the sectors, no lower bound | a power | N | me, Referee D, who also followed the proof of (C) |
| 13 | Run 2453, Theorem 1022 (line 33743) | t^3 f(t) at one t, with a condition at a second time | a sector with gap at least c'/t | (log t)^3 | N | no check found |
| 14 | Run 2453, Theorem 1045 (line 34502) | t^3 f(t) on a set of scales of positive upper logarithmic density | gap in almost every sector | none, but no scale is named | N | no check found |
| 15 | Run 2453, Theorem 1662 and Corollary 1663 (lines 53174, 53195) | t^3 f(t) at one t, with a bound on the pressure at shorter times | gap at least d/t in at least half of the sectors | the condition on the past | N | Carbon, row 2480: HOLD |
| 16 | Run 2453, Theorem 1731 (line 55128) | the same, with a weaker condition on the past | gap of order 1/t in **every** sector | the condition on the past | N | Carbon, row 2480: HOLD, conditional on sections 859-908, H1 to H4 there, and Theorems 943, 961, 1375 |
| 17 | Run 2456, (1718) (line 29851) | T^3 p_F(T) at **one** late T (p_F is f) | common gap, with a lower bound | T^{-16} and a factor smaller than any power | O | nobody |
| 18 | Run 2456, (1730) with (1743) (lines 30051, 30232) | the same | common gap, at least (1/4)(2t)^{-1-12/m} with t = 2 + T/rho | (log T)^{-4} | O | nobody |
| 19 | Run 2456, (1744) and (1822) (lines 30259, 31518) | T^3 p_F(T) in the mean over log T, in one of two senses | common gap | none, but no scale is named | O | nobody |
| 20 | Run 2456, (2410) (line 42925) | t^3 f(t) at **one** t | gap of order 1/t in every sector | none | O | **Referees E, I, J: HOLDS, given its inputs** (below) |

**(c) Other forms**

| # | Where | What has to be small | Conclusion | Loss | | Checked by |
|---|---|---|---|---|---|---|
| 21 | Run 2456, (2460) and (2462) (lines 43843, 43907) | the distance of a moment A of the trace of the stress tensor from its ultraviolet value 31 dim G/(12960 pi^5) | gap if and only if A reaches this value; the strength of the spin-two part at scale R is comparable to 1/(1 + (gap x R)^2) | none | O | nobody |
| 22 | Run 2456, (2736) (line 48923; first form (2707), line 48495) | 62 q (1 - A/A_UV) <= 2^{-900}, q = dim G | gap in that phase. **The only explicit threshold** among the continuum criteria | none | O | nobody (its arithmetic: Lean; I recomputed only the last step) |
| 23 | Run 2456, (2820) and (2821) (lines 50139, 50147); (2846) (line 50498) for states at rest without electric flux | in **one** continuum box of side R, with levels eps_i and weights w_i proportional to e^{-R eps_i/2}: the sum of w_i over i > m, below exp(-C (1 + log m)^{4/3}) for one m | common gap of order (1 + log m)^{1/3}/R | none | O | nobody |

(Row 23 is the continuum relative of the lattice theorem in 4.3.)

*What has been checked of rows 10, 11 and 20.* I re-derived (2405) to (2411) from (2397), (2400), (1698), (1796), (1881), (2212) and from (814), (837), (841), (842), (859), (1703), (2366), and found no failing step. Then a fresh referee (Report E) went through the whole chain (2366) to (2412). It re-derived the dichotomy (2376), the slope bound (2397),
the interval bound (2400), the cutoff (2405) and the three conclusions. It tested the operator identities behind them on a free massive scalar and a free massive Dirac field, to between seven and fifteen digits, with the opposite sign as a control, and the scale-free limits on a massless scalar, a Weyl fermion and a photon. It found no failing step. Its verdict is
conditional on six hypotheses: (H1) Wightman axioms with one vacuum per phase and a local conserved symmetric stress tensor; (H2) the averaged null energy operators exist, commute, are positive and obey a commutator rule; (H3) near-canonical bounds of the stress tensor between energy cuts; (H4) a trace slightly better than canonical at short distance; (H5) one constant in (H3) for all
phases, and the gap test (1698); (H6), for row 20 only, facts about SU(2) on finite tori, partly from unrefereed statements of Sussman and Alpöge. It verified none of these for Yang-Mills. It read the proof of the sign of null energy (lines 21,965-22,900) once and saw no gap; it calls that proof, the contact term (2157) and the strict power (1576) the places where a second reader should start.

*The inputs (Report H; statements read, nothing compiled).* For the October construction (H1), (H3), (H4) and (H5) follow from facts that are proved in Lean, some of them after a short argument that is in the report. Two of these facts, the short-distance limit of the shear pair and the difference bounds behind the heat-kernel expansion (1256), are proved in the release but are not part of its main
exported statement `YangMills.constructed`. The structure `Broad` contains all of them, and it is proved in the lemma `fromFunded` (YM/R2I/Campaign/Accepted.lean, lines 130 to 167). So run 2456 should cite that. For November, (H1) and (H4) are in the public statement, and (H3) and the common constant in (H5) are not. But the same structure with the same proof is in that release too (I compared the two texts),
so the same citation should do there. The step from these facts to (1256) is a long hand argument; Report H found no gap in it but did not re-prove all of it. (H2) has no counterpart in Lean.

*The null-energy part (Reports I and J).* Report I recomputed all 107 displays from (1241) to (1347): the positivity of null energy, (1249), and the calculus of the operators on one null plane. It found no failing step. One printed statement is false, the second one in (1259), by a factor Q^2; the run says so itself at (1295), and nothing uses it. One input should be named where it is used: (1256) and (1257) need the price of a product minus one field, for arbitrarily many copies and at a positive cell height
(`cost_funding`, YM/OPE/Log/Fees.lean, lines 53 to 71). Report H has it in its list, and the text is the same in both releases. The short-distance input is essential, as it must be: T + c Box T has the same charges and obeys locality, conservation and polynomial energy bounds, but its averaged null energy is negative along some rays in some states; for it the proof stops at (1254) and (909).
Report J re-derived three later steps: the commutator rule (1490), the strict power (1576) and the contact term (2157). They hold, with the factor 2 and the coefficient -4 as printed; for the criterion only the sign and the size (at least 2) of the second one matter. Two displays need a correction. (1551) has to be stated with the power that its proof gives, because (1576) uses it. In (2166) the first term of d_1' has to be -m/h_l.
Both referees took the earlier sections of the run as inputs, mainly (813), (909) to (921), (936) to (943), (1111) and (1158) to (1160). Report I calls (1256) and (1271) to (1286) the steps that deserve another reading.

One more check, of the numbers: the logarithmic deficits 31/36, 11/36, 1/6 of the three densities in (2424) are half of a/c = 31/18, 11/18, 1/3, the known values for a free vector, a Dirac fermion and a scalar.

*Where the losses come from.* I know only one way to a criterion without loss for the two-point function at ONE distance, or for the pressure at ONE temperature: (2397) to (2412), which use the positivity of null energy. (Rows 1, 4, 6 and 7 have no loss either, but they ask for more than one number of this kind.) Without null energy the unreviewed (1803) loses an iterated logarithm and (1730) loses (log T)^4. The loss of a power in
Corollary 2 and in Theorem TP is a loss of my proofs. *Why some loss is natural without such an input (ARGUED).* Between the ultraviolet scale and t the strength of the stress tensor, t^8 S(t), could in principle rise to a large number M^2 before it falls. Divide p_j by M. Then the rotation identity reads [B, p] = p/M: the rescaled field
almost commutes with its own charges, as in a large-N theory, where the stress tensor divided by N becomes a generalized free field. No local argument excludes such a regime, because it exists. What excludes it in an asymptotically free theory with few fields is a monotonicity theorem: the number of degrees of freedom cannot grow towards the infrared.

*Why (2400) is plausible (ARGUED).* Hartman and Mathys write the change of the anomaly a along a flow as an expectation value of the averaged null energy in states created by the trace (arXiv:2309.14409), and the change of c as a matrix element between such a state and a spin-two state (arXiv:2405.10137; I read the abstracts). The null energy is
positive, so the Cauchy-Schwarz inequality gives |dc| <= C (c da)^{1/2} per unit of the logarithm of the scale. As a changes by a bounded amount in total, sqrt(c) grows at most like the square root of the logarithm of the scale. Where the flow is slow the collider bound c <= 3a holds and stops even this growth. Hartman, Mathys and Stergiou (arXiv:2611.23370, November 2026; abstract read) announce a function that is monotone along the whole flow, from the same positivity. The run turns the idea into
statements at finite scales, without assuming fixed points at the two ends.

*Which one to use.* For the October construction the crux takes its simplest form so far: **one number at one physical scale, in the vacuum (row 10) or in the thermal state (row 20, SU(2)), below a fixed constant.** FINISH.md works with the weaker (8.2) of row 2576, and I found no file outside run 2456 that cites (2405) to (2412). After Reports E and H the deduction and its short-distance inputs are no longer the main doubt. What remains is that the calculus of null energy, (H2), is hand work without a machine check, that it leans on earlier hand sections which nobody has re-proved, and for row 20 also (H6). If one prefers to avoid null energy, row 9 loses only an iterated logarithm, and its chain, (1685) to (1703) and (1796) to (1803), is much shorter. None of this touches the real difficulty: every row fails for a photon and for a Banks-Zaks theory at every scale (that is the same theorem read backwards), and no row says why pure SU(2) is different.

## 4. Proposition W: how far one-box criteria can go

### 4.1 Statement

The criteria (E0) to (E4) of opus56-free-b.md use only these facts about F(L_1,...,L_4): F is symmetric in the four sides; for
each choice of the time axis e^F is, up to a bulk factor exp(-const V), the trace of the T-th power of a positive operator with integer
multiplicities and simple top eigenvalue; and the log of the top eigenvalue grows at most linearly in each side. (For (E0), (E1), (E3), (E4) the
third referee of that file checked this. For (E2) I read the proof, critic141.md section 2; it uses the same facts.) Call such an F a *torus
datum*. If a gapless torus datum has a small one-box value at every scale, then no criterion of this kind can have a threshold above that value.
Row 705 (gap-seed-shape.md, section 4) introduced this idea and used two data: two degenerate vacua, and a compact Gaussian field. The closest
earlier datum is in free-b, section 7: free twisted gluons on sheared period lattices, a scale-invariant example with excited sum 0.04 to 0.06 at
aspect 1, for another family of periods.

**Proposition W (PROVED).** The free massless Weyl fermion, antiperiodic in all four directions, with the bulk removed,

  F*(L) = (V/pi^2) int_0^infty s^{-3} [1 - prod_i theta_4(exp(-L_i^2/s))] ds,  theta_4(q) = sum_n (-1)^n q^{n^2},  V = prod L_i,

is a torus datum. It is scale invariant, its gap on a cube of side D is pi sqrt(3)/D, and F* = (2/3) log 2 on every cube L_i = D.

*Proof.* Symmetry and scale invariance are visible. For L_4 = T split the sum over n in Z^4 behind the bracket into n_4 = 0 and
n_4 != 0. The terms with n_4 = 0 give -T E_0 with E_0 independent of T. For n_4 != 0 use Poisson summation in the other three:
sum_n (-1)^n e^{-n^2 L^2/s} = (sqrt(pi s)/L) sum_{j in Z} e^{-pi^2 (j+1/2)^2 s/L^2}. With w_k = 2 pi |((k_i + 1/2)/L_i)|, k in Z^3, the
terms with n_4 != 0 become

  -(T/pi^2) pi^{3/2} sum_{n != 0} (-1)^n sum_k int_0^infty s^{-3/2} e^{-n^2 T^2/s - w_k^2 s/4} ds
  = -2 sum_k sum_{n >= 1} ((-1)^n/n) e^{-n T w_k} = 2 sum_k log(1 + e^{-T w_k}),

by int_0^infty s^{-3/2} e^{-a^2/s - b^2 s} ds = (sqrt(pi)/a) e^{-2ab}. So e^{F*} = e^{-T E_0} prod_k (1 + e^{-T w_k})^2, which is the
trace of e^{-TH} on a fermionic Fock space with two species: positive, with integer multiplicities and a simple ground state. The
smallest w_k on a cube is 2 pi sqrt(3)/(2D). The ground state energy E_0 is a scale-invariant function of the three sides that is bounded by a constant times
the volume of the slice over the fourth power of its shortest side, so the growth condition holds as well.

The value on the cube. With t = D^2/s, F* = pi^{-2} int_0^infty t [1 - theta_4(e^{-t})^4] dt. By Jacobi's four-square theorem
theta_4(q)^4 = 1 + sum_{n>=1} (-1)^n r_4(n) q^n, where r_4(n)/8 is the multiplicative function that is 3 at 2^k (k >= 1) and the sum
of divisors at odd prime powers. For Re z > 2 this gives
int_0^infty t^{z-1} [1 - theta_4^4] dt = 8 Gamma(z)(1 - 2^{1-z})(1 - 2^{2-z}) zeta(z) zeta(z-1). The left side is analytic for
Re z > 0, so the formula holds at z = 2 as a limit: 8 * (1/2) * log 2 * pi^2/6 = (2 pi^2/3) log 2. QED

**Proposition W2 (PROVED; found by Referee F).** F*/16 is a torus datum as well. It is scale invariant and has the same gap pi sqrt(3)/D on a cube of side D.

*Proof.* The energies w_k depend only on the numbers |k_i + 1/2|, and these are never 0. So the modes come in groups of sixteen: eight choices of signs and two species. Hence
e^{F*/16} = e^{-T E_0/16} prod_{k in N_0^3} (1 + e^{-T w_k}), the trace over a Fock space with one fermionic mode for each k in N_0^3. It is symmetric in the four sides because F* is. QED

There is an exact version on lattice sides: Z(L) = prod_{0 <= j_i < L_i} sum_i (2 - 2 cos(pi (j_i + 1/2)/L_i)). For each choice of the time axis it equals prod_k (e^{T E_k} + e^{-T E_k}), because prod_{0 <= j < T} (2 cosh E - 2 cos(pi (j+1/2)/T)) = 2 cosh(TE).
(I checked both forms numerically, work/scripts/ceilings_one_sixteenth.py.)

### 4.2 Values, and what follows

For a scale-invariant datum the left sides of the criteria are the same at every scale. (work/scripts/weyl_datum.py and ceilings_one_sixteenth.py; Referees B and F computed the same numbers with their own programs.)

| Criterion | Threshold on file | F*/16 (PROVED) | Weyl fermion F* | Two vacua (F = log 2; row 705) |
|---|---|---|---|---|
| (E0) 16F(D^4) - F((2D)^4) | 0.01 | **0.433** | 6.931 | 10.397 |
| (E1) 2F(D,(2D)^3) - F((2D)^4) | 0.01 | **0.166** | 2.657 | 0.693 |
| (E2) excited sum S(M;(2M)^3) | 0.02; in 4.4: 0.024, and 0.0275 for even M | **0.0890** | 2.911 | 1 |
| (E3) 2F(T,(2T)^3) - F((2T)^4) | 1/18 for T >= 3; 0.064 for T >= 7 (4.4) | **0.166** | 2.657 | 0.693 |
| (E4) (3/2)F(2u,(3u)^3) - F((3u)^4) | 1/120; 1/84 in 4.4 | **0.0399** | 0.639 | 0.347 |
| excited sum S(2d;(3d)^3) | 0.0086 in 4.4 | **0.0300** | 0.604 | 1 |
| excited sum on the symmetric box, S(b;b^3) | none | **0.0044** | 0.0732 | 1 |

For the excited sum S(a;(ra)^3) the datum F*/16 gives 0.0044, 0.0113, 0.0183, 0.0300, 0.0890, 0.195, 0.371 at r = 1, 1.2, 4/3, 1.5, 2, 2.5, 3. It stays below the two-vacua value 1 up to r = 3.87. (Row 705 has 0.32, 0.58, 1.15 at r = 1, 1.2, 1.5 from the compact Gaussian, GUIDE. My first version used F* only.
The better datum is the referee's.)

*Consequence (PROVED).* A theorem of the form "one-box value at most c implies a gap that does not shrink with the size of the box", with a proof that uses only the facts listed in 4.1, cannot have c at or above the (unrounded) value in bold: F*/16 has these facts and this one-box value at every scale, and its gap on a cube of side D is pi sqrt(3)/D.

*So one-box criteria with a single light level are nearly finished.* The thresholds in 4.4 are within a factor of 2.6 to 4 of the ceilings (6 for the box d, 4d). In a dilute gas of strings and glueballs with remembered masses (GUIDE, work/scripts/guide_sizes.py) the largest side that is needed for SU(2) is now about 3.4 in units of 1/sqrt(sigma), for S(2d;(3d)^3).
With the best possible threshold it would be about 3.1. Other shapes give nearly the same (guide_sizes_shapes.py): 3.3 for side/time = 4/3, where 4.4 has the threshold 0.0045, and 3.9 for side/time = 2. For Phi(D) <= 1/100 the largest side 2D is about 6.4, and 5.0 at best. The deconfinement length is about 1.4 in these units. So better criteria of this kind can save about ten percent in the size. They cannot make the box weakly coupled.

### 4.3 Weaker lattice inputs, and a complete proof for one of them

Phi(D) <= 1/100 says that one state, the vacuum, carries nearly the whole partition function of a box. A gap in every vacuum sector needs less: several states may be light, as long as their number stays bounded. The record has several inputs of this kind. I found
them only after 4.1 and 4.2 were written. "Run 2453" and "run 2456" are the files named in 3.7.

| Where | What has to hold at one physical size, for arbitrarily small spacing | Constant | Checked by |
|---|---|---|---|
| the brief; S1a, S1b, S12 of cmtev-skeleton-r1.md | Phi(D) <= 1/100 | explicit | S12: Lean kernel |
| run 2456, (2036) and (2044) (lines 35857, 35984) | 2 log Z(n;(2n)^3) - log Z(2n;(2n)^3) <= 0.064, n >= 12 | explicit | me and Referee L: complete proof in 4.4, now for n >= 7 |
| S1c, row 2281 | on the cube of side n the trace over the states without electric flux, at time n/512, exceeds 1 by at most 1/2; n >= 2^70 | explicit | row 2297 |
| run 2453, Theorems 142 and 144 (lines 7099, 7144) | on all boxes n x [n, A_r n]^3 the part of the partition function beyond r levels is small | exists for each r | Theorem 142: read by Carbon in row 2475. Theorem 144: no check found |
| run 2453, Theorem 479 (line 16633) with Theorem 142 | on **one** cube of side N at most B levels are active at one time x <= (1-eta)N, and at time N the part beyond r levels is small | exists for each r, B, eta | Referee F re-derived both, no error |
| run 2453, Theorem 499 (line 17243); row 2466, (61) | the number of active levels M = Tr T^u/\|\|T\|\|^u on the cube of side pu satisfies C M^2 <= p; in row 2466, C M < p | C absolute, not computed | row 2475 (the second form) |
| run 2453, Theorem 1204 (line 39816) | a defect made of three partition functions is at most eps on **all** cubes above one size, however many levels are active | eps absolute, not computed | row 2468: holds after correction |
| row 2466, (22) and (63) | on **one** cube, d R (1+log R)^L < c, where d is a defect made of three partition functions and R counts the active levels | c, L absolute, not computed | nobody |
| followup/polynomial.md, (C1) | on **one** cube, D <= (2H)^{-A}, with D and H of the same kind | A absolute, not computed, perhaps very large | nobody |
| followup/joint9.md in _astra-thread | the neutral trace on the cube of side n at a time u <= eta n exceeds 1 by at most 1/4 | explicit for even n: eta = 1/640 (followup/scalar140p.md) | nobody. I read the statements only |
| run 2456, (2064) to (2074) (lines 36445 to 36580) | on **one** box n x (2n)^3 the part of the partition function beyond m levels is small | exists for each m | me: Theorem FL below |
| run 2456, (2112) to (2115) (lines 37154 to 37228) | the same, for the states without electric flux only | exists for each k | me: Corollary N below |

FINISH.md does not mention the rows of run 2456, and the list of inputs in cmtev-skeleton-r1.md (lines 88 to 95) does not contain them. They are convenient: one box of a moderate shape, any fixed number of light levels, and no
knowledge of the top eigenvalue. So I re-derived them. (Theorem 479 of run 2453 is close: the test of Theorem FL below implies its two hypotheses, with N = 2n, x = n, B = 2m, r = m. So part (ii) for cubes, and Corollary C with the test of Theorem FL, also follow from run 2453 alone. New in run 2456 are part (i), boxes of bounded shape, and another proof.) The ideas below are the record's: the exchange of a space direction with the time direction, elementary symmetric functions of the weights, extrapolation of signed exponential sums, compactness, constancy of the rank, and the
map Theta in Corollary N. I shortened the end of the proof (the explicit form of the limit is not needed) and the continuum step.

*Setting.* A *torus array* is a function Z(L_0,...,L_3) > 0 of integer sides >= 3, symmetric in the four sides, with inf log Z/V > -infty (V is the product of the sides), such that for each choice of the time axis

  Z(t;B) = sum_j lam_j(B)^t for all t,  lam_1(B) >= lam_2(B) >= ... >= 0,

where B denotes the other three sides and the lam_j(B) do not depend on t. The Wilson partition function is a torus array for every compact gauge group and every beta >= 0; the lam_j(B) are the eigenvalues of the transfer operator on the slice B. Put
f = inf log Z/V and p(T) = lim_{R -> infty} R^{-3} log Z(T;R^3) - T f. (Up to the factor T this is the pressure at temperature 1/T.) For a summable list y of numbers >= 0 let e_r(y) be the sum of all products y_{i_1}...y_{i_r} with i_1 < ... < i_r. For B = (2n)^3 let

  w_i = lam_i(B)^n / Z(n;B),  so that sum_i w_i = 1.

(m+1)! e_{m+1}(w) is the probability that m+1 independent draws from the distribution w are all different (this reading is also in run 2453, after (430)). By Newton's identities it is a polynomial in the numbers Z(jn;B)/Z(n;B)^j, j <= m+1.

**Theorem FL (finitely many levels; PROVED).** For each m >= 1 there are N_m and eta_m > 0, depending only on m, such that e_{m+1}(w) <= eta_m for one n >= N_m implies, with a = 2n:

- (i) 0 <= T^3 p(T) <= C e^{-cT/a} for all integers T >= a;
- (ii) sum_{j>m} (lam_j(B)/lam_1(B))^{L/2} <= C' e^{-cL/a} for every box B with shortest side L >= C'a and longest side at most R_0 L.

C and c > 0 depend only on m, and C' on m and R_0. So on every large box of bounded shape (longest side at most R_0 times the shortest) at most m levels lie below an energy of order 1/n.

*Proof.* Put r = m+1, D = (m+1)^r, M = r + D. C_m denotes constants that depend only on m and may change from place to place.

(0) *Monotonicity.* (sum_j lam_j^t)^{1/t} does not increase with t. So log Z/V does not increase when a side grows. The same holds for c(B) = log lam_1(B)/|B|, which is the limit of log Z(t;B)/(t|B|) for t -> infty. Both have the infimum f, and c of a cube tends to f when its side grows to
infinity. By Hölder's inequality log Z is convex in each side.

(1) *Symmetric functions.* Let x_1 >= x_2 >= ... >= 0 be summable and e_r(x) <= d. Then sum_{j>m} x_j <= (r! d)^{1/r}, and e_r((x_j^u)_j) <= e_r(x)^u for u >= 1. For the first claim: for l <= m, (l+1) e_{l+1}(x) = sum_{|S|=l} x_S sum_{j not in S} x_j >= e_l(x) sum_{j>m} x_j,
where x_S is the product over S; multiply these inequalities for l = 0,...,m. The second claim is sum a_S^u <= (sum a_S)^u for a_S >= 0. If moreover x_1 <= 1 and d <= 1, then sum_j x_j <= A_m := m + (r!)^{1/r}.

(2) *Signed sums of exponentials.* Let G(h) be a sum of at most D terms b z^h with b real and 0 <= z <= 1. If |G(h)| <= u for h = r, r+1, ..., r+D-1, then |G(h)| <= C_m (1+h)^D u for all real h >= M. Indeed, drop the terms with z = 0 and combine equal z. Let q be the polynomial of degree < D that equals
z^{h-r} at the remaining values of z. In Newton's form its j-th coefficient is the j-th derivative of z^{h-r} at some point of (0,1], divided by j!; as h - r >= D > j, it is at most (1+h)^j. A product of j factors z - z_i has coefficients with absolute sum at most 2^j. So the coefficients q_l of q satisfy
sum_l |q_l| <= C_m (1+h)^D, and G(h) = sum_l q_l G(r+l).

(3) *Normalised lists.* For an integer a >= 3 put c_a = c(a,a,a). For v in [1,infty)^3 with av integral let y_i(v) = lam_i(av)^a exp(-c_a a^4 v_1v_2v_3). Then 0 <= y_i(v) <= 1, because c(av) <= c_a, and y_1(1,1,1) = 1. Let delta_a be the maximum of e_r(y(v)) over v in {1,...,M}^3.

(4) *Turning.* Fix v_2, v_3. For integers i >= 1 and real h >= 1 with ah integral put F(i,h) = exp(-c_a a^4 i h v_2 v_3) Z(ai, ah, av_2, av_3). Take first the first and then the second side as the time:

  F(i,h) = sum_j y_j(h,v_2,v_3)^i = sum_j y_j(i,v_2,v_3)^h.

*Claim:* if e_r(y(l,v_2,v_3)) <= d <= 1 for l = 1,...,M, then e_r(y(h,v_2,v_3)) <= C_m (1+h)^D d for all h >= M with ah integral. *Proof:* By Newton's identities e_r(y(h,v_2,v_3)) = E(F(1,h),...,F(r,h)), where in each monomial of the polynomial E the indices add up to r. Let P_i(h) = sum_{j<=m} y_j(i,v_2,v_3)^h.
For h >= r and i <= r, 0 <= F(i,h) - P_i(h) = sum_{j>m} y_j(i,v_2,v_3)^h <= (sum_{j>m} y_j(i,v_2,v_3))^r <= r! d by (1). All these numbers lie in [0,A_m]. So for h >= r the function G(h) = E(P_1(h),...,P_r(h)) differs from e_r(y(h,v_2,v_3)) by at most C_m d. Expand it: G is a signed sum of terms
z^h with z in [0,1]. Their number is at most the number of ways to write r as an ordered sum of parts and to give each part one of m labels, that is m(m+1)^{r-1} <= D. For h = r,...,r+D-1 the hypothesis gives |G(h)| <= (1+C_m) d. Now use (2).

(5) *Normalising again costs little.* Let gamma = 1/(2D). There is d_m > 0 such that delta_a <= d and 0 < d <= d_m imply y_1(v) >= exp(-C_m d^gamma) on {1,...,M}^3. *Proof:* Let H be the smallest integer >= d^{-gamma}; for small d it is at least M. Suppose y_1(1,v_2,v_3) >= exp(-K d^gamma) for two grid values
v_2, v_3. Then F(1,H) >= y_1(1,v_2,v_3)^H >= e^{-2K}. By (4), e_r(y(H,v_2,v_3)) <= C_m d^{1/2}. So by (1), for small d the terms j > m contribute at most e^{-2K}/2 to F(1,H) = sum_j y_j(H,v_2,v_3), and therefore y_1(H,v_2,v_3) >= e^{-2K}/(2m). For s = 1,...,M,

  (e^{-2K}/(2m))^s <= F(s,H) = sum_j y_j(s,v_2,v_3)^H <= A_m y_1(s,v_2,v_3)^{H-1},

so y_1(s,v_2,v_3) >= exp(-K' d^gamma) with K' depending only on m and K. Start with y_1(1,1,1) = 1 and do this in the three directions one after the other. For v = (2,2,2) the result reads 0 <= c_a - c_{2a} <= C_m d^gamma/a^4.

(6) *Doubling.* There are eps_m > 0 and K_m >= 1 such that delta_a <= eps_m implies delta_{2a} <= K_m delta_a^2. *Proof:* Let d = delta_a, or any small d > 0 if delta_a = 0. Use (4) in the three directions one after the other to go from the grid {1,...,M}^3 to {1,...,2M}^3; this gives e_r(y(v)) <= C_m d on the larger
grid. The list that belongs to 2a is y'_i(v) = y_i(2v)^2 exp(16 a^4 (c_a - c_{2a}) v_1v_2v_3), and by (5) the exponential is at most C_m. So e_r(y'(v)) <= C_m e_r(y(2v)^2) <= C_m e_r(y(2v))^2 <= K_m d^2.

(7) *delta_a <= eps_m implies (i) and (ii).* Let also eps_m <= d_m and K_m eps_m <= 1/2, and a_j = 2^j a. Then delta_{a_j} <= min(eps_m, 2^{-2^j}). By (0), and by (5) at the scales a_k with d = min(eps_m, 2^{-2^k}), c_{a_j} - f = sum_{k>=j} (c_{a_k} - c_{a_{k+1}}) <= C_m a_j^{-4} 2^{-gamma 2^j}. For a_j <= T < 2a_j this gives 0 <= T^4 (c(T,T,T) - f) <= C e^{-cT/a}. By (0) the density log Z/V of the
box T x R^3 is at most that of T x R x T x T when R >= T, and the latter tends to c(T,T,T) for R -> infty. So p(T)/T <= c(T,T,T) - f, and (i) follows. For (ii) choose j with Ma_j <= L < 2Ma_j. The ratios B_i/a_j lie in [M, 2MR_0]. By (4), used in the three directions, e_r(y(B/a_j)) <= C' delta_{a_j} as soon as j is
large enough, that is for L >= C'a. Also y_1(B/a_j) = exp(-a_j |B| (c_{a_j} - c(B))) >= exp(-(2MR_0)^3 a_j^4 (c_{a_j} - f)) >= 1/C'. So by (1) the sum of (lam_i(B)/lam_1(B))^{a_j} over i > m is at most C' delta_{a_j}^{1/r} <= C' e^{-cL/a}. As a_j <= L/2, this is (ii).

(8) *One box.* It remains to show that for suitable N_m and eta_m, e_r(w) <= eta_m with n >= N_m implies delta_{2n} <= eps_m. If this is false, there are torus arrays (perhaps a different one for each n) and n -> infty along a sequence with e_r(w) -> 0 and delta_{2n} > eps_m. Let b = 2n.

- *The fold is bounded.* By (1), sum_{i>m} w_i -> 0. So sum_i w_i^2 >= 1/m - o(1), and the fold phi := -log sum_i w_i^2 = 2 log Z(n;(2n)^3) - log Z(2n;(2n)^3) is at most some constant A.
- *Scaling.* For L in (1/b)Z^4 with bL_i >= 3 put F_b(L) = log Z(bL) - V log Z(b,b,b,b), V = L_0L_1L_2L_3. By (0), F_b/V does not increase in any side, and F_b is convex in each side. F_b(1,1,1,1) = 0 and F_b(1/2,1,1,1) = phi/2. So F_b <= 0 if all sides are >= 1, and F_b <= AV if one side is in [1/2,1) and the
  others are >= 1. By convexity, F_b(s,.) >= F_b(1,.) + 2(s-1)(F_b(1,.) - F_b(1/2,.)) for s >= 1. Used for the four sides in turn, this bounds F_b from below on [1,R]^4, uniformly in b. By convexity every slope in one side on [1,R] lies between the slope 2(F_b(1,.) - F_b(1/2,.)) of the secant over [1/2,1] and the slope F_b(R+1,.) - F_b(R,.) of the secant over [R,R+1]. So the slopes are bounded, uniformly in b. So along a subsequence F_b converges
  locally uniformly on [1,infty)^4. Let Z_* be the exponential of the limit. It is positive, continuous and symmetric.
- *The limit is again a trace.* Let B in [1,infty)^3, and let grid points B_b in [1,infty)^3 tend to B. Put x_{b,j} = lam_j(bB_b)^b exp(-|B_b| log Z(b,b,b,b)). Then exp F_b(t;B_b) = sum_j x_{b,j}^t. The bound at t = 1/2 gives sum_j x_{b,j}^{1/2} <= C, so x_{b,j} <= (C/j)^2. After passing to a further subsequence x_{b,j} -> x_j for every j, and
  sum_j x_{b,j}^t -> sum_j x_j^t for every t > 1/2, also if t varies along grid points that tend to t. For t >= 1 the limit is Z_*(t;B). This determines the x_j; call them x_j(B). (So the further subsequence was not needed.) Hence Z_*(t;B) = sum_j x_j(B)^t for t >= 1, and the right side is analytic in t > 1/2. By symmetry Z_* continues
  analytically to s > 1/2 in each single side s, when the other three sides are fixed and >= 1.
- *The rank is constant.* Let k(B) <= infty be the number of j with x_j(B) > 0. Move one side s >= 1 of B and keep the others fixed. Suppose k < q at s = s_0 and k >= q at s = s_1, for some integer q. For t >= 1 let A(t,s) = e_q((x_j^t)_j), with the list x_j at s. By Newton's identities it is a polynomial in the numbers Z_*(lt;B), l <= q, so
  it is analytic in s > 1/2. It vanishes at s_0 and not at s_1. Let nu(t) >= 1 be the order of its zero at s_0. As A >= 0 for s >= 1, nu(t) is the limit of log A(t,s)/log(s-s_0) for s decreasing to s_0. For fixed s, log A(t,s) is convex in t by Hölder's inequality, and log(s-s_0) < 0. So nu is concave on (1,infty). It is finite, hence
  continuous, and it takes integer values, hence it is constant. But A(2t,s) <= A(t,s)^2 by (1), so nu(2t) >= 2 nu(t). This is a contradiction. So k(B) is the same for all B in [1,infty)^3.
- *End.* We have x_{b,j}(1,1,1) = w_j^2/sum_i w_i^2, which tends to 0 for j > m. So k(1,1,1) <= m, and k(B) <= m for all B in [1,infty)^3. For a = b the lists of (3) are y_i(v) = x_{b,i}(v) x_{b,1}(1,1,1)^{-v_1v_2v_3}, with x_{b,i}(v) formed with B_b = v; and x_{b,1}(1,1,1) tends to x_1(1,1,1) > 0. So for each of the finitely many v in
  {1,...,M}^3, e_r(y(v)) tends to x_1(1,1,1)^{-r v_1v_2v_3} e_r((x_j(v))_j) = 0. Hence delta_{2n} -> 0. This is a contradiction. QED

**Corollary N (only states without electric flux count; PROVED).** Let H be a finite abelian group of measure-preserving maps of the link configurations of a slice that commute with the transfer operator. For SU(2) take the group of eight elements generated by the center cuts: multiply all links that cross a plane orthogonal to axis i by -1.
Let v_1 >= v_2 >= ... be the numbers lam^n for the H-invariant eigenfunctions of the transfer operator on the box (2n)^3, divided by their sum. (For SU(2) this sum is the mean of the partition functions over the eight temporal twists.) For each k >= 1 there are N' and eta' > 0, depending only on k and |H|, such that e_{k+1}(v) <= eta' for one
n >= N' implies the conclusions of Theorem FL with m = k|H|. For k = 1 the hypothesis says that the vacuum dominates among the states without electric flux.
(For k = 1 there are explicit constants on file, but they need the neutral trace with a long side as the time too: opus56-free-b.md, section 10, 2 max_j log N_j(D,(2D)^3) - log N(2D) <= 1/300 for one D >= 3. Corollary N needs only the short side.)

*Proof.* The transfer operator T has a strictly positive kernel. So its top eigenfunction Om is positive and simple, and it is invariant under H. The operator P g = Om^{-1} T(Om g)/lam_1 is a Markov operator, self-adjoint for the probability measure dmu = Om^2 dU, with 0 <= P <= 1; it commutes with H, and its eigenvalues are lam_j/lam_1. For a
character chi of H let 1 >= w_{chi,1} >= w_{chi,2} >= ... be the eigenvalues of P on the functions that transform with chi, followed by zeros if there are only finitely many. chi = 0 denotes the trivial character; w_{0,1} = 1.

*Claim:* sum_{j<=q} (1 - w_{0,j}) <= 2 sum_{j<=q} (1 - w_{chi,j}) for every q >= 1. Suppose first that w_{chi,q} > 0. Let g_1,...,g_q be orthonormal eigenfunctions for w_{chi,1},...,w_{chi,q}, and let u(x) = (g_1(x),...,g_q(x)) in C^q. Then E u u* = 1. Put Theta(u) = u ⊗ conj(u)/|u|, Theta(0) = 0. This map keeps the length, and
|Theta(u) - Theta(u')|^2 <= 2|u-u'|^2: for unit vectors the left side is 2 - 2|<u,u'>|^2 <= 4(1 - Re<u,u'>) = 2|u-u'|^2, and for vectors of lengths rho, rho' both sides split into a radial part (rho-rho')^2 (twice that on the right) and rho rho' times the value for the directions. The q^2 components Theta_al(u(x)) are H-invariant functions of x. For coefficients
A = (A_{ij}), Cauchy-Schwarz in the second factor, which has length 1, gives E|sum A_{ij} Theta_{ij}(u)|^2 <= sum_j E|sum_i A_{ij} u_i|^2 = sum |A_{ij}|^2. So R = sum_al |Theta_al><Theta_al| satisfies 0 <= R <= 1, its trace is E|u|^2 = q, and its range consists of invariant functions. Therefore Tr PR <= sum_{j<=q} w_{0,j}. With two
successive points X, Y of the stationary Markov chain,

  sum_{j<=q} (1 - w_{0,j}) <= Tr (1-P)R = (1/2) E|Theta(u(X)) - Theta(u(Y))|^2 <= E|u(X) - u(Y)|^2 = 2 sum_{j<=q} (1 - w_{chi,j}).

If only q' < q of the w_{chi,j} are positive, use this for q'; each further term is at most 1 on the left and equal to 2 on the right.

*Conclusion.* The claim gives 1 - w_{0,q} <= 2q (1 - w_{chi,q}). Suppose the corollary is false. Then there are n -> infty with e_{k+1}(v) -> 0 and delta_{2n} > eps_m, m = k|H|. Let N_0 = sum_j w_{0,j}^n and N = Tr P^n. By (1) sum_{i>k} v_i -> 0. As v_1 = 1/N_0 is the largest v_i, 1 - o(1) <= k/N_0, so N_0 is bounded. The kernel of P^n is nonnegative, so
Tr U P^n >= 0 for each element of H, where U is its action on functions. N_0 is the mean of these traces over H, and N is one of them. So N <= |H| N_0 is bounded too. Next, w_{0,k+1}^n = N_0 v_{k+1} -> 0, and this means n(1 - w_{0,k+1}) -> infty. By the claim n(1 - w_{chi,k+1}) -> infty, so w_{chi,k+1}^n -> 0 for every chi. Remove the first k levels of each of the |H| characters from the full list of eigenvalues of
P^n. The squares of the others add up to at most N max_chi w_{chi,k+1}^n -> 0. So the weights w_i of the full list satisfy sum_{i>m} w_i^2 -> 0, and the fold phi = -log sum w_i^2 <= 2 log N is bounded. This is all that was used of the hypothesis in (8) after its first item: x_{b,j}(1,1,1) = w_j^2/sum_i w_i^2 -> 0 for j > m. So (8) gives delta_{2n} -> 0, a contradiction. QED

**Corollary C (the continuum; Theorem 144 of run 2453 with another input; PROVED GIVEN the November construction as in 3.5).** Fix one infinite-volume limit of the construction, as in 3.6, an integer m, and a length rho > 0. Suppose that for arbitrarily large sides P of its sequence, and for each of them for arbitrarily small spacings a of its sequence, the test of Theorem FL (or of Corollary N)
holds at the coupling beta(a,P) for some n >= N_m with na <= rho. (For the test of Corollary N read n >= N' and m = k|H|.) Then every vacuum sector of this limit has a gap, with a common lower bound.

*Proof.* (P is a length here, not the operator in the proof of Corollary N, and a is the spacing.) Let e^{-aE_i} be the eigenvalues of the transfer operator on the box P^3 divided by its norm, 0 = E_1 <= E_2 <= .... Fix a countable dense set of times. Take P -> infty through sides with the test, and for the j-th side a spacing a with the test that is so small that the two- and four-point functions used below, at the first j times, are within 1/j of their limits a -> 0 at this P. By (ii), sum_{i>m} e^{-PE_i/2} -> 0 for P -> infty, and E_i >= g for i > m with some g > 0 that depends only on m and rho. So N = sum_i e^{-PE_i} stays between 1 and m + 1. Pass to a subsequence along which, for i <= m, E_i -> eps_i in [0,infty] and e^{-PE_i}
converges. Let I be the set of the i with a positive limit; so E_i -> 0 for i in I, and sum_{i not in I} e^{-PE_i} -> 0. Let A be the operator of a thin time slab with one insertion of the lattice field p_j, and X_t = A* T^{t/a} A >= 0 (T now has norm 1). By reflection the lattice two-point function of p_j at time distance about t is

  G(t) = N^{-1} sum_i e^{-(P-t')E_i} (X_t)_ii,

where t' - t is the width of the two slabs. *Outer levels.* Let s > 0 and Y = T^{s/2a} X_t T^{s/2a}. As Y_ii^2 <= (Y^2)_ii,

  sum_{i not in I} e^{-(P-t')E_i} (X_t)_ii = sum_{i not in I} e^{-(P-t'-s)E_i} Y_ii <= ( sum_{i not in I} e^{-PE_i} )^{1/2} ( Tr T^{(P-2t'-2s)/a} Y^2 )^{1/2}.

The last trace is N times a four-point function of p_j at fixed separations t, s, t. By the public theorem it converges, so it is bounded. Hence only the i in I contribute to the limit of G(t). *Inner levels.* (X_t)_ii = sum_k e^{-tE_k} |A_ki|^2. Fix t_1 > 0. All terms of G(t_1) are nonnegative, so the numbers sum_k e^{-t_1E_k} |A_ki|^2, i in I, are bounded. So for t >= t_1 the limit of G(t)
is the limit of the integrals of e^{-(t-t_1)e} over positive measures of bounded mass that are carried by {E_1,...,E_m} and [g,infty]. By weak compactness lim G(t) = int e^{-(t-t_1)e} dnu(e) for t > t_1, with nu carried by {eps_1,...,eps_m} and [g,infty].

On the other hand lim G(t) is the mean over the sectors of int e^{-te} dsig(e), where sig is the energy distribution of p_j(0) Omega in the sector. By uniqueness of Laplace transforms, for almost every sector sig is carried by {eps_1,...,eps_m} and [g,infty). It has no atom at 0, because <Omega, p_j Omega> = 0. It has no atom at an energy E > 0 either: if psi is an eigenvector of H with
eigenvalue E > 0, the vector boosted by a small rapidity theta has its spectrum on the boosted plane, which meets the plane k^0 = E only where one component of k has a value that depends on theta, and these values are different for different theta; so for all but countably many theta the boosted vector is orthogonal to psi, which contradicts continuity in theta. Hence sig vanishes on [0,g) for
almost every sector, and S_j(t+s) <= e^{-gs} S_j(t) there. Both sides are continuous in the sector and the measure on the sectors has full support, so this holds in every sector. So W(E) = 0 for E < g, and W(E) <= C(1+E)^d with common constants by (N). Then (V) of Theorem VT holds for a large R that is common to all sectors. QED

(Run 2456 proves the same for the October construction, (2076), with g itself as the lower bound. It uses words of all fields and a bound on slab operators; for the November construction such a bound is (BN.4) of run 2467.)

*What this changes in the crux.* Phi(D) <= 1/100 at one physical size implies the test with m = 1 at a fixed multiple of D. Indeed, with F = log Z - fV, the numbers F(2^kD;(2^kD)^3) tend to 0 at a rate that does not depend on the spacing (3.6), and with n = 2^kD, F(n;(2n)^3) <= 8 F(n;n^3) by (0); as log lam_1(B) >= f|B|, this gives w_1 >= e^{-F(n;(2n)^3)} -> 1 and
e_2(w) <= 1 - w_1 -> 0. For m >= 2 the converse fails: for k degenerate vacua, Z = k e^{fV}, the test with m = k holds at every scale, while Phi = 15 log k at every scale.
For m = 1 nothing is gained: e_2(w) = (1 - e^{-phi})/2 with the fold phi, so the test is the fold test (E3), and by (ii) and step (7) it is equivalent to Phi <= 1/100 up to a fixed factor in the size. So, as a condition on torus arrays, the inequality in the brief can be replaced by a strictly weaker one, and the gain is that several vacua, or a bounded number of light levels, are allowed:

> **(FL-crux)** For one m and one physical size rho: for arbitrarily large sides P of the construction, and for each of them for arbitrarily small spacing a, there is n >= N_m with na <= rho such that at the coupling beta(a,P) all but a fraction kappa_m of the partition function of the box n x (2n)^3 is carried by m levels. Here kappa_m > 0 depends only on m. By Corollary N it is enough to ask this of the mean of Z over the temporal twists.

(If sum_{i>m} w_i <= kappa, then e_{m+1}(w) <= kappa, since every product in it contains an index > m and the other factors sum to at most 1.)

*U(1) test.* For free photons in the box, e_{m+1}(w) is a positive number that does not depend on the scale: 0.43, 0.11, 3.0e-3, 2.0e-7 for m = 1, 2, 4, 8 without the zero modes of the field, and larger with them (work/scripts/finite_rank_ceilings.py; GUIDE). So the hypothesis fails at every scale, as it must.

*Ceilings (PROVED; Referee F).* The datum F*/16 of Proposition W2 is scale invariant and gapless. Its values at aspect 2 show that eta_m must be below 0.0765, 1.4e-3, 5.2e-8, 3.9e-19 for m = 1, 2, 4, 8, and kappa_m in (FL-crux) below 0.082, 0.021, 0.011, 0.0033. (I repeated this computation. F* itself gives only 0.465, 0.137, 4.9e-3, 6.2e-7.
m + 1 exact vacua violate (ii), not (i), and give (m+1)^{-(m+1)}.)

*Is it easier to satisfy? Probably not (GUIDE).* In the gas model of 4.2 I computed the side 2n at which e_{m+1}(w) falls below these ceilings: 3.5, 3.7, 3.8, 3.8, 4.0 in units of 1/sqrt(sigma) for m = 1, 2, 3, 4, 8 (work/scripts/guide_fl_sizes.py). So if SU(2) has the spectrum that everybody expects, allowing more levels does not make the box smaller.
What Theorem FL gives is logical room: a proof need not exclude degenerate vacua or a few very light states first.

*What it does not do.* eta_m and N_m come from a compactness argument and are not computed (for m = 1 explicit values are in 4.2 and 4.4). (The version with grids, delta_a <= eps_m, is explicit in principle; run 2453 estimates such constants as exp(-e^{Cm}).) And the dynamical difficulty is untouched. At a fixed physical size the number of active levels should stay bounded when the spacing goes to zero. For SU(2) run 2456 derives such a bound, (496) (line 9259), from inputs that are not refereed. But nothing known brings e_{m+1}(w) below eta_m, and in a small box, where the
coupling is weak, the test fails because the number of active levels grows as the box shrinks.

### 4.4 One small box, with explicit numbers and a complete proof

The criteria (E0) to (E4) are proved in different files, partly for large boxes only. Run 2456 has a shorter argument with only two inequalities, (1957) and (2016) (lines 34132 and 35491). It covers all of them with the constants on file; for (E3) it gives 1/18 for every T >= 3, and the sharper test at the end gives 0.064 for every T >= 7. (A fold of 1/18 means S(T;(2T)^3) <= 0.02859. For T = 3, 4, 5 there are routes from this value, work/scripts/referee_L_routes.py; T = 6 is twice 3.) Nobody had reviewed it. I re-derived it, found routes for other box shapes, and write it out here, because it is the simplest
complete proof I know that one box is enough.

*Setting.* Z is a torus array as in 4.3, with sides >= 2 allowed. (For the Wilson theory count each positively based plaquette once when a side is 2. The trace formula and the symmetry then still hold: CCLXXXVI.2 of run 2456, which I followed.) S(t;B) = sum_{j>1} (lam_j(B)/lam_1(B))^t is the excited sum.

**Proposition G (PROVED).** Let d >= 1 be an integer. Suppose that one of these conditions holds (with all sides >= 2):

| Box: time, side of the spatial cube | Condition on the excited sum | Rate r | Ceiling from 4.2 |
|---|---|---|---|
| 2d, 3d | S <= 0.0081 | 0.177 | 0.0300 |
| 2d, 3d | S <= 0.00813 | 0.171 | 0.0300 |
| 2d, 3d | S <= 0.0086 | 0.041 | 0.0300 |
| d, 2d | S <= 0.024 | 0.060 | 0.0890 |
| 2d, 4d | S <= 0.0275 | 0.045 | 0.0890 |
| d, 3d | S <= 0.092 | 0.078 | 0.371 |
| d, 4d | S <= 0.165 | 0.070 | 1 |
| 3d, 4d | S <= 0.0045 | 0.038 | 0.0183 |

Then on **every** spatial box, of any shape, whose three sides are all at least the side of this cube, the top eigenvalue of the transfer operator is simple and every other eigenvalue is at most e^{-r/d} times it.

*Proof.* *(G1) One inequality.* Let 2 <= a < b <= h be integers, let c, c' be two more sides, y = S(a;(b,c,c')) and x = S(a;(h,c,c')). Then

  (b - a) log(1+x) <= h log(1+y),  and  b log(1+x) - a log(1 + x^{b/a}) <= h log(1+y).

Write e(B) = log lam_1(B) and Z(p,q) for the array at the sides p, q, c, c'. With time a: log Z(a,h) = a e(h,c,c') + log(1+x). With time h, since (sum_j lam_j^t)^{1/t} does not increase with t: log Z(a,h) <= (h/b) log Z(a,b) = (h/b)(a e(b,c,c') + log(1+y)). With time b on the left and time h on the right:
b e(h,c,c') + log(1 + S(b;(h,c,c'))) = log Z(b,h) >= h e(b,c,c'). Multiply the last line by a/b and combine the three. The terms with e cancel, and

  b log(1+x) - a log(1 + S(b;(h,c,c'))) <= h log(1+y).

All ratios lam_j/lam_1 are at most 1 and b > a, so S(b;.) <= x and S(b;.) <= x^{b/a}.

*(G2) Solving it.* For 0 <= x <= 1 the function b log(1+x) - a log(1+x^{b/a}) increases, because its derivative is b(1 - x^{b/a-1})/((1+x)(1+x^{b/a})). So if h log(1+y) < (b-a) log 2, then x < 1, and x <= X for every X in (0,1) with b log(1+X) - a log(1+X^{b/a}) >= h log(1+y).
The smallest such X is at least y, and it increases with y and with h.

*(G3) Boxes of any shape.* Let B = (L_1,L_2,L_3) and B_b = (min(L_1,b), min(L_2,b), min(L_3,b)). Let S(a;B_b) <= y. Apply (G2) three times, with h, to get X_1, X_2 and X_3 from y. Then S(a;B_h) <= X_3. Indeed, change the sides one after the other. If L_i <= b nothing changes. Otherwise the old side is b and the new one min(L_i,h) <= h, and the bound for h covers it. Hence S(t;B_h) <= X_3^{t/a} for t >= a.

*(G4) Routes.* All this is homogeneous: a, b, h may be multiplied by d. So a list of pairs (a_0,b_0), (a_1,b_1), ... with a_k <= a_{k+1}, b_k <= b_{k+1} and a_k < b_k gives caps y_k for S(a_k d; B_{b_k d}): enlarge the sides from b_k to b_{k+1} at the old time, then raise the result to the power a_{k+1}/a_k. These routes prove the table (every cap is rounded up):

| Start | Pairs (a,b) and caps |
|---|---|
| 2d, 3d: 0.0081 | (2,3) 8.10e-3, (2,4) 2.57e-2, (3,5) 1.27e-2, (4,6) 7.42e-3, (5,8) 9.02e-3, (6,10) 9.61e-3, (8,12) 4.95e-3, (10,16) 5.06e-3, (13,20) 2.87e-3, (17,25) 1.32e-3, (21,31) 7.12e-4, (25,37) 3.70e-4, (30,43) 1.40e-4, (35,50) 5.74e-5, (41,57) 1.78e-5, (48,65) 4.54e-6, (56,74) 9.53e-7, (64,84) 2.10e-7, (76,98) 2.09e-8, (90,114) 1.40e-9 |
| 2d, 3d: 0.00813 | the same pairs; the last cap is 2.40e-9 |
| 2d, 3d: 0.0086 | (2,3) 8.60e-3, (2,4) 2.76e-2, (3,5) 1.43e-2, (4,6) 8.81e-3, (5,8) 1.17e-2, (7,11) 1.04e-2, (10,15) 7.83e-3, (14,21) 7.08e-3, (19,29) 6.57e-3, (27,40) 4.34e-3, (40,57) 2.19e-3, (64,87) 6.36e-4, (99,147) 1.94e-4 |
| d, 2d: 0.024 | (1,2) 2.40e-2, (2,3) 8.53e-3, (2,4) 2.73e-2, (3,5) 1.40e-2, (4,6) 8.59e-3, (5,8) 1.12e-2, (7,11) 9.73e-3, (10,15) 7.05e-3, (14,21) 5.95e-3, (20,30) 4.45e-3, (31,44) 1.92e-3, (52,70) 4.44e-4, (90,126) 5.24e-5 |
| 2d, 4d: 0.0275 | (2,4) 2.75e-2, (3,5) 1.42e-2, (4,6) 8.78e-3, (5,8) 1.16e-2, (7,11) 1.03e-2, (10,15) 7.72e-3, (14,21) 6.91e-3, (19,29) 6.33e-3, (27,40) 4.08e-3, (41,58) 1.84e-3, (66,89) 4.71e-4, (104,150) 9.98e-5 |
| d, 3d: 0.092 | (1,3) 9.20e-2, (2,3) 8.47e-3, (2,4) 2.71e-2, (3,5) 1.38e-2, (4,6) 8.42e-3, (5,8) 1.09e-2, (7,11) 9.26e-3, (10,15) 6.50e-3, (14,21) 5.21e-3, (20,29) 3.04e-3, (30,42) 1.29e-3, (49,65) 2.38e-4, (84,113) 1.58e-5 |
| d, 4d: 0.165 | (1,4) 1.65e-1, (2,4) 2.73e-2, (3,5) 1.40e-2, (4,6) 8.57e-3, (5,8) 1.12e-2, (7,11) 9.68e-3, (10,15) 6.99e-3, (13,20) 6.83e-3, (18,27) 4.71e-3, (26,38) 2.65e-3, (39,55) 9.88e-4, (63,83) 1.41e-4, (104,137) 7.30e-6 |
| 3d, 4d: 0.0045 | (3,4) 4.50e-3, (4,6) 8.88e-3, (5,8) 1.18e-2, (7,11) 1.06e-2, (10,15) 8.06e-3, (14,21) 7.42e-3, (19,29) 7.09e-3, (27,40) 4.90e-3, (41,58) 2.53e-3, (66,89) 8.44e-4, (104,143) 2.17e-4, (170,240) 1.66e-5 |

*(G5) The rest of the way.* From the last pair (a,b) with cap y go on by (a,b) -> (2a,2b) for ever. If X = 2.1^3 y satisfies 2.1 (1 - X/2 - X^{b/a-1}) > 2, each of the three sides multiplies the cap by at most 2.1, because with x = 2.1 y' one has log(1+x) - (a/b) log(1+x^{b/a}) >= x(1 - x/2 - x^{b/a-1}) >= 2y' >= 2 log(1+y').
(The condition also gives 2 log(1+y') < (1-a/b) log 2, which (G2) needs: with s = b/a - 1 it says X < 0.1 and X^s < 0.05.)
So the caps go y -> (2.1^3 y)^2, which decreases to 0.

*(G6) End.* Given B, take a stage with b_k d >= max L_i. Then B_{b_k d} = B and S(a_k d;B) <= y_k < 1. So the top is simple and every other ratio is at most y_k^{1/(a_k d)}. Take r = min_k (-log y_k)/a_k; along the doublings this number falls by at most 6 log(2.1)/a in total. That gives the rates in the table. (Longer routes give somewhat better rates: 0.181, 0.060, 0.085, 0.064, 0.102, 0.087 for 0.0081, 0.0086, 0.024, 0.0275, 0.092, 0.165.)
The numbers were checked twice: by my program with decimal arithmetic, 40 digits, rounding up (work/scripts/growth_certificate.py, growth_short_routes.py), and by Referee K's program in integers only (work/referee/refK_growth_exact.py, refK_short_exact.py). The line 3d, 4d was added after that report; I checked it with the first program and with a second one in integers (work/scripts/growth_line_3_4.py). QED

*A version without the top eigenvalue.* If (3/2) log Z(2d,3d,3d,3d) - log Z(3d,3d,3d,3d) <= 1/84, then S(2d;(3d)^3) <= 0.0086. (Put s = S(2d;(3d)^3). The left side is (3/2) log(1+s) - log(1 + S(3d;(3d)^3)). It is at least (1/2) log(1+s), so s < 1, and at least (3/2) log(1+s) - log(1+s^{3/2}), which increases in s and is 0.01204 > 1/84 at s = 0.0086.)
So (E4) holds with 1/84 for every u >= 1. (On file: 1/120 for u >= 2, and 1/84.8 for large u.)

*A sharper test that keeps two partition functions (PROVED; run 2456, Experiments CCCI and CCCII, lines 35835-36110, with a new proof of the last step by Referee L).*

**If n >= 7 and 2 log Z(n,2n,2n,2n) - log Z(2n,2n,2n,2n) <= 0.064, then on every box with sides >= 2n the top eigenvalue is simple and every other one is at most e^{-1/(200N)} times it, N = max(96,2n).**

For a < b put D_b(a;B) = log Z(a;B) - (a/b) log Z(b;B), and f_r(x) = log(1+x) - (1/r) log(1+x^r). This is the value of D_b for two levels with ratio x at time a, if r = b/a. It increases in x on [0,1].

(i) *Comparison with two levels (PROVED).* If D_b(a;B) <= f_r(x) with x < 1, then S(a;B) <= x, and D_h(t;B) <= f_{h/t}(x^{t/a}) whenever a <= t <= b <= h, t < h. *Proof.* Let p_0 >= p_1 >= ... be the normalized weights at time a, so D_b = -(1/r) log sum p_i^r. Choose u <= x with D_b = f_r(u) and put c = 1/(1+u), l = u/(1+u). Then sum p_i^r = c^r + l^r > 2^{1-r}.
So p_0^{r-1} > 2^{1-r}, that is p_0 > 1/2. From p_0^r + (1-p_0)^r >= c^r + l^r we get p_0 >= c, because the left side increases for p_0 > 1/2. This is S(a;B) <= u, and all other p_i are at most l. As a function of p^{r-1} the power p^{z-1} is concave for 1 < z < r and convex for z > r. So outside the interval (l,c) it lies below, respectively above, the chord through the values at l and c.
Multiply by p and sum over i. The sums of p_i and of p_i^r are the same as for the two numbers c, l. So sum p_i^z <= c^z + l^z for 1 <= z <= r, and >= for z >= r. Use this for z = t/a and z = h/a.

(ii) *One turn (PROVED).* If one side of B grows from b to h, giving H, then D_b(a;H) <= (h/b) D_h(a;B), because log Z(a;H) <= (h/b) log Z(a;B) and log Z(b;H) = log Z(h;B). With (i), a cap f_r(x) on D_b(a;B) becomes the cap f_r(y) on D_b(a;H), where f_r(y) = (h/b) f_{h/a}(x).

(iii) *One step b -> b+1 (PROVED).* Let a = a(b) = floor((8b+11)/14), r = b/a and eps = 1/b. Let D_b(a;B) <= f_r(x) hold for the box B with sides b (or shorter, if a side has reached its final length). Write x = e^u and z = -ru. The step consists of three turns at the time a, which lead to a cap e^{u_3}, and of the passage to the time a(b+1) by (i), which is allowed because a(b) <= a(b+1) <= b.
The new cap at the time a(b+1), for the later period b+1, belongs to z' = -r(1+eps) u_3; the new time drops out. *Claim:* if b >= 96 and z >= 6.815, then z' >= 6.81 + (1+eps)(z - 6.81).

Notation: L(w) = log(1+e^w), phi(u) = f_r(e^u) = L(u) - L(ru)/r, X = x/(1+x), q = x^r, Q = q/(1+q), k = phi'(u) = X - Q, M = log(1+x) + |u|Q, G_r(u) = M/k. All arguments below are <= -3, and 1.7 <= r <= 1.76.

- *One turn.* By (ii) it gives u_1 with phi(u_1) = (1+eps)L(u) - L(ru(1+eps))/r. L is convex, so phi(u_1) - phi(u) <= eps(L(u) + |u|L'(ru)) = eps M. Here phi is convex: k' = X(1-X) - rQ(1-Q), and the second term is at most r x^{r-1}(1+x)^2 < 1/4 of the first. So phi(u + eps G_r(u)) >= phi(u) + eps M >= phi(u_1), that is u_1 <= u + eps G_r(u).
- *G_r increases with u.* With l = log(1+x) one finds M'k - Mk' = X(x-l)/(1+x) + Q^2 - 2XQ + l r Q(1-Q) + |u|QX(r-1-rQ+X). As x >= l >= X and |u| >= 3, this is at least XQ(4r - 5 - 4rQ) > 0.
- *Three turns.* So if G_r(u + 2.7 eps) <= 1.35, then u_3 <= u + 3 eps G_r(u + 2.7 eps), and the claim follows from T := 3r(1+eps) G_r(-z/r + 2.7 eps) <= 6.81. T decreases with z and increases with eps.
- *b >= 2000.* Then 14/(8+11 eps) <= r <= 14/(8-2 eps) lies in [1.7487, 1.7503], and at eps = 1/2000, z = 6.815 one has T <= 6.8046 on this interval. (At r = 7/4: x = 0.020385, q = 0.0010998, M = 0.024457, k = 0.018880, G = 1.2954, T = 6.8044.) This settles all b >= 2000 and all z >= 6.815.
- *96 <= b < 2000 (finite computation).* The exact z' does not decrease when z grows. So if the claim holds at z with the margin m, it holds up to z + m/(1+eps). March in this way from z = 6.815 until T <= 6.81 takes over; this happens at z <= 6.98. All these b together need about 370,000 steps. No step fails, m stays above 3*10^{-6} in both programs named below, and the smallest value of b m is 0.0075, at b = 102, z = 6.815. (Double precision; my program fold_threshold_proof.py and the referee's refL_fold_proof.c agree.)

(iv) *Entry and end.* The hypothesis says D_{2n}(n;(2n)^3) <= 0.032 < f_2(0.0331), so the cap at the time n is 0.0331, and z = -2 log 0.0331 = 6.8164 at b = 2n; the passage to the time a(2n) does not change z. If 2n < 96, go up to b = 96 step by step: the exact values of z at b = 96 are at least 6.8164 for every n >= 7 (same programs; for n = 6 this fails). So z >= 6.815 at b = N.
By the claim (z - 6.81)/b does not decrease from there on, so z >= 6.81 + b/(200N) for all b >= N, and the cap at the time a(b) is at most e^{-a(b)/(200N)}. Take b at least as large as the longest side of the given box. Then S(a(b);B) <= e^{-a(b)/(200N)} < 1, which is the statement. (A side that has reached its final length is left alone. Then the cap does not grow in that turn, because f_r(x) increases with r.) QED

*Where the method ends (GUIDE).* For very large boxes the step is a flow, dz/dlog b = z - 3r G_r(-z/r). Its smallest fixed point is z = 6.8047, at b/a = 1.761. So the fold in the statement cannot be pushed beyond 0.0644 in this way (refL_limit3.c). For the other shapes the ends are (b/a) log Z(a;b^3) - log Z(b;b^3) = 0.0061, 0.0146, 0.0267, 0.294, 0.669 at b/a = 4/3, 3/2, 5/3, 3, 4. In terms of S alone that is 0.0046, 0.0098, 0.0161, 0.103, 0.182, and 0.0327 at b/a = 2. The gain over (G1) is at most about 12 percent in S, which is one or two percent in size.

*It is weaker than the brief's inequality at the same largest box, also for the Wilson theory itself (PROVED).* Let Phi(D) <= 1/100, D >= 2. Put F = log Z - fV with f = inf log Z/V. Then F(D^4) = sum_{k>=0} Phi(2^k D)/16^{k+1} <= 0.0006533, because Phi(2x) <= 70 Phi(x)^2. Let d be the integer part of 2D/3. Then 3d <= 2D and 2d >= D. As log Z/V does not increase when a side grows, F(2d;(3d)^3) <= (54 d^4/D^4) F(D^4) <= (32/3) F(D^4) <= 0.00697,
so S(2d;(3d)^3) <= 0.0070. This is the first condition of the table with room to spare, on a box whose sides are at most 2D. (The version without the top eigenvalue follows too, because (3/2) 0.00697 < 1/84.) Conversely, at fixed D the number S(2d;(3d)^3) is continuous in beta, it is 0 at beta = 0 and exceeds 0.0081 at large beta (free-b, section 9). Where it equals 0.0081 there is a gap by Proposition G, but Phi(D) > 1/100.

*Credit.* (G1), the clipping in (G3) and the first route are from run 2456, (1957) and (2016), with 1/6 as the rate. Its table has the caps 0.0085 and 0.0272 for (2,3) and (2,4). A relative of (G1) is in free-b, section 9. Mine: this write-up, the thresholds for the other shapes, the value 1/84 for every u, and the comparison with Phi.
Referee G re-derived (G1), (G2), the clipping and the route of run 2456. Referee K re-derived Proposition G and the parts around it, except the line 3d, 4d and the sharper test, which are later; it found no failing step. The routes for 0.0086, 0.024, 0.0275, 0.092 and 0.165 are this referee's, shorter than mine. Referee L re-derived all of 4.4 with programs of its own, including the line 3d, 4d. In the sharper test my step (iii) had rested on certificates of run 2456 that I had not read; the complete proof above, and the range n >= 7, are Referee L's.

*U(1) test.* For free photons S(2d;(3d)^3) does not depend on the scale and is far above 0.03, so the condition fails at every scale. By Proposition G it fails at every d for every gapless torus array. Proposition W2 shows that the threshold cannot be raised to 0.0300.

### 4.5 The strong-coupling end: an overlooked result, with one repair

The brief gives beta <= 0.816 as the end of what is proved from the strong-coupling side. Run 2456 contains a proof up to beta = 17/20 = 0.85 (transfer.md, lines 34126 to 35563; its summary is in lines 143 to 155). FINISH.md does not mention it, and nobody had reviewed it. I gave it to a fresh hostile
referee (Report G). It is right, after the repair of one inequality. I checked that repair by hand, and so did a second referee (Report K). A third one (Report L) derived the whole proof again and recomputed every count and every estimate with its own programs. I have not done that myself: for everything except the repair I rely on Reports G and L.

**Theorem (CITED: run 2456, (2008), (2013), (2016); proved there by hand, with finite counts checked by the Lean kernel; refereed here, one repair).** Let Z be the SU(2) Wilson partition function with the weight exp(beta tr U_p/2) per plaquette, and 0 <= beta <= 17/20. Then S(2;3^3) < 0.00813.
Hence, by the second line of the table in 4.4 with d = 1, on every spatial torus with three sides >= 3 the top eigenvalue of the transfer operator is simple, and every other eigenvalue is at most e^{-1/6} times it. Also 2 log Z(16;32^3) - log Z(32;32^3) <= 1/100. (This last statement follows from the first by the rules of 4.4 with the pairs (2,3), (2,4), (3,5), (4,6), (5,8), (6,10), (8,12), (10,16), (13,20), (16,25), (16,32): they give S(16;32^3) <= 0.00481, and the fold is at most 2 log(1+S) <= 0.0096.)

*How the proof goes.* Let nu be the spatial Wilson measure on the 3^3 torus and Q the gauge-averaged kernel of one time step, both normalised so that Q = 1 + K with K a positive operator in Haar measure. The top eigenvalue is at least M = E Q >= 1, where E is over two independent samples of nu. So S(2;3^3) <= E Q^2/M^2 - 1 = Var K/M^2: a variance on 81 links.
It is expanded in gauge-invariant functions with fixed spins on the links. The parities of the spins form a closed even subgraph c of the torus. The factor of the density nu that carries the parity c is bounded by a sum over surfaces with boundary c. All c with at most ten links are counted one by one (149,742 of them), the larger ones with a determinant for walks that do not turn back.

*The repair.* The bound for the density uses a reflection inequality for the 3^3 torus with plaquette weights that differ from place to place, (1965), line 34315. As printed it is **false**. Take the group Z_2, the weight 1 + t s_p on the six faces of one unit cube, where s_p = +1 or -1 is the plaquette variable, and the weight 1 on all other plaquettes. Then Z = 1 + t^6, but the right side is (1 + t^9)^{2/3}, which is smaller for 0 < t <= 1.
(For SU(2) take 1 + a chi_1 on the six faces, 0 < a <= 1/2: Z = 1 + a^6/16 against (1 + (a/2)^9)^{2/3}.)
The proof says that a reflection copies a whole layer in a certain numbering. It does not. The correct version is this.

**Lemma (Referee G; checked by me and by Referee K).** Take the three-dimensional torus with three sites in each direction. Let the plaquette weights be nonnegative, central, invariant under inversion and positive kernels under convolution. For a site x and signs sigma in {+,-}^3 let Z(x,sigma) be the partition function in which every plaquette of type ij has the weight of the one plaquette of type ij with corner x that lies in the octant sigma of x.
Then Z <= prod_{x,sigma} Z(x,sigma)^{1/216}.

*Proof.* Take one axis first, with layers 0, 1, 2, the weights h_i of the plaquettes in layer i, and the weights b_ij of the plaquettes between the layers i and j. Fix the links of layer i. The rest is a pairing <F_j, K F_k>, where K is the kernel between the layers j and k (positive, also after the gauge average) and F_j contains h_j and b_ij. By Schwarz, for K and then for the density h_i,
log Z(h;b) <= (1/2) log Z(h_i,h_j,h_j; b_ij,b_ij,b_jk) + (1/2) log Z(h_i,h_k,h_k; b_ik,b_ik,b_jk).
Choose i and one of the two copies at random and repeat. The expected value of log Z never decreases, there are finitely many states, and with probability one the process ends with all h equal and all b equal. Let the first step copy j onto k. Then the h are (h_i,h_j,h_j) and the b are (b_ij,b_ij,b_jk). The next step that changes anything
makes with probability 1/2 all b equal to b_ij, with h_i, h_i, h_j left, and with probability 1/2 all h equal to h_j, with b_jk, b_jk, b_ij left. From then on one kind of label is absorbed with probabilities 2/3 and 1/3. So the pairs (h_i,b_ij), (h_j,b_ij), (h_j,b_jk) have probability 1/3 each.
The average over the first step gives each of the six pairs (layer, bond next to it) the probability 1/6. Do this for the three axes, one after the other. A plaquette of type ij lies in a layer for the third axis and between layers for the axes i and j, so the 6^3 = 216 outcomes are the pairs (x,sigma). Weights with zeros follow by continuity. QED

Every use of (1965) survives with the same constants, because for each sigma every plaquette occurs for exactly one x. For example, if Z(x,sigma) <= L z^{54 j} when j of the three weights at (x,sigma) belong to plaquettes of a set X, then the product is at most L z^{2|X|}, as before. The first relation of (1991) has the same error. It is repaired by averaging its majorant over the eight sigma (geometric mean <= arithmetic mean).
Report G goes through all uses, and Report K checked three of them again. Nothing in the Lean files covers these two steps. Referee K also tested the Lemma on 120,000 sets of weights for Z_2, with exact partition functions: no violation, while (1965) is violated 6,105 times.

*How much room there is.* The proof ends at S(2;3^3) < 0.008122 at beta = 0.85. The printed routes of run 2456 need a value below about 0.00814 for the rate 1/6; other routes still reach this rate from 0.0082 (31 pairs, refL_seed0082.py), and 4.4 gives a smaller rate from 0.0086. So the room is between one and six percent. The true value is lower: the referee measured the quantity that bounds S as 0.0025(2) in a simulation (GUIDE).

*What it is worth.* The statement at 0.816 on file (rows 2186, 2187) is of another kind: a convergent polymer expansion, for every sign of the plaquette weights, on tori with even periods >= 26. Rows 2176 to 2188 tried to bring that to 17/20 and failed. Here one gets the gap up to 17/20 on all boxes without a convergent expansion.
**It does not touch the crux.** The coupling is fixed, the rate is in lattice units, and the crux is about beta -> infinity.

*A possible extension (a guess, not carried out).* The second box shape of 4.4, side 4 at time 2, allows S <= 0.0275. The leading terms suggest S(2;4^3) of about 0.001 at beta = 0.85 (GUIDE). So a much cruder estimate would do there, and the same method might reach beta of about 0.9 to 0.95. I did not try, because the bare endpoint is only a proxy (row 2194).

## 5. The comparison with the two-dimensional chiral model (attack A4)

### 5.1 The statement, and where it comes from

It is on record as (DF2), item B8 of row 669 (gap-skeleton-max.md, lines 163-173): compare 4D gauge theory with the 2D chiral model at the same coupling,
<W(C)>_4D <= C exp(-c m_2D^2 Area(C)). The record gave the U(1) and Z_2 checks and set it aside for two reasons: nothing is known that lowers the dimension by
two, and "the gap of the d = 2 O(4) model is open as well". **The second reason has gone**: the 2D gap is now a posted theorem, with the sharp rate
c sqrt(beta) e^{-pi beta} <= m_2D(beta) <= C sqrt(beta) e^{-pi beta} (CITED through gap-2don-proofs-read-opus.md, 7.3; I did not check that proof). So I took it up again and tested it.

A form that is well posed (the referee's wording; my first form was too loose):

> **(CD_c)** For every compact group G in U(N) whose centre has no non-zero invariant vector in C^N, and every beta > 0: if in the 2D nearest-neighbour model
> with weight exp(c beta (1/N) Re tr(g_x^{-1} g_y)) the infinite-volume function <(1/N) Re tr(g_0^{-1} g_x)> decays exponentially, then 4D lattice gauge theory with weight
> exp(beta (1/N) Re tr U_p) has an area law, in infinite volume, for the Wilson loop in the defining representation.

For G = SU(2) alone the premise holds at every coupling, so (CD_c) for SU(2) alone says no more than "4D SU(2) has an area law at every beta". It has content as a
statement that is uniform in G, or in the quantitative form of 5.2. That also says what a proof would have to use: a comparison argument that works for every G.

| Group | End of the disordered phase in 2D | End of the confining phase in 4D | Ratio: c must be at least |
|---|---|---|---|
| Z_2 | 0.4407 | 0.4407 (self-dual) | 1 |
| U(1) | 1.1199(1) (cond-mat/0502556) | 1.0111331(21) (arXiv:1204.3243, hep-lat/0210010) | 1.108 |
| non-abelian closed subgroups of SU(2) other than SU(2) | see 5.3 | see 5.3 | 0.98 to 1.03 (GUIDE) |
| SU(N), N >= 5 | none | none expected: there is a bulk transition, but the area law is believed to persist | no condition |

*New against the record:* at equal coupling (c = 1) the comparison is false for U(1), in the window 1.0111 < beta < 1.1199. So c >= 1.108 is needed.

The comparison would pass the brief's first test: for U(1) at weak coupling the 2D model is in its massless phase and nothing follows. In five dimensions it is
expected to be false, so a proof must use that the dimension is at most four. The usual reason for the pairing is the Migdal-Kadanoff recursion: one 4D step by the factor b is one 2D
step by the factor b^2. This supports the pairing of the phase diagrams. It does not support the exponents: it would give sigma = const * m_2D, which is false for SU(2) at large beta.

### 5.2 What it would give, and what is missing

A quantitative form is sigma(beta) >= const m_2D(c beta)^2, in lattice units, for beta >= beta_0. (For small beta it is false: there sigma = log(4/beta) and m_2D^2 is about log^2(4/(c beta)).) The O(4) correlation length grows like exp(pi b), the 4D
length like exp(beta/kappa) with 1/kappa = 3 pi^2/11 = 2.692. The transfer argument on file (Theorem T, row 1332) tolerates a lower
bound on the gap that is off by a power: a rate up to (3/2)/kappa for the plain Wilson action, up to 2/kappa for an action improved to second order. So the window is

  1.108 <= c < 1.285 (tolerance 3/2),  c < 1.713 (tolerance 2).

(Row 2583 mentions a factor 1 + 4/3 as a hope. It would allow c < 1.999.) Missing are: (i) the comparison itself, in the quantitative form; I have no idea for a proof, and the
record has none either (gap-skeleton-max.md, line 408); (ii) the step from an area law to a gap on tori, including the sectors without electric flux; (iii) the ultraviolet carry (UNIV-K) of row
1332 at the rate L^{-2K}, which is open. The rate of the 2D mass is not missing.

### 5.3 A test on finite subgroups of SU(2) (GUIDE; pre-registered, then repeated by the referee)

Comparing at equal coupling could still fail badly for some non-abelian group. The finite subgroups of SU(2) test this cheaply, because both models freeze at a finite coupling. The rule was written down before any run
(work/subgroups/PREREG.md): a ratio above 1.30 for any of them kills the route at tolerance 3/2, a ratio above 1.72 kills it at tolerance 2, and a pass proves nothing.

*My runs* (work/subgroups/sub.c, heat bath over all group elements): in 4D a start half ordered and half random, to see which phase wins, at L = 6 and 8; in 2D the peak of the specific heat at L = 32 and 64. *The referee's runs* (its own programs refB_freeze.c and refB_integrate.py,
output refB_runs.txt): in 2D the second-moment correlation length over L at L = 32, 64, 128; in 4D the point where the free energies of the two branches are equal. Its errors are grid spacings, not statistical errors.

| Group | 2D, mine | 2D, referee | 4D, mine (L = 8) | 4D, referee | published 4D values (arXiv:2201.09625; arXiv:1906.11213) | ratio 2D/4D (referee) |
|---|---|---|---|---|---|---|
| Q_8 | 1.24 | 1.245(5) | 1.22-1.26 | 1.238(3) | 1.15(15); none | 1.01(1) |
| 2T | 2.22 | 2.22(1) | 2.18-2.20 | 2.155(5) | 2.15(15); 2.24(8) | 1.03(1) |
| 2O | 3.30 | 3.25(1) | 3.24-3.28 | 3.186(5) | 3.20(10); 3.26(8) | 1.02(1) |
| 2I | 5.9-6.2 (broad) | 5.77(3) | 5.80-5.85 | 5.66(1) | 5.70(20); 5.82(8) | 1.02(1) |
| binary dihedral, order 12 | not run | 1.47(1) | not run | 1.49(1) | | 0.99(1) |
| binary dihedral, orders 16 to 128 | not run | 1.485(10) | not run | 1.51(1) | | 0.98(1) |
| Z_5, Z_6, Z_8 | not run | 1.05, 1.11, 1.12 (recalled; its runs agree) | not run | 0.99(1), 1.005(5), 1.005(5) | | 1.06, 1.10, 1.11 |

**Outcome: no obstruction.** Every type of non-abelian closed subgroup lies between 0.98 and 1.03. The largest ratios are those of the cyclic groups, and they tend to the value of U(1). So the binding condition is c >= 1.108.

*What was weak in my own part, according to the referee.* (a) The peak of the specific heat is not the end of the disordered phase. For U(1) it would give a ratio of 0.96 instead of 1.108, so my test could not have seen the one violation of c = 1 that is known, and its pass said little. (b) My 4D values for
2T, 2O and 2I are 2 to 3% too high, because the half-and-half start drifts down with L. (c) I left out the dihedral groups, and I did not run the check with Z_2 in 2D that the rule had promised. The referee ran both; the check passes. (d) My logs do not record sweeps, seeds and errors.

### 5.4 Two tests with other weights for U(1) (GUIDE; the second pre-registered; not refereed)

*Villain weight.* 4D: transition at 0.640-0.645 on L = 8 (work/subgroups/u1.log). 2D: 0.7524(7) (hep-lat/9404016). Ratio about 1.17. So a comparison that also covers the Villain
weight needs c >= 1.17.

*Hard constraint.* The weight 1(|theta| <= t0) equals all its positive powers. A change of coupling does nothing to it, so it tests whether a proof may treat the weight as a general class function. Rule
written before the run (work/subgroups/PREREG2.md): if the 2D model is massive at a t0 at which the 4D theory is still in its Coulomb phase, by more than 0.05 in t0, then a comparison valid for all
class weights is false for every c. Result (exact heat bath, cons.c; my first program was not ergodic and its 4D runs are void):

| t0 | 2D: m^2 L^{1/4} at L = 64 and 128 | 4D: density of monopoles; mean modulus of the Polyakov loop |
|---|---|---|
| 1.75 | 0.93 at L = 16, 32 and 64 (massless) | Coulomb |
| 1.90 | 0.68, 0.58 (massive) | 0.010-0.012; modulus 0.28, 0.17, 0.10, 0.063 at L = 6, 8, 10, 12, three to five times the random value (Coulomb) |
| 1.94 | 0.53, 0.31 (massive) | 0.022-0.026; modulus 0.14, 0.077, 0.042 at L = 8, 10, 12 (Coulomb) |
| 1.98 | - | 0.079-0.085; modulus 0.042 at L = 8, the random value (confining) |

The 4D energy and monopole density jump between 1.94 and 1.98; the 2D transition lies near 1.7 to 1.8. **Outcome: the general comparison is refuted at this level.** At t0 = 1.90 and 1.94 the 2D
model is massive and the 4D theory is not confining, for every c. So a proof of (CD_c) must use the exponential form of the weight. Checks: the same programs place the Wilson transitions at 1.12
(2D) and between 1.00 and 1.02 (4D). Some 2D runs from a random start at t0 <= 1.75 got stuck and are not used.

*Why the two models are so close (ARGUED).* Both have two interaction terms per independent variable. At the level of the leading free energies of the ordered and the disordered phase the balance is the same equation,
2 log w^_0 = 2 log w(e) - log|G|, once in 2D and three times in 4D.

### 5.5 Verdict

A corrected status and three tests, **not a step on the crux**. The route is alive for the exponential weight, with 1.108 <= c < 1.285 at the present tolerance. It is the only route I know in which the difference between SU(2) and U(1) comes
from a theorem somebody has already posted. Its key inequality has no proof idea, and 5.4 rules out the soft kind of proof that would treat every weight alike.

## 6. Attacks and ideas that died, with the reason

**6.1 Much better constants in one-box criteria.** Theorem 36 of row 2463 already takes infinitesimal steps, and 1/84.8 is where that
argument stops (re-derived by the referee). The argument of 4.4 gives 1/84 and works for every u. Proposition W2 limits the thresholds of every method that uses only torus data; in the gas model of 4.2 that leaves about ten percent to gain in the size of the box (GUIDE). (Earlier drafts of mine had other numbers here, 1/50 and 1/70. Both were wrong.)

**6.2 The weak-coupling gap on the thin twisted torus.** I worked it out before reading free-b to the end. It is Theorem W there.
Withdrawn as a contribution.

**6.3 Estimate (H) of the speed-limit route** (the many faint levels). Soft methods do not reach it: the trivial bound is of order
D^3 log beta, the plan itself (next-plan-2583, lines 651-667) gives a local symmetric model in which it fails, and it is a weak form of (BDD-Delta).

**6.4 Refuting (MK-Phi)_b by counting losses (FAILS).** The record defines exp(R_b f) as the b^2-fold convolution of exp(b^2 f): first the
power, then the convolution. In that order the loss per doubling is (b^2-1)/(3b^2) = 0.25 for b = 2 against the true 0.2575, so at leading order there is
no contradiction. At beta = 2.4 to 2.7 there is numerical evidence against b = 2 (opus56-attempt.md, section 5.2, GUIDE); b = 3 survives.
What remains: the inequality cannot hold for every SU(2) class weight (ARGUED). Take a weight with two coexisting phases
(Proposition V of the record, conditional). Its Phi does not tend to 0, while the recursion flows to strong coupling (Ito 1985,
Mueller-Schiemann 1988, CITED, not read). So a proof must use the Wilson form.

**6.5 The 2D engine for 4D gauge theory.** In 2D the engine bounds the cost of a symmetric twist, and the commutator makes the bound fall
from scale to scale. In 4D the continuous symmetries that act on lines are abelian, so an SU(2) twist needs a colour frame, and a frame costs direct energy: E sum_l |D_l n|^2 >= V/(23544 beta^2)
is checked on file (Lemma FR, gap-pinned-cell-gauge-max.md 7.3, with Lemma NAB (iii), gap-short-step-check-opus.md line 123). I expect c V/beta, because two links that
share no plaquette are independent given the rest, with concentration at most 6 beta; then a twist of total angle pi over a cell of side L costs at least c L^2 for beta >= 1 (ARGUED).
Two variants also stop: a tube with flat Dirichlet walls of width w has an exact global SU(2), but its starting stiffness is of
order beta w and the length obtained is exp(C beta w), not uniform; and an infinitely stiff face (BR-2 on record) gives only a perimeter
type of decay (both ARGUED). A third variant would use the one continuous non-abelian symmetry that is left, local rotations of space-time, with the stress tensor as the current. It has to fail, because the free photon field has the same symmetry,
a positive measure and a constant stiffness.

**6.6 The speed-limit route is numerically tight.** plan-2583-X-carbon-check.md, section 7, already says so: alpha < 1/1310, and ceilings
for K below 1/kappa at window ratios 1.25, 1.5 and 1.75. I tried to refute the budget with the measured dip in the step scaling of SU(2)
near beta = 2.4. FAILS: (R) is asked for sufficiently large D only, hence for large beta, where the speed approaches its limit from below.

**6.7 Trial maps for the cost of a twist.** A transport map exact at one loop, with Jensen's inequality, gives at best a cost of order
1/g^2(L). A Coulomb phase has that as well.

**6.8 Convexity of log S_D in beta.** It would give the bound on the logarithmic slope at once. It is false in the scaling region, where
the exponent behaves like exp(-beta/kappa) and log S is concave.

**6.9 A gap on every thin torus does not exclude a Coulomb phase in 4D (ARGUED).** In a photon phase with SU(2) charges, on T^2 x R^2 the
winding of the photon and the winding monopole operator have dimensions e^2/pi and pi/e^2. The product is 1, so one of them is relevant and
the thin theory has a gap, exponentially small in the thin side.

**6.10 Analyticity in the size.** In the strip |Im log L| < pi/8, carrying small-box data to size L needs a precision of order
exp(-c (L/l_0)^4).

**6.11 Certified bounds on loop averages, fed into (E4).** log Z is the integral over beta of the mean plaquettes, and every torus with sides at least 4 obeys the same
loop equations and positivity conditions for loops of extent at most 3. So if these conditions confine the mean plaquette to an interval of width w(beta), then
int_0^beta w <= (1/120)/7776 = 1.07e-6 proves (E4) at u = 2 for that beta (useful up to beta about 2.1, GUIDE). Published certified intervals in 4D (Kazakov and Zheng,
arXiv:2404.16925) are about 1e-3 wide at beta = 3.2 to 3.6, with 343,851 loops. That is a thousand times too wide, and the method says nothing new at large beta. Not run. The general
reduction is on record (rows 754, 760, 767, 1326, 1498).

**6.12 Local loop constraints for excited states, or a Groenwall argument for the defect in beta.** FAILS: local constraints cannot tell one excitation from a finite density of them, and the
trivial rate is of the order of the volume.

**6.13 High-order improvement in place of a sharp speed.** See 7.1. The price is an infrared bound for an improved action. Finite-range improved actions lose reflection positivity. A blocked action
gives nothing new. Local changes of the action that are smaller than e^{-C beta} with C > 4/kappa = 10.8 do not change the continuum limit, but they cannot create a gap either (ARGUED).

**6.14 Dropped early, after a short look (ARGUED).** Schroedinger-functional twists (they need the frame of 6.5); a Lee-Yang
property in the masses of added fermions (true at beta = 0, unknown beyond, and its full form is equivalent to the gap); rigidity of torus data alone (excluded by free fields, section 4); zero-free discs
in beta (rows 677-696; nothing beyond 0.816).

**6.15 Excluding an infrared conformal theory by general principles (ARGUED).** After Theorem VT the alternative to a gap is a theory whose stress tensor stays visible at all scales. The general constraints
that I know (the a-theorem, absence of a tuned relevant operator, no continuous symmetry, the centre symmetry) leave at least free photons: Maxwell's theory has a = 62 in units of a real scalar, below the
186 of three gluons, and it has no relevant operator. Since C is not a symmetry of SU(2) gauge theory apart from gauge transformations, no selection rule forbids an operator that creates the photon either. So a
dynamical input is needed here too.

**6.16 Removing the loss in Corollary 2 by elementary means (FAILS; ARGUED).** One reading gives W(E)^2 <= e^{E t_0} S(t_0) for all E. Let X be the logarithm of the a priori bound divided by the reading; it is of order log t_0. A cutoff function with compact support in time can have a Fourier transform of size
exp(-s/(log s)^{1+e}). With such cutoffs the heavy states, up to energy X/t_0, are harmless at the time scale t_0 (log X)^{1+2e}, and the loss would be only a power of log log t_0. The step that fails is Lemma 6, from the vacuum vector to operators, for weights of this kind. At the energy E_1 where
the weighted norm is largest, the state that Lemma 4 has to treat has an energy of about E_1 t_0 (log X)^{1+2e} in units of the inverse size of the test function. Lemma 4 costs at least an exponential of this number, and the weight gains only e^{E_1 t_0}. For a general polynomial F the cost cannot be made less than
exponential, because of coherent states. The record's row 2576 optimizes over many scales and reaches the loss exp(-C (log t)^{1/2}). Section 3.7 says why only a monotonicity theorem is likely to remove it.

**6.17 Super Yang-Mills as an anchor for the pressure (FAILS; ARGUED).** For N = 1 super Yang-Mills with periodic gluinos the partition function Tr (-1)^F e^{-tH} in a box is an index, so the pressure of that theory vanishes at every scale. Give the gluino a mass M. At M = infinity the periodic pressure is the pressure of the pure
theory, so the f(t) of 3.6 is t times the integral over M of the change of the gluino condensate that is caused by the finite length t of the periodic direction. A bound on this integral at one t would be the missing input. I found neither a sign nor a bound. The integrand needs the measure of the interacting theory at every M, and for M much larger than 1/t it is the
change of tr F^2 with t, that is, the pressure of the pure theory again.

**6.18 The Gribov horizon as the missing reason (FAILS; ARGUED).** Every gauge field can be put into the minimal Landau gauge, where the Faddeev-Popov operator is not negative. For SU(2) this bounds the low momenta of the field at every coupling; for U(1) it says nothing (Dell'Antonio and Zwanziger; item P27 of gap-purity-mp-strategy-fable.md). So it
looks like the reason that section 0 asks for. The record set it aside because nobody knows how to get from it to gauge-invariant decay (row 1032, B9). It also says that the horizon excludes "the massless branch" beyond an explicit scale, at every coupling (gap-council-geom-fable.md, line 76). That is right for a gluon that does not interact, and wrong in
general. The bound holds for each single field configuration, so it holds just as well in SU(2) with five massless adjoint Majorana fermions. The two-loop beta function of that theory has a zero at alpha = 0.137, so one expects a weakly coupled theory without a gap. There the ghost propagator times q^2 grows like q^{-gamma} with gamma = 3 g^2/(16 pi^2), and the gluon
strength g^2 q^2 D(q) falls like q^{2 gamma}. Gribov's sum over the scales is then the integral of gamma e^{-2 gamma l} over l from 0 to infinity. It is 1/2 for every small coupling, below the critical value 1 (work/scripts/horizon_bz.py). So the gluon can stay inside the horizon and massless. No consequence that is drawn from the geometry of the gauge orbits
alone can give a gap; the measure has to enter.

**6.19 More light levels to reach a smaller box (FAILS as a way to save size; GUIDE).** Theorem FL allows any fixed number m of light levels, so one could hope that a smaller box is enough for larger m. In the gas model of 4.2 the side does not become smaller: 3.5, 3.7, 3.8, 3.8, 4.0 in units of 1/sqrt(sigma) for m = 1, 2, 3, 4, 8.
The levels of a box come in towers, and the ceilings of 4.3 fall faster with m than the tail of a tower. For m -> infinity the test turns into a condition on the pressure (row 23 of 3.7).

**6.20 Other ideas looked at late and dropped (ARGUED).** (a) A Tomboulis-type decimation with a parameter that keeps Z exact gives an identity for Phi, not a bound; the missing inequality is again a comparison valid at all couplings. (b) The a-theorem says that the flow goes down, not how fast; it gives no lower bound on the speed close to a fixed point, and a Banks-Zaks theory is one.
(c) SU(2) with fractional 't Hooft flux on a small two-torus, or a Higgs field that breaks SU(2) at a high scale in an asymptotically free theory, are under control at small size only. The way from there to pure SU(2) at a large size has a possible phase transition on it, and excluding this is the crux again.
(d) Yang-Mills theory in AdS_4 (row 1005; arXiv:2512.00150): the curvature radius takes the place of the box, and small radius is under control. Reaching a large radius is again the same step.

## 7. Smaller remarks (I do not claim they are new)

1. *Any finite speed is enough if the action is good enough (ARGUED).* In Theorem T of row 1332 the ultraviolet rate q is free. An action improved to
   order 2n has q = L^{-2n}, and the condition reads c < (1 + n/2)/kappa. The case n = 2 is in record/ym4d-exercise-1208/committee-snapshot/carbon/B-carbon.md, line 214. The price is an
   ultraviolet matching of that order and an infrared bound proved for the improved action.
2. *The sign of the trace anomaly gives (BDD-Delta).* This is Proposition MB with (MONO-Delta), gap-phys-seed.md line 357: if the mean plaquette action in the box is at most its infinite-volume value at all larger
   beta, then Delta(D;beta) <= Delta(D;beta') with beta' so large that D is a small physical box, where an ultraviolet bound (BASE-Phi) has to be supplied.
3. *An upper limit on the speed in the physical size is free (ARGUED).* Convexity in each side gives |L d_L Delta| <= 8 sup Delta. What is missing is a
   lower bound on the speed: nothing excludes a plateau.
4. *An unbounded datum (ARGUED).* Delta = (n_1+n_2+n_3+n_4-3) log 2 (plaquette Ising model at zero temperature) is the limit, as the temperature goes to zero, of data that satisfy the facts listed in 4.1.
   At zero temperature the top eigenvalue is multiple.
5. *Slab area law (PROVED).* On Z^2 x (Z/l)^2 let C be a rectangle in the infinite plane and W_C = (1/2) tr U_C. Multiply the links (x_1, x_2, y; 2) by a
   sign eps(x_1, x_2) that does not depend on y. Only the plaquettes in the (1,2) plane feel it. For each x_2 this is an Ising chain in x_1 with couplings of size at most beta l^2, given all
   other variables. So |<W_C>| <= tanh(beta l^2)^Area. It holds for U(1) as well and gives no gap.

## 8. State of the literature (searched on 2026-12-23)

- *Existence.* The [working-group assessment of 30 November 2026](https://ncatlab.org/nlab/files/YM-Mass-Gap-Status_2026-11-30.pdf) reports a Lean-verified construction of pure 4D Yang-Mills for every compact
  simple group, along chosen lattice families, a volume subsequence and a phase. It lists the gap as not claimed. I read the assessment and, in the release of 4 November, the statements listed in 3.5. I did not compile it.
- *Super Yang-Mills.* [arXiv:2612.20720](https://arxiv.org/abs/2612.20720) (Kai Xu, December 2026) claims a gap for N = 1 super Yang-Mills, conditional on the continuum theory
  and on operator identities. It says that its text was written by GPT; it is an unrefereed draft. I read sections 1, 3 to 8 and appendices C and E. I did not verify the identities.
- *2D models.* The posted proofs for O(4) and O(3) and [arXiv:2611.04908](https://arxiv.org/pdf/2611.04908) use the engine of 6.5.
- *Claims or partial results in 4D.* [preprints.org 202611.1282](https://www.preprints.org/manuscript/202611.1282) could not be read. A search summary says that it reduces the gap to one inequality between partition functions of two tori, as the brief does, and proves the inequality at strong
  coupling only (up to about beta = 0.36; the record has 0.816). [arXiv:2611.11534](https://arxiv.org/pdf/2611.11534) (Mihajlovic) has strong-coupling and finite-box bounds and says that a positive bound along a continuum construction is not established. Claims on
  PhilArchive and Zenodo and in arXiv:2506.00284 and arXiv:2606.19362 were not read, and nothing here uses them. [arXiv:2612.06189](https://arxiv.org/abs/2612.06189) has no theorem.
  [arXiv:2602.00436](https://arxiv.org/abs/2602.00436) concerns groups that contain the full circle of scalar matrices, so not SU(2).
- *Two newer manuscripts, known to me only through the record's scans of 21 and 22 December (library/prior/arxiv-scan-2026-12-21-astra63.md and -22-).* [arXiv:2612.30552](https://arxiv.org/abs/2612.30552) (Shabir, Gunara, Faizal) proves an exact blocking statement for reflected histories; its Wilson estimate is a hypothesis. A repository
  manuscript of 21 December claims existence and a gap for all compact simple groups; the scan (its section 2) shows by a small example that the slab bound it uses does not follow from its recursion. I read neither.
- *Around Theorem VT.* Two searches found no earlier theorem that derives a gap from a power law for the stress tensor. Related: [arXiv:2605.18640](https://arxiv.org/abs/2605.18640) (cost of preparing states by local operators, from modular
  theory; abstract read), [arXiv:1912.11102](https://arxiv.org/abs/1912.11102) (energy inequalities are not known to hold generally in interacting theories; abstract read), and
  [hep-th/9702056](https://arxiv.org/abs/hep-th/9702056) (Anselmi, central functions; abstract read).
- *Around null energy (read in part by Referees I and J, not by me).* [arXiv:1610.05308](https://arxiv.org/abs/1610.05308) (Hartman, Kundu, Tajdini) derives the positivity of averaged null energy from causality for interacting theories and says that the argument does not immediately cover asymptotically free ones.
  [arXiv:1605.08072](https://arxiv.org/abs/1605.08072) (Faulkner, Leigh, Parrikar, Wang) gets it from relative entropy. [arXiv:1810.05706](https://arxiv.org/abs/1810.05706) (Cordova, Shao) has the commutator rule (1490) of run 2456, with an assumption on the operators that may appear; [arXiv:1703.10656](https://arxiv.org/abs/1703.10656) (Casini, Teste, Torroba) agrees with it. Run 2456 argues by hand and without that assumption.
- I found no proof of the gap for SU(2) at all couplings.
- *Added 29 December 2026 by the lead: two results next to Theorem VT that the searches above missed.* Nazeeh Abdul-Hadi, From the energy density to the full vacuum gap (preprint, public since 12 December 2026), and a research note of 12 December 2026 by the account Magicalliuning,
  prove m <= M <= 2m, where m is the lowest energy above the vacuum and M the lowest energy in one component of the stress tensor, each under its own hypotheses. They start from an empty interval or an exponential rate, VT from a power law. The proofs have not been compared in full. Links and the scope of the reading: SOURCES.md, section 2. Cite both beside VT.

## 9. What I read, and the duplicate check

In full: next-plan-2583-astra63.md (lines 1-175 twice), gap-obstruction-inventory.md, cmtev-skeleton-r1.md, opus56-free-a.md,
opus56-approaches.md, opus56-attempt.md, prior/gap-2don-proofs-read-opus.md, prior/gap-gauge-stiffness-read-opus.md,
prior/gap-o4-pinned-cell-read-opus.md, gap-pinned-cell-gauge-max.md and the five tools. Nearly in full: opus56-free-b.md, gap-r8-loop-consumer-fable.md.
In part: gap-seed-shape.md, gap-shrink-box-fable.md, gap-compact-rigidity-max.md, plan-2583-R-astra63.md, plan-2583-X-carbon-check.md,
B-carbon.md, gap-ac-lat.md, opus56-largen-attack.md, gap-afield-b-max.md, gap-crux-exercise2-max.md, gap-crux-carbon3.md, gap-skeleton-max.md, gap-phys-seed.md, critic141.md, math-tools/INDEX.md,
FINISH.md, and the head or the result line of many other files. In a later pass, for the table in 3.7: rows 2453 to 2585 of FINISH.md on these lines, plan-2569-P-astra63.md (most of it) with the verdict of its check, check-november-pressure-carbon.md (part), next-plan-2524, next-plan-2533 and next-plan-2569 (the decision
sections). In the last pass, for 3.7 and section 4: FINISH.md, rows 2176 to 2194, 2456, 2466 to 2480 and 2569 to 2579; opus56-free-b.md, sections 9 and 10; cmtev-skeleton-r1.md, lines 80 to 112; solution.md of row 2466 and the notes joint9, single138, scalar140p, polynomial and critic141 of the Astra thread (statements only). **The big build files:** ym4d-fresh-attack-b-astra63/build.md (run 2467, 15,104 lines), sections A-C, E, I, J, N.1, W, X, AL to AY, BC, BD, BN to BR, parts of BS to CF, the end of GC and GD, the headings of the rest, and CHECKPOINT.md of the same run;
ym4d-fresh-attack-astra63/build.md (run 2453, 56,197 lines), the opening, sections 576, 578, 592 to 595, 1005, 1053, 1054, Theorems 142, 144, 479 and 499 with their proofs, and the statements named in 3.7 and 4.3; ym4d-method-transfer-astra63/transfer.md (run 2456, 54,255 lines), the summary (lines 1 to 625), parts CXXIV, CXXV, CXXVII, CXXVIII, CXXXVIII to CXL, CCXLI to CCXLIII, CCLXXXVI to CCXCVII (lines 34126 to 35563; most of the proofs),
CCCI to CCCXV (lines 35850 to 37230), CCCXLVI to CCCLII, CCCLXI to CCCLXIV, CDXXVII, the statements of every row of 3.7, and parts of others;
transfer.md of run 2463, Theorem 36. In _releases/OpenAI-YM-20261104: README, NOTES, the files in lean/YangMills
that state the public theorem, and the internal files named in 3.5. Not read: most of these big files, most of _astra-thread and _releases. So more
duplicates are possible, and more unreported results as well.

Ideas of mine that were already there:

| Idea | Where it is | Status there |
|---|---|---|
| Commutator bootstrap without supersymmetry | Theorem J, Theorem 1019, transfer.md CXXVII (see 3.0) | proved there, unrefereed |
| A gap from one vacuum two-point function, and from one distance | Theorem AQ of run 2467; (1698) to (1704) and (2411) of run 2456; Theorem 1049 of run 2453; row 2576 (see 3.7) | proved there; only row 2576 has a check on file |
| A gap from a small pressure at one low temperature; such a bound is weaker than Phi <= 1/100 | Theorems 1022, 1662, 1731 of run 2453 with row 2480; (2410) of run 2456; BN to BR of run 2467; earlier, as a seed in one box, item Q4 of gap-phys-seed.md (line 195) and (N-phys) of row 1161 | conditional; the pressure bound itself is open everywhere |
| Purity test on one box shape | critic141.md section 2 | proved there |
| A growth inequality that turns one small box into a gap at all sizes | (1957) and, sharper, (2036) to (2044) of run 2456; (E2), (E3) in free-b, section 9; rows 705 and 707 | proved there; 4.4 is a write-up with better numbers |
| Finitely many light levels are harmless | Theorems 142 and 479 of run 2453; (2064) to (2115) of run 2456 | proved there; refereed here (4.3) |
| The same in other forms | Theorem 144 of run 2453 (the continuum); (22), (63) of row 2466; joint9.md | proved there; no check found |
| A gap is stable under small changes, because a one-box or one-distance criterion is a strict inequality | Theorem CRIT (a) of row 709, Proposition CB of row 1008 | proved there; the continuum form is Corollary 4 |
| A gap from the strong-coupling side up to beta = 17/20 | (2008) to (2018) of run 2456 | proved there; refereed here, one repair (4.5) |
| 4D gauge theory against the 2D chiral model | (DF2), row 669, B8 | open |
| No zeros of Z near the real beta axis gives the gap at every beta | rows 677-696 | open input |
| Certified loop averages as a seed | rows 754, 760, 767, 1326, 1498 | far too expensive |
| Rewrite SU(2) with an exact global non-abelian symmetry, then run the 2D engine | row 1016 | ten families tried, none works; its cross-check calls the route "unresolved, not closed" |
| Anisotropic 2+2 lattice, decoupled 2D O(4) sheets | rows 1053, 1066, 1069 | no 4D continuum limit inside the proved region |
| Compactness: no gap implies a scale-recurrent limit, then exclude it | row 1017, Theorem CR | the exclusion is equivalent to the gap |
| Finite-size criteria for frustration-free dynamics | row 1032 | done |
| Joint analyticity of the torus partition function in the sides | gap-mini-seed2-fable.md L83, cube-attack-2567-carbon.md L239 | does not help (6.10) |
| Large N in one box | row 2535 | stopped by its own rule |
| One decimation step (MK-Phi)_b | opus56-attempt.md | open (6.4); its tree-level check is section 5.1 there |
| Sign of the trace anomaly (MONO-Delta) | gap-phys-seed.md | open; false for the ordered Ising model |
| Flux split and a seed in the even sector | row 737, free-b Theorems N and D | no gain in size |
| Thin twisted torus, fractional instantons, transverse spreading | gap-crux-exercise2-max.md, gap-brainstorm-max.md L655, gap-mini-solve-j-fable.md | open |
| Colour frames and the adjoint Laplacian gap | Lemma FR, Lemma MASS, gap-mini-free-fable.md 3.5 | no-go for direct-cost twists |
| Nonlinear diamagnetic inequality, decay uniform in the background | gap-crux-carbon3.md, Theorems 2.1-2.3 | refuted in 2D and 3D |
| Gap or tension on small thin tori, uniform in the cutoff | row 2453, free-b Theorems W and S | proved there; growing the thin side through 1/Lambda is the crux again |
| Ceilings for one-box criteria | row 705, section 4; free-b, section 7 | see section 4 for my addition and the referee's |
| Pure SU(2) at theta = pi as a control theory | gap-assume-opus.md item 72, gap-measured-assumptions-opus.md a10 | known |

Control theories that an argument must fail on, all on record: U(1) at weak coupling; a product with a massless factor; SU(2) with an adjoint
Higgs field; SU(2) with two adjoint fermions; SU(N >= 5) on the Wilson axis (bulk transition); the mixed fundamental-adjoint action; pure
SU(2) at theta = pi; the finite groups Q_8 and 2T; five dimensions.

## 10. A version that uses translations only (PROVED; superseded by section 3)

This was my first theorem. A referee found the proof correct. The iteration with the translation charge alone is Xu's; mine is only the energy bound (EB) below in the place of his supersymmetric input. The version avoids rotations and boosts, and pays with (EB), which is a second unproved
input for interacting theories (it is not known in general: even one-sided quantum energy inequalities are not). For Poincare covariant theories section 3 is stronger in every respect. I keep it
because (EB) shows what a bound for small momentum transfer has to deliver when no rotation charge is available.

*Setting.* U(x) = exp i(x^0 H - x.P) as in 3.1, joint spectrum in |P| <= H, unit vector Omega invariant under translations. No clustering and no uniqueness of Omega is assumed. DD_0 is the union of the ranges of the P_E.
p_mu, mu = 0,...,3, stands for T_{0 mu}. For every E there is a bounded self-adjoint p_mu^E on the range of P_E with P_E p_mu^{E'} P_E = p_mu^E for E < E'. Put p_mu^E(x) = U(x) p_mu^E U(x)^{-1} and
tau_E = max_mu ||p_mu^E||, which is nondecreasing in E. For a Schwartz function f let p_mu(f) be the quadratic form on DD_0 that equals the integral of f(x) p_mu^E(x) d^4x on the range of P_E.

*Hypotheses at an energy e > 0, with constants K >= 1 and m >= 4.*

- **(F)** tau_F <= K (F/e)^m e^4 for all F >= e.
- **(EB)** Fix a smooth g on R^4 whose Fourier transform is 1 for |k| <= 1 and 0 for |k| >= 2, and put g_s(x) = s^4 g(s x).
  For e/2 <= E <= e and 0 < s <= 3E: || int g_s(x) p_mu^E(x) d^4x || <= K s^3 E.
- **(Q)** With f and f_R as in 3.1 and Q_mu^R = p_mu(f_R), for every R > 0:
  - (Q1) If h in C_c^infty(R^4) is real and supported in |t|+|x| <= R, then i[Q_mu^R, p_nu(h)] = - p_nu(d_mu h) as forms on DD_0.
  - (Q2) There is a set AA of bounded operators such that the span of the vectors A Omega is dense, every A Omega lies in the
    domain of H, and for each A in AA there is R(A) with
    <Q_0^R psi, A Omega> - <A* psi, Q_0^R Omega> = <psi, H A Omega> up to a factor i^{+-1}, for all R >= R(A) and psi in DD_0.

(EB) says: a state of total energy E, seen through a window of size 1/s, has energy and momentum density at most K s^3 E. Vacuum
fluctuations of size s^4 are covered because s <= 3E. Under (EB) the vacuum expectation of p_mu vanishes (let s -> 0). That Q_mu^R maps DD_0 into the
Hilbert space, so that the products in (Q) make sense, follows from (F) and Lemma 5 of section 3 (its proof applies to p_0 as well).

**Theorem ST.** For all K, m there is eps_0 > 0, depending only on K, m and the fixed functions, such that
the hypotheses at e together with **tau_e <= eps_0 e^4** imply that H has no spectrum in (0, e/2).

(In this proof eps_0 is at most about 1e-38 at K = 1, m = 4, and 1e-25 for the best m; for comparison, a free massless scalar field has tau_E/E^4 at least 1/(16 pi^2) = 0.0063. Referee's numbers.)

*Proof.* C_1, C_2, ... depend only on K, m, the integer N = max(18, ceil(2m)+1) and the fixed functions. The filter bound (Lemma 5 of section 3) reads: for 0 <= E < F < F',
|| P_E p_mu(f) (P_{F'} - P_F) || <= C_1 (F-E)^{-N} ||d_t^N f||_1 tau_{F'}.

**Step 1 (the commutator).** For E <= e let G(E) = max_{mu,nu} || d_mu p_nu^E(0) ||, the derivative of x -> p_nu^E(x) at 0. It
exists in norm because H and P are bounded on the range of P_E. Claim: for e/2 <= E' < E <= e and R > 0, with delta = E - E',

  (1)  G(E') <= 2 ||f||_1 R^3 tau_E^2 + C_2 R^3 (R delta)^{-N} e^8.

Take h_r >= 0 smooth, with integral 1, supported in |t|+|x| <= r <= R. On the range of P_{E'}, (Q1) gives
int h_r(x) d_mu p_nu^{E'}(x) d^4x = i[Q_mu^R, p_nu(h_r)]. In both products insert 1 = P_E + sum_{j>=0} Pi_j between the factors,
with Pi_j = P_{2^{j+1}E} - P_{2^j E}.

- The P_E term. ||f_R||_1 = R^3 ||f||_1 and ||h_r||_1 = 1, so each product is at most R^3 ||f||_1 tau_E^2.
- The Pi_j term. By the filter bound, ||P_{E'} Q_mu^R Pi_j|| <= C_1 (2^j E - E')^{-N} R^{3-N} ||d_t^N f||_1 tau_{2^{j+1}E}. Here
  2^j E - E' >= 2^j delta. The other factor is at most tau_{2^{j+1}E}. Since e <= 2^{j+1}E <= 2^{j+1}e, (F) gives
  tau_{2^{j+1}E} <= K 2^{(j+1)m} e^4. The sum over j of 2^{-jN} 2^{2(j+1)m} converges since N >= 2m+1.

The bounds do not depend on r. Let r -> 0. This proves (1).

**Step 2 (small and large momentum transfer).** For e/2 <= E' <= e and 0 < s <= 3E',

  (2)  tau_{E'} <= K s^3 E' + (C_3/s) G(E').

The first term is (EB). For the rest write 1 - ghat(k/s) = sum_nu k_nu [(1 - ghat(k/s)) k_nu/|k|^2], with |k| the Euclidean length.
The function (1 - ghat(k)) k_nu/|k|^2 is smooth and is k_nu/|k|^2 for |k| >= 2. Its inverse Fourier transform decays faster than any
power at infinity, and near 0 it is O(|x|^{-3}), which is integrable in R^4. So it is in L^1, and by scaling the version with s has
L^1 norm C/s. Therefore p_mu^{E'}(0) - int g_s p_mu^{E'} is a sum over nu of convolutions of d_nu p_mu^{E'} with kernels of L^1
norm C/s. (All these functions of x have Fourier transform supported in a fixed compact set, so the identity may be checked there.)
This proves (2).

**Step 3 (iteration).** Put E_n = (e/2)(1 + 2^{-n}), lambda_n = L 4^n with L >= 1, R_n = lambda_n/e, t_n = tau_{E_n}/e^4 and
g_n = G(E_{n+1})/e^5. Then E_n - E_{n+1} = e 2^{-n-2}, and (1) becomes

  g_n <= 2||f||_1 lambda_n^3 t_n^2 + C_2 lambda_n^3 (L 2^{n-2})^{-N}.

In (2) take E' = E_{n+1} and s = r E_{n+1} with 0 < r <= 1. Since e/2 <= E_{n+1} <= e, t_{n+1} <= K r^3 + 2 C_3 g_n/r. With
r = g_n^{1/4}, allowed if 0 < g_n <= 1, this gives

  (3)  t_{n+1} <= (K + 2C_3) g_n^{3/4}.

If g_n = 0, let r -> 0 and get t_{n+1} = 0.

Claim: with c small and then L large (depending only on K, m and the fixed functions), t_0 <= c L^{-9/2} implies
t_n <= c L^{-9/2} 2^{-9n} for all n. Suppose it holds for n. Then

  2||f||_1 lambda_n^3 t_n^2 <= 2||f||_1 c^2 L^{-6} 2^{6n-18n} = 2||f||_1 c^2 L^{-6} 2^{-12n},
  C_2 lambda_n^3 (L 2^{n-2})^{-N} = C_2 4^N L^{3-N} 2^{(6-N)n} <= C_2 4^N L^{3-N} 2^{-12n}, because N >= 18.

If C_2 4^N L^{9-N} <= 2||f||_1 c^2, then g_n <= 4||f||_1 c^2 L^{-6} 2^{-12n}, and (3) gives

  t_{n+1} <= (K + 2C_3)(4||f||_1)^{3/4} c^{3/2} L^{-9/2} 2^{-9n}.

This is at most c L^{-9/2} 2^{-9(n+1)} if (K + 2C_3)(4||f||_1)^{3/4} c^{1/2} <= 2^{-9}. Choose c <= 1 so small that this holds and
4||f||_1 c^2 <= 1 (so that g_n <= 1). Then choose L so large that C_2 4^N L^{9-N} <= 2||f||_1 c^2, which is possible as N >= 18.
Put eps_0 = c L^{-9/2}. Since E_n decreases to e/2 and tau is nondecreasing, tau_{e/2} = 0.

**Step 4 (conclusion).** Let 0 < d < e/2, let psi be a unit vector in the range of P_d, and let A be in AA. By Step 3,
P_{e/2} Q_0^R psi = 0. By the filter bound with shells starting at e/2,
|| Q_0^R psi || <= sum_{j>=0} C_1 (2^j e/2 - d)^{-N} R^{3-N} ||d_t^N f||_1 tau_{2^j e}.
The sum is finite by (F), since N > m, and R^{3-N} -> 0. So Q_0^R psi -> 0 as R -> infinity. The same holds for Omega in place of
psi. Now (Q2) gives <H psi, A Omega> = 0 for all A in AA. The vectors A Omega have dense span, so
H psi = 0. So the range of P_d is the kernel of H for every d < e/2, which is the statement. QED

**(EB) holds for free fields (PROVED for the scalar field).** For the free real scalar field of any mass M >= 0 in four dimensions, with p_mu the Wick-ordered canonical T_{0 mu},
(EB) holds for all E > 0 and all s > 0 with a universal constant K.

*Proof.* Let b_k be the annihilation operators with [b_k, b_{k'}*] = delta(k-k') and w = sqrt(k^2 + M^2). Then p_mu(0) is an
integral over k, k' of B(k,k') b_k* b_{k'} plus half of D(k,k') b_k b_{k'} + h.c., and |B|, |D| <= c sqrt(w w'): the terms are
products of w, k_i or M from each factor, divided by 2 sqrt(w w'). The window multiplies the kernels by ghat(transfer/s), which is
bounded and vanishes when |transfer| >= 2s. For the first term the transfer contains k - k', for the second it is -(w+w', k+k').
First term, for phi, psi in the range of P_E: its matrix element is at most
C int int_{|k-k'|<2s} sqrt(w) ||b_k phi|| sqrt(w') ||b_{k'} psi|| <= C (4 pi/3)(2s)^3 <phi,H phi>^{1/2} <psi,H psi>^{1/2} <= C' s^3 E,
by the Cauchy-Schwarz inequality. Second term: the kernel vanishes unless w, w' < 2s, so its norm on psi is at most
C (int int_{w,w'<2s} dk dk')^{1/2} (int int w w' ||b_k b_{k'} psi||^2)^{1/2} <= C' s^3 ||H psi|| <= C' s^3 E, because
||H psi||^2 = int int w w' ||b_k b_{k'} psi||^2 + int w^2 ||b_k psi||^2. The adjoint term has the same norm between P_E and P_E. QED

With s = 3E this gives (F) with m = 4 for every mass, with one K. For Maxwell's theory the kernels have the same size and the proof is the same. For fermions one splits off the modes with w <= 6s, which contribute at most C s^4 (ARGUED).

*What the energy bound must give.* With s^a E^{4-a} in place of s^3 E in (EB), the step is t <= C t^{2a/(1+a)}. That is better
than linear exactly when a > 1. With a filter in energy transfer alone, as on a lattice with continuous time, free fields give a = 1 (ARGUED), the marginal case. With the rotation charge of section 3 no such bound is needed,
because the commutator [B_ij, p_i] = p_j returns the density itself and not its derivative.

## 11. Referee reports and second passes

Fresh subagents refereed this file and the results of the record on which it leans. None had seen my reasoning. Each was told to look for the first step that does not follow, and to compute what could be computed. Their
reports and scripts are in work/referee/, together with the frozen texts they read. The referees are language models of the same family as I am. So this is a second look, not an independent review by people.

**Report A (refA.md), on the first version of section 3, now section 10.** No failing step in the proof. Its main objection was the claim of novelty: the same bootstrap is in the record
three times. That was right, and the claim is gone. It also found that a second input, the polynomial energy bounds, had not been listed as unproved, and that the version with the rotation
charge is better. This led me to the record's Theorem AQ and to the present section 3.

**Report B (refB.md), on sections 2, 4, 5, 6 and 7.** Lemma P and Proposition W hold; the referee re-derived both and recomputed the table in 4.2 with its own program. It found these errors, all corrected:
the drift of a free photon in the saturation-entropy tool is positive, not zero; two wrong constants in 6.1; the window-energy row of 2.2; the value of the Weyl sum at r = 1.5; a wrong lemma name in 6.5;
the status of the datum in 7.4 and of the two-vacua datum in 4.2 (the repaired datum there is the referee's); the first form of (CD_c), which was not well posed; the claim that the rate of the 2D mass is missing. It found that credits were
missing: critic141.md, (DF2), free-b section 7, Proposition MB, and the open input (UNIV-K). It repeated the simulations of 5.3 with its own programs: my estimator was biased and my 4D values for three groups 2 to 3% too high, but the outcome holds, now for all types of closed subgroups of SU(2).

**Report C (refC.md), on section 3 as it stood before Corollaries 2 and 5 and before 3.6 and 3.7.** No failing step in the proofs of 3.2 to 3.4. It re-derived every lemma and tested the lemmas numerically. It corrected the credits (the last step of the proof is Xu's), a remark on clustering in 3.1, the
hypotheses quoted from the record's section AR, and three overclaims in 3.5. It counted the threshold: log(1/eps_5) is at least 2*10^27. It considers the limit of p along each ray in Lemma 4 the weakest step, because there every field of the family must satisfy (G).

**Report D (refD.md), on Corollaries 2 to 6 and on 3.5, 3.6 and 3.7.** The corollaries hold. The first step that did not follow was the definition of the pressure f in 3.6: the source proves its inequality (C) only along the volumes of one limit, and I had taken all volumes. The repair is one sentence and is made. Lemma B was on record and not credited, and its title claimed too much. My first map
in 3.7 was incomplete: at least ten criteria were missing, among them one that is better than my Theorem TP. The present map of 23 rows is the result.

**Report E (refE.md), on the sharpest criterion of the record, (2366) to (2412) of run 2456.** No failing step. The verdict is conditional on six hypotheses, H1 to H6 (listed in 3.7). It tested the operator identities on free fields to between seven and fifteen digits.

**Report F (refF.md), on section 4.3.** Theorem FL and Corollaries N and C hold, no step fails. But my text around them claimed too much, and the referee was right on each point: for m = 1 the test is not weaker than Phi <= 1/100; there are far lower ceilings than the ones I had given (Proposition W2, now in 4.1); the first form of (FL-crux) did not say at which couplings the test is
asked for; and Theorem 479 of run 2453 already contains the case of cubes. All this is corrected. The referee then compared the corrected text with its report and found seven smaller points, which are corrected too.

**Report G (refG.md), on run 2456's proof of a gap for 0 <= beta <= 17/20.** One displayed inequality, (1965), is false as printed, with a small counterexample. The referee proved a corrected version that serves every later use with the same constants (4.5; I checked this proof by hand, and Referee K did too). It recomputed the finite counts and the constants with its own programs and found no other error.
It also ran the 38 Lean files of that part again without error (they cover finite arithmetic only), and it compared the main intermediate bounds with a simulation. All of them hold there with room to spare.

**Report H (refH.md), on the inputs of Report E.** It compared the hypotheses H1 and H3 to H5 with the statements that are proved in Lean. *October release:* nothing that the chain uses goes beyond what is proved there. Two inputs are proved in the release but are not part of its main exported statement; the report names the lemma that contains them. *November release:* the bound of the stress
tensor between energy cuts, and the constant common to all phases, are not in the public statement, but the same lemma is in that release too. H2, the operators of null energy, has no counterpart in Lean at all; it is hand work of run 2456. Nothing was compiled.

**Report K (refK.md), on 4.4, on the repair in 4.5 and on Proposition W2.** No failing step. It re-derived Proposition G, proved all lines of its table again with a program that uses integers only, and gave shorter routes, which are now printed. It tested the repaired inequality on 120,000 sets of weights with exact partition functions. It corrected two sentences next to
the proofs: that a condition of this kind fails for every gapless theory follows from Proposition G and not from W2, and the constant 1/18 in (E3) is not quite reached by the table.

**Report I (refI.md), on the sign of null energy and the operators on a null plane, (1241) to (1347) of run 2456.** No failing step in 107 displays, all recomputed by hand. One printed statement, the second one in (1259), is false by a factor Q^2; the run corrects it itself, and nothing uses it. One input was not listed where it is used, the price of a product minus one field for arbitrarily many copies; it is proved in both releases. The referee tested the detector on free fields. It names the expansion (1256) as the weakest step.

**Report J (refJ.md), on the commutator rule (1490), the strict power (1576) and the contact term (2157).** All three hold; the factor 2 and the coefficient -4 are right. Two displays need a correction, (1551) and (2166) (see 3.7); the arguments do not change. The coefficient was tested on free fields and, for the case that free fields do not reach, in models with finitely many particles, in exact arithmetic and with controls that must fail.

**Report L (refL.md), on the whole file (version 10), by a referee who was asked to break it.** No failing step in any proof marked PROVED. The first statement that was false as written was a side remark in 4.4 (that the constant 1/18 in (E3) needs T divisible by 3 or 4); it holds for every T >= 3. The one real gap was in the sharper test of 4.4: I had marked it PROVED, but its last step rested on certificates that I had not read.
The referee gave a complete proof, now in 4.4, and extended the range from n >= 12 to n >= 7. I checked that proof line by line and repeated its finite part with my own program (work/scripts/fold_threshold_proof.py). The other points were overclaims in Section 0 (conditions left out in items 2 and 3 and in the row of Theorem VT), the mark of 4.5 (the proof is in another file, so CITED), a missing route in 4.5, and a few numbers. All are corrected.
The referee also derived the whole proof of 4.5 a second time, with its own counts. Its three weakest places: rows 10, 11 and 20 of 3.7 (null energy); the step from the abstract theorems to Yang-Mills, which was read and not compiled; the long numerical chains with small margins.

*Second passes, by me.* (i) I checked the record's chain AL-AQ step by step before rewriting it, and found no failing step. (ii) After Report C I added Corollaries 2 and 5, shortened the proof of Corollary 4 accordingly, tested the algebra of Corollary 2 numerically (work/scripts/one_distance_check.py), checked the hypotheses for
Yang-Mills in the November release (table in 3.5), and wrote 3.6. (iii) I then searched the three big files of December again and found that the forms with one distance and one temperature are on record, partly stronger and partly checked. So 3.0, 3.5, 3.6, section 0 and section 9 were rewritten, and 3.7 was added.
(iv) After Reports D and E I rebuilt 3.7 and read the record's lattice criteria again; this gave 4.3. (v) After Report F I recomputed its ceilings with my own program, corrected 4.1 to 4.3, and wrote 4.4 with new routes. (vi) After Reports G and H I checked the repair in 4.5, rewrote section 0, and read the whole file once more against itself. (vii) While Reports I and J were running I re-derived the sharper fold test at the end of 4.4 and recomputed its finite parts. Then I read the whole file again, from the first line to the last. (viii) After Report L I checked its corrections one by one, with my own programs where they are numbers (work/scripts/referee_L_routes.py), and made them.

## 12. What is weak or unchecked, and the next step

*Weak or unchecked.*
1. **The input is missing.** No criterion of section 3 or 4 is verified for Yang-Mills at large beta, and each is in the end equivalent to the gap, up to the size of the box or the scale. So these are better forms of the question and not an answer.
2. The thresholds in section 3 are absurdly small: eps_5 is below exp(-2*10^27), and Referee L's fuller count gives exp(-4*10^56). No numerical test of these criteria is possible with the present proofs. The threshold of the sharpest criterion (row 10 of 3.7) is not computed. For numbers, the one-box criteria of 4.2 and 4.4 are the usable ones.
3. For Yang-Mills everything in section 3 rests on the constructions of October and November. I read the statements of the Lean files; I did not compile them and did not read the estimates behind the polynomial bound (N). For 3.6 it rests also on sections AT to AW and BN to BR of run 2467; Report D followed the proof of the one result that I use, (C), and nobody has refereed these sections as a whole.
4. The sharpest criteria in 3.7 rest on the calculus of null energy operators in run 2456 (hypothesis H2 there) and on the long hand argument (1256). Reports E, I and J read these parts, and I and J recomputed them; no step fails. But there is no machine check, all readers are models of one family, and the earlier sections of the run that enter, (813), (909) to (921), (936) to (943), (1111) and (1158) to (1160), were read and not re-proved. Row 20 rests also on facts about SU(2) on finite tori that come from unrefereed statements (H6).
5. In 4.5 I rely on Reports G and L for everything except the repair. The printed constants there are tight (0.0081212 against 0.00813), and the hand steps with the most weight have no machine check.
6. The simulations of section 5 are small and serve as orientation only. Section 5.4 has not been refereed.
7. I read a small part of the largest files of the record. I found important results there late, at least five times. More of them are possible.
8. Statements marked ARGUED or GUIDE were not refereed to the standard of a proof.

*Next steps I would try, in this order.*
1. **Look for a Yang-Mills input that makes one of these numbers small.** This is the crux, and I have no candidate that I believe in. The input must fail for a photon and for a Banks-Zaks theory. The two directions that I would still try: a comparison inequality for the exponential weight that uses the dimension (attack A4, section 5; 5.4 shows that a proof valid for all weights cannot exist), and a computation with
controlled errors that crosses the factor of about ten in the length (section 0), aimed at S(2d;(3d)^3) <= 0.0086 or S(3d;(4d)^3) <= 0.0045 of 4.4. These are the smallest boxes with a proved explicit threshold that I know, with sides of about 3.4 and 3.3 in units of 1/sqrt(sigma) (GUIDE).
2. **Let the plans use the better targets.** Rows 9, 10 and 20 of 3.7 are weaker conditions than the (8.2) of row 2576 that the plans use now, and 4.4 is weaker than Phi <= 1/100. For the October construction the inputs of rows 10 and 11 match what is proved in Lean, except for the null-energy part, which is hand work. For the November construction one would cite the lemma named in Report H, or add the cell bound and its common constant to the exported theorem.
3. Have sections 859-908 of run 2453 refereed, on which the checked Theorem 1731 depends (row 16 of 3.7).
4. Improve Lemma 4. Its constant exp(C K^3 log K) comes from analytic continuation over the distance K. It cannot become better than exponential in K, because of coherent states. For a threshold that can be written down one needs exp(C K) there and a much smaller K in Lemma 6 as well (Report L). A part of this is on record: part CCXLI of run 2456 continues over a short time and not over a long distance.
With a constant of about 10 in its estimate (1685) I count log(1/eps) between 10^7 and 10^9 there (GUESS; that constant is not computed).
5. If somebody wants a higher strong-coupling end: the box 4^3 at time 2 with the threshold 0.0275 (end of 4.5). This would not help the crux.
