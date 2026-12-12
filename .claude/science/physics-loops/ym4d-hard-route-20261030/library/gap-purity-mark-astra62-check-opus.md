# Check of row 1975, `gap-purity-mark-astra62.md` (FINISH row 1977)

Read in full: `library/gap-purity-mark-astra62.md` (754 lines); `library/gap-purity-crux-card.md` (64 lines); `library/gap-direction-astra62.md` (310 lines, row 1968, including (1), (5), (7)-(13b)); `library/gap-direction-astra62-check-opus.md` (128 lines, row 1971).

checker: Opus 5.5 (laptop subagent), 2026-11-30. Line-by-line hand check.

## Plan

1. Read the note, the card, row 1968 and check 1971 in full. (Done.)
2. Check each PROVED step in sections 1-6, in order. Give a verdict per step.
3. Redo the constants with exact arithmetic where useful (python3 -I, scratch folder, guide only).
4. Answer (a), (b), (c). Write the summary, the corrections and the RESULT line.

Computation used as a guide only: python3 -I with `fractions`, in the session scratch folder (outside the repo). numpy is not available under -I. I checked identity (1), the spectator law equality and P' = P P_S exactly on random positive 3x3 nonnegative kernels, u = 3, q = 2, a = 3/5. I also checked the small rational constants of sections 3, 5 and 6. No computed result is a proof step here.

Not checked: the repo-search and citation paragraphs at the top of the note (CITED); the lines of row 1689 (11) and row 1656 (the note re-derives the bound it uses, and I checked that derivation); the Lean receipts; the band ledger.

## 0. Pre-filter Q1-Q4 (ARGUED in the note)

Not PROVED steps. Comments only.

- Q1: right. The split/joined normalizer is exactly the card's purity P = Z_{2u}/Z_u^2 with Z_t = Tr T_0^t.
- Q3: the abelian half is proved in section 1. The 5D half is only that the mark has nonzero weight in 5D SU(2). The note does not compute the sign of a 5D *response of the law*. So the 5D clause of Q3 stays ARGUED. See correction C2 on what "fails Q3" means.
- Q4: log 2 = 0.693 > log(625/457) = 0.313. Right.

## 1. Section 1

### 1a. "The missing scalar", identity (1). Verdict: **HOLDS** (C1, wording).

- Algebra: r(a,b) = Tr(B_aB_b)/(Tr B_a Tr B_b) = P c(a,b)/(p(a)p(b)). Exact. Checked by hand and exactly on a random example.
- Traces as kernel integrals. Each K_{i,f} is positive with K_{i,f} <= T_0, so it is trace class, hence Hilbert-Schmidt. Products of HS operators are HS. Tr(XY) for HS X, Y is the kernel integral with the coordinates exchanged. Words have length u >= 2, so the split into two nonempty products exists. Kernels are pointwise nonnegative by row 1968 (9) (inclusion-exclusion inside the positive integral). So every trace is a nonnegative cylinder integral. HOLDS.
- "Every relative gluing weight": ratios r(a,b)/r(a',b') depend only on p and c. One absolute r fixes P. Event sums give the same identity. HOLDS.
- Positive mass of every legal word for beta > 0. I checked that the row-1968 construction needs only beta > 0 for the parts used here: rho = 1 - 1/t <= e^{-1/t}; (H+14)e^{-H/(48t)} <= 64t for t >= 1; beta(1-rho) = beta/t < 1; kappa <= e^{-61} since beta^24 <= t^24 <= (64t)^48. Row 1968 states the marking for beta >= 1. The note says "in the range of the marking" and does not name the range. See C1. The open set with all required d_j nonzero comes from the section-3 argument (checked there). All centre-twisted terms are positive integrands; the untwisted one gives strict positivity. HOLDS.
- Wording: "a lower bound P >= 457/625 is exactly the seed". The scalar is the per-cube purity inequality of the card itself. See C1.
- Note: (1) alone does not show that P is undetermined by the record laws. That needs a construction. Section 2 supplies it. The section-1 claim is the identity, and that is what it proves.

### 1b. "The abelian response". Verdict: **HOLDS** as a statement about the records. Its use against Q3 is a filter verdict (C2).

- Charge +1/-1 packet: tr = 2cos(theta_A + eps theta_B + eta theta_C) in both orders. So every order difference is zero and the success column V J_j = 0. Then V P_j V* = (V J_j)(V J_j)* = 0. For commuting products, any pattern with a success gives V(J_j ...)(...)* V* = 0. The all-failure pattern gives T. Tensor squares, coupling changes, erasures and the centre projector keep the zero. HOLDS.
- Normalized record = deterministic all-failure record, in 3D and 4D. Joined and split records both put mass one on it. Any readout of the records has zero response. HOLDS.
- 3D: a 2D spatial vertex has 4 edge germs, not 6, so the patch does not exist. Right.
- 5D SU(2): petals in the first three spatial axes; private links set i, j, k; d = 1. Centre twists do not touch contractible spatial petals. Ten vertices in a 4D spatial lattice have at most 10 x 8 = 80 incident edges. With e^{-81}: h_j <= e^{-81} e^{80 beta(1-rho)} <= e^{-1}. HOLDS. Open set of positive mass: as in 4D. HOLDS. This proves a nonzero mark, not a 5D response sign.
- "Consequently ... cannot have the sign required in the gapped 3D abelian test and a different sign in the weak 4D abelian test." Right: the outcome-only response is zero in both. But the clause it fails is the card's "agree for gapped 3D U(1)" clause. That clause tests faithfulness, not soundness. An outcome-only argument gives nothing for 4D U(1), so it does not prove a false gap there. The Q3 failure is a verdict of the card's pre-filter (marked "unchecked" on the card). It is not a theorem that an outcome-based proof of (PUR-io) is impossible. The real obstructions in the note are sections 2 and 5. See C2.

## 2. Section 2, the spectator. Verdict: **HOLDS.**

- S_beta = J + a(I-J): entries a delta_ij + (1-a)/q > 0 for a < 1; spectrum 1 (once), a (q-1 times); rank one at beta = 0. Right.
- Tensoring every cut kernel by S multiplies the mass of a closed word of length t by Tr S^t = s_t = 1 + (q-1)a^t. All normalized record laws at fixed period are unchanged. Joined over split gives r -> r P_S and P -> P P_S. I checked P' = P P_S and equality of all split and joined normalized laws exactly on an example. HOLDS. Random schedules, conditional resampling and data-chosen cutoffs are mixtures of words of fixed length, so they agree too. HOLDS.
- Rank at fixed exterior: kernel K(x,y)S(i,j); at fixed i, j it is a scalar times the old kernel. HOLDS.
- (7), (11), (12): these are ratios of word masses of the same length, or statements about the Wilson field marginal, which the independent spectator does not change. HOLDS.
- (13b) leakage. Product eigenbasis psi_i (x) phi_j, eigenvalue lambda_i b_j, b_j in {1, a}, top lambda_*. Band membership of (i,j) implies band membership of i since b_j <= 1. Weight lambda_i^v b_j^v/(Z_v s_v); sum over all j of b_j^v is s_v. Leakage of (H_all (x) I) reads only i. So the new leakage is at most the Wilson leakage. First line of (13b) is a flag probability, unchanged. HOLDS. (13) and (13a) follow the same way.
- Calibrated limit: 1 - a^u = (1-a)(1 + ... + a^{u-1}) <= u e^{-beta^2}. With beta >= (alpha/2) log n and u <= n, log(n e^{-beta^2}) -> -infinity. So P_S -> 1/q and P' <= P_S < 457/625 eventually for every q >= 2 (2 x 457 = 914 > 625). HOLDS. Since the release calibration gives beta_K/log n_K -> alpha along every K, the comparison passing set is finite. HOLDS.
- Rescaled spectator s_u^{-1/u} S: Tr(S'^u) = 1, so every split word keeps its absolute Wilson mass; Tr S'^{2u} = s_{2u}/s_u^2, so (3) is unchanged. HOLDS.
- Scope (the note says it): this is a comparison class, not a second Wilson model. It refutes only arguments whose premises are invariant under spectator tensoring. See answer (b).

## 3. Section 3, equal marked data and the Wilson seam. Verdict: **HOLDS.**

- Invariance (5). With U -> zU, V -> zV, z_e = +-1: g_x z_e V_e g_y^{-1} (z_e U_e)^{-1} = g_x V_e g_y^{-1} U_e^{-1}. So every X_e is unchanged at fixed gauges and cut signs. A petal holonomy gets a scalar sign; d gets the product of three signs; d^2 is unchanged. So h_j, 1 - h_j and the erased variants are unchanged. Only M changes. Both identities in (5) follow. For a signed single diagram both endpoint factors get prod z^{m_e}, which cancels. HOLDS.
- Fields. Plaquette (1,2) at x: z_{x,1} z_{x+e1,2} z_{x+e2,1} z_{x,2} = (-1)^{x1+1}(-1)^{x1} = -1; (2,3) and (1,3) plaquettes give +1. n/2 is even, so translation by n/2 fixes z. s_{te} = z_e s_e checked in both halves. B_e = z_e s_e V_e = s_{te} V_{te} = A_{te}. So M(B) = M(A) and (5) gives K_f(B,B) = K_f(A,A) for every pattern and placement. HOLDS. (Remark: A itself has (1,2)-curl near -1 in the second half, so A is a high-action field. Nothing in the claim needs otherwise.)
- Nonzero determinants. For one test, d is continuous; inside any open box the three private edges move the three imaginary parts over open sets of R^3; so the zero set has empty interior and the nonzero set is open dense. A finite intersection is open dense. Holonomies stay within 4/16 = 1/4 of 1. HOLDS.
- Crossed bound. C_p = -g_x A_p g_x^{-1} (xi flat, z_p = -1). |C_p - A_p| >= |(-s_p) - s_p| - |C_p + s_p| - |A_p - s_p| >= 2 - 1/4 - 1/4 >= 1. Telescoping and inversion invariance give 1 <= sum |C_e - A_e|; Cauchy-Schwarz on 4 edges gives sum |C_e - A_e|^2 >= 1/4, so the deficit sum is >= 1/8. Squares at even x1, x2: N/4, edge-disjoint. So D(A,B) <= e^{-beta N/32}. HOLDS.
- Diagonal. Untwisted term weight 1/8; gauges within chord 1/32 move each link by at most 2/32; deficit per link <= 1/512; 3N links give 3N/512 = 6N/32^2 <= N/128. D(A,A) >= (1/8)v_0^N e^{-beta N/128}. Ratio <= 8 v_0^{-N} e^{-3 beta N/128} <= e^{-beta N/64} iff (8/v_0)^N <= e^{beta N/128}, true for beta >= 128 log(8/v_0) and N >= 1. D(B,A) = D(A,B) by symmetry of the kernel; D(B,B) = D(A,A) by (5). So (4). HOLDS.
- Almost-sure reading. E_split R = Z_{2u}/Z_u^2 = P by direct substitution. Phi fixes every conditional split-flag law by (5) (split seams of history 2 get z at both ends). R > 1/2 and R o Phi < 2e^{-beta N/32} on a neighbourhood of the constant (A,A) histories; disjoint once beta N > 32 log 4. The split density is positive w.r.t. product Haar, and Phi preserves Haar. So R is not measurable w.r.t. the flag readings. HOLDS. The note says rightly that the neighbourhood has no proved mass uniform in the cutoff.

## 4. Section 4, exact support (6). Verdict: **HOLDS.**

- Failure factors. ||J_j||^2 <= e^{-61}/32^2 = b (row 1968, checked in 1971); erasure multiplies by e^{-h beta} <= 1. Commuting positive contractions give (1-b)^{|J\F|} X <= X prod(I - P_j) <= X with X = prod_{j in F} P_j. Conjugating by V gives the sandwich. Same kernel, so same closed range. HOLDS.
- Factorization S_F = c_F U C_t U*. Erased links appear only in W at the two ends (row 1968 (11)). U*psi is invariant under gauge and centre action on t (change of variables on the erased links, Haar invariant). So the vertex and centre averages act as the identity, and C_t is the bare product convolution. HOLDS.
- C_t strictly positive. exp(gamma q.q') = prod_k exp(gamma q_k q'_k) expands into positive multiples of products of monomials; the form is a positive sum of squared moments; monomials separate points, so Stone-Weierstrass gives f = 0. gamma_e > 0 on retained links (beta or rho beta). HOLDS.
- ker S_F = ker U*, so closed range = closed range of U. W = m_0(t) prod_j w_j(x_j,t) since no plaquette meets two erased sets and d_j reads only its own erased set. The product of the commuting fibre projections has fibre span W(.,t). The range of U is dense in that closed space by truncation of g. HOLDS. (6) is stated for the four-link marking only; the note says so.
- Infinite rank. W w_p^m (p a retained plaquette away from the erased sets) are gauge and centre invariant and in (6). Linear independence: W > 0 on an open set, w_p ranges over an interval there. HOLDS.
- Many placements. Tile side D = 32(k+2); type centres at x in [32i, 32i+8), y, z in [8,16). Different types are at least 24 apart in x; tiles at least 88 apart. Patch extent is 2, so all selected patches are separated. Each translated b_n-cube holds at least (b_n/(8D))^3 full tiles for large n. On X = intersection of the selected ranges, selected Pi_j act as I; the other Pi_j of the same grid commute with them, preserve X and are positive. So N_J >= (selected count) I on X, and X lies in ran H(C) once the selected count >= m_C p/2, which holds since m_C <= b_n^3 and p -> 0. HOLDS.

## 5. Section 5, bound (7). Verdict: **HOLDS.**

- Change of measure. d nu/d mu = R/P. b <= R a.e. and b o Phi = b give b <= R o Phi a.e. (Phi preserves Haar null sets; mu has positive density). So E_mu b <= E_mu min(R, R o Phi) = P E_nu min(1, R o Phi/R). This is (8). HOLDS. Readings at the split seams are Phi-invariant by (5); crossed-seam readings are not, and the note correctly excludes them from the readings.
- R o Phi/R. Magnetic factors cancel; the split electric kernel of history 2 is invariant; D(zU,V) = D(U,zV). So R o Phi/R = prod over the two joined seams of D(U,zV)/D(U,V). HOLDS.
- Mean action. The note re-derives the bound: 4Nt links restricted to angle <= beta^{-1/2}, Haar mass >= (2/pi) int_0^eps theta^2/4 = eps^3/(6 pi); 6Nt plaquettes each with deficit <= (1/2)(4 beta^{-1/2})^2 = 8/beta; trivial cuts cost t log 8 <= Nt log 8. So -log Z <= beta N t A(beta). Convexity of log Z with log Z(0) = 0 gives beta E S <= -log Z. HOLDS. The centre projection at every time has the same spatial marginal (P_0 idempotent, commutes with T). HOLDS.
- Event. Time translation gives each of the six partial sums mean <= N A. Markov: Pr(S_d > N/1024) <= 6 x 1024 A = 6144 A. HOLDS.
- On the event: violators at the two ends <= 8 S_d <= N/128; passing squares >= N/4 - N/128 >= N/8. On a passing square, |C_p - U_p| >= 2 - 1/2 - 1/2 = 1; temporal cost >= N/64; D(U,zV) <= e^{-beta N/64}. HOLDS.
- Lower bound on D(U,V): sampled twist (weight 1/8) and gauges within chord 1/64: deficit <= a^2 + 4/64^2 per link; total <= 2 S_d + 12N/4096 <= 5N/1024 <= N/128 (exact). Ratio <= 8 v_1^{-N} e^{-beta N/128} <= e^{-beta N/256} for beta >= 256 log(8/v_1). Two seams give e^{-beta N/128}. HOLDS.
- Randomized readouts: given the spatial fields, the flag law at each cut is K_f/K, Phi-invariant; the conditional mean of b is Phi-invariant and <= R. HOLDS.
- Sharpness: min(R, R o Phi) is Phi-invariant (Phi^2 = I) and attains (8). eta_K -> 0 since A(beta_K) -> 0 and beta_K -> infinity. HOLDS.
- Scope (my addition, consistent with the note's last paragraph): the conditional mean E_mu[R | readings] is a function of the readings with mean exactly P. So the readings do not lose the purity in mean. They lose it only for pointwise minorants. To use the conditional mean one must know mu, that is, the unmarked dynamics. See C3.

## 6. Section 6. Verdict: **HOLDS.**

- 5D: N = n^4, 4N spatial links per slice, 10 plaquettes per site (6 spatial + 4 temporal), 5Nt links, 16 cut choices. A_5 = [80 + 5 log(6 pi) + (15/2) log beta + log 16]/beta: 10Nt x 8 = 80Nt, 5Nt[log(6 pi) + (3/2) log beta], t log 16. Right. Squares in axes 1,2: N/4. Seam ball: 2N/1024 + 4N x 4/64^2 = 6N/1024 <= N/128 (exact). Twist weight 1/16 gives threshold 256 log(16/v_1). HOLDS. This uses no 5D spectral premise. So the pointwise obstruction is dimension-blind, as an obstruction to a method should be allowed to be.
- Coupling tests: at beta = 0 the electric and magnetic weights are 1, the kernel is the constant, rank one, purity one; kappa = 0. U(1) zero at every beta > 0. SU(2) success positive for beta > 0 (kappa > 0, open set from section 3). beta(1-rho) < 1 and kappa <= e^{-61}. HOLDS.
- Extra data (operator version): in each abelian model the resolved family equals the family with all mass on all-failure, including unnormalized traces. HOLDS.
- Local example: with S = {e}, kappa -> kappa e^{-beta} and the factor on e goes from e^{-beta(1-rho)X_e} to e^{-beta X_e}. Ratio e^{-beta - rho beta X_e} at fixed gauges. HOLDS. So full kernels at new crossed pairs read the temporal half-trace, and a no-go for arbitrary functions of the K_f would cover functions of T = sum K_f, i.e. the purity itself. The scope statement is right.

## Corrections

- C1 (section 1, wording). (i) State that the row-1968 marking's positivity, the contraction bound and h_j <= e^{-1} hold for every beta > 0 (row 1968 states beta >= 1); "in the range of the marking" should name that range. (ii) "a lower bound P >= 457/625 is exactly the seed": say instead that it is the card's per-cube purity inequality, i.e. (PUR-io) at that cutoff. No claim changes.
- C2 (section 1, Q3, Summary and RESULT line). "Fails Q3" is a verdict of the card's pre-filter, which the card marks unchecked. The outcome-only response fails the clause "agree for gapped 3D compact U(1)", a faithfulness clause. It passes the clause "differ for weak 4D U(1)" (zero response, so no false gap). The 5D clause is not tested: section 1 proves only a nonzero 5D mark, not the sign of a 5D response. The note should say that Q3 failure alone does not exclude a proof; sections 2 and 5 are the logical obstructions.
- C3 (section 5, scope). Add: E_mu[R | split readings] is a function of the readings with mean exactly P. So (7) is a statement about pointwise (almost sure) minorants invariant under the one involution Phi, not about the information in the readings. Using the conditional mean needs the law mu, i.e. an estimate of the unmarked dynamics. The note's last paragraph of section 5 implies this; one explicit sentence would fix the scope.
- C4 (section 2, scope). List what the spectator class T (x) S lacks that a Wilson proof may use: the physical slice with no extra factor (the note says this), axis-exchange (hypercubic) symmetry, since the spectator propagates only in time, and any spatial reflection-positivity structure. Arguments that use such premises are outside section 2.

## Answers

(a) Yes. Every PROVED step in sections 1-6 holds by hand. The obstruction is correct in its stated scope: (i) the normalized split and joined record laws, with all row-1968 proved bounds ((7), (11), (12), (13)-(13b), rank one at fixed exterior), are preserved by spectator tensoring, which drives the purity to at most 1/q on every calibrated sequence; so these data alone cannot give (PUR-io); (ii) on the actual Wilson cube, a Phi-invariant pointwise minorant of the seam ratio R has mean at most P eta_K with eta_K -> 0; (iii) outcome-only responses are identically zero in both abelian twins.

(b) Mostly precise. It does NOT exclude: arguments that also use an estimate of the unmarked dynamics (the law mu, the spectrum of T, Z_{2u}/Z_u^2 itself); conditional means of R given the readings (mean exactly P; C3); lower bounds in expectation rather than pointwise; full kernels K_f(U,V) evaluated at new crossed endpoint pairs (they read X_e, section 6); the spectrum of T tested against the projections (6); arguments that use Wilson structure absent from T (x) S (physical slice, axis-exchange symmetry, spatial reflection positivity; C4); and anything aimed at the second plug-in ExpClusters. The Q3 verdict is a filter verdict, not a soundness obstruction (C2).

(c) No. The note gives no new upper or lower bound on the Wilson purity at any cutoff: (7) bounds E b, not P; (3) concerns the comparison model; (4) is a ratio at specified fields, not a thermal mean. No band endpoint moves. (PUR-io) stays open, with the same standing.

## Summary

All PROVED steps hold: identity (1), the abelian zero response, the 5D nonzero mark, the spectator comparison with its (13b) leakage bound and the calibrated limit P_S -> 1/q, the equal-marked-data fields with seam bound (4) and the almost-sure non-measurability, the exact support (6) and its infinite rank for all grids at once, the change-of-measure bound (7) with its re-derived mean-action input, and the 5D extension with A_5. The corrections are wording and scope only. The note is a valid negative result about a method class. It does not move (PUR-io).

RESULT: HOLDS WITH CORRECTION (C1-C4; no step fails). (a) Yes: the obstruction is correct in its stated scope (spectator-invariant use of the record laws and row-1968 bounds; Phi-invariant pointwise minorants of the seam ratio, fraction eta_K -> 0; zero abelian response). (b) Mostly: it does not exclude arguments using the unmarked dynamics, conditional means of R (mean exactly P), expectation-level bounds, full kernels at crossed pairs, the spectrum of T against (6), Wilson structure absent from T (x) S, or ExpClusters; "fails Q3" is a pre-filter verdict on the 3D-U(1) faithfulness clause, not a soundness obstruction, and the 5D clause is untested. (c) No: no band endpoint moves; (PUR-io) stays open.
