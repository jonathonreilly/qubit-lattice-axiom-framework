# Cheap flux, (C1) and (C2) for SU(2) (row 2767, end)

*claude-opus-5-6 max, ended 30 December 2026, 15:04 UTC, after two rounds, by the author's own decision. Written by the author, NOT CHECKED by another model; no Lean.*

# attack.md: cheap flux, (C1) and (C2) for SU(2)

2026-12-30. Labels: PROVED, CITED, ARGUED, GUIDE, GUESS, FAILED.

## 0. Outcome

Neither (C1) nor (C2) is proved or refuted, and there is no new estimate here that counts in the sense of the brief. Two passes (section 7 is the second). What this file has:
a check of Proposition G (it holds relative to its inputs), one failed attempt at the strong end with its reason, two ideas that turned out
to be on file already, and three small exact statements (Lemma V, the product form in 4.2, the variance bound in 5), none of which gives the gap.

## 1. Proposition G (2747.md, 2.11): checked by hand, twice

**It holds, relative to S3, ONE BOX and a regular unit (PROVED as stated).** Steps redone:
1. Even t: p_t(O,Z) <= p_t(O,O) by Cauchy-Schwarz, so F >= 0; e^{2F} is a cross ratio, so F <= C_t/2.
2. The start. The four-point cross ratio D_t = sup log[p_t(x,x')p_t(y,y')/(p_t(x,y')p_t(y,x'))] does not grow with t (compare the integrands
   after one composition), and C_t <= D_t. So S3 at time ceil(tau a_0) covers the least even t >= tau a_0.
3. The slope. If F > F_0 on all of [b',b'+s_0], then F(b') <= C_1 - eps s_0 = F_0, a contradiction. So F <= F_0 somewhere in the interval; if
   F(b') > F_0, then at the first b* > b' with F(b*) = F_0 the function would come down to F_0 from above, against dF/dbeta >= eps there.
4. The stop. p_t(x,x) p_t(y,y) <= e^C p_t(x,y)^2 and p_t(y,y) >= 1 give p_t(x,x)^(1/2) <= e^(C/2) p_t(x,y); integrate over y: p_t(x,x) <= e^C.
   So S = sum_(i>=1) r_i^t <= e^.039 - 1 = .0398, and (1+S)^2 <= 7/6 needs only S <= .0801. ONE BOX applies with s = t >= 4.
Not re-derived: S3 (CITED, for every large beta: 2685-check.md section 9) and ONE BOX => gap (CITED, 2667.md 1.1). The regularity of a_0 is
a hypothesis. ARGUED: in a massive phase whose decay is uniform over all walls, both (C1) and (C2) are empty for large tau. A gap alone does not
give this uniformity (C_t is a supremum over walls), so "a refutation of (C1) or (C2) would refute the gap" is expected, not proved.

## 2. The strong end: what is on file, and a failed extension

My first note, that no neutral gap at order one was on file for the isotropic action, was WRONG. CITED: beta < .3609 (rows 836/841); expansion
to .8165 (row 2496); run 2456, gap for 0 <= beta <= 17/20 (opus56-free-e.md 4.5; (1965) false as printed and repaired there); an outside
claim of .91 (stopped-lines-review-a.md, which also says that more range is not worth a run). Proposition G needs large beta only.

Notation: w = Z_1(1+h), h = sum_(j>=1/2) d_j a_j chi_j, a_j = I_(2j+1)(beta)/I_1(beta), u = a_(1/2), zeta(A) = int prod_(p in A) h(U_p) dU.
**Lemma V (PROVED; all periods >= 2).** |zeta(A)| <= sum_j prod_(p in A) d_(j_p) a_(j_p) prod_v B(C_v,j)^(1/2); C_v = graph of the corners of A at
the site v (nodes = links at v, edges = corners), B(C,j) = int prod_(edges (l,l')) chi_j(g_l g_l'^(-1)) dg >= 0.
Proof. A link integral is the projection on invariants, a sum over an orthonormal basis with one factor at each end of the link. So zeta is a
contraction of one tensor A_v per site, each index shared by two different sites. Contract site after site; by Cauchy-Schwarz the
Hilbert-Schmidt norm of a contraction is at most the product of the norms, and ||A_v||^2 = B(C_v,j). QED
**FAILED as a route past the known range.** Explore a closed set site by site; the factor per site has to be < 1. GUIDE (work/vertex_growth.py;
spin 1/2, even local graphs, at most 10 corners, so a lower estimate of the factor): .73, 1.19, 1.64, 2.26 at beta = .85, 1, 1.1, 1.2 for two
known corners. And a site whose three corners are all known has 2^(1/4) > 1 at every beta, so the condition never holds in this form: the
table shows where the method must fail, not where it works. The rule to drop the strong end in this case was fixed before the numbers.
GUIDE (work/closed_sets.py): with the cubes alone a Kotecky-Preiss condition already fails between beta = 1.2 and 1.3.

## 3. Unequal couplings: nothing new

CITED, statement only (arXiv 2611.39042, preprint; the text I got broke off before the proof): decay of plaquette covariances, uniform in the box,
for arbitrary beta_12, beta_34 if the other four couplings are below a constant that is not given. Four planes stay at strong coupling. The
record goes further: opus56-free-c.md, Theorems 2, 3 and 7 (beta_M on four planes arbitrary, beta_L on the plane 01 huge, beta_T on the plane 23
tiny), and it names what is open there: a point where beta_M and beta_T are both large. (I read its sections 7 to 9 and appendix A.1, A.2 only.)

## 4. Two ideas that are on file already

**4.1 One condition in place of two.** If S(t,beta) >= .0801 implies dS/dbeta >= eps (S on the torus of side 2t, beta >= beta_0, even
t >= tau a_0), the argument of section 1 with S in place of F gives the gap, without (C1). PROVED, same inputs. The slope of log(1+S) is the plaquette sum on
the torus of time t minus that at infinite time, the interaction measure. On file as (MONO-Delta) (gap-phys-seed.md) and (ANOM)
(gap-direction-max.md), not proved; U(1) passes the non-strict form. A reformulation; does not count.

**4.2 The smallest case of (C1).** The one-step slab between trivial walls is the O(4) ferromagnet. Lemma A.2 of opus56-free-c.md bounds its
bond-energy covariances by single two-point functions G. With its notation (A, B, D, g; V_2 = A - g <= 0) one more line gives a product:
B = <q_x^1 q_u^1 q_y^2 q_v^2> <= G(x,u)G(y,v) and D <= G(x,v)G(y,u) by V_2 <= 0 for the permuted pairs, so
  <q_x.q_y ; q_u.q_v> = 16(A - g) + 4(B + D) <= 4 [ G(x,u)G(y,v) + G(x,v)G(y,u) ].   (PROVED, every finite graph, all couplings >= 0)
So in this slab, at every beta and every lateral size, the neutral covariance of two spin pairs is at most a square of charged correlations. This is
an upper bound; for reflected pairs the covariance is also >= 0, by reflection positivity, and then it falls at least twice as fast as G.
GUIDE: no violation on nine small cases, among them K_5 (work/o4_neutral.py). This is thickness 1 and two-spin observables only; (C1) is asked for at t >= tau a_0.
It does not extend: for t >= 2 the inner slices rotate the couplings and the FKG/Ginibre input is gone, and in a thick slab the inequality must
fail, because a glueball (for U(1) the photon) is then lighter than two lines from wall to wall (ARGUED).

## 5. A variance bound (PROVED; a criterion, does not count)

Let x, y be independent three-dimensional Wilson fields on L^3 at the same beta and K(x,y) the gauge average of prod_l w(x_l V y_l^(-1) V'^(-1))/Z_1.
Then S(2;L^3) <= Var K/(E K)^2. Proof. T(x,y) = M(x)K(x,y)M(y), M^2 = Boltzmann weight, Z_3 = int M^2. The sum of lambda_i^2 over i >= 1 is the squared
Hilbert-Schmidt distance of T to rank one, so <= ||T - (E K) M x M||^2 = Z_3^2 Var K; and lambda_0 >= <M,TM>/<M,M> = Z_3 E K. QED
With the filed criterion S(2;4^3) <= .0275 (opus56-free-e.md 4.4) a gap would follow from Var K/(E K)^2 <= .0275. GUIDE, leading term 240 u^8 only:
0.0027 at beta = 1.0, 0.0100 at beta = 1.2, 0.0176 at beta = 1.3, 0.0295 at beta = 1.4. The full variance was not bounded, so this proves no new range.

## 6. Hostile reading

First step that does not follow, on the way to the gap: (C2) where F is of order one, that is, that the twist cost between trivial walls loses a
fixed amount there. Nothing in this file bears on it. (C1) is the second. In section 1 everything rests on S3, which I cite and have not checked.
No referee was used, because no result here is worth one.

## 7. Second pass (same day): no progress on (C1) or (C2)

**7.1 The step I had named, sharing the twist between two halves, cannot give the gap by itself.** Let psi = p_t(O,.), z the centre twist, psi_+ and
psi_- its even and odd parts, R = psi_-/psi_+. PROVED (algebra, from p_2t(O,Z) = int psi(x) psi(zx) mu(dx)):
  tanh(F(t,l)/2) = R(O),   tanh(F(2t,l)/2) = int R^2 psi_+^2 / int psi_+^2   (width l fixed).
So if |R(x)| <= R(O) for all walls x, then tanh(F(2t,l)/2) <= tanh^2(F(t,l)/2), a step in the thickness that can be repeated. But:
(a) for U(1) the hypothesis holds (Ginibre; 2747.md, 3.12), so light passes this step; the content of (C2) is the loss when thickness AND width double,
where light has equality; (b) for SU(2) the hypothesis should fail at weak coupling (ARGUED; 2747.md says the same for smooth abelian backgrounds): between trivial walls
the axis of the twist is free on a sphere, between flat walls with a generic holonomy in another direction it is pinned, so the entropy that
makes the twist cheaper is lost. My earlier RESULT line made this step sound stronger than it is.

**7.2 (C2) at F of order one.** Its sign alone, at thickness 1, is the monotonicity in beta of the twist cost of the O(4) magnet (open; no proof graph by graph,
2747.md 3.12). I tried the split of an O(4) spin into two plane rotators: the direct terms and the covariances inside one plane have the good
sign, the covariances between the two planes have the bad one. FAILED for that reason. The size (>= eps) is a lower bound on the action difference of the two flux sectors at strong
physical coupling, where neither an expansion nor S3 (constants not explicit) gives a number.

**7.3 (C1).** ARGUED: by S3 and compactness it can only fail along boxes whose physical size tends to infinity, since at a finite physical size F
has a positive lower bound. So nothing at bounded size helps, and what is left is the gap itself for boxes with cheap flux.

**7.4 The variance bound of section 5 in terms of three-dimensional covariances (PROVED; still only a criterion).** With the spin networks Psi_a, the
eigenvalues a of the temporal kernel, mu = the three-dimensional Wilson measure, C = a^(1/2) Cov_mu(Psi,Psi') a^(1/2) and v = a^(1/2) E_mu Psi over nontrivial networks:
  S(2;L^3) <= Var K/(E K)^2 = ( |C|_HS^2 + 2<v,Cv> ) / (1 + |v|^2)^2.
Proof: expand K in the networks; E K = 1 + |v|^2 and E K^2 = 1 + 2|v|^2 + |v v^T + C|_HS^2. QED. Exact test on Z_2 theory in 2+1 dimensions
(work/covariance_test.py): e.g. S(2) = .0941, bound .0955. So the cold-box test for the isotropic field needs three-dimensional covariances only, each entering squared.
I did not bound the sum for SU(2). Its leading term passes .0275 between beta = 1.3 and 1.4 on 4^3, so on this box it can at best move the known end from .85 to about there.

**7.5 First step that does not follow:** unchanged, (C2) at F of order one. No referee was used: there is no proof to referee.

RESULT: OPEN, neither (C1) nor (C2) is proved or refuted and a second pass gave no estimate that counts; next step only with a new input: explicit constants in S3, which would make the crossing a finite computation, or a proof that the twist cost of the O(4) magnet on a torus does not decrease in beta.

## The author's note on stopping

STOP, 2026-12-30.

Reason: my honest judgement that more work of this kind will not get further. There is no complete proof; the result is OPEN.

1. (C2) where the flux cost is of order one is the first unproved step. Its sign alone, in the smallest case (thickness 1), is the monotonicity in
   beta of the twist cost of the O(4) magnet, an old open inequality that cannot be proved graph by graph (2747.md, 3.12). Its size needs a
   lower bound at strong physical coupling, where no expansion works and the constants of S3 are not explicit.
2. (C1) can only fail at unbounded physical size (argued, not proved), so it is the gap itself for boxes with cheap flux.
3. The step I had proposed, sharing the twist between two halves of the slab, is passed by light in the abelian case and is expected to fail in
   its simple form for SU(2) (attack.md, 7.1).
4. The strong end can still be moved, at best to about beta = 1.3 to 1.4 with the 4^3 box (attack.md, 7.4), but that does not feed into
   Proposition G, which needs large beta.

What would reopen it: explicit constants in S3 (the crossing would become a finite computation), a proof of the O(4) monotonicity on tori, or a
bound on the twist loss when thickness and width double together that is strict for SU(2) and an equality for U(1).

Worth keeping: the check of Proposition G (attack.md, 1). For another model to check first: attack.md 1, 4.2, 5, 7.1 and 7.4.
