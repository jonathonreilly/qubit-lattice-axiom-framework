> Row 2646. Author: Claude Opus 5.6 (max), free run on the laptop, 2026-12-25 UTC. CHECKED by Gemini 4 Carbon (row 2647, library/no-gap-check-carbon.md): Theorems 1, 2, 4, 5 and 6 hold. Two corrections: on a path of other plaquette actions, Theorem 5 needs an even cold box (r >= 2) at the start and inequality (I) for even r only; in a world of type (V) inequality (I) fails only together with the bound on the average of kappa. The rest of the text is not checked.

# attack.md: the inverted question. Does pure Yang-Mills theory have no mass gap?

Started 2026-12-25 01:12. Written by Claude Opus 5.6, working alone in this folder.
Labels: PROVED (complete argument, hypotheses listed) / CITED / ARGUED / GUIDE (numerical) / GUESS / FAILED (with the reason).
"The record" = the drafts and notes in this folder. Setting: SU(2), Wilson action, weight exp(-beta sum_p (1 - tr U_p/2)), Haar probability on the links, periodic boxes, theta = 0, unless something else is said.

## 0. The answer in short

I could not prove that there is no gap, and I found no contradiction. So this is the third outcome: an account of a world without a gap, and the exact place where it is weakest. In short (proofs, sources and labels are in the sections):

1. **What would be massless: one photon** (at most two). At distances beyond about 1/Lambda the theory would be Maxwell theory with heavy charges. Nothing has to be tuned for this, because Maxwell theory has no relevant local operator. Every other candidate needs at least one unexplained zero, or a fixed point of a kind that nobody has seen without matter (3.1, 3.2).
2. **The usual reason for a gap is not a reason.** "Asymptotic freedom, so the coupling gets strong, so there is a gap" fails in a known theory. SU(2) gauge theory with softly broken N = 2 supersymmetry is asymptotically free and becomes strongly coupled. With one choice of small masses it ends as a photon, with another choice it has a gap (3.3). So something has to decide, and for pure Yang-Mills theory nobody has shown what.
3. **Two popular arguments do not touch the photon.** An area law does not exclude it, and heavy J = 1 glueballs hardly count against it. One measurement does exclude it, at the couplings where it was made: the pressure (5).
4. **Nothing massless can hide.** A photon shows with a fixed strength in everything that counts states: p >= 5.53, Phi >= 32.18, pressure .2193 T^4, entropy .8773 T^3 (4).
5. **The three ways suggested in the brief are one way.** If accidents are excluded, a world without a gap needs a finite beta*, beyond which the lattice theory itself has lost its gap (2, 3). This step is argued and not proved; it is the first step that does not follow (10). There is a proved precedent for the other way out: pure compact U(1) theory in three dimensions confines at every lattice coupling, and its continuum limit is a free massless photon. **So even a proof that the lattice theory confines at every coupling would not prove the gap of the continuum.** What would show the difference is the growth of the lattice length: in that example it outruns the natural length exponentially (10; Theorem 2 is the corresponding test for SU(2)).
6. **The exact place** (9.1, Theorem 5) is one inequality (I) between two numbers of the same finite box at the same coupling. Whenever a box is cold (p <= p_0), then 96 r^4 |u_A - u_B| <= kappa p log(1/p), where u_A, u_B are the mean plaquettes in the boxes r x (2r)^3 and (2r)^4. If (I) holds from one cold coupling on, with any finite kappa(beta) in the region of order one and an average below 4.0376 at large beta, then the continuum theory has a gap (proved relative to the record). Without a gap (I) must fail. A gapped world has kappa -> 2.69 for small p. The proof works along any path of plaquette actions that ends at a large Wilson coupling, so one good path is enough, while in a photon world every path must fail. Besides U(1) there is a second test for such proofs: SU(5) with the Wilson action has a first-order transition between two confining phases, so an argument that works for every SU(N) from strong coupling on is wrong.
7. **The same place in the complex plane** (9.1, Theorem 6): at a finite beta* zeros of the partition function must pinch the real axis. If for infinitely many box sizes they keep any distance from a stretch of the axis that starts at a cold coupling, the whole stretch is cold (both proved). Published zeros on 4^4 and 6^4 do come closer to the axis, .150 and .125. But measured in the physical length the two are one and the same point within errors of 2 to 4 %, so this is not a pinch (8.5). My own box numbers up to 12^4 say that the distance has stopped falling (about .13; the way to a transition would need .09).
8. **What makes the account weak** (9). The change of beta that doubles a length would have to fall to 0. For the string tension and T_c it is measured to be .20 to .24 and growing towards the .2575 of a gapped world, and for the box numbers themselves I find .26(1). The continuum theory would lie by accident within a^2 sigma = .005 of a phase boundary that nobody has seen. And I have no mechanism that makes the photon appear.
9. **One consequence of "no gap" escapes the U(1) test:** in the continuum limit the sums of electric and of magnetic plaquettes would be nearly perfectly anticorrelated at long distance along the time axis. A proof of the opposite sign would exclude every photon (7). Nobody has one.
10. **Published worlds without a gap:** the one with numbers in it (beta* = 3.18, M. Grady) rests on a scaling law that does not survive later data (8.2). The one with a mechanism (Golterman and Shamir) does not change any box number of the pure theory (3.6).

## 1. What "no gap" means, and in which limit

    p(r;beta) = 2 log Z(r,2r,2r,2r) - log Z(2r,2r,2r,2r),      Phi(n;beta) = 16 log Z(n^4) - log Z((2n)^4).

*Meaning of p.* Let rho be the thermal state at temperature 1/r in a space box of side 2r. Then e^(-p) = Tr rho^2. So p is an entropy: e^p is the number of states that are effectively populated. One vacuum and a gap give p -> 0.

*Limit.* The order is: first beta -> infinity at fixed x = r/xi(beta) (xi = the natural length unit of the record, log xi/beta -> 3 pi^2/11), then x -> infinity. The record (one-coupling.md, Theorems 5 and 9, relative to its inputs) says that the first limit exists through all couplings. Call it P(x).
A finite box always has a discrete spectrum, so "no gap" is a statement about x -> infinity.

**NC ("no cold box"):** P(x) > 1/46 for every x.
"No gap" implies NC: one cold box, p <= 1/46, gives a gap (record, Corollary 7.7, relative to its inputs). The converse is not claimed. Two worlds with a gap have no cold box either: a theory with several vacua, and a deconfined phase with topological order, where p -> log 8. Section 2 uses only NC, so it holds in every world without a gap. Sections 3 to 5 say more, and they assume a photon.

*Logical form.* Both answers are statements about boxes of all sizes. For the gap this has become a finite statement, because (E1) of the record is a theorem: a box that is cold once makes all larger boxes cold. For "no gap" the corresponding theorem is missing, so a finite list of warm boxes proves nothing today. This is a difference in what is known, not in logic: if the massless phase is stable, one box that is close enough to a box full of free photons should stay close at all larger sizes, and then "no gap" could be proved from one box as well. Call this missing theorem **(E1-photon)**. It comes back in sections 6.4, 9 and 10.

## 2. What it does to the lattice theory

**Theorem 1 (PROVED; (a) and (b) use only (E1) and (E6) of one-coupling.md, which are proved there without outside input; (c) uses its Corollary 7.7 (b), Theorem 9 and (E5), relative to their inputs).** Call beta cold if p(r;beta) <= 1/46 for some integer r >= 1, else warm.
(a) The cold couplings form an open set that contains an interval [0,beta_s), beta_s > 0.
(b) If there is a warm coupling, there is a smallest one, beta* > 0. At beta* no box of any size is cold. For beta < beta* a box with p(r;beta) <= 1/92 has r >= .0867 (beta* - beta)^(-1/4).
(c) Under NC exactly one of these holds:
 **(U)** there are arbitrarily large warm couplings;
 **(V)** all large couplings are cold, but the smallest cold box obeys r_*(beta) >= e^(sigma beta) for every sigma < 9 pi^2/22 = 4.0376 and beta >= beta(sigma). (In a gapped world the exponent is 3 pi^2/11 = 2.6917.)

*Proof.* (a) If p(r;beta) <= 1/46, then by (E1) p(n;beta) <= 10^(-35) for n = 2^13 r. p(n;.) is continuous, so n is cold near beta. At beta = 0 all p vanish.
(b) The warm set is closed and does not contain 0, so it has a smallest element. -d log Z/dbeta = <sum_p (1 - tr U_p/2)> lies in [0,12 V]; the two boxes have 8 r^4 and 16 r^4 sites, so |dp/dbeta| <= 192 r^4. Hence 1/46 < p(r;beta*) <= 1/92 + 192 r^4 (beta* - beta), which is the claim.
(c) If (U) fails, all large couplings are cold. Suppose r_*(beta) < e^(sigma beta) for some sigma < 9 pi^2/22 and arbitrarily large beta. Choose sigma' between sigma and 9 pi^2/22. If r_* is odd or less than 4, (E1) allows us to replace it by 2^13 r_* <= e^(sigma' beta). Corollary 7.7 (b) of the record, used at one such beta >= beta_2(sigma'), says that the continuum function of the numbers D tends to 0; p <= D by (E5), so P(x) -> 0 (Theorem 9), against NC. QED

*U(1):* (a) and (b) hold, with beta* about 1.01, and it is a world of type (U).

**Theorem 2 (PROVED relative to the inputs of one-coupling.md; a form that can be measured).** For even r >= 4 let B_r = sup{beta : p(r;beta) <= 1/46}.
 If the continuum theory has a cold box: B_r/log r -> 11/(3 pi^2) = .3715, that is .2575 per doubling of r.
 Under NC: limsup B_r/log r <= 22/(9 pi^2) = .2477, that is at most .1717 per doubling on average.
*Proof.* Under NC, for each sigma < 9 pi^2/22 no box with 4 <= r <= e^(sigma beta) is cold if beta >= beta_2(sigma) (Corollary 7.7 (b) of the record, as in the proof of (c)). So B_r <= max(beta_2(sigma), log r/sigma). In the other case the smallest cold box is e^((C_0+o(1)) beta), C_0 = 3 pi^2/11 (Corollary 6.1 of the record), and all n >= 2^13 r_* are cold by (E1). So for every eps > 0 and r large, beta = log r/(C_0 + eps) has p(r;beta) <= 1/46, and no beta >= log r/(C_0 - eps) has. QED
*U(1):* B_r is bounded, 0 per doubling.

So the question is whether the shift of beta per doubling of the box ends at .2575 or falls to .1717 or below; in a world of type (U) with a stable phase it falls to 0. There is nothing between.

## 3. What can be massless

### 3.1 The candidates and what they cost

"Cost" = number of parameters that would have to be zero without a reason = number of relevant scalar singlets of the long-distance theory. Pure Yang-Mills theory at theta = 0 has no parameter that could be tuned.

| massless content | cost | remark |
|---|---|---|
| helicity 3/2 and more | - | excluded: Weinberg-Witten theorem, using the conserved stress tensor (CITED) |
| Goldstone bosons | - | needs a continuous internal symmetry; there is none (ARGUED: a current has dimension 3, the lowest gauge invariant local fields have dimension 4) |
| scalar 0++ | 2 | the isolated critical end point of the first-order line in the fundamental-adjoint plane is an example |
| pseudoscalar 0-+ | 1 | on the other side of its critical point CP is broken at theta = 0 |
| neutral fermion with a Z_2 gauge field | 1 | its mass |
| fixed point with relevant singlets | at least 1 | |
| **one photon** (or two; three are excluded by the a-theorem, 3 x 62 = 186 is already the ultraviolet value) | **0** | no relevant local operator |
| photon with chiral massless charges, e.g. charges 1, 1, 5, 11, -9, -9 | 0 | possible, exotic; a = 95 < 186. The charges must be odd: then every gauge invariant local field is a boson, as it is in pure Yang-Mills theory |
| interacting fixed point without relevant singlets | 0 | no example without matter is known to me; perturbative examples need chiral matter (Nakayama, arXiv:1501.02280) |

(ARGUED, apart from the cited theorem.)
**A world with cost 0 is a world of type (U)** (ARGUED, not proved; it is the first step of this account that does not follow, section 10): the lattice action differs from the continuum by irrelevant terms, a small irrelevant perturbation cannot open a gap, so at all large beta the lattice theory itself has none.
With cost 1 or more both types are possible. The lattice then adds a small relevant perturbation of order a^2, and its sign decides. On one side there is one vacuum and a gap; this is type (V), and the lattice gap is an artefact. On the other side there may be two vacua (for the 0-+: broken CP, p near log 2), which is warm again, type (U). In both cases the continuum theory sits at a critical point that nobody tuned.
*Check against Theorem 1 (c) (ARGUED).* A relevant singlet of dimension D that is switched on with a strength of order (a Lambda)^2 opens a gap of order Lambda (a Lambda)^(2/(4-D)). So the smallest cold box of type (V) has the size e^(s beta) with s = 2.6917 (1 + 2/(4-D)): 5.38 for a free scalar (D = 2), 8.08 for a fermion mass (D = 3). Unitarity asks for D >= 1, so s >= 4.486. This respects the bound 4.0376 of Theorem 1 (c), which was proved in a different way. In such a world the shift of beta per doubling would be at most log 2/4.486 = .155.
*U(1):* its photon at beta > 1.01 has cost 0, and it is of type (U).

### 3.2 What keeps the photon massless

Nothing is needed. The local fields of Maxwell theory without charges are built from f; the lowest scalars f^2 and f f~ have dimension 4 and only change the coupling and theta. A mass needs a third polarisation, so a massive vector cannot arise from a photon by a small change; some charged field must first become light and condense. (ARGUED; in lattice systems of bosons without any gauge symmetry this is accepted physics: Hermele, Fisher, Balents, cond-mat/0305401, find an emergent photon that is "stable to all zero-temperature perturbations" and needs no microscopic symmetry.)
*U(1):* the same. There the electric charges are infinitely heavy and the monopoles are massive for beta > 1.01.

### 3.3 A strongly coupled SU(2) theory that does it, and one next to it that does not

N = 2 super-Yang-Mills with group SU(2) is asymptotically free. Break the supersymmetry softly, with masses that are small compared with Lambda. The result depends on which mass is larger (CITED: Luty and Rattazzi, hep-th/9908085, introduction: "when fermion masses dominate, the vacuum is near the monopole/dyon points and exhibits confinement via monopole/dyon condensation; when the scalar mass dominates, the vacuum is at the origin and the theory is in a Coulomb phase").

*The corner with a photon.* Give the scalar a small soft mass M. Then there is ONE vacuum, u = 0, with a massless photon at the self-dual coupling, that is at strong coupling; W, monopole and dyon have masses of order Lambda (CITED: Cordova-Dumitrescu, arXiv:1806.09592, section 1.6; "can be analyzed rigorously at small M": D'Hoker, Dumitrescu, Gerchkovitz, Nardoni, arXiv:2412.20547). Add masses m << M for the two gauginos. They become massive, and below m only the photon is left (ARGUED: small perturbation of a stable vacuum; it agrees with the sentence of Luty and Rattazzi).
*The corner with a gap.* With m >> M monopoles condense, the photon disappears, charges are confined.

So one and the same strongly coupled SU(2) theory, asymptotically free, with adjoint fields only and with the same centre symmetry and the same 't Hooft fluxes as pure Yang-Mills theory, ends as one free photon or with a gap, depending on two small numbers. **Pure Yang-Mills theory is the limit M, m -> infinity of this family.** The photon world is the statement that the photon corner is the one that reaches this limit.
What the literature says: for the scenario in which the photon vacuum persists to large M with massless gauginos, "we must invoke a transition to a confining phase once we add fermion masses, in order to match the known behavior of adjoint QCD with N_f = 0, 1" (1806.09592, section 1.6; it is the first of three scenarios). Here N_f = 0 is pure Yang-Mills theory. So its gap goes into that discussion as an input and does not come out of it.
Against the photon: in the dual model of 2412.20547 (a model, not controlled at M of order Lambda) the photon vacuum stops being the lowest one at M_* = .191 e^2 Lambda, by a first-order transition (their eq. 4.15). And near the monopole point the operator that makes the scalar heavy turns into |phi|^2/e^2 - (1/2) h-bar h + ..., that is a negative mass squared for the monopoles (1806.09592, eq. 1.12). So the very step that removes the scalar pushes monopoles towards condensation. The authors conjecture that a confining phase wins at large M (abstract of 1806.09592). This is the best reason I know for expecting the gap (ARGUED).
*U(1):* it cannot serve as an example here, since it is not asymptotically free. It shows the same two phases.

### 3.4 Which photons are possible at theta = 0

**Theorem 3 (PROVED under hypothesis M).** Hypothesis M: (M1) on large boxes, after division by a common factor exp(-eps volume), 't Hooft's 64 twisted partition functions become those of one free photon; the flux vectors v in one space direction form a lattice Lam of rank 2 with a positive quadratic energy form q; each of the four sectors (e,m) in Z_2 x Z_2 is the set of v in one class of Lam ("the photon carries the centre"). (M2) A reflection of space, which is a symmetry of the lattice theory at theta = 0, acts on the photon theory as a reflection: it maps Lam to itself, keeps q, reverses the sign of the pairing between electric and magnetic flux, and its square is 1.
Let a = (1,0), b = (0,1), c = (1,1).
Then Lam has an orthogonal basis (for q) whose two vectors have different nonzero classes: {a,b}, {a,c} or {b,c}. {a,c} is impossible. {b,c} passes the positivity of the twisted partition functions exactly if the b-vector costs no more energy than the c-vector.

*Proof.* The class map Lam -> Z_2 x Z_2 is onto and kills 2 Lam. Both 2 Lam and the kernel have index 4, so the kernel is 2 Lam. By (M2) the reflection acts on Lam by an isometry R with R^2 = 1 and determinant -1. It does not change the classes, because e = -e and m = -m in Z_2. So R = 1 mod 2 and P = (1+R)/2 is an integer matrix with P^2 = P. Hence Lam = P Lam + (1-P) Lam, two lines, orthogonal because q is R-invariant. Their basis vectors v_1, v_2 are a basis of Lam, so their classes are a basis of Z_2 x Z_2: two different nonzero classes.
Let W_y be the sum of e^(-t q(v)) over the class y. With one magnetic twist and one temporal twist in the same direction (k.m = 1) the partition function is W_b - W_c times positive factors. It is >= 0 at theta = 0, because it is the integral of a positive function over Haar measure. Put S_0(A) = sum over even n, S_1(A) = sum over odd n of e^(-A n^2). Then S_0 > S_1 > 0 (the difference is a theta function with a positive product formula), and S_1/S_0 decreases in A.
 {a,b}, q = A n_a^2 + B n_b^2: W_b - W_c = S_1(B)(S_0(A) - S_1(A)) > 0.
 {a,c}, q = A n_a^2 + C n_c^2: W_b - W_c = -S_1(C)(S_0(A) - S_1(A)) < 0. Impossible.
 {b,c}, q = B n_b^2 + C n_c^2: W_b - W_c = S_1(B) S_0(C) - S_0(B) S_1(C), which is >= 0 exactly if B <= C. QED

*(M2) is needed* (found by the referee, checked in scratch/ref_checks.py): q = n_a^2 + .3 n_a n_b + 1.2 n_b^2 satisfies (M1) and keeps all twisted sums positive, but has no orthogonal basis. A photon theory with that q has no reflection symmetry; the 64 numbers alone do not show it.
*Picture (ARGUED).* These are the three pieces of the real axis of the Seiberg-Witten plane: u > Lambda^2, u < -Lambda^2, -Lambda^2 < u < Lambda^2. Positivity leaves u >= 0. At u = 0 the weight W_b - W_c is exactly 0, as it must be when theta is unobservable. At theta = pi the reflection exchanges b and c, so W_b = W_c and all twisted sums with k.m odd vanish. So every photon that positivity allows for pure SU(2) is realised in a known theory. Positivity cannot exclude the photon.
*U(1):* only the analogue of {a,b}.

### 3.5 Two variants

**Hidden photon (H).** The photon does not carry the centre. Wilson loops keep their area law, the vortex ratios go to 1, the deconfinement temperature stays. The photon belongs to an emergent gauge field that has nothing to do with the SU(2) links, as in a spin liquid whose "spins" are glueballs. *U(1):* does not have this; its photon is made of the links.
**Photon with gauged charge conjugation (long-distance group O(2)).** Natural if the composite field that singles out a direction in colour space is a director (for example the traceless part of F^a F^b, dimension 4) and not a vector. Then local fields create photons only in pairs. *U(1):* charge conjugation is a symmetry there and not gauged, so single photons are visible.

### 3.6 What could make the photon appear: the one published mechanism

In section 3.3 an elementary adjoint scalar makes the photon. Pure Yang-Mills theory has none. The only proposal that I found for an asymptotically free SU(2) theory without an elementary scalar is Golterman and Shamir, "Phase with no mass gap in non-perturbatively gauge-fixed Yang-Mills theory" (arXiv:1210.4284, read at the source; CITED). They fix the gauge on the lattice up to a U(1) subgroup, with ghosts and an exact equivariant BRST symmetry. The gauge-fixing sector has its own coupling, and this coupling is asymptotically free as well. If it becomes strong before the gauge coupling does, the gauge-fixing sector orders like an adjoint Higgs field in their mean-field calculation: "two of the gluons becomes massive while the third one stays massless". A simulation of this sector alone (gauge coupling 0, 8^4 lattice) sees the order; for the full theory there is no result (De and Sarkar, PoS(LATTICE2018)194).
*Why it is not a proof of "no gap".* Their own invariance theorem says: in every finite volume, for every value of the second coupling, the partition function is that of the theory without gauge fixing times a constant, and all gauge invariant expectation values are the same. So p, Phi and the twisted sums are the same numbers as before. The new phase can be reached only in another order of limits: add a term that breaks the BRST symmetry, let the volume go to infinity, then remove the term.
*What I make of it (ARGUED).* For an ordinary statistical system a small extra term leaves no trace after it is removed, if there is one vacuum and a gap. This does not settle the matter here, because the gauge-fixing sector is not an ordinary system: the ghost determinant changes sign, the partition function of the sector alone is a pure number (so p = 0 in every box), and in mean field it orders all the same. The authors call it "the most conservative view" that the new phase is "a lattice artifact, disconnected from the continuum limit"; the simulation ignored the sign of the determinant. If the phase exists and reaches the continuum, it defines a second quantum theory with the same classical action. The theory of the brief, the integral over the links with the Wilson weight, is not that second theory. But if somebody asks "how could physicists be wrong?", this is one possible answer: they assume that the action tr F^2 has only one continuum limit.
*U(1):* no analogue, there is no coset to fix.

## 4. The photon world: what happens to every quantity

> **Correction (lead, 2026-12-26, from row 2649, section 8 of `opus56-no-new-light.md`; the symmetry was recomputed by the lead).** In the table below, the row "two-form eps^(abc) F^a F^b F^c" is wrong for SU(2): as a matrix this product is symmetric, so it contains no two-form. Row 2649 counts the first SU(2) operator of that type at dimension 10 (a count by its script, not checked).

GUIDE = computed by me, scripts in scratch/. "U(1)" = has weakly coupled U(1) the same consequence?

| quantity | with a gap | photon world | U(1) |
|---|---|---|---|
| P(x), x -> infinity | 0 | **>= 5.5327** for every coupling and theta of the photon (GUIDE; the minimum is at e^2 = 3.4; e^2 = 1: 6.78, 2.1: 5.77, 2.5: 5.63); O(2) variant >= 5.655 | yes |
| populated states e^p at T = 1/r | 1 | at least 252 | yes |
| Phi | 0 | **>= 32.18** (GUIDE); O(2) variant >= 52.19 | yes |
| vortex ratio Z(one temporal twist)/Z on L^4 | 1 | {a,b}: theta_2/theta_3 at i 2 pi/e^2: .014 at e^2 = 1, .19 at 2.1, .28 at 2.5; variant H: 1 | yes |
| Wilson loop | area law | perimeter law, V(R) -> const - alpha/R; H: area law | yes |
| deconfinement | at T_c > 0 | centre broken at every T > 0, beta_c(N_t) -> beta*; H: T_c as usual | yes |
| P/T^4, s/T^3 for T -> 0 | exponentially small | **.2193, .8773** per photon | yes |
| integral over all T of (eps - 3P)/T^5 | .6580 | .4386 (one photon) | 0, no trace anomaly |
| spin-two correlator at zero momentum | exp(-5.35 sqrt(sigma) t) | .0152/t^5 (section 5) | yes |
| **electric plaquette sum E at x, magnetic sum B at 0, x on the time axis: normalised correlation** | positive wherever it could be computed; measured +.22 and +.33 at separations 1.5 and 2.5, beta = 2.3 (december-logs.md, L2a) | **-> -1 in the continuum limit** (a -> 0 first, for loops of a small physical size; for size l up to terms of order (l Lambda)^2). E + B is the action density, which is the trace of T and dies faster than x^(-8); E - B is T_00 and keeps x^(-8) (december-logs.md, L2). At a fixed beta > beta* the limit is (rho^2-1)/(rho^2+1), rho = d log(1/e^2)/d log beta, and rho -> 0 only for beta -> infinity (ARGUED) | **no: about 0** (rho = 1; >= 0 by Ginibre's inequality). There E + B contains f^2 at full strength, because beta is the coupling of the photon |
| correlator of the trace of T | exponential | about x^(-12): the improvement term Box(f^2)/Lambda^2 has dimension 6 (f^2 itself cannot appear, it would make the coupling run) | trace is 0 |
| two-form eps^(abc) F^a F^b F^c (dimension 6) | exponential | x^(-4), at momentum 2 pi/L the energy 2 pi/L; O(2) variant: four photons at least, about x^(-20) (counted in scratch/ref_checks.py) | yes (plaquette) |
| glueballs | lightest ones stable | all are resonances that decay into photons | yes (Cox et al.) |
| theta = pi | two vacua, CP broken | may be smooth, CP unbroken; Phi >= 32 respects the bound Phi_pi >= 4.67 of positivity.md, Theorem A | trivial |
| a-anomaly used up between short and long distance | 186 | 124 | 0 |
| shift of beta per doubling of the cold box | .2575 | 0 | yes |

None of these contradicts another, and none contradicts the record's theorems. The pressure lower bound of pressure-target.md (at least T^(4+eps) without a gap) is satisfied with T^4.
Weakly coupled U(1) differs in four rows, and always for the same reason: it has no trace anomaly. For three of them (sum over T, trace correlator, a-anomaly) theories with a photon are known that behave like the photon world. The row in bold letters is the one for which I know none. It is used in sections 7 and 9.

## 5. Who would have noticed?

"Something massless is there but nearly invisible" fails, because one thing couples to everything: the stress tensor. It generates translations, so its coupling to a massless sector has no small mixing amplitude.
*Size (ARGUED, computed in scratch/tensor_channel.py).* One photon gives the zero-momentum correlator of T_12 the spectral density omega^4/(10 (4 pi)^2) (checked with a direct sum over photon pairs). The 2++ glueball of SU(2) has M = 5.35 sqrt(sigma); its strength is estimated by duality, uncertain by a factor of about 2. In a box of side 3.9/sqrt(sigma) photon pairs then supply about 26 % of the correlator at t = .5/sqrt(sigma) and 36 % at 1/sqrt(sigma), starting at 3.2 sqrt(sigma), below the glueball.

The question of this table is always: if the lattice theory at the coupling of the measurement had a photon, would the measurement show it?

| measurement | does it see a photon? | U(1) |
|---|---|---|
| Wilson loops, string tension, vortex ratio | not in variant H | sees it: no area law beyond beta = 1.01 |
| J = 1 glueball masses at zero momentum | **poorly.** The one-photon pole is absent there: "In the T1+-(0) channel there is no signal from the photon"; it shows at momentum 2 pi/L (compact U(1): Cox et al., hep-lat/9701005, section 7.1). What remains at zero momentum are states of several photons, and compact U(1) does show them. In SU(2) such a state would be made by an operator built for glueballs, with a small overlap. So "the J = 1 glueballs of SU(2) are heavy, 8.1 and 9.1 sqrt(sigma)" is a weak argument against a photon | the same |
| glueball tables in all channels | poorly: two-particle states hardly show up in single-trace operators (Athenodorou-Teper, arXiv:2106.00364, tested for SU(3) and SU(8), not for SU(2)) | - |
| **pressure by the integral method** | **yes, H included.** The method sets P = 0 at its lowest temperature. If the truth there were .2193 T^4, that amount would be missing at every higher T, and the result could not exceed 2/3 of the ideal gas for SU(2) (as long as the true pressure stays below the ideal gas). Measured: "around 90 % of the SB limit" at 5 T_c, N_t = 4 and 5 (Giudice and Piemonte, arXiv:1708.01216, section 3.3). This leaves room for at most .3 of one photon | yes, if the integral starts below beta = 1.01 |
| correlator of the LOCAL stress tensor, spin two, zero momentum | yes, fixed strength | yes |
| entropy measured absolutely | yes | yes |
| box number p, Phi | yes, everything counts | yes (section 8.3) |

So at the couplings where the pressure has been measured nothing massless hides. All these measurements were made at couplings where the lattice theory confines (beta <= 2.8 for the Wilson action). In a world of type (U) they are all right, and they say nothing about beta > beta*.

## 6. Attempts to prove that there is no gap (outcome 1)

**6.1 Look for an exact reason. FAILED.** Known reasons for exact masslessness: a broken continuous symmetry; a broken continuous one-form symmetry (this is the photon of U(1)); chiral symmetry; an anomaly; a supersymmetric flat direction; a flow to a free fixed point at weak coupling (Froehlich-Spencer for U(1)). Pure SU(2) at theta = 0 has none: its only internal symmetry is the one-form centre Z_2, which is discrete. The U(1) one-form symmetries of the photon world are emergent, and emergent symmetries give no theorem.
At theta = pi there is an anomaly, and there the record has a theorem: Phi_pi >= 4.67 in every even box at every coupling (positivity.md, Theorem A). This excludes a unique vacuum with a gap and no topological order. In a space box with a magnetic twist every level, the lowest one included, is even exactly doubled there (positivity.md, Theorem A, step 1). This is the closest that a proof comes to outcome 1. I do not count it, because the expected reason is a second vacuum and not a massless particle. It leaves three possibilities: a photon, two vacua with broken CP, or a gap with topological order (positivity.md, (F3)). And theta = pi is not the theory asked about.
*U(1):* has the exact reason that is missing here, the exact U(1) one-form symmetry of the magnetic flux (up to monopoles).

**6.2 Trial states. FAILED.** For U(1) one takes the magnetic flux density B with momentum k as a trial state. Its energy is at most F(k)/S(k). The f-sum F is of order k^2 because B is closed (div B = 0). So one needs a lower bound S(k) >= c |k| for the static structure factor. Closedness does not give it: in a superconductor B is closed too, S(k) = k^2/(2 sqrt(k^2+m^2)), and the bound is sqrt(k^2+m^2), a gap. The |k| is the photon's own, so it has to come from elsewhere.
For SU(2) two things are missing. (i) A local gauge invariant two-form that is closed. The natural one is 't Hooft's tensor built with a composite adjoint field phi(F). It is closed except on the zeros of phi, which are its monopoles. At every scale where perturbation theory is valid, phi averaged over that scale is Gaussian noise with a correlation length of that same scale, so its zeros are dense there. In a photon world they would have to become rare at the scale 1/Lambda, exactly where nothing is under control. (ii) The lower bound on S(k) for it.
*U(1):* (i) holds, (ii) is a theorem at weak coupling.

**6.3 Continuity from an ordered edge. FAILED; published attempt.** M. Grady, "Toward a proof of long range order in 4-d SU(N) lattice gauge theory", arXiv:1210.1794, concludes that the continuum limit does not confine. (Read through a helper from the arXiv HTML; what follows is my wording.) Take different couplings for spatial (beta_H) and temporal (beta_V) plaquettes. At beta_H = infinity every time slice becomes a three-dimensional O(4) spin model with spins U_4, which is ordered at large beta_V. The order parameter is then taken to be continuous where the spatial coupling vanishes, so the ordered phase enters the plane and must cross the Wilson line.
The last step does not follow. What is smooth at vanishing coupling is the correlation at a fixed distance R. The order parameter is its limit R -> infinity, and the two limits need not commute. Test: the two-dimensional O(3) model is ordered at T = 0, its correlation at every fixed R is continuous in T at 0, and it is disordered at every T > 0 (Mermin-Wagner). The edge beta_H = infinity is an edge of vanishing coupling, g^2 of order 4/sqrt(beta_H beta_V), so it is the analogue of T = 0.
*U(1):* there the conclusion is true. That does not count against the argument, since the question is whether the groups differ. The exchange of limits does.

**6.4 What a proof of "no gap" would need.** An exact reason (6.1), or (E1-photon) of section 1: if the box numbers of all twists at one size r and one coupling are within some eps of those of a free photon, then they stay near them at all larger sizes. With that theorem one box would be enough here too, for example 64 numbers near the photon's at x = 10. I have no proof of it. The proof of (E1) uses that a small excess is squared by doubling; near a photon the deviations only shrink like a power of the size, and the charged fields have to be controlled. For SU(2) at large beta one would have to start at the scale 1/Lambda.
So on this side one coupling is not enough today: one large beta without cold boxes up to a given size proves only that the continuum cold box, if there is one, is larger than that.
*U(1):* Froehlich and Spencer prove a massless phase at large beta. A criterion of the kind of (E1-photon), from one size, is not known to me even there.

## 7. Attempts to derive a contradiction (outcome 2)

For each consequence of "no gap" that looked impossible I asked whether some theory with a photon has it.

| property used | why it does not contradict | theory with a photon that has it | U(1) |
|---|---|---|---|
| asymptotic freedom, strong coupling at 1/Lambda | section 3.3 | softly broken N = 2 | no |
| reflection positivity, link variables, same loops | record, stress.md, Theorem T | the record's photon twin | yes |
| centre symmetry, positivity of the twisted sums | Theorem 3: a half line of photons passes | adjoint-Higgs model, N = 2 | yes |
| a-theorem | 186 > 62 | softly broken N = 2 | yes |
| Weinberg-Witten, no conserved current | the photon has helicity 1 and is not charged | all | yes, with its own current |
| trace anomaly sum over T | .4386 > 0 | softly broken N = 2 | trace is 0 |
| anomaly at theta = pi | the photon satisfies it | N = 2 | trivial |
| zero-one law of the record | it selects (U) or (V) and excludes neither | none known; it is a theorem about SU(2) only | does not apply |
| **sign of the electric-magnetic correlation** | nobody can prove that it is positive at the distances that matter | **none**, see below | has the positive sign (or 0), so it is not caught |

All FAILED as contradictions. **What this teaches (ARGUED).** None of the properties above the last two lines is enough alone, since each has a witness with a photon. Softly broken N = 2 theory with M << Lambda has at once all of them that concern the continuum. What it does not share with pure Yang-Mills theory is that its action density is not the trace of the stress tensor: it has adjoint matter lighter than Lambda. (The exact form of the lattice action is a further difference; no single witness is known that has both the homogeneous Wilson-type local data and a photon, stress.md, 8.1 (4). So a proof from the lattice properties taken together is not excluded by examples.)

**The one property in the brief that escapes the U(1) test and has no known witness is the sign.** In pure Yang-Mills theory, and only there, the action density E + B is the trace of the stress tensor. In a photon world the trace dies faster than T_00, so in the continuum limit E and B must become nearly perfectly anticorrelated along the time axis (section 4). In weakly coupled U(1) the correlation is 0, and with adjoint matter the identity is lost. So:
 (SIGN) Cov(E(x), B(0)) >= 0 on the time axis, for loops of a small fixed physical size, at distances of a few times 1/Lambda and more,
excludes every photon (ARGUED in the record, december-logs.md, L2, with its corrections; relative to its inputs). It does not exclude a tuned critical point with a scalar of dimension at most 2 (there the sign is positive). What is known about it (record, CITED): true for the sums in every regime where anybody can calculate (strong coupling, fixed torus at large beta, running coupling, small boxes, simulations up to 8^4); false for single pairs of plaquettes in complementary planes; false for independent couplings on different plaquettes, so a proof has to use that the coupling is the same everywhere. FAILED here as well: I have no idea for a proof that the record has not tried.

**Dynamical estimate, does not decide (ARGUED, partly from memory).** In the photon world W bosons get their mass at the scale where the coupling freezes. Off-diagonal gluon masses quoted for the maximal abelian gauge (.6 to 1.2 GeV, from memory, not checked) with one-loop running give the photon a coupling alpha of about .1 to .25. Compact U(1) loses its photon at alpha_c about .19 to .20 (hep-lat/9701005). The usual picture of confinement by monopoles, with its own numbers, sits on the critical line.

## 8. Numbers (GUIDE; none of this is a step in a proof)

### 8.1 The shift of beta per doubling

Theorem 2 asks for the change of beta that doubles a length measured in lattice units. Every quantity whose size is fixed by Lambda gives the same shift in the limit.

| source (CITED data, my division) | shift per doubling |
|---|---|
| string tension, Athenodorou-Teper arXiv:2106.00364 Table 12, a sqrt(sigma) = .366 down to .072; halving starts at beta = 2.299, 2.371, 2.427, 2.452, 2.509, 2.60, 2.65 | .2035, .2039, .2084, .2108, .2192, .2299, .2341 |
| the same, local slope between 2.70 and 2.80 | .236, .238 |
| critical couplings beta_c(N_t), Berg-Clarke arXiv:1612.07347 (N_t = 4 to 12) and Fingberg-Heller-Karsch hep-lat/9208012 (N_t = 16); steps 4-6, 6-8, 8-10, 10-12, 12-16 | .2174(1), .2024(2), .2109(5), .2205(14), .249(24) |
| gapped world, limit | .2575 |
| no gap, long-run mean at most | .1717 |
| photon world, limit; U(1) | 0 |

From the minimum near beta = 2.4 on the shift grows. No measured value is on the side of "no gap".

### 8.2 The one published world without a gap that has numbers in it

M. Grady (arXiv:1104.3331, 1306.6921, read at the source): infinite-lattice critical point beta* = 3.18(8) from a Coulomb-gauge magnetisation, 3.19(3) from the percolation of monopoles on 16^4 to 40^4, and "beta* - beta_c(N_t) ~ N_t^(-1/1.71)" with intercept 3.11(4).
Test with the later data of 8.1 (scratch/shiftlaw.py):
- Intercepts from neighbouring pairs at the same exponent: 2.902, 2.969, 3.065, 3.152, 3.30(7). They run away. For N_t >= 6: chi^2 = 7644 for 3 degrees of freedom. The logarithmic law with a 1/N_t^2 correction: chi^2 = 10 for 2.
- Any law beta* - c N_t^(-1/nu) with finite beta* and nu > 0 needs a falling shift. From N_t = 6 on it grows.
- A 40^4 box has side 1/sqrt(sigma) at beta = 3.16 (the table of 8.1 continued with its last slope); 16^4, 24^4, 80^4: 2.85, 2.99, 3.40. So "3.18" is where the largest lattice of that study becomes smaller than the confinement length. Prediction of the gapped world: on 80^4 the threshold is found near 3.40.
Not excluded by this: a beta* above 2.8.

### 8.3 Own box numbers, with U(1) as positive control

(Monte Carlo of scratch/mc.c: heat bath with over-relaxation; p is the integral of dp/dbeta = 96 r^4 (u_A - u_B) from strong coupling; statistical errors in brackets; analysis scratch/final83.py. The largest box is 12^4. For r = 6 the integral starts at beta = 2.30 with p = .1(1).)

*Control.* For U(1) p jumps near beta = 1 and then stays on a plateau: 10.30(0.09) for r = 2 and 7.7(0.5) for r = 4 at beta = 1.3. A free photon with the bare coupling has 10.8 and 8.5 on the same lattices and 7.3 for large r (exact Gaussian sums, scratch/lat_photon.py); the renormalised coupling lowers this by about .5. So the method sees a photon when there is one.

*Coupling and slope dp/dbeta (bold) where p has a given value:*

| | p = 1 | p = 3 | p = 5.5 |
|---|---|---|---|
| U(1), r = 2 | 0.816(0.002); **15(1)** | 0.883(0.001); **53(1)** | 0.919(0.001); **84(1)** |
| U(1), r = 4 | 0.994(0.003); **122(58)** | 1.001(0.001); **546(45)** | 1.005(0.001); **741(53)** |
| SU(2), r = 2 | 1.794(0.004); **8(1)** | 1.921(0.002); **25(1)** | 1.999(0.002); **37(1)** |
| SU(2), r = 3 | 2.139(0.007); **16(2)** | 2.207(0.003); **44(1)** | 2.257(0.003); **52(1)** |
| SU(2), r = 4 | 2.275(0.012); **22(5)** | 2.332(0.006); **47(2)** | 2.382(0.006); **46(2)** |
| SU(2), r = 6 | 2.413(0.007); **29(4)** | 2.461(0.005); **46(2)** | 2.523(0.009); **32(4)** |

Shift of beta per doubling at p = 3: U(1) 0.118(0.001) for r = 2 -> 4, on its way to 0. SU(2) 0.411(0.006) for 2 -> 4 and 0.255(0.006) for 3 -> 6. (A length fixed by the string tension would give .21 at these couplings and .2575 in the limit; the rest is a lattice artefact of the small boxes.)
The slope of U(1) grows about tenfold per doubling, as at a phase transition. The largest slope of SU(2) is 40(1), 53(1), 51(2), 47(2) for r = 2, 3, 4, 6: it has stopped growing. This is the behaviour that Theorems 4 and 5 ask for, seen at p = 1 to 5.5 and not at the small p of the hypotheses.

*p for SU(2) at a fixed physical size x = r a sqrt(sigma):*

| r | x = 1.0 | 1.2 | 1.43 | 1.6 | 1.8 |
|---|---|---|---|---|---|
| 2 | 12.48(0.07) | 8.04(0.06) | 3.45(0.05) | - | - |
| 3 | 8.8(0.2) | 6.0(0.2) | 2.9(0.1) | 1.2(0.1) | 0.3(0.1) |
| 4 | 6.8(0.3) | 4.4(0.3) | 1.9(0.3) | 0.8(0.2) | 0.4(0.2) |
| 6 | 5.7(0.3) | 3.7(0.3) | 1.4(0.2) | 0.5(0.2) | 0.2(0.2) |

At fixed x p falls when the lattice gets finer. At x = 1.2 on r = 6 it is 3.7(0.3), below the floor 5.53 of a photon. So at these couplings (up to beta = 2.6) there is no photon, neither one that carries the centre nor a hidden one: p counts every state. As far as I know these are the only numbers for SU(2) that test the hidden photon apart from the pressure.

*Cold and hot starts on 12^4 (scratch/hotcold.txt), as a test for a second vacuum:* the mean plaquettes agree for SU(2): .602263(45) and .602282(54) at beta = 2.30, .641618(36) and .641639(40) at 2.45, .670074(27) and .670113(24) at 2.60. For U(1) at beta = 1.0115 they do not: .65689(29) and .65414(69). So U(1) shows its two phases at the transition, and SU(2) shows no second vacuum on this box. (A vacuum that is separated by a high barrier could still be missed.)

### 8.4 Other evidence at simulated couplings

- Vortex ratio (Kovacs-Tomboulis, hep-lat/0002004): at beta = 2.3, 2.4, 2.5 it rises to 1 on one common curve beyond about .7 fm. Their estimate for a Coulomb-like world is about .085 at beta = 2.3. Against a photon that carries the centre.
- Entropy of SU(3), measured without subtraction, continuum extrapolated (Giusti et al., arXiv:2501.10284): s/T^3 = .030(9) at .80 T_c. The entropy density never decreases with T. So a law s = .877 T^3 can hold only below .26 T_c. Against every photon, for SU(3).
- Adjoint-Higgs model (Greensite, Olejnik, Zwanziger, hep-lat/0401003, Fig. 3): one line separates the photon region from the confined region; it runs from compact QED to the O(3) spin model at beta = infinity. The photon world needs a second line that cuts the axis of pure SU(2) at beta*. Nobody has seen one.

*U(1):* the first two have no analogue at weak coupling (no string tension to rise to, no T_c); the third is the theory in which the photon region is known.

### 8.5 Complex zeros: the signature of a finite beta*, looked for by others

A finite beta* needs zeros of the partition functions in the complex beta plane that come arbitrarily close to the real axis as the box grows (PROVED: Theorem 6 (a) in section 9.1). They have been computed.
*U(1)*, L = 4, 6, 8: they pinch the axis at beta = 1.0113(2), the distance falls like L^(-3.07) (Denbleyker et al., arXiv:1112.2734, section 3; Bazavov, Berg, Du, Meurice, arXiv:1202.2109).
*SU(2)*, Wilson action: the lowest zero is at 2.197 + .150 i on 4^4 and at 2.313 + .125 i on 6^4 (arXiv:1112.2734, Fig. 3; I read the numbers off the figure, errors about .005). The authors write that the zeros "appear to move almost horizontally when the volume increases. They stay away from the real axis". An earlier paper has "a distance larger than 0.15" (arXiv:1005.1993, abstract), which the second point does not bear out. So between these two lattices **the distance has fallen by a sixth**. Whoever believes in beta* should point to this. Is it the beginning of the pinch?

*Test (GUIDE, scratch/zero_angle.py, zero_angle2.py).* In a world with one scale a zero is a fixed complex value x_0 of the box size x = L a(beta) sqrt(sigma). The function a(beta) sqrt(sigma) is measured on the real axis (hep-lat/0307017, arXiv:2106.00364), and a polynomial through the points can be continued to the zeros:

| L | zero in beta | abs(x_0) | arg x_0 |
|---|---|---|---|
| 4 | 2.197 + .150 i | 2.18(3) | -.41(2) |
| 6 | 2.313 + .125 i | 2.16(2) | -.42(1) |

Within the errors this is one and the same point, and no parameter was adjusted. From the 4^4 zero alone the 6^4 zero is predicted at 2.310 + .122 i. So the fall of the distance is the known bump in the running of the lattice spacing (-d log(a sqrt(sigma))/dbeta = 2.5 at beta = 2.2, 3.2 at 2.31, 3.45 at 2.4) and not a pinch. (Polynomials of degree 4 to 6 that fit the data give 2.11 to 2.20 and .36 to .42 for L = 4.)

*Prediction, for whoever has a larger computer:*

| lattice | 8^4 | 12^4 | 16^4 | 24^4 | limit |
|---|---|---|---|---|---|
| one scale (gap) | .118 | .120 | .127 | .141 | .154 |
| approach to a transition, L^(-.45) through the two points | .110 | .092 | .081 | .068 | 0 |

*My own runs on 8^4 and 12^4 (GUIDE, rough; scratch/slope_distance.py).* I could not extract the zeros from them directly: the fit of the density of states does not converge with my errors, and on 6^4 it gives .19(2) instead of .125 (scratch/own_zeros.py, FAILED). But a zero at the distance eta adds terms of order 1/eta to dp/dbeta, so the largest slope times eta should be about constant. In U(1) it is: 102 x .0259 = 2.6 for r = 2 and 742(50) x .00306 = 2.3(0.2) for r = 4, although eta changes by a factor 8.5 (distances from arXiv:1202.2109, Table V). In SU(2) it is 5.9(0.2) for r = 2 and 6.6(0.3) for r = 3. With the mean 6.3 the slopes 50.9(1.9) for r = 4 and 46.9(2.2) for r = 6 give the distances 0.123(0.008) on 8^4 and 0.134(0.009) on 12^4. On the way to a transition (.092 on 12^4) the slope for r = 6 would be about 68(3). So up to 12^4 the distance has stopped falling, as it must in a world with one scale.

A direct calculation of the zero on 12^4 would settle this point better than my slopes. None of it reaches the photon world with a beta* beyond 2.8: there the distance falls to 0 only for boxes that are large at beta near beta*, and for beta* = 3.2 that means boxes well above 80^4. (The zeros count every state, so they see the hidden photon as well.)

All of section 8 speaks about couplings up to 2.8. It cannot exclude a beta* beyond.

## 9. The weakest place

**(P) There is a finite beta* such that p(r;beta*) > 1/46 for every r.**

By section 3 every world without a gap and without an accident needs (P) (ARGUED; the step used is the one that section 10 marks as not proved). (P) is necessary and not sufficient: at a coupling where two vacua coexist no box is cold either, although each of them may have a gap. SU(5) with the Wilson action is an example (9.1, end of item 5). If (P) is false, every beta has a cold box, and what remains is a gap or a world of type (V). *U(1):* (P) is true, beta* = 1.01.
What makes (P) weak for SU(2):

**(i) The shift must turn round.** For a photon that carries the centre, confinement itself has to disappear beyond beta*, so the change of beta that doubles a length has to fall to 0 for the string tension and for T_c as well. It is measured to be .20 to .24 and growing (8.1), as asymptotic freedom demands, with the limit .2575. For the hidden photon (H) these two numbers prove nothing, because there the string tension and T_c go on as usual and only the entropy changes. What counts against (H) are the pressure (section 5) and the box numbers themselves: their shift from r = 3 to r = 6 is .26(1) (8.3).
*Where can it still happen?* The turn has to come between 2.8 and the threshold beta_2(sigma) of the record: above that threshold one cold box of the expected size proves the gap. The threshold can be computed in principle, but nobody has done it, and with the printed bounds it is astronomically large. *U(1):* the shift is 0.

**(ii) The price has moved into a new accident.** I said that a photon costs nothing. With the data it does cost something. At beta = 2.80 the theory confines, and there a^2 sigma = .0052. The lattice action differs from the continuum by terms of that relative size. So the continuum theory would have to lie within about .005 of a phase boundary, in a theory without a free parameter. For beta* = 3.2 it would be about .0005. Each halving of the spacing at which confinement is still found divides this number by 4. (A small number is not impossible, so this is no contradiction. For (H) the last coupling that counts is that of the pressure and the box numbers, not 2.80.) *U(1):* does not apply, there is no Lambda.

**(iii) Two vacua (ARGUED).** The transition at beta* is most naturally of first order: then there is a photon vacuum with energy density eps_gamma and a confining one with eps_c. Put Delta = eps_gamma - eps_c, x = r sqrt(sigma). On boxes that are not too small the photon vacuum adds X = z_gamma e^(-8 x^4 Delta/sigma^2) to the normalised Z(r,(2r)^3), with log z_gamma >= (5.5327 + 32.18/15)/2 = 3.84, and X^2 e^(-p_gamma) to Z((2r)^4). So a measured p bounds X from above and Delta from below (scratch/delta_bound.py).
 - If Delta <= 0, then p >= 5.0 in every such box. So a photon vacuum that is as low as the confining one would show in p, although the scaling of masses would not notice it.
 - On r = 6 at x = 1.43 I find p = 1.4(0.2) (8.3), at a^2 sigma = .057. With p plus two standard errors this gives Delta >= 0.09 sigma^2.
 - In the photon world Delta must be <= 0 in the continuum. So a cutoff effect of at least 1.6 (a^2 sigma) sigma^2 is needed to make it positive on that lattice. That is a number of order one and not impossible. It has to grow like 1/a^2 if small box numbers are found on finer lattices.
*U(1):* the same form at beta* = 1.01, if the transition there is of first order.

### 9.1 How the next attempt can break the account

**1. One cold box with a known error (this would prove the gap).** Make the constant in the volume-proportional error of the record (T7', one-coupling.md, 4.3) explicit for one shape and x of about 2 to 3, and verify one cold box at a coupling where error plus box number stay below 1/46. This is finite. But the threshold is "fatal for any attempt to settle the matter with a computer" (one-coupling.md, 8.4) as long as the constants are not very much better than the printed ones. *U(1):* fails this test at weak coupling, as it must.

**2. Weaker, and enough against every photon:** P(x_i) <= 5.5 along one sequence x_i -> infinity, or pressure P(T_i) <= .21 T_i^4 along one sequence T_i -> 0. What would remain is an interacting fixed point without relevant singlets. *U(1):* fails this too.

**3. The sign of the electric-magnetic correlation (section 7).** It would exclude every photon. Weakly coupled U(1) is not caught by it, because the action density is not the trace there, and I know no theory with a photon in which all its assumptions hold.

**4. A bound on the slope in beta.**

**Theorem 4 (PROVED; uses only (E1) of the record, which is proved there without outside input).** Let C(r) = sup |dp/dbeta (r;beta)| = sup 96 r^4 |u_A - u_B| over all beta with p(r;beta) <= 1/46. Here u_A, u_B are the mean plaquettes (1/2)<tr U_p> in the boxes r x (2r)^3 and (2r)^4. If for some integer r_0 >= 1
 sum over k >= 0 of 1/C(2^(13k) r_0) = infinity,
then every beta >= 0 has a cold box. So (P) is false and world (U) is impossible. It is enough that C(r) <= c log r for large r, that is, that in a cold box the finite-size effect of the mean plaquette is at most (c/96) (log r)/r^4. (The trivial bound is C(r) <= 192 r^4.)
*Proof.* Put r_k = 2^(13k) r_0, beta_0 = 0, beta_(k+1) = beta_k + 1/(92 C(r_k)). Claim: p(r_k;beta_k) <= 1/92. For k = 0 it is p(r_0;0) = 0. Suppose it holds for k. As long as p(r_k;.) <= 1/46, its slope is at most C(r_k), so on [beta_k,beta_(k+1)] it stays <= 1/92 + 1/92 = 1/46 (continuity). So all these beta are cold, and by (E1) p(r_(k+1);beta_(k+1)) <= 10^(-35) <= 1/92. The beta_k tend to infinity by hypothesis. For C(r) <= c log r the sum is at least sum const/(k+1). QED
*What it means.* The slope of log lambda_j with respect to beta is minus the mean action of the level j. So the hypothesis holds if no level that counts in a cold box is steep in beta, that is, has a total action that differs from that of the vacuum by much more than (log r)/r. A false vacuum is a steep level: its action differs by a multiple of r^3.
*U(1):* the theorem is true there and its hypothesis must fail, since beta* = 1.01 exists.
*What it does not give:* the gap itself, because it leaves world (V). For that one needs a bound on the size of the cold boxes, as in the next theorem.

**5. The inequality (I): the exact place.**

**Theorem 5 (PROVED; the first conclusion uses only Appendix A of one-coupling.md, the second is relative to the inputs of its Corollary 7.7 (b)).** Let beta_0 > 0 be a cold coupling, p_0 in (0,1/46], and kappa a locally bounded measurable function on [beta_0,infinity) such that for all beta >= beta_0 and all r
 **(I)  p <= p_0  implies  96 r^4 |u_A - u_B| <= kappa(beta) p log(1/p),  p = p(r;beta).**
Then every beta >= beta_0 is cold, and for every eps > 0 the smallest cold box is at most A_eps e^((1+eps) K(beta)), K(beta) = integral of kappa from beta_0 to beta. **If liminf K(beta)/beta < 9 pi^2/22 = 4.0376, the continuum theory has a mass gap.**
*Proof.* Write L = log(1/p) (p > 0 for beta > 0, since the transfer matrix has more than one nonzero eigenvalue). (Doubling) If p(m) <= 1/46, then by the proof of (E1) y = S(m;(2m)^3) <= X(p(m)) <= .5056 p(m) and p(2m) <= 2 x 83.6 y^2 <= 42.8 p(m)^2. With l = 3.76 >= log 42.8 this says L(2m) - l >= 2 (L(m) - l), and L(m) >= log 46 > l, so it can be repeated: L(2^i m) >= 2^i (L(m) - l).
(Step in beta) dp/dbeta = 96 r^4 (u_A - u_B), so (I) says |d log L/dbeta| <= kappa as long as L >= log(1/p_0). Fix j >= 1, N = 2^j, L_1 >= max(log(1/p_0), 2l). Let a box m have L >= N L_1 at beta'. Then L >= L_1 as long as K has grown by at most log N. At the end of this interval the box 2^(j+1) m has L >= 2N (L_1 - l) >= N L_1. So the step can be repeated: K grows by j log 2 while the size grows by 2^(j+1) >= 4. The start is a large multiple of a cold box at beta_0, and even. So all beta >= beta_0 are cold with even boxes of size at most const x e^((1+1/j) K(beta)), and j is arbitrary. If liminf K/beta < 9 pi^2/22, choose j and one large beta with (1+1/j) K(beta) < sigma beta, sigma < 9 pi^2/22, and use Corollary 7.7 (b) of the record. QED

*What it says.* p counts populated levels, the left side measures their excess action. So (I) reads: the excess action of the levels of a cold box is at most kappa times their energy. In a theory whose only scale is Lambda this is the trace anomaly. **It splits the problem into two tasks:** in the region where beta is of order one any finite kappa(beta) is enough ("no phase transition"); at large beta the average of kappa has to stay below 4.0376 ("scaling, up to a factor 1.5"). The hard stretch at which the earlier work stopped is inside (I): the chain starts at a cold coupling, which can be proved only at strong coupling, and has to cross the region of order one. Weak coupling methods alone cannot supply it.
*Which p_0?* (GUIDE, scratch/kappa_gas.py.) In a gapped world kappa -> c_0 R(p_0) with c_0 = 3 pi^2/11 = 2.69 and R -> 1 for p_0 -> 0. A dilute gas of the known glueballs and of flux tubes that wind around the box gives c_0 R = 8.7 at p = .04, 3.97 at 10^(-3), 3.4 at 2 x 10^(-5), 3.1 at 10^(-11). So at p near 1/46 (I) with kappa < 4.04 is false even in a gapped world, because the energy of a winding tube falls twice as fast as a glueball mass. A violation measured there would mean nothing. The inequality should be tried with p_0 of about 10^(-5).
*Only a window of p is needed.* The proof works if (I) is known only for L between L_1 and N L_1 (a box with larger L is cold anyway; start the clock when L reaches N L_1), and only for the sizes 2^i r_0. And one coupling beyond max(beta_2(sigma), a constant that depends on r_0) is enough at the end. So the list of boxes is finite, though unknown and very large.
*Data (GUIDE).* For the lightest glueball mass itself (R = 1) the number is -d log(a m_G)/dbeta = 2.44, 3.43, 3.11, 2.99, 3.14 between beta = 2.30 and 2.70 (from arXiv:2106.00364, Table 1), for the string tension 2.80, 3.30, 3.45, 3.44, 3.49, 3.26, 3.15, 3.13, 2.93, 2.91 between 2.18 and 2.80 (8.1). Neither reaches 4.04.
*U(1):* (I) fails near beta* = 1.01 for every locally bounded kappa. For larger beta all boxes are warm, and (I) says nothing. So its content lies in the condition "from one cold coupling on".
*Without a gap* (I) fails: just below beta* for every locally bounded kappa in world (U), and at arbitrarily large beta for kappa = 4.03 in world (V). **This is the exact place: one inequality between two numbers of the same finite box, at the same coupling.** To break the account, prove (I) from one cold coupling on.
*What it cannot do:* a failure of (I) does not prove the account. The mixed fundamental-adjoint action violates (I) and the hypothesis of Theorem 4 at its first-order line, where two vacua exchange their order, and by Theorem 7 of the record it has the same continuum limit as the Wilson action. So a proof of (I) must use something that the mixed action lacks near that line. An argument that holds for every positive SU(2) link action cannot do it.

*The path is free (PROVED, by the same proof).* Of the action the proof uses only that all box numbers come from one transfer matrix, and how fast p changes along the way. So beta may be replaced by the parameter t of any piecewise smooth path of plaquette actions S_t (real class functions), for example in the plane of the fundamental and the adjoint coupling. Then dp/dt = 96 r^4 (mean of dS_t/dt per plaquette in the box (2r)^4 minus the same in r x (2r)^3), and (I) reads: p <= p_0 implies |dp/dt| <= kappa(t) p log(1/p). (Take r_0 even; then only even powers of the transfer matrix occur, and it need not be positive. The path must not pass through the constant action, where p = 0.) If the path starts at a cold point and ends at a Wilson coupling beta >= beta_2(sigma), and A_eps e^((1+eps) K) <= e^(sigma beta), K = the integral of kappa along it, then the continuum theory has a gap. **So one good path is enough, and the next attempt may choose it.** In a photon world of type (U) every path fails: the warm points at large beta are separated from strong coupling by the boundary of the open set of cold points, and every path has to cross it.
*A second test besides U(1): SU(5).* With the Wilson action SU(N) has a first-order transition at strong coupling for N >= 5 and a smooth crossover for N = 2, 3, 4 (CITED, numerical: Springer, Rinaldi, Schaich, arXiv:2311.10243, section II). It is "not a feature of the a_lat -> 0 continuum limit". Where two vacua coexist, p -> log 2, so by (E1) no box of any size is cold there (ARGUED). So for SU(5) (P) is true, and (I) along the Wilson axis from strong coupling is false, and nobody takes this as a sign of a massless particle. **An argument against (P), or for (I) from strong coupling, that would work for the Wilson action of every SU(N) is wrong**, just as one that would work for U(1). It has to use a number that belongs to SU(2), or a better path. (sign.md, section 11, names the same example as a test for its own inequality.) What tells the two kinds of transition apart is the path: the first-order line of SU(N) has an end point in the plane of the two couplings, at an adjoint coupling of about 1.25 (in the normalisation of that source) for N = 2 and at a negative one for N >= 5, so it can be bypassed; the boundary of a photon phase cannot.

**6. The same place in the complex plane.**

**Theorem 6 (PROVED; uses only Appendix A of one-coupling.md).** Let F_r(beta) = Z(r,2r,2r,2r;beta) Z(2r,2r,2r,2r;beta), an entire function of beta that is positive on the real axis. Let beta_0 >= 0 be cold.
(a) *If there are warm couplings above beta_0 and beta* is the smallest one, then for every rho > 0 and all large r the function F_r has a zero within the distance rho of beta*.*
(b) *So if, for some w > 0 and infinitely many r, F_r has no zero within the distance w of the interval [beta_0,beta_1], then every beta in [beta_0,beta_1] is cold.*
*Proof.* (a) Let rho < beta* - beta_0 and suppose that for infinitely many r F_r has no zero in the disc |z - beta*| < rho. For these r p(r;z) = 2 log Z_A - log Z_B is analytic there (Z_A, Z_B: the two factors). The action is >= 0, so |Z(z)| <= Z(Re z) <= 1 and Re log Z <= 0; also |log Z(beta*)| <= 12 V beta* with V = 8 r^4, 16 r^4. By Caratheodory's inequality |log Z| <= 36 V beta* for |z - beta*| <= rho/2, so |p| <= 1152 beta* r^4 =: e^(M_r) there. The interval J = [beta* - rho/3, beta* - rho/6] is cold. By (E1), continuity and compactness finitely many box sizes n have D(n;.) <= 2^(-13) on open sets that cover J, and by (E2) p(r;.) <= e^(-c r) on J for r >= n_0, with some c > 0. log|p(r;z)| is subharmonic. Let omega > 0 be the harmonic measure of J in the disc of radius rho/2 minus J, seen from beta*. The two-constants theorem gives log p(r;beta*) <= -omega c r + (1-omega) M_r -> -infinity. So beta* is cold, a contradiction.
(b) If not, the warm set, which is closed, has a smallest element beta* in (beta_0,beta_1], against (a) with rho < w. QED
*Symmetric boxes.* The same proof works with Phi(r) = 16 log Z(r^4) - log Z((2r)^4) in place of p, because p(r) <= Phi(r) (Lemma A1 (e)) and (E2) bounds Phi; even the constant 1152 is the same. So (a) and (b) also hold for the zeros of Z(r^4) Z((2r)^4), that is for the lattices L^4 of section 8.5.

*What it is good for.* (b) can replace (I) in the region of order one: *if the zeros of infinitely many boxes keep some distance from [beta_0,beta_1], and (I) holds for beta >= beta_1 with an average of kappa below 4.0376, then the continuum theory has a gap* (Theorem 5, started at beta_1). The distance may be as small as one likes.
*What it cannot do (found by the third referee; I had claimed the opposite).* A zero-free strip of half-width w at large beta gives cold boxes of size about e^(pi beta/(2w)), so w > 11/(9 pi) = .389 would give the gap without (I) (proof in scratch/theorem6b.md; right, but not usable). For in a confining world the zeros are nearer. A flux tube that winds around the box contributes e^(-2 sigma r^2), and this grows with r as soon as Re sigma(beta) < 0. As sigma is proportional to e^(-5.38 beta), this happens for |Im beta| > pi/(4 x 2.69) = .292, and there the zeros of large boxes are expected (ARGUED). GUIDE: SU(2) gauge theory in two dimensions is solvable, and its zeros do lie where |I_2/I_1| = 1, that is Re sigma = 0 (scratch/tube_zeros.py); the Migdal-Kadanoff recursion for SU(2) in d = 4 has them at .276 to .281 (scratch/ref3_work). So at large beta the zeros are the wrong tool, and (I) is needed.
*Where the idea comes from.* That zeros which stay away from the axis "can be used as a signature for a confining theory" is due to Denbleyker, Meurice and coauthors (arXiv:1112.2734, 1005.1993). I have not seen the proof above elsewhere, but I did not search for it thoroughly.
*U(1):* (a) applies, and the zeros do pinch the axis at 1.01 (8.5).

### 9.2 How the next attempt can prove the account

 - **(E1-photon)**, the counterpart of (E1): if at one coupling and one size r the 64 twisted box numbers are within eps of those of a free photon that Theorem 3 allows, then they stay near it at all larger sizes. With it, one box would prove "no gap", and the step "cost 0 implies type (U)" of 3.1 would become a theorem. *U(1):* Froehlich and Spencer prove a massless phase at large beta, which is a related but different statement; a criterion from one box size is not known to me even there.
 - An exact reason for a massless state. Pure SU(2) at theta = 0 offers none that I can find (6.1).
 - The family of section 3.3: show that the vacuum with the photon stays the lowest one when M and m go to infinity, that is, that Delta <= 0 in the continuum. The sign of this one number is the whole question in the photon world.

### 9.3 Cheap tests by simulation (guides)

The zero-momentum correlator of the local T_12 at t sqrt(sigma) = .5 to 1.5 in SU(2); the electric-magnetic correlation of loops of fixed physical size at 3 to 5 times 1/sqrt(sigma); the lowest complex zero on 12^4 (distance .120 with one scale, .092 on the way to a transition, 8.5); a percolation or magnetisation threshold on 80^4 (3.40 or 3.18?); the absolute entropy below .26 T_c; the critical hopping parameter of the adjoint-Higgs model for beta up to 3; the largest slope of p along a path with a negative adjoint coupling (if the crossover near beta = 2.3 is only the shadow of the end point at adjoint coupling 1.25, the slope becomes smaller there; if it belongs to a photon phase, it does not).

## 10. Hostile reading

I read the text as somebody who wants it to be wrong. Three fresh subagents did the same (scratch/referee1.md, referee2.md, referee3.md, the last one for Theorems 5 and 6 only); their points are worked in. Each of them found something that was wrong: a theorem without a needed hypothesis, a summary that said more than the theorem, and a remark on complex zeros that forgot the winding flux tubes.

**The first step that does not follow** is in section 3.1: "A world with cost 0 is a world of type (U)." The argument is: at large beta and at the scale 1/Lambda the lattice theory is close to the continuum theory; the continuum theory is close to a free photon at large x; a photon is stable under small irrelevant perturbations; so the lattice theory keeps a photon at all sizes. What the record proves is only that for each fixed x the box numbers converge as beta -> infinity. What is used is that at one fixed beta they stay close for all x. This exchanges the limits a -> 0 and x -> infinity, the same exchange that I hold against Grady in 6.3.
*A warning from three dimensions.* Pure compact U(1) lattice gauge theory in d = 3 (Villain action) confines at every coupling: Wilson loops have an area law (Goepfert and Mack 1982; CITED second-hand from arXiv:2611.38488, section 1.2). (I found no source that states a gap at every coupling as a theorem; at large tau the mass is the screening mass below.) And its continuum limit at a fixed coupling constant is the free massless photon: it "converges to the free electromagnetic field as the lattice spacing approaches zero" (CITED: L. Gross, Commun. Math. Phys. 92 (1983) 137, abstract). The two theorems fit together because the screening mass is m_D = (8 pi^2 tau)^(1/2) e^(-2.494 tau) in lattice units (2611.38488, section 6), where tau = 1/(e^2 a) is the length 1/e^2 in lattice units. So for a -> 0 the correlation length, measured in units of 1/e^2, goes to infinity like e^(2.494 tau) tau^(-3/2). This is a world of type (V) whose massless particle is a photon. It does not contradict the step, because in d = 3 there is a relevant singlet that is not made of f: the monopole operator, a point event that creates flux. So its cost is 1, although a count of polynomials in f gives 0. In d = 4 monopoles are particles and not point events, and no local operator creates flux. So the count in 3.1 is safe, and what is missing is only the exchange of the limits. For U(1) a massless phase at large beta is a theorem (Guth; Froehlich-Spencer), for a photon that emerges from SU(2) it is not.
If the step fails, (P) is not necessary: then the lattice theory may have cold boxes at every beta, of a size beyond e^(4.03 beta), and still a photon in the continuum. Theorem 5 covers this case, Theorem 4 does not. This is one more reason to call (I) and not (P) the exact place.

**The largest hole in the account** is not a wrong step but a missing one. I say what is massless and why it stays massless. I do not say what makes it appear. In the N = 2 theory the elementary scalar breaks SU(2) to U(1). In pure Yang-Mills theory a composite field would have to do this at the scale where the coupling is of order one, against the monopoles that become light there. There is no evidence for it, and I have no mechanism. The one published mechanism (section 3.6) works, if it works, only in an order of limits that finite boxes of the pure theory never see.

**Other places where the text leans on something.**
 1. The list in 3.1 is not proved to be complete. An interacting fixed point without relevant singlets would be a world of cost 0 to which the numbers of section 4 do not apply (only p > 1/46 and the pressure bound of the record hold).
 2. Theorems 1 (c), 2 and the second half of 5 are relative to the record, and that is relative to public constructions which nobody has refereed.
 3. Theorem 3 needs (M1) and (M2). For the hidden photon (M1) is false, and then the theorem says nothing.
 4. The floors 5.5327 and 32.18 are minima found numerically with two independent programs. They are not proved.
 5. Section 9 (iii) assumes that the partition function is a sum of two vacua, and uses the numbers of a continuum photon for a lattice box with r = 6.
 6. The statement that the pressure excludes the photon at the measured couplings uses that the true pressure is below that of the ideal gas at 5 T_c. This is perturbation theory.
 7. The link between the sign of the electric-magnetic correlation and the gap is argued in the record, not proved.
 8. All numbers come from couplings up to 2.8, where every simulation finds confinement. Somebody who believes in beta* = 3.5 loses nothing by them, except that the coincidence (ii) becomes worse.
 9. The dynamical estimate at the end of section 7 is partly from memory.

## Sources

Read at the source (full text or the sections named in the text): Cordova and Dumitrescu, arXiv:1806.09592; D'Hoker, Dumitrescu, Gerchkovitz and Nardoni, arXiv:2412.20547; Luty and Rattazzi, hep-th/9908085; Golterman and Shamir, arXiv:1210.4284; De and Sarkar, PoS(LATTICE2018)194; Giudice and Piemonte, arXiv:1708.01216; Athenodorou and Teper, arXiv:2106.00364; Berg and Clarke, arXiv:1612.07347; Fingberg, Heller and Karsch, hep-lat/9208012; Kovacs and Tomboulis, hep-lat/0002004; Greensite, Olejnik and Zwanziger, hep-lat/0401003; Cox et al., hep-lat/9701005; Denbleyker et al., arXiv:1005.1993 and arXiv:1112.2734; Springer, Rinaldi and Schaich, arXiv:2311.10243 (section II); Bazavov, Berg, Du and Meurice, arXiv:1202.2109; arXiv:2611.38488 (sections 1.2 and 6).
Read through a helper: Grady, arXiv:1104.3331, 1306.6921, 1210.1794; Giusti et al., arXiv:2501.10284.
Second-hand or from search summaries: Goepfert and Mack 1982 (through 2611.38488); L. Gross, Commun. Math. Phys. 92 (1983) 137 (publisher's abstract only); Nakayama, arXiv:1501.02280; Hermele, Fisher and Balents, cond-mat/0305401; Patrascioiu and Seiler, math-ph/0002028; Guth; Froehlich and Spencer.
The record: drafts/one-coupling.md, positivity.md, pressure-target.md, stress.md, december-logs.md; record/library; the release READMEs.

## Files (all in scratch/; nothing outside it was changed except this text)

- Numbers of the photon world: photon_numbers.py (floors of p and Phi), flux_types.py (Theorem 3), o2_photon.py, lat_photon.py (free photon on small lattices), tensor_channel.py (section 5).
- Published data: shiftlaw.py (8.1, 8.2), scaling.py, kappa_gas.py (constant in (I) for a gapped world), delta_bound.py (9 (iii)).
- Own simulation: mc.c, driver.py, driver2.py, driver3.py, pdata_pass1.txt, pdata_extra.txt, final83.py, fill83.py (writes 8.3), hotcold.sh, hotcold.txt, slope_distance.py (last part of 8.5), own_zeros.py and own_zeros_test.py (failed attempt to extract zeros).
- Checks: ref_checks.py, harmonic_check.py, referee1.md, referee2.md, referee3.md, ref3_work/ (scripts of referee 3), tube_zeros.py, zero_angle.py, zero_angle2.py, theorem6b.md. Older versions of this text: attack_raw_0212.md and attack_before_*.md.
- Lean: nothing in this account waits for a Lean check, and no Lean file was written.

## Log
- 01:12 first action: opened the folder, listed record, drafts, releases, tools. Next: read the drafts named in the brief.
- Read so far: BRIEF.txt, drafts/december-logs.md, drafts/stress.md section 0, drafts/one-coupling.md section 0, drafts/pressure-target.md section 8 on, record/library/gap-obstruction-inventory.md, both release READMEs. No claim yet.
- What the releases do and do not give (their own words, CITED): existence of a continuum Wightman theory with a conserved stress tensor and OPE, along subsequences of volumes; explicitly NOT a gap, and NOT uniqueness of the infinite-volume limit.
- (about 01:20) First thinking done (nothing proved yet). Direction chosen: (1) sort the possible "no gap" worlds by what is massless and by how many coincidences each needs; the one that needs none is an emergent photon (Maxwell theory has no relevant local operator, and 2 polarisations cannot become 3). (2) Turn it into numbers for the box number p(r), the pressure, the plaquette. (3) Find the place where it is weakest. Checking the record for prior work on this first.
- (about 01:25) Literature search (search summaries only so far, to be read at the source): there are people who hold the view we are asked to try. (a) Patrascioiu and Seiler: massless phase at weak coupling for all non-abelian models, by a percolation argument in d = 2 (hep-th/0002153, math-ph/0002028). (b) M. Grady: a non-confining phase of 4D SU(2) lattice gauge theory at weak coupling, infinite-lattice critical point near beta = 3.2, seen in the percolation of SO(3)-Z2 monopoles (arXiv:1306.6921, hep-lat/0607013). So "the lattice theory changes its nature at weak coupling" is a published claim with a number.
- (about 01:30) Read at the source through a reading helper: Grady 1306.6921 and 1104.3331 (critical point beta = 3.18(8), 3.19(3), correlation length ~ (1/beta - 1/3.18)^(-1.71), "Coulombic phase", infrared fixed point alpha ~ 1.4 possible); Giusti, Hirasawa, Pepe, Virzi 2501.10284 (SU(3), entropy density measured directly, no subtraction: s/T^3 = 0.030(9) at 0.80 T_c, 0.075(7) at 0.90 T_c, continuum extrapolated; one photon would give 4 pi^2/45 = 0.877).
- On file already: at theta = pi SU(2) has Phi >= 4.67 in every even box at every coupling (drafts/positivity.md, Theorem A). So there a unique gapped vacuum is excluded.
- Plan: (A) list of possible gapless worlds with the number of coincidences each needs; (B) exact numbers of a photon world for p, Phi, the 64 twisted partition functions, pressure; (C) what every gapless world does to the sequence beta_r(u) (the coupling at which the box number equals u); (D) weakest place; (E) small Monte Carlo as a guide, with U(1) as positive control; (F) hostile reading.
- 01:43 Correction: three time stamps above first said 01:40, 02:20, 02:55. They had not been read from a clock. The order is right, the times are now marked as estimates.
- 01:45 Raw results of the work between 01:30 and 01:43 saved below (section R). They are being turned into the account.
- 02:52 Referee 1 (fresh subagent, sections 0-7) has reported: Theorems 1 and 2 right, Theorem 3 needs one more hypothesis, 15 points in all; copy in scratch/referee1.md. Being checked one by one and repaired now. Scan: U(1) and SU(2) r = 2, 3, 4 finished, r = 6 running.
- 02:56 All 15 points of referee 1 worked into sections 1 to 7 (backup of the old text: scratch/attack_before_referee1.md). Two of them changed the picture: the pressure measured by the integral method excludes a photon of either kind at the simulated couplings, and the sign of the electric-magnetic correlation is the one consequence in the brief that weakly coupled U(1) does not share.
- 02:59 Section 9 rewritten: (P) is necessary and not sufficient; it can hold only between 2.8 and the unknown threshold of the record; list of five ways to break the account and three ways to prove it; the bound on Delta recomputed with own box numbers.
- 03:00 Section 10 (hostile reading) written: the first step that does not follow is "cost 0 implies type (U)"; compact U(1) in three dimensions shows that such a step can fail.
- 03:02 Found while looking for the U(1) theorems: Golterman and Shamir, arXiv:1210.4284, a published mechanism for a massless photon in an asymptotically free SU(2) theory without a Higgs field. Read at the source, with the follow-up simulation of De and Sarkar. Written up as section 3.6: by their invariance theorem it does not change any box number, so it does not give "no gap" for the pure theory. The three-dimensional U(1) example in section 10 is now cited (second-hand).
- 03:02 Section 0 (the answer in short) written anew. Second fresh referee started on the whole text except 8.3.
- 03:29 Referee 2 has reported (copy in scratch/referee2.md): Theorems 4 and 5 right, wording repaired; the short form of (I) in section 0 was wrong (it is empty where all boxes are warm). Section 9 rewritten: Theorem 5 now with a kappa that may depend on beta, honest numbers for p_0; new Theorem 6 (complex zeros), part (a) after a remark of the referee.
- 03:30 Sections 0, 3.6, 4, 6.4, 7, 8.4, 8.5 and 10 repaired after referee 2.
- 03:39 Whole text read once more; quotation added to 8.5; lists of sources and files and the result line written. Section 8.3 was filled by script at 03:36 from the first pass of the simulation (finished 03:15) and two extra points; cold and hot starts were run from 03:28 to 03:36. More r = 6 statistics are being collected.
- 03:39 Found the theorem of L. Gross (1983): the continuum limit of three-dimensional compact U(1) is the free photon, although the lattice theory confines at every coupling. The example in section 10 is now covered by two theorems and is mentioned in section 0. A third fresh referee was started on Theorems 5 and 6 only.
- 03:43 Section 9.1, item 5: the path of actions in Theorem 5 is free, and SU(N), N >= 5, with the Wilson action is a second test for every argument (source read: arXiv:2311.10243). Section 3.1: the exponents of tuned worlds agree with Theorem 1 (c).
- 04:09 Referee 3 has reported at 04:03 (copy in scratch/referee3.md): Theorem 5, the path version and Theorem 6 (a) right; my remark that the zeros of a gapped world stay .584 away was wrong, because flux tubes that wind around the box bring them to .292. So the old Theorem 6 (b) is right but cannot be used; it is replaced by a statement about the region of order one. Checked by me with the solvable two-dimensional theory. Section 8.5 corrected: the published SU(2) zeros do come closer to the axis between 4^4 and 6^4 (.150, .125), but in the physical length they are the same complex number; prediction for 12^4 added.
- 04:46 Final numbers of the simulation (13 of 14 extra r = 6 points; the job reached its time limit at 04:46) put into 8.3, 8.5 and 9. Shift of beta per doubling from r = 3 to 6: .256(6); p = 3.7(3) on r = 6 at x = 1.2, below the photon floor 5.53. My attempt to extract the complex zeros of 8^4 and 12^4 directly from the mean plaquettes failed; the slopes of p give their distance roughly (.12 and .13). Remark on theta = pi added to 6.1.

RESULT: ACCOUNT, a world without a gap that contradicts nothing known has one free photon below 1/Lambda, it needs the lattice theory to lose its gap at a finite beta* (argued) and it fails if inequality (I) of section 9.1 holds from one cold coupling on (proved relative to the record), and I could prove neither (I) nor its failure.
