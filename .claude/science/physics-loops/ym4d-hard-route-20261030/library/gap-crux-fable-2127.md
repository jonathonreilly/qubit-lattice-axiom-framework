# FINISH row 2127: fresh crux attempt at beta = 1 (Claude Fable)

Author: Claude Fable 5.2, one session, no cross-check. Research-stage text. Nothing here grants status.

Labels: PROVED (hand proof in this note, one author, not checked by another model), CITED (on file, with row), ARGUED (inference short of proof), GUESSED, GUIDE (floats; proves nothing).

Scripts: `ym4d-crux-fable/<name>`. Exact scripts run with `python3 -I` and use integers and `fractions` only. One float guide is named as such.

## 0. Verdict (updated in place)

Status: FINISHED. Sections 1 to 3 were written before any exact script ran. One float guide had run before (Section 3, disclosure).

- **No gap statement is proved at any coupling above 7/10. The yardstick does not move.**
- C0 (normalisations): all pass, exact.
- C1: the flat-exterior majorant (b) is FALSE for adjoint labels at graph level (K_(3,3): flat value 0, twisted value 1/729, exact). It is PROVED for labels in {0, 1} (Lemma W), with exact compact node weights 1/(n+1)!. So (b) is not a majorant for the character expansion. Kind K1 for (b) as a graph lemma; nothing is shown about the lattice graph itself.
- C2: Q(7/10) = 2.0177, Q(4/5) = 1.7760, Q(1) = 1.4409 (certified, all at beta' = 37/20). The necessary test does not kill at 1. The largest density input that would close the arithmetic at beta = 1 is at least 0.057 at beta' = 37/20.
- C3: no supplier. The density must hold in every subdomain, and it is squeezed between the discounted and the plain rooted sum at beta' (Lemma N and Remark N2). The only proved bound for it is the rooted sum itself, which needs convergence at beta' > beta. A torus-only density (reflection positivity, convexity) does not control subdomains (Example N3). A monotonicity in the domain would need a second Griffiths inequality; majorant (a) has no positive spin weight from beta = 4/5 on (exact, Section 6), and majorant (b) fails C1.
- Binding step: the subdomain-uniform density bound of Lemma N. Largest beta at which the method gives a statement: below 7/10, and only by importing rows 2116 to 2119, so it gains nothing.
- Kill kind: K3 (the proof style has no supplier; its necessary test passes; the target stays open). By rule 13 (d) the reduction is not progress.

## 1. Sources and credits

- CITED. Rows 2116 and 2118 (Codex gpt-6.2-astra), checks 2117 and 2119 (Claude Opus): two-colour walk expansion, full Kotecky-Preiss to 7/10 on even tori with periods >= 6. The four-colouring is by Carbon (agy, row 2016) and Neon (agy, row 2105). Rows 2097/2101: SU(2) vertex projector.
- CITED. Row 2120 (Codex): the selected-pair expansion cannot converge for every exterior above 0.8222. Row 2121 (Carbon): decimation with the same uniform first stage. Row 2122 (Codex, `library/gap-seed1d-astra62.md`): the even-site Cauchy-Schwarz majorant, |I(k)| <= (prod_even J_v prod_odd J_v)^(1/2), J_v >= 0; its scalar face queue fails at 1 by 0.4 percent. I use the majorant of row 2122 as a cited input. Its cross-provider check is not on file at my reading.
- CITED. Row 1858 (Claude Fable, `library/gap-strong-typical-fable.md`): typical-exterior Dobrushin test, one-link floor. Row 2113 (Luna): literature survey, every rigorous criterion found is worst-case.
- CITED. Skeleton sections 0a and 0b (`library/gap-crux-skeleton-combined.md`). S2 binds: a monotone must measure neutral data. The method below works on the neutral partition function itself.
- Ethan Sussman and Levent Alpoge (with Claude and Codex) give the one-bond Bessel spectrum and the abstract KP theorem; they state that the activity estimate is a separate task (quoted in row 2118). Balaban's RG papers are not used at this fixed coupling.
- The Kotecky-Preiss and Dobrushin criteria, Shearer's bound, the Ginibre and Griffiths inequalities and the Aizenman-Simon Ward-identity method are named from memory as known mathematics. None is a load-bearing input of a positive claim here.

## 2. The new mathematics, stated before computing

**The idea.** Every ruled-out method counts polymers or bounds one conditional update over the worst exterior. I try to pay the entropy of closed surfaces with a probability instead of a count. Take a positive polymer gas phi+ that dominates the absolute Wilson activities (a majorant). In that gas, "polymer Gamma is present" is an event, so sum over Gamma through p of phi+(Gamma) P(nothing else touches Gamma) is at most 1 with no counting at all. If the gas is dilute, P(nothing touches Gamma) is at least (1 - rho)^(9 |Gamma|), with rho a density. The discount is then removed by running the majorant at a larger coupling beta' and using that activities scale at least like (b_1(beta)/b_1(beta'))^|Gamma|. The output is full KP at beta from a density bound at beta' > beta. Two candidate majorants: (a) the even-site vertex model of row 2122; (b) a compact Gibbs model, the Wilson measure with one pair of link colours integrated and the other links restricted to the centre ("flat exterior"), which would keep SU(2) compactness that the Gaussian walk bound drops.

**Why it could escape the ruled-out mechanisms.** No absolute coefficient sum over a worst exterior appears: the density is an expectation. No walk series is summed: the 5^m growth of closed walks never enters, because the identity sum of probabilities <= 1 replaces the count. No curvature and no fixed cost per face enter.

**What I must check first (the risk I see before computing).** In an abstract hard-core gas this argument cannot beat a direct rooted sum unless the density bound comes from outside the polymer expansion (a spin representation, a correlation inequality, reflection positivity). So the method lives or dies on a supplier for the density at beta', uniform in subdomains. I state this as the binding step in advance.

## 3. Criteria fixed before the exact runs

Disclosure: before writing this section I ran one float guide, `ym4d-crux-fable/mc_k33_guide.py`, on criterion C1 below. It printed flat value 0.0 and twisted maximum 8.99999. The criterion C1 was written after seeing this. It is confirmed or not by the exact script only.

Notation. r_k = I_(k+1)(beta)/I_1(beta), b_k = (k+1) r_k. Plaquette weight exp(beta u), u = tr(U)/2.

- **C0, normalisations (all exact).** Second moment of one S^3 coordinate 1/4; tenth moment 21/512. One fundamental cube boundary: Haar integral of the six characters 1/16, so the activity is b_1^6/16 = 4 r_1^6. Cycle norms J_4 = 1/4, J_6 = 1/16 (row 2122's J_j = 2^(2-j)). Three adjoint characters at one vertex: integral 1. If one fails, the code is wrong; nothing else is read until it passes.
- **C1, majorant (b), all labels.** Statement tested: for a bipartite graph, labels k_e, and SU(2) elements A_e, B_e on the edges, |Int prod_e chi_(k_e)(g_v A_e h_w^(-1) B_e)| <= Int prod_e chi_(k_e)(g_v h_w^(-1)). Test case: K_(3,3), all labels adjoint, exact rational rotations. If the exact twisted value exceeds the exact flat value in modulus, the statement is false at graph level: K1 for majorant (b) with general labels. Majorant (b) then survives only for labels in {0, 1}, where I prove it by hand (Lemma W). This test says nothing about majorant (a).
- **C2, the method's key quantity.** Let rho_*(beta') be the supremum over subdomains D and plaquettes q of the density of the majorant gas (a). Lemma N (Section 4) gives: full KP-type rooted sum at beta if b_1(beta) <= b_1(beta') (1 - rho_*(beta'))^9. A PROVED floor is rho_*(beta') >= rho_floor(beta') = 4 r_1(beta')^6 / (1 + 4 r_1(beta')^6) (one cube as the subdomain). Key quantity: Q(beta) = max over beta' in {beta + j/20, j = 0..40} of b_1(beta') (1 - rho_floor(beta'))^9 / b_1(beta), with certified rational brackets for r_1. **Kill value: Q(1) <= 1 kills the method at 1 (K3: even the smallest possible density input cannot close the arithmetic).** It must give Q(7/10) > 1. This is a necessary test; it bounds the method from above only (rule 12 (h)): Q > 1 never shows that the method works.
- **C3, the supplier.** If C2 does not kill, the method proves a gap statement at beta only with a PROVED upper bound rho_*(beta') <= 1 - (b_1(beta)/b_1(beta'))^(1/9) at some beta'. I allow three attempts at a supplier. With none, the row ends KILLED under rule 13 (d) (a reduction whose new input is not proved is not progress), kind K3, and I report the largest beta at which a proved supplier exists.

## 4. Statements and proofs

### 4.1 Lemma N (normalisation bound). PROVED

Setting. Lambda is the plaquette set of a finite torus. A polymer is a nonempty set Gamma of plaquettes. Its activity phi(Gamma) is nonnegative, and it is zero unless every link of Gamma lies in at least two plaquettes of Gamma. Two polymers are compatible if they share no link. For D in Lambda, Z_D is the sum over families of pairwise compatible polymers inside D of the product of their activities. N(Gamma) is the set of plaquettes that share a link with Gamma (it contains Gamma). The density is rho_D(q) = 1 - Z_(D minus q)/Z_D, and rho_* is its supremum over all D in Lambda and q in D.

Claim. For every plaquette p,
$$\sum_{\Gamma\ni p}\varphi(\Gamma)\,(1-\rho_*)^{9|\Gamma|}\ \le\ \rho_\Lambda(p)\ \le\ \rho_*.$$

Proof. (i) A polymer is compatible with Gamma exactly when it contains no plaquette of N(Gamma). So the probability that Gamma belongs to the family is pi(Gamma) = phi(Gamma) Z_(Lambda minus N(Gamma))/Z_Lambda. (ii) Order N(Gamma) as q_1, ..., q_n and remove one plaquette at a time. Each ratio Z_(D_i minus q_i)/Z_(D_i) equals 1 - rho_(D_i)(q_i), which is at least 1 - rho_*. (iii) A link of Gamma lies in at least two plaquettes of Gamma, so Gamma has at most 2|Gamma| links. Each link lies in at most four plaquettes outside Gamma. So n <= 9|Gamma|. (iv) Two polymers that contain p are not compatible. So the events "Gamma is in the family", Gamma containing p, are disjoint, and their probabilities add up to rho_Lambda(p). QED

Use. For the even-site majorant (a) of row 2122, phi+_beta(Gamma) = sum over labels k >= 1 on Gamma of prod b_(k_p)(beta) prod_(v even) J_v(k), with J_v >= 0 (CITED, row 2122), and |phi(Gamma)| <= (phi+_even(Gamma) + phi+_odd(Gamma))/2 (row 2122's Cauchy-Schwarz and the arithmetic-geometric mean). The weight prod_v J_v factorises over supports that share no link, because J_v is an integral over independent spokes (ARGUED). So each of the two sums is a hard-core gas as in the setting. For beta <= beta', b_k(beta)/b_k(beta') <= b_1(beta)/b_1(beta') for k >= 1, because each ratio I_(i+1)/I_i increases with beta (ARGUED: standard, not re-proved here; for i = 1 it is the variance argument of row 2118). Then phi+_beta(Gamma) <= (b_1(beta)/b_1(beta'))^|Gamma| phi+_beta'(Gamma), and Lemma N at beta' gives, with lambda = (b_1(beta')/b_1(beta)) (1 - rho_*(beta'))^9,
$$\sum_{\Gamma\ni p}\varphi^+_\beta(\Gamma)\,\lambda^{|\Gamma|}\ \le\ \rho_*(\beta').$$
With lambda > 1 this is a rooted sum with an exponential weight, which is the input of full KP. No polymer is counted.

**Remark N2 (PROVED).** The same proof inside any D gives rho_D(q) >= sum over Gamma in D through q of phi(Gamma)(1 - rho_*)^(9|Gamma|). Also rho_D(q) <= sum over Gamma through q of phi(Gamma), because Z_(D minus N(Gamma)) <= Z_(D minus q). So rho_* lies between the discounted and the plain rooted sum at the same coupling. In particular, for one cube C and majorant (a): a proper nonempty subset of the six faces has a link in exactly one of its faces, so Z_C = 1 + phi+(C) and Z_(C minus q) = 1, and rho_* >= phi+(C)/(1 + phi+(C)) >= 4 r_1^6/(1 + 4 r_1^6). The last step keeps the label k = 1 only: b_1^6 times J_3 = 1/2 at the four even corners.

**Example N3 (PROVED).** A density on the whole domain does not control subdomains or emptiness. Take two polymers a, b that are not compatible, both with activity z. Then P(a absent) = P(b absent) = (1 + z)/(1 + 2z), and P(both absent) = 1/(1 + 2z), which is less than the product. Emptiness events are negatively correlated in a hard-core gas. With a density rho of the full torus only, a union bound gives P(N(Gamma) empty) >= 1 - 9|Gamma| rho, which is useful only for |Gamma| < 1/(9 rho).

### 4.2 Lemma W (flat exterior for fundamental strands, exact compact weights). PROVED

Let (V_1, V_2, E) be a finite bipartite multigraph. Put a unit vector x_v in S^3 on each vertex of V_1, y_w on each vertex of V_2, and a rotation R_e in SO(4) on each edge. Let n_v be half the degree of v. Then
$$\int\prod_{e=(v,w)}2\langle x_v,R_e\,y_w\rangle\ =\ \sum_{\text{pairings}}\ \prod_{v}\frac{1}{(n_v+1)!}\ \prod_{\text{loops}}\operatorname{tr}_4(\text{holonomy of the loop}),$$
where a pairing matches the edge-ends at every vertex in pairs, and the loops are the closed strands that the pairing makes. The integral is zero if a degree is odd. Hence |integral at R| <= integral at R = 1, for every R.

Proof. The integrand is homogeneous of degree deg(v) in x_v. A standard Gaussian vector in R^4 is a uniform direction times an independent radius. So the sphere integral equals the Gaussian expectation divided by the product over vertices of E|xi|^(deg v), and E|xi|^(2n) = 4 times 6 times ... times (2n+2) = 2^n (n+1)!. Wick's rule gives the Gaussian expectation as the sum over pairings, with coefficient +1, of the product over loops of tr(R_(e1) R_(e2)^T R_(e3) ...). The 2 on each edge gives 2^(n_v) at each vertex (half of each factor at each end). The trace of an orthogonal 4 by 4 matrix has modulus at most 4, with equality at the identity. QED

Link to the lattice. With the two selected colours integrated, chi_1(U_p) = 2 <x_v, R_p x_w> with R_p made of the two unselected links. So for labels in {0, 1} the flat exterior maximises the selected integral, and every pairing carries the node factor omega(n) = 2^n/(n+1)! relative to independent passes (1, 2/3, 1/3, 2/15, ...). Rows 2116/2118 set this factor to 1 (their relaxed node price). The factor is the trace of compactness. It does not remove the growth 5^m of single closed walks, which pass each node once.

**What Lemma W does not give.** For labels k >= 2 the character is not a monomial, and criterion C1 shows the flat exterior is not maximal (Section 5). In the power-series expansion every term is dominated by the flat one, but that expansion has no orthogonality, so single plaquettes are polymers with activity near 0.23 and nothing converges.

## 5. Exact results

`ym4d-crux-fable/exact_checks.py` (integers and fractions; 8 s). `ym4d-crux-fable/key_quantity.py`. `ym4d-crux-fable/w2_sign.py`. All run with `python3 -I`.

**C0. PASS (exact).** Second moment 1/4 and tenth moment 21/512, by the monomial formula and by the recurrence. Cube boundary, six fundamental characters, twelve links contracted with the exact moment tensors: 1/16, so the activity is 4 r_1^6. Ten-face shell: 1/256 = 2^chi/2^F. Cycle norms J_4 = 1/4, J_6 = 1/16. Three adjoint characters: 1, both from 64 M_6 - 48 M_4 + 12 M_2 - 1 and from the epsilon formula <eps, eps>^2/36. A third known value, K_(2,4) flat = 1/8 (hand: 3/24), also comes out.

**C1. The statement is FALSE for adjoint labels (exact; K1 at graph level).** On K_(3,3) with all nine labels adjoint, each vertex integral is eps eps/6, and the integral is F(Ad A) F(Ad B^T)/6^6 with F(R) = sum over indices of the six epsilon tensors and the nine matrix entries. F(1) = 0: the 3 by 3 Latin squares cancel in sign. For the signed permutation rotations printed by the script, F = 8. With B_e = A_e^(-1) the twisted integral is 64/46656 = 1/729, and the flat one is 0. (The float guide found 9 with general rotations: GUIDE.) Scope: this refutes the inequality for general bipartite graphs and general labels, which is the generality of the Wick proof. It does not exhibit a failing label set on the lattice graph. Nonplanar trivalent adjoint structures are needed for the sign cancellation; whether the selected lattice graph carries one was not examined.

**Lemma W instances. PASS (exact).** Three multigraphs, six sets of rational rotations each (x -> a x b^(-1), rational unit quaternions), contracted with moment tensors from the monomial formula (not from pairings). Flat values 10/9, 1/8, 1/8; the largest twisted modulus is below 0.13, 0.019, 0.020.

**C2. The necessary test does not kill (certified rationals).** r_1 from the continued fraction R_i = beta/(2i+2+beta R_(i+1)), bracketed from 0 < R_14 < beta/30, and cross-checked against series enclosures. r_1(7/10) = 0.171533..., r_1(4/5) = 0.194871..., r_1(1) = 0.240193....

| beta | Q(beta) | best beta' | rho_floor(beta') | density input allowed, need(beta, beta') | decision |
|---|---:|---:|---:|---:|---|
| 7/10 | 2.017677 | 37/20 | 0.018127 | >= 0.0915 | not killed (required) |
| 4/5 | 1.776036 | 37/20 | 0.018127 | >= 0.0785 | not killed |
| 1 | 1.440913 | 37/20 | 0.018127 | >= 0.057 | not killed |

Reading, with rule 12 (h): the floor is the smallest density the gas can have (one cube). The test can only refute. It did not. A small Q would have killed; a large Q proves nothing.

## 6. C3: three attempts at a supplier, all fail

1. **Rooted sums (PROVED remark).** rho_* <= sup_q sum over Gamma through q of phi+(Gamma) at beta' (Remark N2). A proved bound of this kind exists only at beta' <= 7/10 (rows 2116 to 2119, for their walk majorant). Then Lemma N returns beta < beta' <= 7/10. The method transfers control downward in the coupling only. Nothing starts it above 7/10.
2. **Monotonicity in the domain.** If rho_D(q) were increasing in D, or bounded by a wired finite box, the supremum over subdomains would reduce to one finite computation, and Lemma N would be a finite-size criterion. In an abelian model this is the second Griffiths inequality: for Z_2 gauge theory it would turn a bound on one plaquette expectation into a bound on the number of closed surfaces (ARGUED; not done here). For SU(2) I found no such inequality. Majorant (a) has no positive weight in spin variables: its plaquette weight W2(a, b) = sum_k b_k chi_k(a) chi_k(b) is 0.0660 at (1, -1) for beta = 7/10, and negative from 4/5 on: -0.0068 at 4/5, -0.1201 at 1 (exact brackets, `ym4d-crux-fable/w2_sign.py`). It keeps the first Griffiths inequality for positive-definite functions and nothing more. Majorant (b) would be a compact Gibbs model with centre signs on one colour pair, where a correlation inequality could be tried; C1 removes it for general labels.
3. **Density of the full torus (reflection positivity, convexity).** Such a bound is not uniform in subdomains (Example N3), and the union bound stops at |Gamma| < 1/(9 rho). Jensen's inequality for P(N(Gamma) empty) in a spin representation loses a factor near exp(-beta^2/8) per plaquette (ARGUED from the single-plaquette relative entropy), about 0.12 per plaquette at beta = 1 and more at beta' = 37/20. The arithmetic allows 0.057 per plaquette.

Why the three fail for one reason (ARGUED). In a hard-core gas with no structure beyond positivity, Lemma N cannot beat the rooted sum: by Remark N2 the density input is at least the discounted rooted sum, and the only general upper bound for it is the plain rooted sum. The gain must come from a density bound that is not a polymer sum. That is a statement about the vacuum-subtracted plaquette energy of an inhomogeneous neutral model, which is wall S2 of the skeleton in other words. So the reduction is not strictly weaker than its target, and it is not progress under rule 13 (d).

## 7. What stays, what is closed, what would reopen it

- Stays (PROVED here, one author, unchecked): Lemma N with Remark N2 and Example N3; Lemma W with the exact node weights 1/(n+1)!; the exact counterexample C1; the sign of W2.
- Closed for this row: majorant (b) as a character majorant (K1 at graph level). The normalisation method at beta = 1 (K3: no supplier).
- What would reopen it: one inequality, named (DM). "For a positive majorant of the absolute Wilson activities, the density rho_D(q) is bounded, for every subdomain D, by its value in one fixed finite box with a stated boundary rule." With (DM), Lemma N and the C2 table reduce full KP at beta = 1 to one finite exact computation at beta' near 37/20 with tolerance 0.057. I do not have (DM), and I do not have a majorant for which it is plausible and that survives C1. It is GUESSED, not a result.
- Not done: no Lean. The exact content is three short scripts; the decisive items (C1 integers, C2 rationals) are small enough for a Lean replay if the lead wants one, but a killed row does not need it.

## 8. Method and non-claims

I read rows 2118 and 2122 in full, the kill-kinds paragraph, skeleton sections 0a and 0b, and the head of row 1858. I did not read the other library notes named in the brief beyond their summaries in the brief and in rows 2118 and 2122. No statement here was checked by another model. The Bessel monotonicity used in Lemma N's scaling step is not re-proved. The float guide proves nothing. The row proves no gap statement and no lemma inside the band.

RESULT: killed (K3) at beta = 1 for bare Wilson SU(2) on even 4D tori with periods >= 6: the normalisation (probability) bound with a positive majorant passes its necessary test (Q(1) = 1.44) but has no proved supplier for its subdomain-uniform density input, so it yields no gap statement above 7/10; the compact flat-exterior majorant is refuted for adjoint labels at graph level (K1, exact: flat 0, twisted 1/729) and proved only for labels in {0, 1} (Lemma W).
