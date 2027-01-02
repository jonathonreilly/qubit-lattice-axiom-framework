> Row 2637, snapshot of 2026-12-24T17:55Z of a run that is still going. Author: Claude Opus 5.6 at max effort. NOT CHECKED by another model.

# contraction: one block step with ratio L contracts the irrelevant local part by C L^{-2} (hypothesis H6)

> **Repairs after the referee report (work/referee/CT_report.md: PASS, no fatal point), added by the main worker, 24 Dec 2026.**
> R-1. (Lemma 2.1) Relabelling the INPUT could push its norm above the cap delta, and the text gives no number for the finite shifts of anchors. Stipulate s_0 fixed before L, and apply Lemma 2.1 only to the OUTPUT list of each step and to the start family (or stipulate that the anchor rule commutes with H; then Lemma 2.1 is empty). Cost: C* -> C_J C*. Proof in the report.
> R-2. (Section 5, "it changes nothing else") True for one step with the same input. Along a trajectory (E,K) differs from the text's from the first merged step on. So every statement about trajectories (Theorem 7.1, Lemma 16.2, Theorems 17.4, 19.1, Prop. 34.1 of the text; ML1, P1; H1, H4, H5 of RT) has to be read for the merged recipe.
>   The report lists the seven properties of a step that these proofs use, and why the merger has them: exact identity (two uses of p.160, l.9801-9818); fixed rule, not data dependent; bounds on the real ball by (C1)-(C3) and on the complex disks with a constant e^{4 a c_1} fixed before L; holomorphy; continuity at fixed depth; covariance and locality; sources only in the forced part.
> R-3. (Section 4(a)) If a rule is an average over H, there is one field b for each copy, not for all: apply Prop. 4.1 to each copy separately.
> R-4. (Addition of the main worker: the two recipes have the same couplings at infinite period.) The merger does not change the density. The proof of Lemma T in one-coupling.md uses only the block kernels, the form (7.4) of the density, the class conditions (value, gradient, affine Hessian zero; norms) and P1. All this holds with and without the merger, so the proof applies word for word to two rule sets that differ by the merger:
>   at the same bare coupling the running couplings of the two recipes have the same limits for period -> infinity, and F_{n,K}(h) is one function. At a finite admitted period R the bare couplings with the same target differ by at most 2.4 eps(R), eps(R) <= C e^{-cR} (one-coupling.md, Lemma 1(b)). By the slopes >= 0.8 the text's beta_N(R) is the bare coupling of the merged recipe for a target h_N with |h_N - bbar| <= 3 eps(R).
> C-1. H6 as worded in RT contains neither L^{-2} nor the merger. Theorem C replaces H6 AND the citation of TC Lemma 4 there; what fails for P = 2 is the rate L^{-2}.
> C-2. "Only displayed estimates" (0.2) is too strong: 5.1(c),(d), 4(a) and 2.1 rest on prose of p.186, 160, 141, 43. List 7.6 should contain p.216-217 (holomorphy of the full step). C-3. C* also depends on s_0 and on one more reserve in the list a_out. C-4. The second route (section 8) also needs the start and RT's rewriting at level m_1 symmetrised.

Author: worker (Claude, Opus 5.6), 2026-12-24. Checked by nobody else so far.
Sources: "p., l." = page and line of canli/nov15-text/cym.txt (the text, taken as given). TC = canli/canli-two/TWO_CUTOFFS.md. R1 = canli/canli-two-ref/two-cutoffs_referee1_REPORT.md. CK = drafts/check-2619.md.
RT = work/notes/rect-two-cutoff.md. Scripts: work/notes/contraction/. Labels as in SETUP.md.

## 0. Result

**Verdict.** H6 of RT (section 1.3) is TRUE relative to the text, and with weaker parameters than it lists: k >= 6, P >= 3, J_m >= 4, any a_in that the text admits. It needs one operation that the text does not
perform: labels are averaged with their image under the inversion about their anchor (the "mirror merger"). It is FALSE for P = 2, a value the text allows (P >= 2, p.194, l.11676): there the rate is exactly 1/L, merger or not.
It is FALSE without the merger: the rate 1/L of (13.1) is sharp for the text's own labels. The exponent 2 cannot be improved.

### 0.1 Statement proved

**Theorem C.** Let T be a torus admitted by the text's period threshold, the threshold being imposed on the shortest side; the four sides may be different. Consider the step m -> m-1 with L = L_m, J = J_m. Assume
 (A1) the text's one-step construction on T in its order of choices (Theorem 7.1, p.46-47, l.2580-2618; order p.194-196);     (A2) k >= 6, P >= 3, J >= 4 at every level;
 (A3) the recipe is completed by the mirror merger of section 5, inserted between Lemma 13.1 (p.161) and "Removing constants and affine Hessians" (p.186, l.11233)
      (and by the relabelling of Lemma 2.1, if the anchor convention is not exactly equivariant).
Let x = (E/delta, K/w), delta = g^{11/5}, delta' = g'^{11/5} the caps before and after the step, z the inverse coupling, real, in the closed band (for complex z see 7.4; it is not needed for (C4)).
There are C* >= 1, FIXED BEFORE L (it depends on the group, kappa, J, k, P, a_in, the finite list of exponents a_out; not on L, g, r, T, N, m along a plateau), and eps_L(g) -> 0 as g -> 0 at fixed L, such that for all COMPLEX families x with ||x|| < 1:
  (C1) the contribution R_E of the incoming E to the regular potentials, before constants and Hessians are removed, satisfies after the merger   ||R_E||_{a_out,r;k,t',P} <= (C* L^{-2} + eps_L) delta      [instead of (13.1): C_J/L + eps_L];
  (C2) after the reset  ||E'(z;E,K) - E'(z;0,K)||_{a_in,r;k,t',P} <= (C* L^{-2} + eps_L) delta;
  (C3) ||E'(z;0,K)|| <= eps_L delta',  ||K'(z;E,K)|| <= eps_L w';
  (C4) for ||x||, ||x'|| <= 1/4 the normalised step map F_m satisfies  ||F_m(z,x) - F_m(z,x')|| <= (4/3)(C* L^{-2} + 3 eps_L) ||x - x'||;
  (C5) for the same input, alpha_m, eps_kin(z,E,K) and the scalar are the same with and without the merger; locality, covariance and gauge invariance of the step are kept.
**Converse.** (N1) for P = 2 there are families E of norm <= delta, all labels invariant under the inversion about their anchor, with ||E'(z;E,0) - E'(z;0,0)|| >= (c/L - eps_L) delta.  (N2) for every P the unmerged recipe has families with
||R_E|| >= (c/L - eps_L) delta.  (N3) for every P, with the merger, there are families with ||R_E|| and ||E'(z;E,0) - E'(z;0,0)|| >= (c/L^2 - eps_L) delta.  c > 0 is fixed before L.
So with the merger the exact order of the linear part is L^{-min(2,P-1)}.

### 0.2 Label
**PROVED relative to the text**, in this sense: sections 2-6 and 9 use only displayed definitions and displayed estimates of the text and are complete here. Section 7 (from (C1) to (C2)-(C4)) uses four statements that the text makes in prose, with
page and line; they are listed in 7.6 (CITED). Nobody has verified the text itself. (A3) changes the recipe, so the text's Theorem 7.1 has to be read for the modified map: section 5 shows that all its bounds survive.

### 0.3 Table of the steps
| step | content | source |
|---|---|---|
| 2.1 | anchors can be made exactly equivariant, cost fixed before L | own; class p.44, anchors p.43 l.2410-2413 |
| 2.2 | the mirror label i^ is a label of the family, same anchor, same function up to transport | own; covariance is a class condition, l.2467 |
| 2.3 | parity: the weight-n jet gets (-1)^n under the inversion, all nonabelian terms included | own, two lines; (21.1) p.223, equivariance l.13478 |
| 2.4 | value 0 and affine Hessian 0  =>  the jet vanishes through weight 4 | own, radial gauge (3.2) p.16 |
| 2.6 | jet = 0 through weight D  =>  all derivatives vanish on polynomial directions of total weight <= D | = Lemma 21.1(1), p.225, l.13522; full proof given here |
| 3 | A_0 b = w_1 + w_2 + w_3 + rho, sizes L^{-1}, L^{-2}, L^{-3}, L^{-4} (needs P >= 3, three differences) | (8.19) p.56, p.57 l.3323-3330, Thm 8.1 p.48, Newton remainder p.227 |
| 4 | one mirror pair of small support: C_J L^{-6} + C_L r^C (t + 1/varpi) | (13.7) p.163, (13.9) p.164, l.10085-10088; text's own version (21.24)-(21.27) p.241-242 |
| 5 | the merger; it changes nothing else | own; indicator change p.160 l.9801-9818 |
| 6 | sum over labels: L^4 L^{-6}; large supports exponentially small | (11.7) p.141, (12.1) p.148, (13.5) p.162, (13.2) p.161 |
| 7 | reset, E = 0 or K = 0, complex ball, Cauchy | p.186-189, p.212-215, p.200-201 |
| 8 | second route: quote (21.27) with D_* = 5, no new estimate at all (k >= 6, P >= 5, J >= 8) | (21.27) p.242, l.14527 |
| 9 | converse: three explicit families | own; (21.4), (21.6) p.225-226 |

## 1. What is taken from the text

C_J: constants fixed before L (they may depend on J, k, P, the group, kappa, the exponent list). C_L: constants that may depend on L. o' = pi(o): nearest central root of the fine site o (p.46, l.2549). r = M_c ~ M_f cover radii, t, t' thresholds, t'/t ~ 1,
g/t = 1/varpi_* ~ 1/varpi.
(T1) CLASS (p.44, l.2444-2470). Labels i with anchor o_i in the support X_i, coefficient E_i, norm  sup_x sum_{i: o_i = x} e^{a_in d(X_i)} n_i <= delta,  d = d_{M_f} the cover number, n_i = ||E_i||_old = max_{j<=k} sup_{U in G_{X_i}} sup |D^j E_i(U)[u^1..u^j]| over
 directions |u_e| <= t(1 + d(e,o_i))^P. Every E_i is gauge invariant, E_i(1) = 0, and for a nonwrapping X_i the Hessian of a -> E_i(e^a) at 0 vanishes on every pair of affine link fields c_mu + sum_nu d_{mu nu} x_nu. "The family is covariant under
 translations and H, acting by permutations of labels" (l.2467-2468). In the exponent stands sum_i 1_{G_{X_i}} E_i.
(T2) PRINCIPAL SINGLETON (13.4) (p.162, l.9881-9895): Lin_i(V) = E_tags E_Z[ chi_int,i(Z) E_i(U(abar + gZ)) ] under the output indicator 1_{G_{X'_i}}, anchor o' = pi(o_i). All other E-dependent terms of the new regular potentials: hit norm <= p g delta, p = a fixed
 power of C_L(1 + r + varpi + Upsilon) ((13.2), p.161, l.9832-9835).
(T3) LARGE SUPPORTS (13.5) (p.162, l.9896-9924): ||Lin_i||_{k,t',P;o'} <= C_J n_i + C_L(1 + r + d(X_i))^C t n_i for d(X_i) >= L^{1/3}; no lift, no gauge chart, no Hessian condition is used.
(T4) SMALL SUPPORTS, COMPARISON WITH A_0 b (d(X_i) < L^{1/3}; p.162-164). In the axial gauge of V based at o', b = log V, cut off outside a hull; u(V,Z) = the fine logarithm of the integration variable after a V-dependent fine gauge transformation;
 ||u||_{o,P} = sup_e |u_e|/(1 + d(e,o))^P over the links that E_i or its indicators read. On the support of chi_int,i:
   (13.7), l.9973-9984:  t^{-1}d^alpha(u(V,0) - A_0 b) = O(C_L r^C t) (|alpha| <= k);  t^{-1}du - t^{-1}A_0 db = O(C_L r^C t(1+|Z|)^C);  t^{-1}d^alpha u = O(C_L r^C t (1+|Z|)^C) (2 <= |alpha| <= k);  t^{-1}d^alpha d_s^j u(V,sZ) = O(C_L r^C (g/t)^j (1+|Z|)^C).
   (13.9), l.10022-10031:  with EE_i(u) := E_i(exp(t u)), |d^j EE_i(u)[v_1..v_j]| <= C_J n_i for ||v_q||_{o,P} <= 1, 0 <= j <= k, along the paths s -> u(V,sZ)/t, u(V,0)/t -> A_0b/t, and the radial path s A_0b/t, 0 <= s <= 1 (they stay in the good domain, l.10005-10020).
   l.10033-10036: b/t' and its first normalised V-derivatives have size <= C_J (1 + |y - o'|)^P; higher ones are O(C_L r^C t).
 The same statements in Part II: (21.24), (21.25), p.241, "They are precisely (13.7)" (l.14476), and: "This comparison applies to the actual centered integral even when the anchor is not a block center or the coefficient arose on a tree or crossing" (l.14458).
(T5) COLUMN. ||A_{0,l}|| <= C_J L^{-1}(1+|l|)^{-1} omega_J(l) for l != 0 ((8.19), p.56, l.3306), ||A_{0,0}|| <= C_J L^{-1} (l.3297), A_{0,0}(0) = L^{-1}I, omega_J(l) = prod_i (1+|l_i|)^{-J}, on a complex strip fixed before L; a fine difference multiplies the alias l by
 at most C(1+|l|)/L (l.3323). Row bounds follow by shifting the contour; every fixed moment of the coarse displacement is allowed (l.2679).
(T6) GROUP. An invariant linear form on the Lie algebra vanishes (p.36, l.1971).

## 2. Labels, inversion, jets

**Lemma 2.1 (exactly equivariant anchors).** Let Gamma be the symmetry group of T generated by translations and the signed coordinate permutations H_T that preserve T. The class says that Gamma permutes the labels, E_{gi}(U) = E_i(g^{-1}U), X_{gi} = gX_i, and that anchors
transform covariantly up to finite shifts "needed to express transformed orientations" (p.43, l.2410-2413): o_{gi} = g o_i + a(g,i), |a| <= s_0, s_0 fixed before L, no shift for translations. Then the labels with d(X_i) < L^{1/3} can be relabelled, without changing any term of the density,
so that o_{gi} = g o_i exactly for them; the norm grows at most by the factor (2 s_0 + 1)^4 (1 + s_0)^{Pk} = C_J. (The other labels are not touched: their anchors play no role below, and moving an anchor could change a borderline decision "wrapping / nonwrapping".)
Such small labels are a Gamma-invariant set and nonwrapping about each of their sites (period threshold).
Proof. Put A(i) = { g^{-1} o_{gi} : g in Gamma }. (i) g^{-1}o_{gi} lies in g^{-1}X_{gi} = X_i. (ii) |g^{-1}o_{gi} - o_i| = |a(g,i)| <= s_0. (iii) A(i) has at most |H| = 384 elements, because g^{-1}o_{gi} does not change if g is replaced by a translate of g.
(iv) A(hi) = { h (gh)^{-1} o_{(gh)i} : g } = hA(i). Replace the label i by the copies (i,v), v in A(i), with coefficient E_i/|A(i)|, support X_i, anchor v, and let g(i,v) = (gi,gv). The sum of the copies is 1_{G_{X_i}}E_i, and the anchors are exactly equivariant.
Norm: 1 + d(e,v) <= (1+s_0)(1 + d(e,o_i)), so n_{(i,v)} <= (1+s_0)^{Pk} n_i/|A(i)|; the copies at v come from anchors within distance s_0 of v. QED
 If the conventions are already equivariant, A(i) = {o_i} and nothing changes. New anchors o' = pi(o) are exactly equivariant under the coarse group, because pi commutes with it (odd L, central roots), and the text keeps result anchors "together with [their] translated
 and H-transformed images" (p.156, l.9582). So the factor is paid at most once per step and belongs to C*. (To keep (Hcov) of RT on a torus with unequal sides, let g run over Z^4 x H acting on the lifts of the small labels.) FROM NOW ON THE ANCHORS OF SMALL LABELS ARE EXACTLY EQUIVARIANT; i stands for (i,v).
 This disposes of labels whose natural centre is a link or a plaquette: a plaquette term anchored at its lower corner becomes four copies anchored at the four corners, and the inversion about a corner maps a copy to the copy of the opposite plaquette at the same corner.

**Lemma 2.2 (mirror label).** Let theta_o be the inversion x -> 2o - x. It is a translation composed with -1, so it lies in Gamma for EVERY torus. For a small label i with anchor o put i^ := theta_o i. Then i^ is a label of the family with the same anchor o, (i^)^ = i,
E_{i^}(U) = E_i(theta_o U), X_{i^} = theta_o X_i, d(X_{i^}) = d(X_i), and (gi)^ = g(i^) for all g in Gamma.
Proof. o_{i^} = theta_o o = o. theta_o^2 = 1. Cover numbers are invariant. (gi)^ = theta_{go} g i = g theta_o g^{-1} g i. QED      So i -> i^ is an involution of the set of labels with anchor o and given d; self-mirror labels i^ = i are allowed.
In formulas (theta_o U)(x, x+e_mu) = U(2o-x-e_mu, 2o-x)^{-1}.

For a gauge-invariant function F of finitely many links, C^k near U = 1, and a smooth connection A near 0 in R^4 put   f_{F,A}(h) := F( Hol[ hA(h(. - o)) ] ),  h real, small, OF BOTH SIGNS.  This is the substitution (21.1), p.223; the coefficient of h^n is the part of
engineering weight n (l.13396).

**Lemma 2.3 (parity).** f_{F o theta_o, A}(h) = f_{F,A}(-h). Hence the coefficient of h^n is multiplied by (-1)^n.
Proof. theta_o Hol[B] = Hol[theta_o^* B] with (theta_o^* B)_mu(x) = -B_mu(2o - x). For B = hA(h(. - o)) this is -hA_mu(-h(x - o)) = h'A_mu(h'(x - o)) with h' = -h. QED
 Nothing is expanded in the field: commutator terms, the nonlinearity of the holonomy and of the exponential chart are all included. No census of terms is needed.
 (If one does not want Lemma 2.1: for an inversion about c with c - o = O(1) one gets h'A^{h'}(h'(x-o)), A^{h'}(z) = A(z - 2h'(c-o)); so if f_{F,A} = h^5 P_5(A) + O(h^6) for all A, then f_{F o theta_c, A} = -h^5 P_5(A) + O(h^6). The next corollary holds for shifted centres too.)

**Lemma 2.4 (what the subtractions of the text remove).** Let E be a label function with nonwrapping support: gauge invariant, E(1) = 0, Hessian zero on affine pairs. Then f_{E,A}(h) = O(h^5) for every smooth A.
Proof. The tested sites form a finite set in the lift. By gauge invariance A may be replaced by its radial-gauge representative about 0 (parallel transport along rays; it commutes with the dilation), which is smooth and vanishes at 0 ((3.2), p.16, l.807). Then the link
logarithms are u(h) = h^2 u_2 + O(h^3), where u_2 is an AFFINE link field (the linear Taylor part of A averaged along the link). dE(1) is an invariant linear form, hence 0 (T6). So E(e^{u(h)}) = (1/2) h^4 d^2E(0)[u_2,u_2] + O(h^5) = O(h^5). QED
 So value and affine Hessian are exactly the obstruction through weight 4: cubic and quartic terms in the field, and "constant against anything", are consequences of gauge invariance and need no separate subtraction.

**Corollary 2.5.** For a small label i put E^s_i := (1/2)(E_i + E_{i^}), a function of the links of X_i u X_{i^}. Then f_{E^s_i,A}(h) = O(h^6) for every smooth A. (f is C^6 because k >= 6; its Taylor coefficients of order <= 4 vanish by 2.4, that of order 5 by 2.3.)

**Lemma 2.6 (flat cancellation; Lemma 21.1(1) of the text, p.225).** Let V_a be the set of link arrays C_mu(x) (x the initial site relative to o, values in the Lie algebra) that are polynomials in x of degree <= a-1. Let D <= k-1 and f_{F,A}(h) = O(h^{D+1}) for every polynomial A.
Then d^jF(0)[C_1,...,C_j] = 0 (logarithmic chart) whenever C_q in V_{a_q}, a_1 + ... + a_j <= D.
Proof. (1) Let u(h) = sum_{n=1}^D h^n u_n, u_n in V_n. There are polynomial connections b_n on R^4 with deg b_n <= n-1 such that a(h) = sum_{n<=D} h^n b_n has link logarithms u(h) + O(h^{D+1}). Indeed the logarithm of the holonomy of a link (x,x+e_mu) is a sum of m-linear
 expressions, m >= 1, in values of a_mu on the link; for m = 1 it is the average M_mu a_mu(x) = int_0^1 a_mu(x + s e_mu) ds. At order h^n the terms with m >= 2 are polynomials in b_1..b_{n-1} of degree at most sum_q (n_q - 1) = n - m <= n-2 in x. On polynomials of degree
 <= n-1 the map M_mu is the identity plus a degree-lowering map, hence invertible. Solve for b_n successively.
 (2) A monomial of degree q in b_n has q <= n-1, so h^n b_n(x) = h [ h^{n-1-q} b_{n,q}(hx) summed over q ]. Hence a(h)(x) = hA^{(h)}(hx) with A^{(h)}(z) = sum_{n,q} h^{n-1-q} b_{n,q}(z), a polynomial in z whose coefficients are polynomials in h: no negative powers.
 (3) Let G(h,h') = F(Hol[hA^{(h')}(h .)]). For fixed h' the connection A^{(h')} does not depend on h, so G(h,h') = O(h^{D+1}), uniformly for |h'| <= 1 (Taylor, F in C^{D+1}). With h' = h: F(exp(u(h))) = O(h^{D+1}).
 (4) Take u_n = sum_{q: a_q = n} eps_q C_q. The coefficient of h^{a_1+...+a_j} in F(exp u(h)) is a polynomial in eps; the m-th Taylor term of F is homogeneous of degree m in eps, so the coefficient of eps_1 eps_2 ... eps_j comes from m = j only and equals d^jF(0)[C_1,...,C_j].
 By (3) it vanishes. QED      (Complex arrays: by linearity.)

## 3. The prolonged field

**Lemma 3.1 (three differences).** Let |beta(y)| <= (1 + |y - o'|)^P on coarse links. For 0 <= v <= J-1:  |nabla^v (A_0 beta)(x)| <= C_J L^{-1-v} (1 + |x-o|/L)^P.
Proof. For v <= J-2 this is Theorem 8.1 (p.48, l.2671) with a displacement moment, i.e. (21.7), p.226. For v = J-1: by (T5) the residue symbol of nabla^v A_0 is at most C_J L^{-1-v} [ 1 + sum_{l != 0} (1+|l|)^{v-1} omega_J(l) ], and (1+|l|)^{J-2} omega_J(l) <= C prod_i (1+|l_i|)^{-2} is
summable; this is the very sum displayed on p.57, l.3327 (the text does not use the factor (1+|l|)^{-1} of (8.19) in its count). The bounds hold on the complex strip, which gives the exponential row bound and the moment. QED
 We need v = 3: J >= 4 is enough by this proof; J >= 5 if one quotes only the statement of Theorem 8.1. (Test 2 below: with J = 4 the third differences are bounded, the fourth ones grow.)

**Lemma 3.2 (splitting).** For beta as in 3.1 let w_a[beta], a = 1,2,3, be the part of degree a-1 of the Newton polynomial of A_0 beta at o:  w_a(x) = sum_{|xi| = a-1} binom(x-o, xi) (nabla^xi A_0 beta)(o),  and rho[beta] = A_0 beta - w_1 - w_2 - w_3.
These maps are linear, w_a[beta] in V_a, and   ||w_a||_{o,P} <= C_J L^{-a},   ||rho||_{o,P} <= C_J L^{-4}   if P >= 3 and J >= 4.
Proof. The first bound: 3.1 at x = o and degree a-1 <= 2 <= P. Remainder for |x-o| <= L: by the Newton formula for signed offsets (p.227, l.13614-13650) rho(x) is a sum of third differences of A_0 beta at points within C|x-o| of o, with total absolute coefficient <= C(1+|x-o|)^3;
 so |rho(x)| <= C_J L^{-4}(1+|x-o|)^3 <= C_J L^{-4}(1+|x-o|)^P. For |x-o| >= L estimate the four functions separately: |A_0 beta(x)| <= C_J L^{-1}(2|x-o|/L)^P and |w_a(x)| <= C_J L^{-a}(1+|x-o|)^{a-1}; after division by (1+|x-o|)^P each is <= C_J L^{-1-P} <= C_J L^{-4}. QED
 Both places need P >= 3 (for P = 2 the remainder is only C_J L^{-3}, and section 9 shows that this is not an artefact).

## 4. One mirror pair of small support

**Proposition 4.1.** Let k >= 6, P >= 3, J >= 4. Let i be a label with anchor o and d(X_i) < L^{1/3}, i^ its mirror label, nbar_i = (n_i + n_{i^})/2. On fields V for which both output supports are good,
      || (1/2)(Lin_i + Lin_{i^}) ||_{k,t',P;o'}  <=  [ C_J L^{-6} + C_L r^C (t + 1/varpi) ] nbar_i.                                                              (4.1)
Proof. Let v_1..v_j be output directions, |v_q| <= t'(1 + d(.,o'))^P, 0 <= j <= k.
 (a) *Same gauge, same field for both labels.* i and i^ have the same o, hence the same o', and the same cover number d. The hull is a box about o' whose radius depends on d only (p.141, l.8695-8699), the axial gauge is based at o'. So b = log V and its cut-off extension are the
  same function for i and for i^. (With different cutoffs, both equal to log V on the buffer, the two fields A_0 b would differ by C_L e^{-c_L r} <= C_L t at the tested links: same conclusion.) Put w = A_0 b/t, omega_q = A_0 d_{v_q} b/t.
 (b) *Reduction to E(w).* For j <= 5:  D^j Lin_i(V)[v_1..v_j] = d^j EE_i(w)[omega_1..omega_j] + O( C_L r^C (t + 1/varpi) n_i ).
  By the chain rule D^j Lin_i is the integral of: 1. terms where a derivative meets the Gaussian density: O(C_L r^C t n_i) (l.9917-9922; at fixed Z the profile chi_int does not depend on V, l.9916); 2. terms with a factor d^alpha u, |alpha| >= 2: O(C_L r^C t n_i) by the third line of
  (13.7); 3. chi_int d^j EE_i(u(V,Z)/t)[d_1u/t, ..., d_ju/t]. In 3 replace each d_q u/t by omega_q (second line of (13.7), cost C_L r^C t n_i); then u(V,Z) by u(V,0) along s -> u(V,sZ): one more derivative of EE_i, j+1 <= 6 <= k, and a factor d_s u/t = O(C_L r^C g/t),
  cost C_L r^C varpi^{-1} n_i; then u(V,0)/t by w (first line, again j+1 <= 6 derivatives, cost C_L r^C t n_i). The integrand now depends neither on Z nor on the tree tags, and the mass of chi_int is 1 + O(C_L r^C e^{-c_L varpi^2}) (l.10053). All paths lie in the good domain (T4).
  This is the text's own (21.26) (p.242, l.14496-14512) for D_* = 5; "the resulting value ... is independent of the tree tags" (l.14511).
 (c) *The pair.* The same holds for i^ with the SAME w, omega_q. Averaging: D^j of (1/2)(Lin_i + Lin_{i^}) equals d^j EE^s(w)[omega_1..omega_j] up to the same error, EE^s(u) = E^s_i(exp(t u)).
 (d) *Taylor.* w and omega_q are of the form A_0 beta with |beta(y)| <= C_J (1 + |y-o'|)^P (T4, t'/t ~ 1); so their norms ||.||_{o,P} are <= C_J/L. For j <= 5
      d^j EE^s(w)[omega_1..omega_j] = sum_{n = max(1,j)}^{5} (1/(n-j)!) d^n EE^s(0)[w,...,w, omega_1,...,omega_j] + R,
  R = an integral of the sixth derivative along the radial path with six arguments of norm C_J/L: |R| <= C_J L^{-6} nbar_i by (13.9). (The term n = 0 is E^s(1) = 0.)
 (e) *What survives.* n = 1: d EE^s(0) = 0 (T6). For 2 <= n <= 5 write every argument, tested or not, as w_1 + w_2 + w_3 + rho (Lemma 3.2; sizes C_J L^{-1}, L^{-2}, L^{-3}, L^{-4}) and expand:
   - only w_a's, sum of the indices a <= 5: zero, by Lemma 2.6 with D = 5 and Corollary 2.5;
   - only w_a's, sum of the indices >= 6: <= C_J L^{-6} nbar_i;
   - at least one rho, n >= 3: <= C_J L^{-4-1-1} nbar_i;
   - n = 2, (w_1, rho): zero. w_1 is a constant link field, on the lift the gradient of a linear site function, and the Hessian at 0 of a gauge-invariant function with vanishing first derivative kills gradients against ANY field (p.165, l.10085-10088);
   - n = 2, (w_2,rho), (w_3,rho), (rho,rho): <= C_J L^{-6} nbar_i.
 (f) *Derivatives of order 6 <= j <= k.* Terms 1, 2 as in (b); in 3 replace only the directions: |d^j EE_i(u(V,Z)/t)[omega_1..omega_j]| <= C_J (C_J/L)^j n_i <= C_J L^{-6} n_i. No cancellation is needed (l.10037-10041; l.14513-14517). QED
 Remarks. (1) No factor "number of links" or "size of the support" appears: (13.9) bounds whole direction arrays, and Lemma 3.2 holds for all x; supports of diameter C r L^{1/3}, much larger than L, are included. (2) The same proof with D = 4 and without the mirror label gives C_J L^{-5} for a
 single label, i.e. (13.13), for P >= 2. (3) The second-order expansion in the noise (error varpi^{-2}) would need j+2 = 7 derivatives for j = 5; the first-order one is enough. So k >= 7 is not needed.

## 5. The mirror merger

Let S be the set of incoming labels with d(X_i) < L^{1/3}; i -> i^ is an involution of S that preserves the anchors. The negative logarithm contains sum_{i in S} 1_{G_{X'_i}} Lin_i (absolutely convergent). Put M_i = (1/2)(Lin_i + Lin_{i^}), Y_i = X'_i u X'_{i^}. Then identically
   sum_S 1_{G_{X'_i}} Lin_i  =  sum_S 1_{G_{Y_i}} M_i  +  (1/2) sum_S [ (1_{G_{X'_i}} - 1_{G_{Y_i}}) Lin_i + (1_{G_{X'_{i^}}} - 1_{G_{Y_i}}) Lin_{i^} ].                                     (5.1)
RULE: the regular family keeps the labels i in S with coefficient M_i, support Y_i, anchor o' = pi(o_i); the second sum goes to the forced gas by "Changing good-event indicators" (p.160, l.9801-9818). Nothing is done with the other labels.

**Lemma 5.1.** (a) d_r(Y_i) <= 4 c_1, c_1 = c_1(c_0) fixed before L. (b) M_i is gauge invariant and smooth on G_{Y_i}; Y_i is nonwrapping. (c) h M_i = M_{hi}, h Y_i = Y_{hi} for all symmetries h of the coarse torus. (d) The corrections in (5.1) are admissible for p.160 and the bound K' <= e^{-c_L varpi^2} survives
with a smaller c_L. (e) The scalar, alpha and eps_kin are unchanged. (f) The rule is local: it is read off from the label i, and the support of the new label contains the supports of both constituents.
Proof. (a) Both supports contain o'; d_r(X'_i) <= c_1(1 + d(X_i)/L) <= 2c_1 (p.46, l.2558; (11.7) p.141). (b) Sum of two such functions; both supports lie in the chart about the same anchor. (c) Lin_{hi} = h Lin_i (l.9894-9895; p.186, l.11206-11232) and (hi)^ = h(i^) (Lemma 2.2; coarse symmetries are fine symmetries).
(d) A correction is nonzero only if one constituent support is good and Y_i is not, so it detects an actual output flag in Y_i, and Lin_i is evaluated on its own good domain, where |Lin_i| <= C_J n_i: this is the situation Y > X of p.160. Its hit sum with exponent a_out + 1 is <= C_L(1+r)^C delta, so (12.11) holds after
the delay; "a fixed finite number of these operations preserves exact coverage, predicates, exclusion normalization, and the flagged estimate with reduced reserved exponents" (l.9816-9818). (e) i -> i^ preserves o', so for each output root the sums of the values at 1 and of the affine Hessians B_i (15.7) over
i in S are the same for M_i and Lin_i; alpha comes from the stationary prescription and does not see E. (f) By construction. QED
 Why the merger cannot be avoided: 9, (N2). Why no symmetry of the block rule under theta_o is used: (4.1) compares both labels with E(A_0 b) for one and the same b; the inversion acts on the incoming family only.

## 6. Sum over the labels: proof of (C1)

Fix an output anchor x and an exponent a = a_out of the finite list. (12.1) (p.148, l.9099): c_1 a/L < a_in/2.
 Small supports. By Lemma 5.1(a) and (4.1), and because for fixed o the map i -> i^ permutes {i in S: o_i = o},
   sum_{i in S, pi(o_i) = x} e^{a d_r(Y_i)} ||M_i|| <= e^{4 a c_1} [C_J L^{-6} + C_L r^C(t + 1/varpi)] sum_{o: pi(o) = x} sum_{i: o_i = o} n_i <= e^{4 a c_1} [C_J L^{-6} + C_L r^C (t + 1/varpi)] L^4 delta.
 Large supports, d_i := d(X_i) >= L^{1/3}: by (T3) and e^{a d_r(X'_i)} <= e^{a c_1} e^{a_in d_i/2},
   sum <= e^{a c_1} L^4 sup_{d >= L^{1/3}} [C_J + C_L(1+r+d)^C t] e^{-a_in d/2} delta <= C_J L^4 e^{-a_in L^{1/3}/2} delta + C_L r^C t delta,   and   L^4 e^{-a_in L^{1/3}/2} = L^{-2} * L^6 e^{-a_in L^{1/3}/2} <= (36/(e a_in))^{18} L^{-2}.
 (Any a_in > 0 is good; a_in >= 4 is not needed for this.)
 All other E-dependent terms: (T2), p g delta. Since t, 1/varpi and p g tend to 0 at fixed L (l.10131), (C1) follows with C*_1 = C_J e^{4 a c_1} + C_J e^{a c_1}(36/(e a_in))^{18}. QED

## 7. From (C1) to the Lipschitz constant of the full step

7.1 *Decomposition.* Let F(E,K) be the family of regular potentials before constants and Hessians are removed. R_E := F(E,K) - F(0,K) is by definition the difference estimated in Lemma 13.1, "the K terms, tags, seed set, coupling, weights, predicates, C terms and thresholds are identical in this comparison"
(p.160, l.9820-9822).
7.2 *The reset is affine-linear* (p.186-189). Put together, the operations of these pages give the new regular family as the union of three lists of labels:
     { F_i - F_i(1) - (1/2) B_i[F](C,C) }_i   (l.11233-11248, (15.7), (15.8); the last term for nonwrapping labels only),
     { eps_kin[F] ((1/2) B_gamma(C,C) - atom_gamma) }_gamma   (l.11293-11346, atoms of the output base),      { (alpha + eps_kin[F]) (C_3, C_4 term)_path }_path   (l.11380-11386).
Here B_i[F] is the affine Hessian of F_i and eps_kin[F] the scalar of sum_i B_i[F] at one root (15.9); everything else (indicator moves, clipping discrepancies of the base) goes to the forced gas. This is linear in F apart from the term with alpha, and alpha does not depend on E. Hence E'(E,K) - E'(0,K) = Res(R_E) with the linear map Res
obtained by dropping alpha. Costs: |F_i(1)| <= ||F_i||; |B_i| <= C_J (t')^{-2} ||F_i|| (l.11259-11266), C_J |B_i| (t')^2 for the clover term (l.11285); C_J |eps_kin| (t')^2 for the atoms (l.11340); C_L |eps_kin| (t')^3 for the paths (l.11382). So ||Res(G)||_{a_in} <= (C_J + C_L t') ||G||_{a_out}. With (C1) this is (C2),
C* = C_J C*_1. The clover links are added to the supports at a cost fixed before L.
7.3 *E = 0.* Then R_E = 0. In (15.6) (p.185) the term (C_J/L + eps_L)delta is the contribution of Lemma 13.1 (l.11203); the rest is C_L(1+r+varpi+Upsilon)^C { g^3 + g^{-C}e^{-c_L r} + e^{-c_L varpi^2/(1+r)^C} }, for every K in the ball. Divided by delta' ~ g^{11/5} it is g^{4/5 - o(1)}. Add C_L(...)(t')^3 from the reset.
||K'|| <= e^{-c_L varpi^2} (l.11396), divided by w' = e^{-varpi_c^{1/5}} it tends to 0. This is (C3).
7.4 *Complex families, complex coupling.* (i) What (C4) needs is a bound for complex (E,K) with ||x|| < 1 at REAL z. The ball consists of complex families "with normalization, symmetry and support restrictions" (p.212, l.12832). The measure is then the real one. Sections 2-4 are linear in E, so they hold for complex coefficients.
The bounds (13.2), (13.5), (15.6) and that of K' are obtained from absolute values of the coefficients: "the coefficients u_Gamma may be signed or complex; the tree estimate uses their nonnegative majorants" (p.159, l.9761-9762); incoming complex E, K "are bounded by their absolute majorants" (p.213, l.12892-12895). So (C1)-(C3) hold.
(ii) Complex z in the disks of p.212 (l.12836) is not needed for (C4), nor for Lemma 5.1 of RT (there z is in the real band, and the z-constants come from H1). If one wants it: the principal term is a complex Gaussian with |pi_z| = (|z|/u)^{d/2} pi_u, u = Re z (l.12869); on small supports the factor is <= 2 after the delay, even profile
and unit mass persist, (13.7)-(13.9) hold with u^{-1/2} for g (p.215, l.12960-12968). Section 4 uses the measure only in (b) and (f), and only through these properties. So (C1)-(C3) hold there too, relative to the prose of p.215.
7.5 *Cauchy.* Let Psi(x) = F_m(z,x) - F_m(z,0), holomorphic on ||x|| < 1. By (C2), (C3) and delta <= delta' its norm is <= S := C* L^{-2} + 3 eps_L (E-part: C*L^{-2} + eps_L for E at fixed K, 2 eps_L for E = 0; K-part 2 eps_L; maximum norm). For ||x|| <= 1/4 and a unit vector v, lambda -> Psi(x + lambda v) is
holomorphic for |lambda| < 3/4, so ||D Psi(x) v|| <= (4/3) S. Integrate along segments of the 1/4-ball: (C4). QED
 With H10 of RT (6C*_j <= L^{eta/2}, post-L errors <= L^{-2}/10): (4/3)(L^{-2+eta/2}/6 + 3L^{-2}/10) <= 0.63 L^{-2+eta/2} < L^{-2+eta}. This is what Lemma 5.1 of RT uses. The bound 1/3 is Theorem 17.4 (p.201, l.12182-12186).
7.6 *Prose of the text on which section 7 rests* (CITED, not re-proved): (i) covariance of the output families, p.186 l.11206-11232 (it is also a clause of Theorem 7.1, l.2585, and a condition of the class); (ii) the operations of p.186-189 and their constants, l.11400-11402; (iii) for E = 0 only the second part of (15.6)
remains (l.11203); (iv) the estimates used are absolute, hence valid for complex coefficients (l.9761, l.12892). Only for complex z: p.215, l.12960-12974.

## 8. Second route: quote (21.27)

The text's operator L_X (21.15) (p.231, l.13907) is the operator Lin of (13.4): same integral, "the full indicator 1_{G_Y} of (13.4)", same tags and marginal (l.13909-13913). For it the text DISPLAYS (p.242, l.14527), for a regular coefficient F on a support with d(X) <= L^{1/3} and Jet_o F = 0 through weight D_*:
      ||L_X(F)||_{k,t',P;o'} <= C_J L^{-1-D_*} n_X + C_L r^C (t + 1/varpi) n_X,      k >= max(6, D_*+1), P >= max(2, D_*), J >= max(4, D_*+3)  (l.13755).
Take D_* = 5: k >= 6, P >= 5, J >= 8, all of them free choices of the schedule (k(j) >= 6 and P(j) >= 2 are arbitrary nondecreasing integers, p.194 l.11676; J_0 >= 4 is free, p.196 l.11783). Add to the class the condition E_i o theta_{o_i} = E_i for labels with d(X_i) < L^{1/3}. Then Jet_o E_i = 0 through weight 5
by 2.4 and 2.3, (21.27) gives L^{-6} label by label, and the sum of section 6 gives (C1), with the text's own supports X'_i. The condition is linear, closed and covariant; it is restored after each step by replacing the output label E'_i by the mean of E'_i and E'_i o theta_{o'_i} on the union of the two supports (section 5 with
E'_i for Lin_i; the label E'_i o theta_{o'_i} is in the family, so the density does not change; the cover number at most doubles, so 2a_in must be in the list of output exponents, which is fixed before L). In this form the sharpened contraction is a corollary of a displayed formula and of Lemmas 2.1-2.4; no estimate of this file is needed.
The price is only larger P and J.

## 9. Converse: P = 2 fails, the merger is needed, the exponent 2 is sharp

Take K = 0, z real. tau = a unit vector of the Lie algebra; k(U) as on p.36 (k(e^X) = X + O(X^3), |k(U)| <= r(U), r(UV) <= r(U) + r(V)).
**Common computation.** Let b = c_0 t' chi_R(y) p(y) tau, p a real coarse link field whose components are polynomials of degree <= 3, chi_R a cutoff equal to 1 for |y| <= R, 0 for |y| >= 2R; R is fixed before L, then c_0 = c_0(R,p) so small that all plaquettes of V = e^b have chord <= t'/2. V has no flags. V is abelian.
 (i) A_0 on polynomials ((21.6), p.226, l.13590; it needs |xi| <= 3 <= J-1): A_0(y^xi e_mu)(x) = sum_{gamma <= xi} binom(xi,gamma) (x/L)^{xi-gamma} a_gamma, a_0 = L^{-1}e_mu, |a_gamma| <= C_J/L (anchor o' = 0). The cutoff changes nabla^v A_0 b, v <= 3, on |x| <= L by at most
 c_0 t' C_J L^{-1-v} e^{-c_J R/2}.
 (ii) For a label i with o_i in the cell of 0 and tested links in |x| <= L: Lin_i(V) = E_i(e^{A_0 b}) + O(C_L r^C (t + 1/varpi) n_i). This is 4(b) with j = 0; the axial-gauge field is b + d'phi, and A_0 d'phi is closed because d_1A_0 = Psi d'_1 (Thm 8.1, l.2668), hence a fine gradient on the lift, which E_i does not see.
 (iii) The reset does not help: M_i(1) and (t')^2 B_i are O(C_L r^C (t + 1/varpi) n_i), because A_0 maps affine fields to affine fields ((21.4)) and E_i has value 0 and affine Hessian 0. So E'_i(V) = Lin_i(V) + O(C_L r^C(t + 1/varpi) n_i) for labels with i^ = i.

**Family B_n (for N1, N3).** 2 <= n <= L/3. For a site o and an ordered pair of axes (i,j) let C_ij(o) be the clover (p.187, l.11269), Q_n the boundary of the square of side 2n centred at o in the plane (i,j), and K_ij(o) the mean over the two signs of k( path . Q_n . path^{-1} ), path = the straight path
o -> o +- n e_i, Q_n run through from its end point in positive orientation. Put
      E_{o,ij}(U) = lam < C_ij(o), K_ij(o) - (2n)^2 C_ij(o) >,     lam = c_G delta / (t^2 n^{P+1}),   support = the closed square.
 *Class.* Gauge invariant, real, E(1) = 0. For affine u the linear part of K_ij - (2n)^2 C_ij is flux minus area times curvature = 0, so the affine Hessian vanishes. Covariance: H permutes the 12 pairs; under a reflection of the axis i or j both factors change sign. theta_o maps every E_{o,ij} to itself: i^ = i.
 *Norm.* On the good set |C_ij| <= Ct, |K_ij| <= r(Q_n) <= (2n)^2 t. A direction |u_e| <= t(1+d(e,o))^P has sum <= C n^{P+1} t over the <= 10n links of the loop, so |D^aK_ij| <= C_a (n^{P+1}t)^a (a >= 1), |D^aC_ij| <= C_a t^a. For n^{P+1}t <= 1 (delay) every derivative of order <= k of E_{o,ij} is
 <= C lam t^2 n^{P+1} = C c_G delta. The cover number is 1 (r >> L). With c_G small the family has norm <= delta/2.
 *Response.* p = y_0^3 e_1. By (i) the fine field depends on x_0 only and its (0,1)-curvature is q(x_0) = c_0 t' L^{-2} Q(x_0/L), Q(xi) = 3 xi^2 + alpha_1 xi + alpha_0, |alpha_i| <= C_J. The mean of q over the square minus its clover mean is exactly (1/2)q'' (n^2-1)/3 [mean of m^2 over
 -n <= m < n is (2n^2+1)/6, over -1 <= m < 1 it is 1/2; the linear parts agree], (1/2)q'' = 3c_0t'L^{-4}. So, up to relative errors C_J/L, C_J e^{-c_J R/2} and terms O_L(t) delta,
      E_{o,01}(e^{A_0b}) = lam (c_0t')^2 L^{-2} Q(o_0/L) 4n^2(n^2-1) L^{-4}.
 The least L^1-norm of 3xi^2 + alpha_1 xi + alpha_0 on [-1/2,1/2] is 3/16 (Chebyshev polynomials of the second kind). Sum over the L^4 anchors of the cell, R large before L, L >= L_0(J):
      sum_{o in cell} |E'_{o,01}(V)| >= (c n^{3-P} L^{-2} - eps_L) delta,   c > 0 fixed before L.                                                                        (9.1)
 n = [L/3]: c' L^{1-P}; for P = 2 this is (N1). n = 2: (N3) for every P. QED
**Family A (for N2).** E_o(U) = c_G (delta/t^2) < k_01(o), Ad(U_2(o)) k_02(o+e_2) - k_02(o) > and its images under H about o (384 labels at o, weight 1/384 each). Value 0, affine Hessian 0 (the difference of the curvatures of an affine field is 0), norm <= delta/2, cover number 1. Response with
p = M y_0 e_1 + y_0y_2 e_2: by (i) the fine curvature is F_01 = c_0t'L^{-2}(M + O(C_J)), and F_02 = c_0t'(L^{-3}x_2 + const), so nabla_2F_02 = c_0t'L^{-3}. With M = M(J) large |E_o(e^{A_0b})| >= c delta L^{-5} for all L^4 anchors of the cell, all of one sign: the unmerged labels have norm >= (c/L - eps_L) delta. QED
 Meaning: A is the weight-5 operator F.DF, which is odd; B_n is F.D^2F (weight 6) with coefficient n^4 lam ~ n^{3-P}. The weight (1+d)^P with P = 2 allows nonlocal stencils of size n ~ L whose weight-6 coefficient is of order L. With P >= 3 the class norm controls the third moment of a label and the coefficient stays bounded.

## 10. Answers to the seven points

1. *Subtractions.* Per label: the value E_i(1) and the whole bilinear form B_i on constant curvatures (15.7)-(15.8), (not only its isotropic part, which goes into the coupling). The first derivative and "constant against anything" vanish by gauge invariance. By Lemma 2.4 this kills EVERY term of total weight <= 4, for single labels
without any symmetry, nonabelian terms and all orders of the chart included. Weight 5: every term is odd under theta_o (Lemma 2.3), none is even; they cancel in the pair. Weight 4 is even and is removed by the subtraction, not by parity. The only term outside the parity argument of formal weight 5 is (w_1, rho) = "constant against remainder",
which has no parity and vanishes by gauge invariance (4(e)); TC Lemma 4 does not mention it (CK does). The full list, as a cross-check (indices of the w's): weight 2: (1,1); weight 3: (1,2), (1,1,1); weight 4: (1,3), (2,2), (1,1,2), (1,1,1,1): zero for every single label.
Weight 5: (2,3), (1,1,3), (1,2,2), (1,1,1,2), (1,1,1,1,1): zero for the pair, not for a single label. (1,rho): zero for every single label. All others have weight >= 6. Nonlinearity of the prolongation, tree, gauge, tags, exponential chart in V: they are not counted in powers of L at all; they sit in the errors C_L r^C t of (13.7), which vanish after L is fixed.
2. *Symmetry at every level.* Covariance under translations and H is a condition of the class (l.2467) and a conclusion of Theorem 7.1 (l.2585, proof p.186). It acts by permutation of labels with transported coefficient functions, so "the same coefficient" is automatic. Finite shifts of anchors and midpoint-type labels: Lemma 2.1 (cost C_J).
Averaged rules: the text averages complete transformed identities over H where a choice is not symmetric (l.11225-11232); for tori of different shape this is stipulation H2 of RT. Different supports X'_i, X'_{i^}: union, (5.1). Fine indicators: equal to 1 on the support of chi_int. Large-field masks: they enter only terms of size p g delta or the forced gas.
The step does NOT need any symmetry of the block rule under theta_o.
3. *Same prolonged field?* Yes, although theta_o does not respect the blocks unless 2o is a root position: Lin_{i^} is not Lin_i o theta. Both are compared, with error C_L r^C (t + 1/varpi), with E_i(A_0b) and E_{i^}(A_0b) for one b = log V in the axial gauge at the common o' (4(a)-(c)); the text says explicitly that the comparison holds for anchors that
are not block centres (l.14458) and that the limit value does not depend on the tree tags (l.14511).
4. *Seminorms.* k >= 6 (six derivatives: Taylor remainder for all j <= 5, one noise derivative for j = 5; j >= 6 is direct). P >= 3 (remainder rho, twice in 3.2), necessary by (N1). J >= 4 by (8.19), J >= 5 by the statement of Theorem 8.1. a_in: as in the text. Supports up to cover number L^{1/3}, i.e. diameter C r L^{1/3} >> L, are covered; beyond that the exponential weight pays.
5. *Before / after L*: section 11.
6. *Lipschitz constant*: section 7. E and K are separated exactly as in Lemma 13.1 (difference at fixed K), and E = 0 leaves only the second part of (15.6).
7. *Unequal sides.* The estimate for small supports is one label on the lift (the threshold on the shortest side makes hull and support nonwrapping, l.8700); -1 belongs to H_T and translations are symmetries for every T; there are L^4 fine sites per cell for every T; kernels are built on Z^4 and periodised (l.2686). Large supports, winding or not, need no lift and no
symmetry (T3). The merger commutes with all of H acting on all tori at once, so (Hcov) of RT is kept. Isotropy of eps_kin is not used here (Prop. 2.2 of RT); eps_kin does not change (5.1(e)).

## 11. Constants

| fixed before L (may enter C*) | after L (enter eps_L only) |
|---|---|
| row and moment bounds of A_0 and three differences (l.2643-2653, 3.1); axial strip constant for b (l.9940-9944); chart conversion in (13.9) (l.10026-10031, l.14491) | C_L r^C t: nonlinear prolongation, chart, tree, gauge, tags, covariance derivatives, second V-derivatives (13.7), l.9917 |
| number of multi-indices with j <= k, n <= 6; the constants of 3.2 | C_L r^C/varpi: noise (4(b)); C_L r^C e^{-c_L varpi^2}: profile |
| s_0 of Lemma 2.1; c_1(c_0) and e^{4 a_out c_1}; the finite list a_out | p g delta: all terms with a second small factor (13.2) |
| (36/(e a_in))^{18} for large supports | L^4 C_L t for large supports; hits of the indicator corrections, C_L(1+r)^C delta |
| C_J of the reset (l.11285, l.11290, l.11340, l.11400) | C_L t' of the reset; E-free part g^{4/5-o(1)}; K': e^{-c_L varpi^2}/w' |
| factor <= 2 from complex z on small supports (l.12963) | |

## 12. Numerical tests (floating point or exact; tests, not proofs)

Scripts in work/notes/contraction/. 
Test 1 (test1_jets.py, exact rational arithmetic, 0.4 s): SU(2) in 4D, link logarithms u(h) = sum_{a<=5} h^a C_a with random C_a in V_a (all monomials of degree <= a-1, noncommuting coefficients). Label A of section 9: first nonzero order h^5 (Lemmas 2.4, 2.6). Mean with the mirror label: h^6. Mean with the image under an inversion about a shifted centre, 2c-2o = (1,0,2,-1): h^6.
 Planted errors, all detected: affine Hessian not removed: h^4; partner = image under the reflection of one axis: h^5; wrong sign: h^5.
Test 2 (test2_column.py, 78 s): the text's column (8.3), (8.9), (8.12), (8.15), identities (8.16) to 3e-15. sup |nabla^3 A_0| L^4 (row sums) for L = 3..15: J = 4, bare level: 7786 ... 23910, 24322 (increments shrink like L^{-3}); J = 4 after one earlier step of ratio 3: 9301 ... 33694, 33499 (bounded).
 Control: fourth differences with J = 4 grow (log-like), fifth like L^{1.4}. This supports J >= 4 in Lemma 3.1.
Test 3 (test3_blocksum.py, output test3_output.txt, 5 s): sums over the L^4 anchors of one cell of |E_o(exp(t A_0 y))|, y = a constant noncommuting su(2) field plus two plane waves, t = 0.4, J = 4, L = 5,...,21. Last local exponents (L = 19 -> 21):
   label A, odd part (E - mirror)/2:  L^{-0.96}  (claimed -1);     even part (E + mirror)/2:  L^{-1.96}  (claimed -2);      derivative of the even part in a plane-wave direction:  L^{-1.96};
   planted wrong partner (reflection of one axis):  L^{-1.32}, tends to -1, detected;
   family B_n with n = L/3, L = 9, 15, 21:  P = 2:  L S(L) = 9.9, 11.0, 11.3 (rate 1/L although the label is exactly inversion-symmetric);   P = 3:  L^2 S(L) = 29.7, 32.9, 33.8 (rate 1/L^2).

## 13. Comparison with the existing argument, and what to change elsewhere

TC Lemma 4 (lines 72-79) with R1 section 2 and CK C.1 reaches the right conclusion. Differences: (1) the census of weight-5 terms is replaced by two lines (2.3, 2.4) plus the text's Lemma 21.1(1); (2) "constant against remainder" is treated (missing in TC and R1, present in CK); (3) the noise is expanded to first order only, so k >= 6 suffices (R1 offers this or
k >= 7); (4) J >= 4 instead of 5; (5) shifts of anchors are removed at the start (2.1), so the pairing is an involution and exactly covariant, no average over h^{-1}((hi)^) is needed; (6) P >= 3 is shown to be necessary; (7) the single-label estimate is displayed in the text, (21.27): "not displayed in the November text" (H6) is true only of the pairing and of its use.
Suggested wording of H6: "k >= 6, P >= 3, J_m >= 4 at all levels; the recipe contains the mirror merger (contraction.md, section 5). Then (13.1) holds with C*/L^2 [contraction.md, Theorem C]. Prose of the text used: p.186 (covariance), p.186-189 (reset), l.11203 (E = 0), l.9761 and l.12892 (complex coefficients); real z." In TC (s4), as far as this step is concerned: k >= 7 and a_in >= 4 can be dropped, J_0 >= 5 can stay
or become 4. In (s3) the noise error is varpi^{-1}. H1, H4 of RT must be read for the map WITH the merger (5.1 (a)-(f) is what is needed for that).

## 14. What is weak

(a) The text itself, unverified. (b) THE WEAKEST STEP is the passage from (C1) to (C4), section 7: it uses sentences, not displayed estimates, of the text: the reset is described in two pages of prose (p.186-189; the formula in 7.2 is my reading), that E = 0 leaves only the second part of (15.6)
(l.11203), and that all bounds are absolute, hence hold for complex coefficients (l.9761, l.12892). Every cost I quote has a line. The new part, sections 2-6, uses displayed estimates only. (c) (13.7) is displayed, but its proof on p.163-164 is a page of prose; it carries the claim that all effects of tree, gauge and nonlinearity are O(t) after L is fixed. If (13.7) had an error that is not
small in t, (13.1) and (C1) would fall together. (d) The merger is an addition to the recipe. Bounds, covariance and locality are checked in 5.1; whoever uses Theorem 19.1 of the text (convergence along the full sequence of cutoffs) for the merged map has to add that the merger is a fixed linear operation on the label list, continuous in the norms (true by (5.1),
but not discussed in the text; the text does allow such regroupings on "a new indexed entry with the original dependencies and predicates retained by the exact density identity", p.212, l.12794-12797). (e) Nobody else has read this file.

## 15. Log and rule slips

All lines marked "l." were looked up on 24 Dec. Runs: test 1 (0.4 s), test 2 (78 s, 92 MB, with lock), test 3 (5 s, 216 MB, with lock).
RULE SLIP: the first version of test 3 (1.6 s, with my own lock) peaked at 319 MB resident, above the limit of 300 MB, because link fields were cached. The script now works slab by slab (216 MB at L = 21). No other slip known. Nothing outside work/notes/contraction.md and work/notes/contraction/ was written; work/calc.lock was created and removed only by me during my runs.
