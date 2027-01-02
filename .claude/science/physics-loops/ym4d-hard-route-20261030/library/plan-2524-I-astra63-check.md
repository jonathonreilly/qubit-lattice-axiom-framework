# Check 2527 · the one check of row 2526 (text I of plan 2524)

Checker: Claude Fable 5.2 (model id claude-fable-5-2), a fresh subagent on the laptop, max reasoning effort. Date: 2026-12-21.
Author of INPUT: gpt-6.3-astra at max effort (row 2526). The checker is a different model from a different provider. This is one check. It is not an audit.

Names used below. LANE is the lane folder `.claude/science/physics-loops/ym4d-hard-route-20261030` of the lead's clone. INPUT is `LANE/library/plan-2524-I-astra63.md` (469 lines). BRIEF is `LANE/committee-Y/BRIEF-2526.txt` (48 lines; its lines 15–39 are the plan's text I). PLAN is `LANE/library/next-plan-2524-astra63.md` (571 lines), cited as PLAN:line. Ck is PLAN's one check, `LANE/library/next-plan-2524-astra63-check.md` (row 2525, Claude Opus 5.5 max), cited as Ck:line. N is the November release's `lean/YangMills` directory. "INPUT:n" is a line of INPUT; "(n)" is INPUT's equation (n); "P (5.n)" is PLAN's equation.

Labels. PROVED = a complete written proof exists (I say whose). CHECKED = re-derived or verified by the named checker. ARGUED, GUESSED, CITED as in the process appendix. In the register, HOLD means: I derived the step again from the stated premises and it is correct. A floating-point number below is a guide and never a proof step.

## 1. Verdict in brief

1. **I on the Wilson witness is OPEN.** INPUT does not prove I and does not refute it. INPUT says the same (INPUT:11, 469). I found no counterexample to I, no false step and no false conclusion in INPUT.
2. **Register (section 6): 47 rows; 42 HOLD, 0 FAIL, 5 OPEN.** No OPEN row contains a failed step. Two OPEN rows are the open mathematics: the estimate (16) (row 30), and I, the dip and the gap (row 46). Three are ARGUED passages of INPUT that I did not find wrong and that are not proofs (rows 7, 37, 47). Two of the HOLD rows are HOLD at step depth only (rows 25, 26; section 10 says what I did not write out).
3. **New proved inputs that hold at their stated scope** (author's proofs, CHECKED here by my own derivation; each is conditional on the November statements used as hypotheses and on the PLAN steps that row 2525 checked):
   - (1): $B_M(b)\le A_M(b)\le C_l\,b^{-2-6\theta}v(b)^{2-\theta}$ for $\theta=2^{-l}$, $l\ge 2$, $M\ge 3$, $0<b\le 1$. It improves P (5.3) by the factor $b^{2-2\theta}$ and lowers the test order from 5 to 3.
   - (4): the localized charge estimate, with the cost of each excess frequency priced separately, and its product form (26) with the power $s^5$.
   - Conditional consumers: (6) with (7) gives a hole $w(a/2)=0$, hence the gap by the checked step P:398–453. Any $\lambda>5+M$ suffices where PLAN used $\lambda>2(5+M)$. The near-endpoint form (21) with (7), and the single-reading variant, also hold.
   - (12)–(15): the exact reflection decomposition in the Wilson law, with a gain $v^{5/2}$ on one part only.
   - (22)–(23): a conditional lower bound. If there is no gap and $v(a)\le a^\kappa$ at arbitrarily small $a$, then I fails. The antecedent is unproved.
   - The single-link contraction condition $r<1$ is false on the fine tail of the running defining SU(2) law.
4. **No strict weakening is shown on the Wilson class.** I implies (6) and the first version of (21); D implies (7); no converse is proved; with the partner condition every pair is equivalent to the gap (section 7.1). Under FINISH rule 13 (d) and PLAN §3.3 nothing moves. INPUT claims no progress either (INPUT:188, 297, 431, 440). No band endpoint moves. No lemma at a named coupling is proved.
5. **First unproved step.** The estimate (16): for the product tests at each small physical $b$ with $v(b)>0$, after the limits of INPUT:249, a bound $U+V\le C(1+j+k)^h v^2(1+v)^pL_*(v)^{-\lambda}$ at the same radius $b$. $U$ is a two-copy covariance conditional on one reflected time cut, between insertions at Euclidean time separation of order $1/b$. $V$ is the response on the exceptional set. The physical scale is energy $b\to 0$, time $1/b\to\infty$.
6. **Decisions (section 8).** No counterexample to the target and no false step: no fact for a K1 label on I or for a K2 label. One failed method at its exact scope (single-link contraction; the K3 wording relative to I). The moment bound (1) is an open estimate with no failed inference. Rule 13 (c) as written applies to line I (K4): ordinary attempts on I end and I stays mathematically open; section 8.3 is the rule 14 (b) check of that one application, with three scope questions flagged. I find no earned repair on I from this return. No dispatch-changing correction. One screen for the lead: a brief that targets (16) or the products (25) asks, by content, for a covariance at physical separation, so the G2 header check must look at it before dispatch (section 8.7).
7. **Kernel.** My own file `Check2527.lean`: 26 theorems, Lean 4.36.0 on the Mac mini, exit 0, axioms within `propext`, `Classical.choice`, `Quot.sound` (18 theorems with none). Plain `decide`, and proof terms built from core lemmas (some with `rw`, one with `simp only`). It checks finite algebra only. One earlier run failed on an unknown lemma name and is kept (section 11).

## 2. What I read and did, and in what order

Order of work. It was fixed before I read any other verdict on INPUT.

1. I read BRIEF, the plan's texts I and C, INPUT in full, and the November files that INPUT binds to. I derived each load-bearing step of INPUT again from the brief's definitions and N's statements. Only at that point did I have a verdict.
2. I then read PLAN and Ck in full, to check INPUT's citations of them and to pin the rules. I read the lead's FINISH row 2526 after my own verdict. It records the author's RESULT as unchecked and takes no adverse decision.
3. I wrote my own Lean file with a formalization different from the author's `Soft.lean`, and ran it on the Mac mini.
4. I wrote the decisions section from FINISH rules 12–14, PLAN §3 and the test registry.

I did not replay or verify the base (text C). I did not read the D return (row 2528) or the U return (row 2530). Rows 2528–2531 were added to FINISH while I worked; I read only those FINISH rows, to state the branch correctly.

Files read, with SHA-256 prefixes. All are unchanged between lane tips 88d39e620 (the tip named in my brief) and b249481f5 (the tip when I finished); in between, only FINISH rows 2527–2531 and my own brief were added.

| File | Lines | SHA-256 prefix |
|---|---|---|
| `library/plan-2524-I-astra63.md` (INPUT) | 469 | 765196242550 |
| `committee-Y/BRIEF-2526.txt` (BRIEF) | 48 | 266ae1cf7604 |
| `committee-Y/BRIEF-2527.txt` (my brief) | 14 | 31150c44d580 |
| `library/next-plan-2524-astra63.md` (PLAN) | 571 | 94050741f35e |
| `library/next-plan-2524-astra63-check.md` (Ck) | 849 | b19429a29f05 |
| `ym4d-plan-2524/I-2526/Soft.lean` | 108 | b89078562d2b |
| `ym4d-plan-2524/C.txt`, `I.txt` | 5, 25 | 571bc085b8b6, e09bbfde5b6d |
| `library/test-registry.md` | 77 | 6b2eb934e5bb |

Also read: `FINISH.md` lines 69–73 (rules 12–14 and the yardstick) and rows 2337, 2340, 2491, 2493, 2499, 2515–2531; `library/plan-2514-R-astra63-check.md` sections 9–10 (the format of an earlier K4 application); `library/cmteq-owner-decisions-neon.md` lines 55–75 (the header checks G1', G2, G3); `library/cmteu-campaign-check-1.md` lines 132–146 (what the G2 list items are); `library/cmtev-contract-r8.md` lines 55 and 87; the author's logs `kernel.zsh`, `kernel4.log`, `kernel5.log`, `pre4.log`, `pre5.log`, `memory5.log`, `count2.log`, `count3.log`, `rerun-lead-mini.log`.

N files read in full (copied read-only from the Mac mini to `~/ym4d-lead/check-2527/work/N/`): `VacuumReconstruction.lean` (4e390788e901), `Wightman.lean` (d31403bbdb6f), `CorrelationHierarchy.lean` (174fd4ac1341), `Phases.lean` (5aa8b8ef0497), `LatticeFields.lean` (2cb992ddc5e7), `WilsonLattice.lean` (4837b8c59f46), `CutoffTrajectory.lean` (a79e6621529b), `Existence.lean` (19ac8b8e3f68), `FiniteVolume.lean` (8b201d3929b7), `PerturbativeMatching.lean` (651df8a1d596), `VolumeLimit.lean` (48871fef2221), `Geometry.lean` (207f1af64eb4). `StressTensor.lean` was copied and not read.

## 3. Fingerprint: witness, law, limits, normalization

CHECKED against BRIEF:15–39 and the N lines named. INPUT:19–24 states the same data, and I found no difference.

- **Group and action.** Any admitted group with its matrix realization; the run needs only defining SU(2). Wilson energy $\sum_{x,\,i<j}\bigl(1-\operatorname{Re}\operatorname{Tr}U_\square/\dim\bigr)$ over one oriented plaquette per site and pair, product Haar prior, weight $e^{-\beta\,\text{energy}}$ (N/WilsonLattice.lean:20–33). For defining SU(2) the divisor is 2.
- **Trajectory.** The calendar, bare interval and $\beta_{N,p}$ of the matched run; $\beta_{N,p}/\log(\text{mesh}_N^{-1})\to 2\,\texttt{wilsonOneLoop}>0$ uniformly in the period (N/LatticeFields.lean:52–54; CutoffTrajectory.lean:30–39). Every period is divisible by 4 (CutoffTrajectory.lean:35).
- **Limits and their order.** Mesh to zero at fixed physical period (FiniteVolume.lean:33–42), then periods to infinity along the refinement (Existence.lean:20–26). Train separation after both (Phases.lean:36–48). The energy unit is fixed after these limits. All infrared tests come after the Wightman surfaces.
- **Character.** The selected character of the hierarchy of that refinement. The character space is a compact metric space with a probability measure of full support (CorrelationHierarchy.lean:34–39, 124–125). A mixture is not the selected character.
- **Stress.** The hierarchy's own grade-four stress, with $T_{ab}=-\zeta_a\zeta_b\,\text{stress}_{ab}$, $\zeta_0=-i$, last axis called 0. Tensor law, VacuumReconstruction.lean:56–59. Adjoint, lines 102–103. No fit to the two-point function.
- **Objects.** $W_{ij}=\partial_iT_{0j}-\partial_jT_{0i}$; $\nu$ the summed positive two-point measure; $w(b)^2=\nu(0<E\le b)$; $v(b)=b^{-5}w(b)$; $F_{IJK}$ the ordered Fourier distribution with the middle letter at the origin; $B_M(b)=b^{-15}\sup|\operatorname{Im}\langle dF_{23,12,13},\phi(q/b,r/b)\rangle|$ over real, exchange-symmetric, rotation-invariant tests with time coordinates in $[-1,1]$, spatial norm at most 2 and $C^M$ caps 1. $A_M$ is the same supremum of the absolute value over complex tests and all components (PLAN:41–57).
- **Quantifiers.** Each statement is for one fixed tuple. Constants may depend on the tuple. Nothing is uniform across tuples, and INPUT claims no such uniformity (INPUT:19).
- **Extra assumptions.** None beyond the November statements, used as hypotheses, and the PLAN steps that row 2525 checked (INPUT:26).

## 4. My own reconstruction of the load-bearing steps

Each subsection gives the route I took, where it differs from INPUT's, and the points where I looked for an error. The proofs are INPUT's (PROVED in writing by its author). The verdicts are mine (CHECKED by this checker). Remarks marked "own remark" are mine, are not checked by anyone, and are not for use.

### 4.1 The boosted bound (1) (INPUT:33–92)

Statement. For $l\ge 2$, $\theta=2^{-l}$, $N=2^l$, $M\ge 3$, $0<b\le 1$: $B_M(b)\le A_M(b)\le C_l\,b^{-2-6\theta}v(b)^{2-\theta}$.

Route.

1. *Product tests.* For multipliers $x(q/b)$, $y(r/b)$ the pairing is $\langle X\Omega,BY\Omega\rangle$, where $B$ is the middle curl component smeared with a real even multiplier in $(q-r)/b$ that equals one on all differences. The pairing does not change, because a smearing of the middle letter multiplies the matrix element between momenta $q$ and $r$ by the multiplier at $q-r$. $B$ is Hermitian because its test function is real and the stress labels are self-adjoint (N/VacuumReconstruction.lean:102–103).
2. *Null expansion.* $T_{0i}=\tfrac14[T(n_+,n_+)-T(n_-,n_-)]$ with $n_\pm=e_0\pm e_i$. I checked it on coefficient vectors: $(1,2,1)-(1,-2,1)=(0,4,0)$ (kernel: `nullCoeff`). So $B$ is a sum of four Hermitian terms, each a spatial derivative of one $T(n,n)$. The bound is linear in $B$, so each term is treated alone and no mixed null directions occur.
3. *Boost.* I wrote twice the boost as the matrix $[[C,S],[S,C]]$ with $C=b+b^{-1}$, $S=b-b^{-1}$, as Laurent coefficients. Then $(2\Lambda)n_+=2b\,n_+$, $(2\Lambda)n_-=2b^{-1}n_-$, $C^2-S^2=4$, $CS=SC$ (kernel: `boostEigen`). So $\Lambda$ is a proper orthochronous Lorentz map with $\Lambda n=bn$, and it exists in N's symmetry group, which is homeomorphic to the whole proper orthochronous Poincaré group (N/Wightman.lean:167–173 and the `coordinates` field). The tensor law gives $T(n,n)\mapsto T(\Lambda n,\Lambda n)=b^2T(n,n)$. Every entry of $(2\Lambda)\otimes(2\Lambda)$ is $C^2$, $CS$ or $S^2$, with absolute coefficient sum at most 4 and lowest power $b^{-2}$ (kernel: `boostLabels`). So an exterior label costs at most $b^{-2}$ for $0<b\le 1$, with constant 1.
4. *Top moment.* $m_N(y)^2=\langle Y\Omega,B^{2N}Y\Omega\rangle$ is a vacuum word with $2N$ middle letters and two end letters. In the boosted frame all multipliers have support in a fixed box (radii $O(b)$ stretched by at most $b^{-1}$). The inverse-transform $L^1$ norm $\|\cdot\|_{\mathcal A}$ does not change under a linear change of variables and is submultiplicative. A middle letter costs $b^2$ (boost) times $Cb$ (the derivative on the plateau). An end letter costs $b^{-2}$ times $Cb\|y\|_{\mathcal A}$. The fixed-box word bound is PLAN's Step 1 (PLAN:275–282; N's `sliceGrowth` at unit gaps, VacuumReconstruction.lean:119–124), CHECKED by row 2525 (Ck:361–380). Hence $m_N(y)\le C_l\,b^{3N-1}\|y\|_{\mathcal A}$, which is (2).
5. *Interpolation.* $m_j^2=\langle Y\Omega,B^{2j}Y\Omega\rangle\le m_0m_{2j}$ on the common invariant domain. I ran the recursion in two directions in the kernel instead of using the closed formula: downward, halving from $m_N$ to $m_1$ (`halve`), and upward, $m_1^{2^{l+1}}\le m_0^{2a_l+1}m_{2^{l+1}}$ (`m0pow`). They agree, and they give $N$ times the exponents $-(2N+6)$ for $b$ and $2N-1$ for $v$ after the bra $w$, the substitution $w=b^5v$ and the division by $b^{15}$ (kernel: `recursionsAgree`, `boundOneExponents`, `levelTwo`). That is $b^{-2-6\theta}v^{2-\theta}$. The same recursion on PLAN's top moment $b^{N+1}$ gives $b^{-4-4\theta}$, so the gain is exactly $b^{2-2\theta}$ (kernel: `gainOverPlan`).
6. *End points.* $m_0(y)^2\le\int|y(r/b)|^2d\nu$ and $\|X\Omega\|\le w(b)\|x\|_\infty$ need the supports to lie in energy at most $b$ and $\nu$ to have no mass at $E=0$. The second holds: $W$ is a derivative, so its vacuum mean is zero, and by uniqueness of the vacuum a vector of zero energy is a multiple of $\Omega$.
7. *All tests with three derivatives.* Collars in the first time variable only; pieces $\phi_j$ with $C^3$ norm $O(1)$ (kernel: `collarTaylor` checks the power count $a-3\le 0$); Fourier series in the first four-vector; cut-off waves $x_n$ of sup norm at most one whose time support stays strictly inside the face, so the bra costs exactly $w(b)$. Plancherel at fixed $z$ and positivity of $\nu$ give $\sum_n\langle n\rangle^6m_0(y_n)^2\le C2^{-j}w(b)^2$. Plancherel in $u$ and $\|y\|_{\mathcal A}\le C\|y\|_{H^3(\mathbb R^4)}$ give $\sum_nm_N(y_n)^2\le C_lb^{6N-2}2^{-j}$. Hölder with exponents $(1-\theta,\theta)$ and Cauchy–Schwarz over $\mathbb Z^4$ finish. The last step needs $6(1-\theta)>4$, that is $l\ge 2$; it fails for $l=0,1$ (kernel: `holderThreshold`, `sobolevOrders`). The two sums use three derivatives in $u$ and three in $z$ separately, never six.

Points where I looked for an error, and found none: Hermiticity of each null term; the linear split before any norm; boosted supports in a fixed box; invariance of $\|\cdot\|_{\mathcal A}$; the radius on the right is $b$ and not a larger radius; no atom at zero energy; legitimacy of the collar and Fourier sums for smooth tests (they converge in every smooth norm).

Own remark (ARGUED, a size test, not a proof step). In a scale-invariant control such as free Maxwell each curl letter at scale $b$ has true size $b^5$, so the true top moment is of order $b^{5N+5}$, below the bound $b^{3N-1}$ for $b\le 1$. So (2) is consistent with the control and is loose there, as INPUT:436 says. I did not find an example in the class that makes $b^3$ per middle letter sharp.

Scope of INPUT's failure sentence. INPUT:87–92 says that a fourth and fifth power for the middle letter "do not follow from the fixed-box $L^1$ argument". As a description of what the written argument gives, this is correct: the boost gives $b^2$, the derivative gives $b$, and the $L^1$ norm does not see the small momentum volume. As a statement that no argument of this kind can give more, it is ARGUED and not proved. It is not a kill of a method (section 8.4).

### 4.2 The localized charge estimate (4) (INPUT:95–141)

Statement. For $0<\alpha<1$, $m=5+M$, $s\ge 1$, $u_n=b(1+(n+4)/s)$: $v(b)^2\le Cs^m\sum_{u_n\le b_*}e^{-c(n+1)^\alpha}B_M(u_n)+Cs^{m'}\sum_{u_n>b_*}e^{-c(n+1)^\alpha}B_{M'}(u_n)$, and the second sum is $O(\exp[-c'(sb_*/b)^\alpha])$ for $b$ a small fraction of $b_*$.

Route. The input is PLAN's Ward identity P (5.6) with $P_0(X)=-|X|^2/2$ and the reduction of the two orderings to one component triple (PLAN:320–338, 517–536), both CHECKED by row 2525 (Ck:112–145, 227–250). I checked the new parts.

1. *Charge weight.* Time test $s^{-1}g(T/s)$ and spatial factor $P_0(X)\chi(X/s)$ give $K_s(\ell)=s^5\widehat g(s\ell_0)\widehat{P_0\chi}(s\boldsymbol\ell)$: two powers from the degree of $P_0$, three from the volume, none from time. The charge is dimensionless ($5-3-2=0$; kernel: `dimensions`). The replacement of $P_0$ by $P_0\chi(\cdot/s)$ is exact because the time support is inside $(-s,s)$ and $\chi=1$ on the causal shadow of the origin.
2. *Two orderings.* With the charge in the middle the transfer is $\ell=q-r$; with the charge on the vacuum the ket momentum is $\ell=r$. Before the cut-offs the tests $\psi_s(q)K_s(\ell)$ are Schwartz in $(q,r)$.
3. *Annuli and windows.* $\eta_n(s\ell_0)$ has $n\le|s\ell_0|\le n+2$. With bra energy at most $1+1/s$ this forces $0\le r_0\le 1+(n+3)/s$ in both orderings (kernel: `windowEq`). The cut-off $\kappa_{n,s}$ is one on a neighbourhood of that part of the cone and has support inside $1+(n+4)/s=u_n/b$ (kernel: `windowLt`). Because $(1-\kappa_{n,s})$ times the test vanishes on a neighbourhood of the support of $F$, the insertion changes nothing, also for shell terms.
4. *Rescaling.* In units $u_n$ the test has time support in $[-1,1]$ and spatial radius at most 1. Its $C^{h_0}$ norm is at most $Ct_n^{h_0}s^{5+h_0}e^{-c(n+1)^\alpha}$, and the normalization adds $t_n^{15}$, with $t_n=u_n/b\le n+5$ (kernel: `rescaleBound`). The tests are real and invariant under simultaneous rotations.
5. *The imaginary part and the sign of the orderings.* Write $W_{23}=\omega_1$, $W_{12}=\omega_3$, $W_{13}=-\omega_2$ for the axial vector $\omega=\nabla\times(T_{0k})_k$. An ordered triple of the three components is a $3\times 3$ signed permutation matrix $T$ of linear forms. For the base triple $T_0=(23,12,13)$ the matrix $R=\varepsilon\,T_0^{\mathsf T}T$ with $\varepsilon=\det T_0\det T$ is a proper rotation and $T_0R=\varepsilon T$. The kernel checks this for all six orderings: $\varepsilon=+1$ for the cyclic ones and $-1$ for the transpositions (`orderings`). The three-point function is trilinear, so the sign of the pairing is $\varepsilon^3=\varepsilon$. Two consequences. The second charge ordering $(23,13,12)$ pairs as $-F_{23,12,13}$ on rotation-invariant tests. The reversed triple $(13,12,23)$ also has $\varepsilon=-1$. The adjoint step uses BRIEF's wave convention $e^{-iqx+irz}$: conjugation reverses the word, so $\overline{F_{ABC}(q,r)}=F_{CBA}(r,q)$. Hence $\overline{\langle dF,\phi\rangle}=-\langle dF,\phi^{\rm op}\rangle$ for real invariant $\phi$; so $\operatorname{Im}\langle dF,\phi^{\rm op}\rangle=\operatorname{Im}\langle dF,\phi\rangle$, symmetrization keeps the imaginary part, and on symmetric tests the pairing is purely imaginary. This agrees with PLAN:526–534 and Ck:227–250. Independence: PLAN and Ck use two generating axis permutations acting on 2-forms. I used the dual vector and one matrix identity for all six orderings. The fact is the same and only the computation differs, so this is a second computation and not an independent argument.
6. *Two-point side.* $\psi_s\ge 0$ equals one on the cone through energy $b$, and the three choices of bra component sum to $\nu$, so the left side dominates $w(b)^2$ in the normalization of PLAN:353.
7. *Tail.* Temperedness gives $B_{M'}(u)\le C_{b_*}(1+u)^k$ for $u\ge b_*$ at a high order $M'$. On the tail $n+4>s(b_*/b-1)$, and half of the exponential pays the polynomial and $s^{m'}$.

Point to keep in mind for any use: the right side of (4) reads $B_M$ at the radii $u_n>b$, never at $b$. The consumer must control $v$ on $[b,u_n]$. INPUT does this with the jump lemma (8).

### 4.3 The consumer (6) with (7) (INPUT:144–196)

Statement. If $J_M(u)\le Cv(u)^2(1+v(u))^pL_*(v(u))^{-\lambda}$ on $(0,b_*]$ with $\lambda>(5+M)/\alpha$, and $\liminf_{a\downarrow 0}\sup_{a\le u\le 1}e^{-d(u/a)^\beta}v(u)=0$ with $\beta<\alpha<1$, then $w(a/2)=0$ for some small $a$. With PLAN's checked step this gives the gap.

I derived the proof again line by line. $R_0=\log(1/(2^5v(a)))$; on $[a/2,a]$, $v\le e^{-R_0}$ by monotonicity of $w$ ($2^5=32$; kernel: `statedNumbers`). For $b\in[a/2,3a/4]$ with $v(b)>0$: $R=\log(1/v(b))$, $s=R^\tau$, $1/\alpha<\tau<\lambda/m$.

- The high part of (4) is at most $\exp[-c'R^{\tau\alpha}]=o(e^{-2R})$ because $\tau\alpha>1$.
- For $n+1>D_0R^{1/\alpha}$ the envelope gives $J_M(u_n)\le C_Ke^{C_K(1+n)^\beta}$, and $\beta<\alpha$ lets the weight absorb it: the sum is at most $C_KR^{\tau m}e^{-c_1D_0^\alpha R}$, which is $o(e^{-2R})$ for $D_0$ large.
- The other indices have $u_n\le a$, since $(n+4)/s=O(R^{1/\alpha-\tau})$.
- If no index has $\log(v(u_n)/v(b))>\delta(n+1)^\alpha$, then every such $v(u_n)\le e^{-R/2}$, the logarithm gives $R^{-\lambda}$, and the sum is $CR^{\tau m-\lambda}e^{-2R}\sum_ne^{-(c-2\delta)(n+1)^\alpha}=o(e^{-2R})$ because $\tau m<\lambda$. This contradicts (4), whose left side is $e^{-2R}$.
- So a jump exists. Its length is $\log(b'/b)\le(n+4)R^{-\tau}\le C(R-R')^{1/\alpha}R^{-\tau}\le C(R-R')R^{-1-\sigma}\le C\int_{R'}^Rt^{-1-\sigma}dt$ with $\sigma=\tau-1/\alpha>0$. The lengths sum to at most $CR_0^{-\sigma}/\sigma<\log(3/2)$, so the jumps never leave $[a/2,3a/4)$, and each lowers $R$ by at least $\delta$ while $R\ge R_0$. This is impossible if $v(a/2)>0$.

Thresholds. The window for $\tau$ is non-empty exactly when $\lambda>m/\alpha$. With $B_M$ in place of $J_M$ any $\lambda>5+M$ works by taking $\alpha$ near 1; text I asked for $\lambda>2(5+M)$, and $5+M<2(5+M)$ always (kernel: `consumerWeaker`). At $M=3$ the threshold is 8; at $M=5$ it is 10, and text I at $M=5$ needs 20 (kernel: `statedNumbers`).

The single-reading variant (INPUT:190–194) also holds. For $b\le 3a/4$ and $u_n>a$ one has $3(n+4)>s$ (kernel: `singleReadingIndex`), these terms cost at most $Ca^{-5(2+p)}$, and $R^{\tau\alpha}$ dominates both $R$ and $\log(1/a)$ because $R\ge(\log(1/a))^\gamma-5\log 2$ and $\gamma\tau\alpha>1$. Such $\alpha,\tau$ exist exactly when $\gamma>m/\lambda$.

The comparisons of INPUT:188 hold: I implies (6); D implies (7), since $x^de^{-d'x^\beta}$ is bounded on $x\ge 1$; each pair gives the gap; the gap gives both pairs on a small tail. The remark on the envelope (INPUT:188, last sentences) holds: with $a_j'=a_j/L_j$, $L_j\to\infty$, $L_j^5v(a_j)\to 0$, the weighted supremum is at most $\max(L_j^5v(a_j),Ke^{-d(L_j^\beta-1)})$.

Thin-tail test (INPUT:196). $\int_0^xe^{-1/s}ds\le x^2e^{-1/x}$, so with $x=a^2$ and the cost $Ca^6$: $v(a)^2\le Ca^{-10}a^6a^4e^{-1/a^2}=Ce^{-1/a^2}$. Correct, and correctly labelled as hypothetical spectral data, not a witness.

### 4.4 The reflection decomposition in the Wilson law (INPUT:199–311)

I checked the statements of N that this part binds to, in the N files themselves.

- *Markov cut.* Let $S$ be the spatial links on the time planes 0 and half the period. From `plaquette` and `wilsonEnergy` (N/WilsonLattice.lean:20–27): a plaquette is spatial in one of the two planes (links of $S$ only), or spatial at another time (links of one half), or temporal between adjacent times (spatial links at the two times and temporal links of one half). So the density is a product of a factor in $S$ and one factor per half, and the halves are independent given $S$. `timeMirrorLinks` (N/LatticeFields.lean:24–27) inverts temporal links and fixes $S$; Haar measure is inversion invariant and the real trace of a reversed loop is unchanged; so the two halves are mirror copies given $S$. The half-period plane exists because 4 divides every period (N/CutoffTrajectory.lean:35).
- *Reflected integral.* For words $A,C$ in the right half, `reflection` (N/LatticeFields.lean:64–66) identifies the mirrored starred insertion with the conjugate on the fine tail, and then the reflected integral is $\int\overline{E_SA}\,E_SC\,d\mathcal P$ exactly.
- *Phase selection.* The character space is a compact metric space (N/CorrelationHierarchy.lean:34–38); signatures are continuous in the character (lines 131–132) and separate characters (N/Phases.lean:44); the measure has full support (CorrelationHierarchy.lean:125). Stone–Weierstrass gives polynomials $h$ with $|h|^2d\mu\to\delta_{\rm selected}$ weakly. `trains` (Phases.lean:45–48) gives, for the unselected continuum reading, the limit $\int\prod_j\sigma_j\,d\mu$ with conjugates for reflected clusters. A reflected product of two right words with the same train is one train after a shift of all slots by a multiple of the separation; such a shift is a lattice translation at every finite lattice. So the limit is $\int|h|^2\sigma_{\rm central}\,d\mu$, and the bump limit gives the selected reading.
- *The multipliers.* $|q_0-r_0|/b\le 1-2\epsilon$ on the supports (kernel: `plateauMargin`), the middle multiplier has $\|z\|_{\mathcal A}\le C(1+j+k)$ from $\int\min(1,1/|t|)(1+\epsilon|t|)^{-2}dt\le C(1+\log(1/\epsilon))$, all three one-letter vectors have norm at most $v$, and (10) follows from (2) with the factor $(C(1+j+k))^N$ in the top moment (kernel: `boundTenExponents`).
- *Euclidean realization (INPUT:218–232).* A right pair $B(t)Y(u)$ with $t<u$ is $e^{-tH}Be^{-(u-t)H}Y\Omega$, with multiplier $e^{-t(p_0-r_0)}e^{-ur_0}$. I checked the density lemma in full: a tempered distribution supported on a closed half-line that annihilates $e^{-tx}$ for $t$ in an open interval has a Laplace transform that is analytic in the right half-plane and vanishes on an interval, hence vanishes; Fourier uniqueness on a vertical line gives zero. I checked the weights: growth of the transfer sum at most $e^{2r_0/b}$, external weight $e^{5r_0/(2b)}$, shifted exponents $(1/2b,3/2b)$ positive, $B$ earlier than $Y$ (kernel: `timeBookkeeping`). I checked the order of the limits. I did not write out the joint Schwartz-seminorm convergence of the products near the cone (section 10). No step failed.
- *(13)–(15).* On $\mathcal E=\{D=0\}\cup\{|z_1|>\kappa|D|\}$ with $\kappa=v^{1/2}$: Chebyshev gives $\int_{\mathcal E}|D|^2\le\|z_1\|_2^2/\kappa^2$, which after the limits is at most $v^2/\kappa^2=v$; on $\mathcal E^c$, $|z_1g/D|\le\kappa|g|$ and Cauchy–Schwarz give $v^{5/2}$ (kernel: `statedNumbers`). The split of $\int\bar fG$ into three integrals holds at every finite lattice, and iterated upper limits are subadditive, so $|\langle X\Omega,BY\Omega\rangle|\le v^{5/2}+U+V$. The two-copy form of $D(G-z_1g/D)$ is the identity $tp-qr-rq+pt=2(pt-qr)$ (kernel: `replicaBasis`, `replicaGeneral`). The second inequality of (15) is Cauchy–Schwarz and (10), once for each upper limit.
- *(16) pays the consumer.* A $C^5$-capped joint test has coefficient sum at most $C2^{-(j+k)/2}$ per collar pair (order 5 because $2\cdot 5>8$; kernel: `sobolevOrders`), and $v^{5/2}\le Cv^2(1+v)^{1/2}L_*(v)^{-\lambda}$. So (16) gives I at $M=5$ for $\lambda>20$, and the gap with (7) for $\lambda>10$. (16) itself is not proved.
- *(17), (18), the toy example.* I derived each again. In the toy example $\mathcal E$ is the set, $\int_{\mathcal E}|D|^2=t\le v$, all norm bounds hold and $V=v^2$. It shows only that the norm bounds alone do not make $V$ small.

What (12)–(15) do and do not give. They hold at fixed $b$ and fixed product test, after the limits in the stated order. They carry no uniformity in $b$, in the test, in the degree of $h$ or in the train separation, and INPUT claims none (INPUT:249). The proved gain is $v^{5/2}$ on the product of one-letter conditional means on the good set. $U$ and $V$ are bounded only by the no-gain bound of (15).

### 4.5 The single-link test (INPUT:313–337)

(19) is the identity $(G-x)-(y-x)=G-y$ with $x=(E_SB)g$ and $y=gz_1/D$ (kernel: `covarianceExpansion`). (20) is a standard contraction estimate; I derived its proof in outline (random-scan coupling, averaged mismatch probabilities $p_e\le\sum_fc_{ef}p_f$, first hitting of $J$) and found it correct. It is not used, because its hypothesis fails.

The failure. From `wilsonEnergy` with divisor 2, the conditional density of an interior link is proportional to $\exp[\tfrac\beta2\operatorname{Re}\operatorname{Tr}(US_0^\dagger)]$ with $S_0$ the sum of six staples ($2(4-1)=6$). Two parallel links at distance one share exactly one plaquette, so changing the opposite link changes one staple. In unit-quaternion coordinates the staple sums are $(6,0,0,0)$ and $(5,0,0,1)$; they are not parallel; $|5+i|^2=26$ and $25<26$ (kernel: `stapleChange`). The two densities are proportional to $e^{6\beta a_0}$ and $e^{\beta(5a_0+a_3)}$ and concentrate at two different group elements as $\beta\to\infty$, so the total variation distance tends to 1. With six such neighbours the row sum exceeds 1 for large $\beta$, and $\beta_{N,p}\to\infty$ along the mesh (N/LatticeFields.lean:52–54). So $r<1$ is false on the fine tail. PROVED by INPUT; CHECKED here.

Guide (floating point, not a proof step; `work/guide/tv_guide.py`). Haar measure projects to the uniform measure on the unit disk in $(a_0,a_3)$. A midpoint rule gives the total variation distance 0.176 at $\beta=1$, 0.354 at $\beta=4$, 0.645 at $\beta=16$, 0.936 at $\beta=64$. Six times the value passes 1 near $\beta=1$. The direction of the guide: it illustrates the proved limit and gives a lower estimate for one row sum; it bounds nothing in (14).

Exact scope of the failure: the worst-case (supremum over frozen neighbours) single-link coefficient matrix of the finite-volume conditional law given $S$; defining SU(2); four dimensions; interior links; the fine tail. It is not a lower bound on $U$ or $V$, and INPUT says so (INPUT:335). It says nothing about block conditions, averaged coefficients, expansions or multi-scale methods.

### 4.6 The near-endpoint form and the conditional lower bound (INPUT:340–431)

- *Time test.* Half-widths $\varepsilon/(jL(j)^\eta)$ are summable for $\eta>1$. For large $|h|$ every $j\le c|h|/L(|h|)^\eta$ has sinc argument at least 2, so $|\widehat g^{(k)}(h)|\le C_k\exp[-c_k|h|/L(|h|)^\eta]$.
- *Products (25).* The factor (24) has sup norm at most one and bounded $\|\cdot\|_{\mathcal A}$; the extra spatial plateau is one where $|\boldsymbol\ell|\le 3t_n$, which covers the supports. All three one-letter vectors cost at most $v(u)$, because each multiplier is bounded by one and has energy support inside $u$. Both exterior energies are inside the box by $1/(4s)$ in units $b$, that is $1/(4(s+n+4))$ in units $u$ (kernel: `quarterReserve`). So (13) and the first inequality of (15) hold for (25) with $v(u)$. (26) follows: $s^5C_0e^{-c_0P_n}$ restores (5) and $t_n^{15}$ is absorbed. For $t_n\le 2$, $P(b,s,n)\le C_Ms^MB_M(u_n)$.
- *Selection (27)–(28).* On the indices $n+1\le D_0RL(R)^\eta$ one has $u_n\le a$. If (28) fails at every $b$, jumps of length at most $C(R-R')/[RL(R)^{\xi_0-\eta}]$ sum to at most $C\int^\infty dt/[tL(t)^{\xi_0-\eta}]$, which is finite and small because $\xi_0-\eta>1$. The same finite-distance argument as in 4.3 gives a contradiction.
- *Sufficiency of (21) with (7).* On (27), after division by $v(b)^2$, the cost is $CL(R)^{-(\xi-\xi_0)m}\sum_ne^{-(c-2\delta)P_n}=o(1)$. The tail is $o(v(b)^2)$ for $D_0$ large. So a hole follows. The same holds for the product version with $m=5$ through (26).
- *(22)–(23).* No use of (21) or (7). With no gap and $v(a)\le a^\kappa$: $R\ge 1+\kappa\log(1/a)-5\log 2$; the tail uses (1) at $M=3$ and costs $Ca^{-K}\le Ce^{(K/\kappa)R}$, which $D_0$ (now depending on $\kappa$) pays. If every $P(b,s,n)<c_*v(u_n)^2/s^5$ on (27), then (26) and (28) give $v(b)^2\le Cc_*v(b)^2\sum_ne^{-(c-2\delta)P_n}+o(v(b)^2)$, false for small $c_*$. So some reading has $|\operatorname{Im}\mathcal P|\ge cv(u)^2s^{-5}$. Then $U+V\ge cv(u)^2s^{-5}-v(u)^{5/2}$ and $s^5v(u)^{1/2}\to 0$; and $B_M(u)\ge c_Mv(u)^2s^{-(5+M)}$.

Reading of (22)–(23). Since $R\le 2R(v(u))$, the lower bound is $B_M(u)\ge c\,v(u)^2[R(v(u))L(R(v(u)))^{\xi_0}]^{-(5+M)}$. Text I asks for $B_M\le Cv^2R(v)^{-\lambda}$ with $\lambda>2(5+M)$. So on a gapless witness with power dips at arbitrarily small $a$, I fails for every $M$. This agrees with the single-reading variant of 4.3: a power dip is deeper than $\exp[-(\log(1/a))^\gamma]$ for every $\gamma<1$, and $\gamma>m/\lambda$ leaves room because $\lambda>m$. An isolated power dip does not give D, which needs control of $v$ above $a$; so this statement is not a corollary of PLAN's equivalence. It is a conditional statement. It is no evidence that I fails, or holds, on the Wilson witness.

## 5. The tests that text C names for I

CHECKED by this checker unless marked otherwise. The plan's order table gives this check the words "the gain, norms, spectral edges and scale uniformity" (PLAN:77); they are items 5.6, 5.4, 5.2 and 5.4.

Which clauses of text C apply. This is the check of run I, so the lists for D and for U do not apply; D and U have their own checks (rows 2529 and 2531). INPUT is a first return on text I and not a repair, so the repair clause does not apply. INPUT is not a stand-alone test; the tests that touch it are pinned in 8.3 and 8.8. INPUT answers the question asked (I is open) and also proposes a different question for the gap goal (INPUT:11 and section 6 of INPUT: the products (25) with (21) and the dip (7)). For that redirected part I checked the actual assertions in full: register rows 38–42, section 4.6 and section 7.1.

**5.1 Single component and symmetry restrictions.** (1) is proved for $A_M$, with complex tests, all components and no symmetry; $B_M\le A_M$ is trivial. The restriction matters in the other direction: the right side of (4) must be the restricted $B_M$ of text I, or a consumer would need more than text I supplies. INPUT's tests (5) are real and invariant under simultaneous rotations, they are symmetrized, and their supports lie inside the box in units $u_n$ (time in $[-1,1]$, spatial radius at most $1\le 2$). The three bra choices and the two charge orderings all pair as $\pm F_{23,12,13}$ on such tests, by proper rotations (4.2 item 5; kernel `orderings`). Symmetrization keeps the imaginary part. HOLD. In sections 5 and 6 of INPUT the letters are 23, 12, 13 in this order, with 12 in the middle (INPUT:205).

**5.2 The two exterior cut-offs (spectral edges).** The ordered distribution has two exterior spectral supports, the bra and the ket; the middle transfer is free. (a) Upper faces. In (1), (9), (10) the bra and the ket cost exactly $w(b)$: every cut-off wave has its time support strictly inside the face. No radius is enlarged. In (4) the bra reaches $b(1+1/s)$ and the ket $b(1+(n+3)/s)$; both are charged to $u_n=b(1+(n+4)/s)$, and each excess is priced by $e^{-c(n+1)^\alpha}$. In (25) both exterior energies are inside the box by $1/(4(s+n+4))$ in units $u$. (b) Lower edge. $\nu$ has no mass at $E=0$. The cut-off $\kappa_{n,s}$ is one on a neighbourhood of the relevant part of the closed cone, so its insertion is exact. (c) Middle. Every middle plateau is one on a neighbourhood of all transfers allowed by the two exterior supports, so it changes nothing. In INPUT 5.1 and in (25) its support stays inside $[-1,1]$, which also gives $\|B\Omega\|\le v$. HOLD.

**5.3 Normalization.** $v=b^{-5}w$ and $B_M=b^{-15}\sup|\operatorname{Im}\cdot|$ are dimensionless for a curl of dimension 5. The change of radius from $b$ to $u_n$ costs $t_n^{15}$, which is tracked. In (9) each letter is divided by $b^5$. In (25) the normalization is $u^{-15}$, and all three one-letter vectors cost $v(u)$, not $v(b)$. The wrong-unit control: a radiative curl of dimension 6 in five dimensions, put into the four-dimensional powers, gives $v\sim b$ and $B\sim b^3$ (kernel: `dimensions`), a false smallness. HOLD.

**5.4 Uniform seminorms and scale uniformity.**

| Statement | Constants depend on | Uniform in | Not uniform in |
|---|---|---|---|
| (1) | the witness, $l$ | $b\in(0,1]$; all tests with $C^3$ cap 1 | the word length $2N+2$ (so not $l\to\infty$); witnesses |
| (4) | the witness, $\alpha$, $M$, $M'$, $b_*$, the cut-off shapes | $b$, $s\ge 1$ | witnesses |
| (10), (15) second bound | the witness, $l$ | $b$; linear in $1+j+k$ | not available for the products (25) (INPUT:395) |
| (12), (13), (15) first bound | none | hold for each fixed $b$ and fixed product test | the limits are not uniform in $b$, the test, the degree of $h$, the coefficients or the train separation (INPUT:249) |
| (26) | the witness, $\eta$, cut-off shapes | $b$, $s$, $n$ | the conversion $P\le C_Ms^MB_M$ holds only for $t_n\le 2$ |
| consumers (6)+(7), (21)+(7) | constants of (4) and of the hypothesis | the sequence of $a$ | need the hypothesis on all of $(0,b_*]$ |

The open estimate (16) asks for exactly what the fourth row lacks: one bound, with constants independent of $b$, after the limits. HOLD for the table as a description of INPUT.

**5.5 Every energy and derivative loss.**

| Step | Loss against the target $v^2L_*^{-\lambda}$ | Derivatives |
|---|---|---|
| (1) | $b^{-2-6\theta}v^{-\theta}L_*^{\lambda}$; $b^{-2}$ remains even at $\theta=0$ formally | 3 |
| (10), (15) second bound | $(1+j+k)\,b^{-2-6\theta}v^{-\theta}$ | none on the product tests |
| (4) | $s^{5+M}$: five from the charge, $M$ from the test order; radii $u_n>b$ | $M$ |
| (26) | $s^5$ only | none (sup norms) |
| (26) to $B_M$ | a further $s^M$, only for $t_n\le 2$ | $M$ |
| (16) to I | none in $v$; $(1+j+k)^h$ against $2^{-(j+k)/2}$ | 5 |
| (22)–(23) | lower bound $v^2s^{-5}$, respectively $v^2s^{-(5+M)}$ | $M$ |

All are stated correctly in INPUT. HOLD.

**5.6 The gain at the claimed $M$.** Text I asks for some $M$ at which $B_M\le Cv^2(1+v)^pL_*(v)^{-\lambda}$. INPUT proves this at no $M$. It proves: at every $M\ge 3$ the bound (1), which exceeds $v^2$ by $b^{-2-6\theta}v^{-\theta}$; the gain $v^{1/2}$ on one part of the Wilson integral only ((13)); and that (16) would give the gain at $M=5$. The claim "three derivatives suffice for (1)" holds. The claim "(16) gives I at $M=5$" holds and is conditional. The gain itself is OPEN.

**5.7 Thresholds.** $l\ge 2$ in (1) (needed, see 4.1 item 7). $\lambda>(5+M)/\alpha$ in (6), so any $\lambda>5+M$ with $B_M$; 8 at $M=3$, 10 at $M=5$; text I at $M=5$ needs 20. $\beta<\alpha<1$ in (7). $1/\alpha<\tau<\lambda/m$. $\gamma>m/\lambda$ in the single-reading variant, with $\gamma\tau\alpha>1$. $\xi>2$ in (21), which leaves room for $1<\eta<\xi_0-1$, $\xi_0<\xi$. $\gamma>10/\lambda$, $\lambda>10$ in (17). All consistent (kernel: `holderThreshold`, `consumerWeaker`, `statedNumbers`). HOLD.

**5.8 Small nonzero signals.** (a) At $v(b)=0$ the triple vanishes at that $b$, for example by (1). (b) The consumer proofs work at $v(b)>0$ small and never divide by a quantity that may vanish; a zero reading ends the argument at once. (c) Coexistence: with Maxwell weight $\epsilon$, $v^2=\epsilon v_{\rm Max}^2$ and $B_M=\epsilon B_{M,\rm Max}$ below the massive threshold, so $B_M/v^2$ does not depend on $\epsilon$ or $b$; a fixed small fraction cannot realize the declared falsifier, and a family with $\epsilon\to 0$ changes the witness. Such a mixture is not a selected character in any case. (d) The toy example of INPUT:311 shows that the norm bounds alone allow $V=v^2$ on a set of arbitrarily small probability. (e) (22)–(23) is the quantitative statement at small signals: on a gapless witness with power dips the triple is at least $v^2s^{-(5+M)}$. (f) INPUT has no upper bound on the witness with $B_M/v^2\to 0$ as $v\to 0$. That is the open point.

**5.9 The whole vacuum space and hidden sectors.** INPUT's own estimates concern stress words only. The passage from a hole in the spin-two weight to a gap on the whole space is PLAN's step (PLAN:398–453), CHECKED by row 2525 (Ck:253–312); it uses implementation on every field and cyclicity (N/VacuumReconstruction.lean:65–87; Wightman.lean:88). INPUT cites it and does not weaken it. A hidden translating factor fails the charge premise, because the visible charge commutes with the spectator words while a rotation moves them. HOLD for INPUT's use.

**5.10 Exchanges.** (a) Point forms and fields: $F$ is used only on smooth tests; no point operator or measure for $F$ is assumed; sharp Euclidean times enter only through N's continuation (N/CorrelationHierarchy.lean:137–143) with spatial smears kept. (b) Limits: the order is fixed in INPUT:249. Each inequality (13)–(15) is proved at a finite lattice and then passed to upper limits; INPUT uses limits of inner products only for polynomial quantities, where N gives convergence. (c) Phases: the selection is made by trains before any estimate, the average is never used in place of the selection, and INPUT notes that $E_S(H_h\,\cdot)/D$ is a complex functional and not a conditional expectation (INPUT:256). (d) Groups: (1)–(15) and (21)–(23) are for any admitted group; the single-link failure is proved for defining SU(2) only. (e) Euclidean and Minkowski labels: the factor $i$ of the time-space stress is applied before reflection (INPUT:222). I found no illegitimate exchange.

**5.11 Controls.** Gap: both sides vanish on a tail. Zero weight at $b$: the triple vanishes at $b$. Maxwell: $v$ is a positive constant, so I passes with a large constant and D fails; the non-vanishing of the curl rests on Ck:406–409 (CHECKED by row 2525, not derived again here). Improvement term: it changes $T_{0i}$ by a spatial gradient, so the curl does not see it. Spectator and coexistence: as above. Weak 4D U(1), weak 5D SU(2), thin slab: ARGUED in INPUT, with the dimension count checked here. No control refutes or supports I on the Wilson law. INPUT says so (INPUT:30: "No example here refutes I for Wilson").

## 6. Register

Status: HOLD = derived again here and correct at the stated scope; "HOLD (step depth)" = each step read and found correct, some details not written out (section 10); OPEN = not proved, or not verified; FAIL = a wrong statement or step. "Row 2525" in the premises column means: a PLAN step used as a premise and CHECKED by Claude Opus 5.5 in Ck, not replayed here.

| # | INPUT lines | Claim | Status | Premises | Reason, or first unsupported step |
|---|---|---|---|---|---|
| 1 | 9 | The declared falsifier: positive signal tending to zero with a test of size at least a fixed multiple of $v^2$ at each test order defeats I | HOLD | text I | I forces $B_M/v^2\le C2^p/L_*(v)^\lambda\to 0$ |
| 2 | 11, 440, 469 | Answer: I is neither proved nor refuted on a Wilson witness; no named-coupling result, no strict weakening, no base verification | HOLD | this check | no proof of I, no counterexample, no false step found; the description of the return in INPUT:440 agrees with sections 7 and 8 |
| 3 | 17 | CITED: the Clay statement, p. 6, §4 and footnote 1, asks for local fields in correspondence with gauge-invariant local polynomials and for short-distance agreement with asymptotic freedom | HOLD | a local copy of the PDF (section 10, item 1) | page 6 read: §4 and footnote 1 say this, and §4 requires a finite mass. The author's proposed precision of the question in the same paragraph is ARGUED and is not a claim of this register |
| 4 | 19–24 | The binding: tuple, law, limits and their order, selected character, stress, unit, $B_M$, $A_M$ | HOLD | BRIEF:15–39; N lines of section 3 | agrees with BRIEF and N |
| 5 | 26 | CHECKED inputs taken from PLAN and Ck, with line numbers | HOLD | row 2525 | every line reference I looked up is accurate (Ck:84–110, 112–145, 227–250, 253–312, 314–320, 343–350, 361–380); contents not replayed |
| 6 | 28 | PROVED controls: gap; zero weight; Maxwell (I passes, D fails); improvement; spectator; coexistence with $v^2=\epsilon v^2_{\rm Max}$, $B_M=\epsilon B_{M,\rm Max}$ | HOLD | row 2525 for the Maxwell polarization (Ck:406–409) | 5.8, 5.11 |
| 7 | 30 | ARGUED controls: weak 4D U(1), weak 5D SU(2), thin slab | OPEN | none | argued, not proved; the dimension count holds (kernel `dimensions`); no error found |
| 8 | 33–40 | (1): $B_M\le A_M\le C_lb^{-2-6\theta}v^{2-\theta}$, $l\ge 2$, $M\ge 3$ | HOLD | N: tensor law, covariance, vacuum invariance, adjoint, `sliceGrowth`; PLAN Step 1 (row 2525) | 4.1 |
| 9 | 40 | Gain $b^{2-2\theta}$ over P (5.3) at the same $\theta$, for $M\ge 5$; no enlargement of the energy on the right | HOLD | P (5.3) | kernel `gainOverPlan` |
| 10 | 42 | Fixed-box word bound in the inverse-transform $L^1$ norm; invariance under linear maps | HOLD | PLAN:275–282 (row 2525) | substitution; convolution |
| 11 | 44–51 | Middle letter: exact plateau, null expansion, Hermitian terms, boost gives $b^2$, exterior labels at most $Cb^{-2}$, fixed box, derivative cost $Cb$ | HOLD | N/VacuumReconstruction.lean:56–59; Wightman.lean:167–201, 255–265 | 4.1 items 1–3; kernel `nullCoeff`, `boostEigen`, `boostLabels` |
| 12 | 53–63 | (2), the end-point bounds, $m_j^2\le m_0m_{2j}$, $m_1\le m_0^{1-\theta}m_N^\theta$ | HOLD | rows 10, 11 | 4.1 items 4–6; kernel `recursionsAgree`, `boundOneExponents` |
| 13 | 65–85 | Three derivatives: collars in one time variable, (3), Hölder, Cauchy–Schwarz over $\mathbb Z^4$, legitimacy | HOLD | row 12 | 4.1 item 7; kernel `collarTaylor`, `holderThreshold`, `sobolevOrders` |
| 14 | 87–92 | Consequences: $p\ge(2+6\theta)/\kappa$ on $v\ge b^{-\kappa}$; the miss factor; $b^{-2}$ in the formal limit | HOLD | (1) | arithmetic |
| 15 | 87–92 | "A fourth and fifth power for the middle letter do not follow from the fixed-box $L^1$ argument" | HOLD | row 11 | holds as a description of what the written argument gives ($b^2$ from the boost, $b$ from the derivative; the norm does not see the small momentum volume). INPUT:92 infers nothing about the actual ratio. It is not a proof that no moment or boost argument can do better (4.1, 8.4) |
| 16 | 97–109 | (4) and its tail bound | HOLD | P (5.6), PLAN:353, PLAN:526–534 (row 2525); temperedness | 4.2 |
| 17 | 112–139 | Construction for (4): $\psi_s$; the Gevrey time test; $K_s$ with $s^5$; annuli; exact insertion of $\kappa_{n,s}$; tests (5); rescaling; $J_M$ | HOLD | row 16 | 4.2 items 1–7; kernel `windowEq`, `windowLt`, `rescaleBound`, `orderings` |
| 18 | 141 | Maxwell diagnostic: (4) forces non-zero restricted imaginary tests in the radiative control | HOLD | (4); scale invariance | left side constant and positive, tail tends to zero |
| 19 | 146–156 | (6) with (7) gives $w(a/2)=0$; any $\lambda>5+M$ with $B_M$; above 8 at $M=3$ | HOLD | (4); for the gap, PLAN:398–453 (row 2525) | 4.3 |
| 20 | 159–186 | Proof through the jump (8) and the finite total distance | HOLD | row 19 | 4.3 |
| 21 | 188 | Comparisons: I implies (6); D implies (7); pairs equivalent to the gap; no converse without the partner; no strict Wilson separation claimed; the envelope remark | HOLD | Ck:314–320 (row 2525) | 4.3; section 7 |
| 22 | 190–194 | Single-reading variant: (6) for $B_M$ and $0<v(a)\le\exp[-(\log(1/a))^\gamma]$, $\gamma>m/\lambda$, give the hole; the refinements at $v>1$ and $v\le v_*$ | HOLD | (4), (1) | 4.3; kernel `singleReadingIndex` |
| 23 | 196 | Thin-tail test: $v(a)^2\le Ce^{-1/a^2}$ for $d\rho_2=e^{-1/s}ds$; hypothetical data only | HOLD | P (5.1) (row 2525) | 4.3 |
| 24 | 203–216 | 5.1: multipliers, $\lvert q_0-r_0\rvert/b\le 1-2\epsilon$, $\lVert z\rVert_{\mathcal A}\le C(1+j+k)$, (9), one-letter norms at most $v$, (10) | HOLD | (2) | 4.4; kernel `plateauMargin`, `boundTenExponents` |
| 25 | 218–232 | 5.2: Euclidean realization of the Gram matrix by finite sums of separated positive-time words; density of exponentials; order of approximations | HOLD (step depth) | N continuation and boundary (CorrelationHierarchy.lean:137–143; VacuumReconstruction.lean:110–136) | 4.4; density lemma and weights verified in full; joint seminorm convergence not written out (section 10) |
| 26 | 234–256 | 5.3: phase selection by trains; the Markov cut and exact reflected integral; (11); the limits; (12) | HOLD (step depth) | N: Phases.lean:23–48; CorrelationHierarchy.lean:34–40, 123–134; LatticeFields.lean:20–27, 62–66, 77–83; WilsonLattice.lean:20–33; CutoffTrajectory.lean:35; FiniteVolume.lean:37–42; Existence.lean:24–26 | 4.4; the N statements read and matched; the quadrature and fixed-word limit steps not written out |
| 27 | 258–268 | (13): the two bounds on the good and exceptional sets | HOLD | (12) | Chebyshev; Cauchy–Schwarz |
| 28 | 269–286 | (14), the two-copy identity, (15) | HOLD | (12), (10) | 4.4; kernel `replicaBasis`, `replicaGeneral` |
| 29 | 289–295 | (16) would give I at $M=5$ for $\lambda>20$, and the gap with (7) for $\lambda>10$ | HOLD | (15); PLAN:297–310 (row 2525) | 4.4 |
| 30 | 291–295 | (16) itself | OPEN | none | unproved; INPUT says "It is *unproved*". First unproved step of the whole return |
| 31 | 297 | Reverse diagnostic: the gap implies (16) on a tail; no proved converse from I to (16) without a dip | HOLD | rows 19, 29 | section 7 |
| 32 | 299–303 | (17): no gap and deep readings force some product test with $U+V$ above the threshold | HOLD | row 22, (15), (1) | 4.4 |
| 33 | 305–311 | (18) and the toy example | HOLD | (10)–(12) | Cauchy–Schwarz; the example checked by hand |
| 34 | 313–319 | (19) | HOLD | definitions | kernel `covarianceExpansion` |
| 35 | 320–327 | (20): covariance decay under $r<1$ | HOLD | $r<1$ | standard; proof derived in outline; not used |
| 36 | 329–335 | Failure of $r<1$ on the running defining SU(2) law, on the fine tail, for interior links; not a lower bound on (14) | HOLD | N/WilsonLattice.lean:20–33; LatticeFields.lean:52–54 | 4.5; kernel `stapleChange`; guide table |
| 37 | 337 | ARGUED: what a favourable sign would still need; the same issue in weak U(1) and 5D | OPEN | none | argued; no error found; the last sentence (nothing of that kind was inserted in (1), (4), (12), (15)) is correct |
| 38 | 340–353 | (21), in either version, suffices with (7) | HOLD | (4) or (26) | 4.6 |
| 39 | 355–368 | (22)–(23): the conditional lower bound and its scale | HOLD | (1), (4), (26), (13)–(15); antecedent unproved | 4.6 |
| 40 | 370–402 | 6.1: the time test with $L^\eta$; (24); the products (25); (26); $P\le C_Ms^MB_M$ for $t_n\le 2$ | HOLD | rows 16, 17 | 4.6; kernel `quarterReserve` |
| 41 | 403–429 | 6.2: (27), (28), sufficiency, proof of (22)–(23) | HOLD | row 40 | 4.6 |
| 42 | 431 | Comparison: I implies (21); the product version has only the $s^M$ conversion; equivalence through the gap under (7); no reverse implication without (7) | HOLD | rows 38, 39 | section 7 |
| 43 | 436 | Free Maxwell cross-check: Wick integrals bounded by sup norms; (10) is loose; the dip still fails; 5D wrong units | HOLD | free field | every line crosses a cut; line energies bounded; kernel `dimensions` |
| 44 | 438 | The $l=2$ check: $b^{13/2}v^{3/4}$, then $b^{-7/2}v^{7/4}$ | HOLD | (2) | kernel `levelTwo` |
| 45 | 442–467 | Kernel record: 16 theorems, Lean 4.36.0, axioms as printed | HOLD | the logs | `kernel5.log` equals INPUT:451–466 and the lead's re-run; I verified each of the 16 statements by hand; arithmetic only |
| 46 | text I | I itself, D or the dip (7) on the witness, and the gap | OPEN | none | not proved, not refuted |
| 47 | 440 | ARGUED: a bound for the raw insertions at one mesh, a contraction at a fixed bare coupling, or a signed charge identity supplies none of the missing uniform gain | OPEN | none | argued, not proved; no error found; not for use as a method exclusion (8.4) |

Totals: 47 rows; 42 HOLD (2 of them at step depth: rows 25 and 26), 0 FAIL, 5 OPEN (rows 7, 30, 37, 46, 47).

## 7. Old premise and replacements, in both directions

Class: the matched Wilson witnesses of section 3. Old premise P: text I, with partner D. PLAN's consumer, CHECKED by row 2525: I and D together are equivalent to the gap on the witness.

### 7.1 Each replacement against the old premise

Replacements of the triple bound I. "Through the gap" means: the two premises together give the gap, and the gap gives the conclusion on a small tail.

| Replacement W | W suffices for | I implies W | W implies I on the class |
|---|---|---|---|
| (6): the bound with any $\lambda>(5+M)/\alpha$, on $J_M$ or $B_M$ | the gap, with (7) | yes: $J_M\le B_M$, and $2(5+M)>(5+M)/\alpha$ for $\alpha>\tfrac12$ | not proved, not refuted; yes if D or (7) holds, through the gap |
| (21), first version: $B_M\le Cv^2(1+v)^pS_\xi(R)^{-(5+M)}$, $\xi>2$ | the gap, with (7) | yes: a power of $R$ absorbs every power of $L(R)$ | not proved; yes if (7) holds, through the gap |
| (21), second version: the same bound with $m=5$ on the two product readings (25) | the gap, with (7) | not proved: the conversion costs $s^M$ and holds only for $t_n\le 2$; yes if D or (7) holds, through the gap | not proved; yes if (7) holds, through the gap |
| (16): the bound on $U+V$ | I at $M=5$ ($\lambda>20$); the gap with (7) ($\lambda>10$) | not proved (INPUT:297); yes if D or (7) holds, through the gap | yes, at $M=5$ |

Replacements of the dip D.

| Replacement W | W suffices for | D implies W | W implies D on the class |
|---|---|---|---|
| (7): the stretched-exponential dip | the gap, with (6) or (21) | yes | not proved, not refuted; yes if I or (6) holds, through the gap |
| single reading: $0<v(a)\le\exp[-(\log(1/a))^\gamma]$ along $a\downarrow 0$, $\gamma>m/\lambda$, or a zero reading | the gap, with (6) for $B_M$ | not proved: D gives no rate for $v(a)$; yes if I holds, through the gap (zero reading) | not proved; yes if (6) for $B_M$ holds, through the gap |

Joint premises. Each of the pairs (6) with (7), (21) with (7), and (6) for $B_M$ with the single reading (zero reading allowed) is equivalent to the gap on the witness, and so to I with D. These are exact equivalences. (16) is a sufficient condition for I, not a weakening of it.

Strict weakening shown on the class: none, for any row. All entries agree with INPUT:188, 194, 297 and 431. INPUT claims no strict relaxation, and I confirm that none is shown.

Why no separation is available on the class. A separation of W from P on the class needs a witness where W holds and P fails. On a witness with a gap all of I, D, (6), (7), (16), (21) hold on a small tail. So a separating witness has no gap. No gapless matched witness is known, and none is claimed.

### 7.2 What new proved input survives, at its exact scope

CHECKED here (author's proofs); premises as in the register.

1. (1), row 8. Scope: each fixed witness; all complex tests and components; $M\ge 3$; $l\ge 2$; $0<b\le 1$. Consumer: the tails and the large-signal clauses in (6), the single-reading variant and (22)–(23). It does not give I.
2. (4) and (26), rows 16, 17, 40. Scope: each fixed witness; all $b\in(0,1]$, $s\ge 1$. Consumer: the hole arguments of rows 19, 22, 38.
3. The conditional consumers, rows 19, 22, 38. Each has unpaid hypotheses on the witness.
4. (9)–(10), row 24, and the decomposition (12)–(15) with the gain (13), rows 25–28. Scope: fixed $b$ and fixed product test, after the limits. Consumer: none until (16) or its (25) form is proved.
5. The identities (19) and the two-copy form, rows 28, 34. Exact at every finite lattice.
6. (22)–(23), row 39. A conditional lower bound with an unproved antecedent.
7. The failure of $r<1$, row 36. A negative result at the scope of 4.5.

### 7.3 Application of FINISH rule 13 (d) and PLAN §3.3

Text of the test, FINISH.md:70 (lane tip 88d39e620; the line is unchanged at b249481f5): "no bridge, wrapper or reformulation row: a reduction is recorded as progress only if its new input is proved, or a check shows it strictly weaker than the old one". PLAN:212: "For a strict relaxation W of P require W to suffice, $P\Rightarrow W$, and a checked failure of $W\Rightarrow P$ with the applicable class and quantifiers. A toy can break a general argument but cannot supply that separation on the Wilson class. An exact equivalence, a conditional theorem with unpaid new hypotheses, an attractive numerical profile or a change in coordinates earns no crux advance."

Application. The reductions of the gap to (6) with (7), to (21) with (7), and of I to (16), have unproved new inputs on the witness, and no check shows a strict weakening on the class. The pairs are exactly equivalent to I with D. So none is progress under rule 13 (d), and none earns a crux advance under PLAN §3.3. The items of 7.2 are checked ingredients that "may be used at [their] true premises" (PLAN:212). No band endpoint moves. The yardstick line (FINISH.md:73) does not change. INPUT does not claim progress of this kind (INPUT:11, 188, 431), so this application rejects no claim of the author.

### 7.4 What remains open

I on the witness. (16), and its narrower form for the products (25). D and (7) on the witness. The gap. Whether (6), (7) or (21) is strictly weaker than its original on the class. Whether the antecedent of (22)–(23) occurs.

### 7.5 Own remark on (7) against D (ARGUED by this checker; unchecked; not for use)

On abstract non-decreasing profiles $w$, (7) does not imply D. Sketch. Take $c_j\downarrow 0$ fast, $\epsilon_j=1/j$, $a_j=c_j\epsilon_j^{-1/5}$, $x_j=e^j$, $V_j=x_j^j$, $y_j=x_ja_jV_j^{1/5}\le c_{j-1}$. Let $w$ be constant $c_j^5$ on $[c_j,x_ja_j)$, jump to $V_j(x_ja_j)^5$ at $x_ja_j$, stay constant to $y_j$, and equal $u^5$ on $[y_j,c_{j-1}]$. Then $v=u^{-5}w$ falls from 1 at $c_j$ to $\epsilon_j$ at $a_j$, stays below $\epsilon_j$ up to $x_ja_j$, jumps to $V_j$, falls back to 1 at $y_j$ and equals 1 up to $c_{j-1}$. At $a=a_j$ the weighted supremum in (7) is at most $\max(1/j,\exp[j^2-de^{\beta j}])\to 0$, for every $d>0$ and $\beta>0$. For D with any exponent $d'$: if $v(a)\ge 1$ the supremum is at least 1; otherwise $a\in[c_j,x_ja_j)$ and the supremum is at least $(c_j/(x_ja_j))^{d'}V_j=j^{-d'/5}e^{j(j-d')}\to\infty$. So D fails for every $d'$.

This is profile data only. It is not a vacuum, not a field theory and not a Wilson witness. By PLAN:212 it cannot supply a separation on the class. Its only content: a proof that (7) implies D on the class cannot use monotonicity of $w$ alone.

## 8. Decisions that would use this return

Every text below is pinned at lane tip 88d39e620, the tip named in my brief. FINISH.md lines 69–73 and PLAN are byte-identical at tip b249481f5, where I finished. The labels K1–K4 are the lead's to give (rule 13 (g)); I give the facts for them. No registry edit is made here (PLAN:211).

### 8.1 This check and its bar

This is the one check of the row 2526 return under FINISH rule 14 (b) as amended ("One check (owner, 2026-12-18 …): before a test rejects anything, its exact text and scope are pinned and it is checked once, by a model other than its author, at top effort, deriving its own verdict from the primary sources") and PLAN:211 ("A new adverse use needs a pinned text, revision, exact application and such a check before steering. Combine it with the scheduled check when possible."). It is by a different model and provider from the author, at max effort, and my verdict was fixed before I read any other verdict on INPUT.

Open on the record (row 2499; Ck:455–458): `library/cmtev-contract-r8.md` lines 55 and 87 still ask for checks "by at least two providers other than its author" before an adverse use. Whether row 2491 overrides that wording is not settled. If it binds, the adverse uses in 8.3 and 8.4 have one of two checks. I do not decide this. The registry entries for lines R and T were made on one check.

### 8.2 The four kinds, as facts

| Kind | Finding in this return |
|---|---|
| Counterexample to the target | None. No witness of the class is shown to violate I. Every control is outside the class. The declared falsifier (INPUT:9) is not realized: no sequence with small non-zero signal and a non-small ratio is exhibited on a Wilson witness |
| False step | None found (register: 0 FAIL). So there is no fact for a K2 label |
| Failed style | One: single-link contraction for the conditional covariance (19). Its sufficient condition $r<1$ fails on the fine tail (row 36). The target stays open |
| Unresolved estimate | (a) The full triple: (1) leaves the factor $b^{-2-6\theta}v^{-\theta}L_*^\lambda$, with no failed inference. (b) $U+V$: the estimate (16). This is the first unproved step |

On the failed style. Rule 13 (g): "K3, one proof style fails (a sufficient condition or a necessary test for that style fails) while the target stays open". That wording fits, relative to line I. At the scope of the input $r<1$ itself, the failure is shown by an explicit configuration, which is the wording "the method's own input is false, shown by a counterexample to it" of K1. PLAN:214: "K1 against a method input alone does not close its parent theorem." Rows 2517 and 2519 recorded failed methods as K3 on their lines (registry entries for R and T).

On the unresolved estimates. PLAN:214: "An open estimate with no failed inference is neither" K2 nor K3. That fits (a) and (b).

### 8.3 Rule 13 (c) on line I: the rule 14 (b) check of that application

**Text.** FINISH.md:70, rule 13 (c): "the brief states a kill rule, and two rounds of a line without a proved lemma at a named coupling in the band end that line". Rule 13 (g): "K4, rule (c) ended the line. A K2 or K3 kill, and a K4 end whose last failure was K2 or K3, makes the line eligible for one repair round, run by a different model from the author, before it closes. … Only a K1 kill or a failed repair round closes a line." PLAN:214: "K4 ends ordinary attempts under the exact clause … Count §5 and I as rounds one and two on I, D as one. Checks do not count. A continuum result is not a named-coupling lemma. … K4 leaves the mathematics open." PLAN:76 calls the I dispatch "the last ordinary I allocation, subject to §3". Registry test T-06.

**Scope.** Line I: the bound of text I on the matched witness (BRIEF:15–39).

**Facts.**

1. The brief states a kill rule. BRIEF:39: "Stop a false claim at an exact counterexample to its stated quantifiers. Stop a broken method at the exact inference that fails. After serious alternatives, stop at the first missing estimate you cannot improve."
2. Two rounds. Round one is PLAN section 5 (row 2524, gpt-6.3-astra; CHECKED by row 2525). Round two is row 2526 (CHECKED here). Row 2525 confirmed the text and scope of this count (Ck:554–561). This check is not a round.
3. What the two rounds proved. Round one: continuum statements under the November hypotheses (P (5.1), (5.3) with (5.4), (5.6), and the equivalence of I and D with the gap). Round two: the continuum statements (1), (4), (9)–(10), (26), the conditional consumers and (22)–(23); exact identities and elementary inequalities of the finite Wilson law that hold at every coupling of the trajectory and give no bound toward I by themselves (the Markov cut, the reflected integral, the Chebyshev and Cauchy–Schwarz steps behind (13) and (15), the two-copy identity, (19)); the conditional bound (20), whose hypothesis $r<1$ INPUT proves at no coupling; and the negative result that $r<1$ fails at all large couplings.
4. None of these is a lemma toward I at a named coupling. The yardstick (FINISH.md:73: "Lemmas proved inside the band: none strictly above 816009490/10^9") does not change.

**Control.** What would stop this application: a proved lemma at a named coupling in the band in either round; or a different count of rounds; or a refutation or proof of I (then K1 or success, not K4). I found none of the first and third.

**Application.** On these facts rule 13 (c), as written, ends line I. Verdict on the application: HOLD, under the readings used in rows 2499, 2515, 2517, 2523 and 2525.

**What it does and does not do.** It ends ordinary attempts on I in this allocation. I stays mathematically OPEN. The line is not closed (only K1 or a failed repair closes a line). It is no evidence that I is false (PLAN:216: "No inference of falsehood from exhaustion").

**Scope questions, flagged and not decided.**

- (a) The owner's rule does not define "round". The count is PLAN's convention. If the plan's own section 5 is not a round, line I has had one round and rule 13 (c) does not yet apply.
- (b) Whether a relation proved at every coupling, or a negative result at all large couplings, is "a proved lemma at a named coupling in the band". I read it as no: the first names no coupling and bounds nothing, the second is a failure of one method. Under the other reading rule 13 (c) does not apply. The registry records the same question for line R.
- (c) The two-provider wording of 8.1.

### 8.4 Method exclusions and other adverse uses, at exact scope

Rule 12 (g): "a route is closed only by an obstruction whose truth and exact scope a different provider has checked", and "The most common failure seen is scope inflation, not falsity". The table gives the exact scope of each finding that could be used adversely.

| # | Finding | What it excludes, exactly | What it does not exclude | State |
|---|---|---|---|---|
| E1 | $r<1$ fails (row 36) | The hypothesis of (20) with $r$ the worst-case single-link row sum (supremum over all frozen neighbours) of the finite conditional law given $S$; defining SU(2); four dimensions; interior links; all sufficiently fine meshes of the running trajectory | A lower bound on $U$ or $V$ (INPUT:335 says so). Contraction for blocks or several links at once. Conditions with averaged instead of worst-case coefficients. Expansions. Multi-scale methods. Other groups (ARGUED only, INPUT:337). Small couplings | truth and scope CHECKED here; kernel `stapleChange` for the finite algebra; the limit is a written proof |
| E2 | (1) leaves $b^{-2-6\theta}v^{-\theta}$ (rows 8, 14, 15) | Nothing. It is the size of one proved upper bound | Any moment, boost or interpolation method. A sharper bound for the middle letter | an open estimate, not a kill |
| E3 | The second bound of (15) cannot give I (INPUT:286) | The use of Cauchy–Schwarz with (10) alone for $U$ and $V$ | Any bound of $U$, $V$ that uses more of the Wilson law | CHECKED (arithmetic) |
| E4 | The toy example (row 33) | A deduction of small $V$ from the probability bound (13) and the norm bounds (12) alone | Small $V$ on the Wilson law. INPUT:311 makes "no claim that these data are the image of the Wilson construction" | CHECKED; a toy against a general argument (PLAN:212 allows that use only) |
| E5 | (22)–(23) (row 39) | On a witness with no gap and power dips at arbitrarily small $a$: I at every $M$, and (6) for $B_M$ at every $\lambda>5+M$ | I on the Wilson witness. The antecedent is unproved; the gap makes it false | CHECKED as a conditional statement |
| E6 | INPUT:440, last part (row 47) | Nothing proved. The author argues that a bound at one mesh, a contraction at a fixed bare coupling, or a signed charge identity does not supply the uniform gain | Any of these as one input among others | ARGUED by the author; not for adverse use |
| E7 | The controls (rows 6, 7) | Inferences that would apply equally to the control: a proof of the dip or of the gap that also covers free Maxwell; a hole-to-gap step without implementation on every field (spectator); a falsifier built from a fixed mixture | Anything about the Wilson law (BRIEF:37: "An outside control does not refute a claim about the Wilson law"; INPUT:30: "No example here refutes I for Wilson") | CHECKED for the PROVED controls; ARGUED for three |

Own remark on E1 (ARGUED by this checker; unchecked; not for use). If the same single-link bound held for the whole law with a mesh-independent $r<1$, correlations of bounded local functions would decay over a few lattice spacings. At any fixed physical separation they would then vanish in the limit faster than any power of the mesh. So the failure of a mesh-independent $r<1$ on the fine tail is to be expected on a trajectory with a non-trivial continuum limit. This suggests that a contraction condition would have to be posed at a block scale comparable to the physical scale. INPUT does not attempt that, and I have no such estimate.

A brief may list E1 as "must avoid" at the stated scope. No brief may use E2, E5, E6 or E7 to steer away from a method.

### 8.5 Repair

**Texts.** Rule 13 (g), quoted in 8.3, and: "The repair brief names the corrected step or the changed style and keeps (a), (b) and a kill rule." PLAN:216: "Spend at most one P across this decision. Require a checked K2 or K3, including such a last failure at K4, a named surviving bound, consumer and a concrete change. Order by restoration of a common-witness path first, then I, D, U. … No repair for a refuted target, an unexplained open residual or a failed repair."

**Facts against each requirement.**

| Requirement | Fact |
|---|---|
| A checked K2 or K3 | There is one failed style with its scope checked: E1. There is no K2 |
| A named surviving bound | $\lvert\langle X\Omega,BY\Omega\rangle\rvert\le v^{5/2}+U+V$ (first inequality of (15)) with (13); the identity (19) and the two-copy form; (26) |
| A consumer | (16) gives I at $M=5$; (21) with $m=5$ on $U+V$ for the products (25), with (7), gives the gap |
| A concrete change | None is named in INPUT, and I have none. INPUT names the need ("the same-radius nonlinear upper bound on the remaining two-copy covariance and rare response, or sufficient cancellation in their sum") and no mechanism that would supply it |

**Two readings of "last failure".** (A) The line stops at an open estimate, (16), with no failed inference; the single-link test was one side test that INPUT ran and did not build on. Then the K4 end has no K2 or K3 as its last failure, and rule 13 (g) gives no repair. Ck:557 states the same rule for this case: "An OPEN result with no failed step earns no repair." (B) The single-link failure is the last failed inference of the return and is K3. Then the line is eligible under rule 13 (g), and PLAN:216 still requires a concrete change, which is missing.

**Finding.** Under either reading I find no earned repair on I from this return. A repair that only names "another contraction method" would also need the screen of 8.7. The slot is the lead's decision, with at most one repair across I, D and U (PLAN:216). If a repair on I is ordered, PLAN:82–83 give it to Claude Opus 5.5 (Fable diagnosed here) and its check to gpt-6.3-astra.

### 8.6 The next branch

No dispatch-changing correction comes from this check. On the facts:

1. Record I as OPEN on the witness, with the checked ingredients of 7.2 at their scopes.
2. Rule 13 (c) ends ordinary attempts on I (8.3), subject to the lead's label and registry entry.
3. PLAN:213: "If both remain open, finish U and at most the earned repair." The D and U rows are done and their checks are launched (FINISH rows 2528–2531). Nothing here changes them. I read only those rows, not the D or U returns.
4. PLAN:213: "No base work in this allocation, even after an apparent success." Nothing here calls for base work.
5. No review trigger of PLAN:217 arises from this return alone: there is no checked physical or in-band discriminator with a consumer, no checked path, and no obstruction that changes a decision.
6. The author's preferred question (the products (25) with (21) at $m=5$ and the dip (7)) is, by content, the same line: the same triple, witness and consumer, with a restricted family of tests. PLAN:210 asks to "check for overlap by mathematical content". So I read a row on (25) as a further round on line I and not as a new line. PLAN does not rule on this case; the reading is mine. Under it, after 8.3, such a row is not an ordinary next dispatch. It would need the repair slot with its conditions, or a new decision under a row 2340 trigger. It also needs the screen of 8.7.
7. FINISH row 2528 reports, unchecked, a gap implication "with a single Euclidean dip and logarithmic exponent above 5+M" in the D return. INPUT section 4 has a single-reading variant with a spectral dip. I did not compare them. They should not be cited for each other before row 2529 reports.

### 8.7 The three header checks

Status on the record. The texts are at `library/cmteq-owner-decisions-neon.md` lines 66–68 (registry T-07). They have no rule 14 (b) check, so they "defer, not reject" (row 2499; Ck:469–470). PLAN:210: "Treat G2 as a dispatch screen only, with its exact prior scope." What follows is a fact about content for that screen. It rejects nothing.

- **G2.** Text I says (BRIEF:16): "this is a distributional estimate on an ordered triple, with no low-block count, uniform cylinder covariance, pressure or seed assumption. Test this distinction." Result. (a) For the target I and for every proved part of INPUT the distinction holds: (1), (4), (6)–(7), (12)–(15), (21)–(23) use no low-block count, cylinder estimate, pressure or seed assumption. INPUT:337 says so and my reading of each proof confirms it. (b) For the open step it does not carry over. $U$ in (14) is a covariance in the Wilson law, conditional on the time cut $S$, in two-copy form, between $B$ and the pair $(H_h,Y)$; INPUT:320: "the support of $B$ is separated from that of either second entry by order $1/b$ or more in physical time". The estimate (16) asks for its size uniformly as $b\to 0$. By content that is a covariance at physical separation, the kind of statement that G2's list names ("physical-separation covariance", `cmteq-owner-decisions-neon.md`:67). Whether it is a known restatement of (BI), (BI-chi) or the cylinder tail I did not determine: that needs the base definitions, which text C tells me not to replay. So a current-model brief that targets (16) or the products (25) by an estimate in the Wilson measure needs the lead's G2 screen by content before dispatch.
- **G1'.** Text I's line (BRIEF:15) names three behaviours. Each was tested: a contribution of the size of two outer overlaps (the toy example, and (22)–(23) on the gapless branch); radiation (Maxwell passes I and fails the dip); a spectator (it fails the charge premise).
- **G3.** No physical side is hard-coded. The unit $b$, the scale $s$ and all boxes stay free.

### 8.8 Tests, registry and affected rejections

- Tests applied to this return: rule 13 (d) (T-05) in 7.3; rule 13 (c) and (g) (T-06) in 8.2–8.5; the header checks (T-07) in 8.7 as a screen. The declared falsifier of INPUT:9 and the single-link test of INPUT:322–327 are tests inside the return; both are pinned by their lines.
- I found no test wrong. So no registered rejection is reopened under rule 14 (d), and no rejection is affected.
- If the single-link finding E1 were later found wrong, exactly one thing would reopen: the single-link route to (20) for the covariance (19). Nothing else rests on it.
- Facts for the lead's registry line under rule 14 (c), if rule 13 (c) is applied. Item: line I of the row 2524 plan, round one PLAN section 5, round two row 2526 (`library/plan-2524-I-astra63.md`). Test: T-06 with PLAN:214; one rule 14 (b) check of the application: row 2527, Claude Fable 5.2 max, section 8.3 of this file. Outcome: K4, ordinary attempts on I end; I stays mathematically OPEN; one failed method at its scope (E1); no K1, no K2; scope questions (a)–(c) of 8.3 open; no earned repair found.

### 8.9 Corrections

None changes a dispatch. For the record:

1. INPUT:442 names its file folder `ym4d-I-2526/`, the name in the author's staging folder. In the lane the files are in `ym4d-plan-2524/I-2526/`.
2. The label PROVED on INPUT 5.2 and 5.3 covers a dense outline. I confirm those two parts at step depth only (section 10).
3. INPUT:87–92 is to be read at the scope of register row 15.
4. PLAN:210 says: "No (3.7)/low block, BI/BI-chi, H4/cylinder tail, trace sandwich or uncalibrated side is being requested." That is true of text I. The first unproved step that this return leaves on the Wilson route is, by content, a covariance at physical separation (8.7). Whether it restates one of the listed items is not determined here.

## 9. What may be used, and what may not

"Checked" below means: checked once, line by line, by Claude Fable 5.2 in this file. It is not an audit, and the premises of each item are the November statements as hypotheses plus the PLAN steps checked by row 2525.

**May be used at the stated scope.**

1. (1) for each fixed witness, $M\ge 3$, $l\ge 2$, $0<b\le 1$.
2. (4), and (26) with the power $s^5$.
3. The implications to the hole and the gap: (6) with (7), any $\lambda>(5+M)/\alpha$; the single-reading variant; (21) in either version with (7). Each is conditional on its hypotheses on the witness.
4. (9) and (10) for the product tests of INPUT 5.1.
5. (12), (13), the first inequality of (15), the two-copy identity and (19), at fixed $b$ and fixed product test, after the limits in the order of INPUT:249. Before a proof is built on them, the details of section 10, items 2 and 3, should be written out.
6. The implication from (16) to I at $M=5$.
7. (22)–(23) as a conditional statement.
8. E1 of 8.4 as a checked obstruction at its exact scope.
9. The controls of INPUT:28, as tests of inferences.

**May not be used.**

1. I, D, (6), (7), (16) or (21) on a Wilson witness as proved. The gap.
2. Any of the reductions as progress under rule 13 (d), or as a move of a band endpoint.
3. (12)–(15) as a gain for the full triple. Only the product of one-letter conditional means on the good set gains.
4. Any uniformity of the Wilson-side limits in $b$, in the test, in the degree or coefficients of $h$, or in the train separation.
5. (10) uniformly for the products (25).
6. E1 outside its scope: not as a lower bound on $U$ or $V$, not against block, averaged, expansion or multi-scale methods, not for other groups.
7. The loss in (1) as proof that moment or boost methods cannot reach I.
8. (22)–(23) as evidence for or against I, the dip or the gap on a Wilson witness.
9. A control outside the class as a statement about the Wilson law.
10. My own remarks (the size test in 4.1, 7.5, the remark in 8.4). They are unchecked and unapproved for use pending their own check. PLAN:211 says who gives that check for a checker's own item ("by Astra max for a Claude author").
11. The guide numbers of 4.5 and section 11 as proof steps. My kernel file as a check of any analytic step.

## 10. What I did not verify

1. **INPUT:17.** I verified the cited content against one local copy only: the PDF that the row 2528 author had fetched to the Mac mini (`~/ym4d-runs/astra-D-2528/ym4d-D-2528/clay/yangmills.pdf`, SHA-256 prefix 3558403ca14c11e3, 14 pages). It is a public document in that run's folder; I read nothing else there. I read page 6 with the system PDF library and removed my temporary copy. I did not fetch the URL myself, so I did not verify that this copy is the public file. No estimate uses the citation.
2. **INPUT 5.2 (row 25), not written out by me:** the joint convergence of the approximating products in Schwartz seminorms near the cone (INPUT:232); the step from the distributional identity with the continued wave to equality at each time, and the removal of the frequency cut-offs on the cone (INPUT:222). Verified in full: the density lemma, the weights, the order of the limits.
3. **INPUT 5.3 (row 26), not written out by me:** the limits of the spatial quadratures; the application of the fixed-period and volume statements to each of the finitely many words; the exact choice of reflected lattice nodes on the fine tail. I read the N statements that these steps use and matched them (FiniteVolume.lean:37–42, Existence.lean:24–26, LatticeFields.lean:62–66, CorrelationHierarchy.lean:12–22). Verified in full: the Markov cut, the mirror symmetry, the selection by polynomials, the use of the train law.
4. **What depends on items 2 and 3.** (12) itself; hence (13)–(15) as statements about the continuum pairing (rows 27, 28), the step from (16) to I (row 29), (17) and (18) (rows 32, 33), the middle inequality of (23) (row 39), and the sufficient condition on $U+V$ for the second version of (21) (row 38). What does not depend on them: (1), (4), the consumers (rows 8–23), (9)–(10) (row 24), the identity (19) and the failure of $r<1$ (rows 34, 36), (26), the first and last inequalities of (23), and both versions of (21) as statements about $B_M$ or the readings $P$.
5. **Base steps taken as CHECKED by row 2525 and not replayed** (text C: "Do not replay or verify the base"): P (5.1); the fixed-box word bound P (5.4); the Ward identity P (5.6) and the normalization PLAN:353; the hole-to-gap step PLAN:398–453; the collar and Fourier convergence PLAN:297–312; the Maxwell polarization example Ck:406–409. For PLAN:526–534 I computed the ordering signs again (4.2 item 5); the rest is taken from row 2525.
6. **The November statements** are used as hypotheses. I read the statements. I did not check that any construction satisfies them. `StressTensor.lean` was not read.
7. **ARGUED passages** (rows 7, 37, 47) are not proofs. I read them and found no error. I checked nothing further in them except the dimension count.
8. **(20)** (row 35): I derived the proof in outline only. Nothing uses it.
9. **Constants.** I tracked on what each constant depends. I did not compute a value of any constant.
10. **General $l$.** The kernel checks the exponent recursions for $l=0,\dots,10$. The statement for all $l$ rests on the written induction $m_1^{2^l}\le m_0^{2^l-1}m_{2^l}$.
11. **The author's Lean file.** I did not run `Soft.lean` again; a second execution is not an independent check, and the lead's re-run is on file (`rerun-lead-mini.log`). I checked each of its 16 statements by hand, and my own file checks the same computations in a different form.
12. **Not read:** the D return (row 2528), the U return (row 2530), the outside thread, the October release, the December manuscripts.

## 11. Kernel record and guide

### 11.1 My Lean file

- File: `Check2527.lean`, 307 lines, 26 theorems, namespace `Check2527`. SHA-256 14a3eb007849b9bf111e289a774c658ac314fcb42fe0c2b10be1d70556be1879. On the Mac mini in `~/ym4d-runs/check-2527/`; copies of the file and all logs in `~/ym4d-lead/check-2527/work/lean/`.
- Folder. The process appendix names a folder under "(SSD)/lean-replay/"; my footer names `~/ym4d-runs/check-2527/`. I followed the footer. `~/ym4d-runs` is a link onto the same SSD volume.
- Command: `ELAN_TOOLCHAIN=leanprover/lean4:v4.36.0 ~/.elan/bin/lean -j1 -M 4000 Check2527.lean`, through `run.zsh`, which first reads `memory_pressure` and counts running `lean` and `lake` processes (by exact name) and stops if free memory is under 40 percent or another Lean job runs.
- Imports: none. No Mathlib, no Std. No `native_decide`, no `sorry`, no `omega`, no `decide +kernel`, no `Rat`.
- Methods. Closed statements: plain `decide`. Statements with parameters: proof terms from core lemmas, written directly (`windowEq`, `windowLt`, `rescaleBound`, `quarterReserve`) or with `rw`, `exact`, `apply` (`singleReadingIndex`, `plateauMargin`, `consumerWeaker`, `covarianceExpansion`), and in one theorem `simp only` with three named core lemmas (`replicaGeneral`).
- Run 1 (2026-12-21T05:12:47Z; 79 percent free; 0 lean, 0 lake processes): **exit 1.** One theorem failed: `Check2527.lean:228:41: error(lean.unknownIdentifier): Unknown constant 'Int.sub_add_sub_cancel'`, so `covarianceExpansion` printed `[propext, sorryAx]`. There was also one linter warning for an unused `simp` argument. The other 25 theorems compiled. The run is kept as `run1.failed.log` with `source1.lean` (SHA-256 prefix e2098be3a639cd5e).
- Run 2 (2026-12-21T05:13:05Z; 79 percent free; 0 lean, 0 lake processes): **exit 0**, no error, no warning. Changes from run 1: a new proof of `covarianceExpansion` by `rw [Int.sub_sub, Int.add_comm x (y - x), Int.sub_add_cancel]`, and the unused argument removed. No statement changed.

Verbatim output of run 2 (`run2.log`):

```text
Lean (version 4.36.0, arm64-apple-darwin24.6.0, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, Release)
'Check2527.nullCoeff' does not depend on any axioms
'Check2527.boostEigen' does not depend on any axioms
'Check2527.boostLabels' does not depend on any axioms
'Check2527.recursionsAgree' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2527.boundOneExponents' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2527.gainOverPlan' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2527.boundTenExponents' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2527.levelTwo' does not depend on any axioms
'Check2527.holderThreshold' does not depend on any axioms
'Check2527.sobolevOrders' does not depend on any axioms
'Check2527.collarTaylor' does not depend on any axioms
'Check2527.windowEq' does not depend on any axioms
'Check2527.windowLt' does not depend on any axioms
'Check2527.rescaleBound' does not depend on any axioms
'Check2527.quarterReserve' does not depend on any axioms
'Check2527.singleReadingIndex' does not depend on any axioms
'Check2527.plateauMargin' depends on axioms: [propext]
'Check2527.timeBookkeeping' does not depend on any axioms
'Check2527.consumerWeaker' does not depend on any axioms
'Check2527.statedNumbers' does not depend on any axioms
'Check2527.replicaBasis' does not depend on any axioms
'Check2527.replicaGeneral' depends on axioms: [propext]
'Check2527.covarianceExpansion' depends on axioms: [propext]
'Check2527.stapleChange' does not depend on any axioms
'Check2527.dimensions' does not depend on any axioms
'Check2527.orderings' depends on axioms: [propext, Classical.choice, Quot.sound]
exit=0
```

Count: 26 lines; 18 with no axioms, 3 with `propext` only, 5 with `propext`, `Classical.choice`, `Quot.sound`. No `sorryAx`, no `Lean.ofReduceBool`, no `Lean.trustCompiler`.

### 11.2 Exactly which statements the kernel checked

Finite algebra only. Nothing here formalizes a Wightman, Wilson, limit or asymptotic argument.

| Theorem | Statement checked | Used in |
|---|---|---|
| `nullCoeff` | coefficient vectors: $(1,2,1)-(1,-2,1)=(0,4,0)$ | 4.1 item 2 |
| `boostEigen` | with $C=b+b^{-1}$, $S=b-b^{-1}$ as Laurent coefficients: $C+S=2b$, $C-S=2b^{-1}$, $C^2-S^2=4$, $CS=SC$ | 4.1 item 3 |
| `boostLabels` | $(2b)^2=4b^2$; the coefficients of $C^2$, $CS$, $S^2$; absolute coefficient sums at most 4 | 4.1 item 3 |
| `recursionsAgree` | for $l=0..10$: the downward and upward interpolation recursions agree, and the share of $m_0$ is $2^l-1$ | 4.1 item 5 |
| `boundOneExponents` | for $l=0..10$, $N=2^l$: $N$ times the exponents of (1) are $-(2N+6)$ and $2N-1$ | row 8 |
| `gainOverPlan` | for $l=0..10$: the same recursion on $b^{N+1}$ gives $-(4N+4)$; the difference is $2N-2$ | row 9 |
| `boundTenExponents` | for $l=0..10$: the exponents of (10) and of (18) | rows 24, 33 |
| `levelTwo` | the numbers of the $l=2$ check: 3, 22, 26, $-14$, 7 | row 44 |
| `holderThreshold` | for $l=0..10$: $4\cdot 2^l<6(2^l-1)$ exactly when $l\ge 2$ | 4.1 item 7 |
| `sobolevOrders` | $4<2\cdot 3$, not $4<2\cdot 2$, $8<2\cdot 5$, not $8<2\cdot 4$ | rows 13, 29 |
| `collarTaylor` | the power count of the collar pieces for orders up to 3 | row 13 |
| `windowEq`, `windowLt` | $s+1+(n+2)=s+(n+3)<s+(n+4)$ | 4.2 item 3 |
| `rescaleBound` | $s+(n+4)\le s(n+5)$ for $s\ge 1$ | 4.2 item 4 |
| `quarterReserve` | $4(s+n+4)=4(s+n+3)+3+1$ | 4.6 |
| `singleReadingIndex` | $4s<3(s+k)$ implies $s<3k$ | row 22 |
| `plateauMargin` | $0\le x,y\le t-2d$, $d>0$ imply $\lvert x-y\rvert<t-d$ | row 24 |
| `timeBookkeeping` | $4<5<6$, $6-5=1$, $8-5=3$ (the weights of 5.2 in units $1/(2b)$) | row 25 |
| `consumerWeaker` | $5+M<2(5+M)$ for every $M$ | row 19 |
| `statedNumbers` | $5+3=8$, $5+5=10$, $2\cdot 10=20$, $2^5=32$ and five more | rows 19, 27, 29 |
| `replicaBasis`, `replicaGeneral` | $tp-qr-rq+pt=2(pt-qr)$, on four basis cases and for all integers | row 28 |
| `covarianceExpansion` | $(G-x)-(y-x)=G-y$ for all integers | row 34 |
| `stapleChange` | $2(4-1)=6$; staple sums $(6,0,0,0)$ and $(5,0,0,1)$ are not parallel; $(5+i)(5-i)=26$; $25<26$ | row 36 |
| `dimensions` | the powers of $b$ in $v$ and $B$ for curl dimension 5 and 6 | rows 7, 43 |
| `orderings` | $\det T_0=1$ and, for each of the six orderings, the four conditions of 4.2 item 5, with signs $+1$ on cyclic orderings and $-1$ on transpositions | 4.2 item 5 |

### 11.3 The author's Lean file

`Soft.lean` (108 lines, 16 theorems, `import Std`; SHA-256 prefix b89078562d2b) uses `omega`, `decide +kernel`, and `simp only` with `omega`. The lead's footer in BRIEF:48 allowed these ("plain decide, decide +kernel or a proof term are all kernel-checked, native_decide is not allowed"). Its axiom lines (INPUT:451–466) are within the standard three and equal `kernel5.log` and the lead's re-run. I checked each of its 16 statements by hand: all are true, and all are arithmetic. INPUT:448 says the same: "They do not formalize the Wightman, Wilson or asymptotic arguments." Rule 13 (e) is met.

### 11.4 Guide for 4.5 (floating point; not a proof step)

`~/ym4d-lead/check-2527/work/guide/tv_guide.py`, run with `nice`, one thread, well under 2 GB. Midpoint rule on a $700\times 700$ grid of the unit disk in $(a_0,a_3)$, on which Haar measure of SU(2) projects to the uniform measure. Densities proportional to $e^{6\beta a_0}$ and $e^{\beta(5a_0+a_3)}$, the two conditional laws of 4.5 in N's normalization of $\beta$.

| $\beta$ | total variation distance | six times it |
|---|---|---|
| 0.05 | 0.0149 | 0.090 |
| 0.10 | 0.0296 | 0.177 |
| 0.17 | 0.0490 | 0.294 |
| 0.20 | 0.0568 | 0.341 |
| 0.50 | 0.1169 | 0.701 |
| 1.00 | 0.1758 | 1.055 |
| 2.00 | 0.2521 | 1.513 |
| 4.00 | 0.3540 | 2.124 |
| 8.00 | 0.4860 | 2.916 |
| 16.00 | 0.6452 | 3.871 |
| 32.00 | 0.8099 | 4.859 |
| 64.00 | 0.9362 | 5.617 |

Direction (rule 12 (h)). The distance for this one pair of frozen configurations is a lower estimate of the worst-case coefficient $c_{ef}$, and six times it is a lower estimate of one row sum $r$. The table can only speak against $r<1$. It agrees with the proved limit (distance tending to 1). It says nothing about small $\beta$, about other methods, or about $U$ and $V$.

RESULT: CHECKED by Claude Fable 5.2 (one check, not an audit): I on the matched Wilson witness is OPEN, neither proved nor refuted. PROVED by the author and confirmed here at the stated scopes, under the November statements as hypotheses and the PLAN steps that row 2525 checked: the boosted bound (1) at M ≥ 3; the charge estimates (4) and (26); the conditional consumers (6)–(7), the single-reading variant and (21); the bounds (9)–(10); the Wilson decomposition (12)–(15) with the good-set gain (13) (INPUT 5.2–5.3 confirmed at step depth only); the implication from (16) to I at M = 5; (17)–(19); the conditional lower bound (22)–(23). FAILED: no step of INPUT (register: 47 rows, 42 HOLD, 0 FAIL, 5 OPEN); as INPUT reports, the single-link condition r < 1 is false on the fine tail of the running defining SU(2) law (one method, at that scope only), and (1) misses I by the factor b^(−2−6θ) v^(−θ) L_*^λ (an open estimate, no failed inference). No counterexample to I, no strict weakening on the class, no lemma at a named coupling, no band movement. Rule 13 (c) as written ends ordinary attempts on line I (K4) with I mathematically open, subject to three flagged scope questions; no earned repair found; no dispatch-changing correction; a brief on (16) or (25) needs the G2 screen by content. FIRST UNPROVED STEP: (16), a bound U + V ≤ C (1+j+k)^h v^2 (1+v)^p L_*(v)^(−λ) at the same radius b after the stated limits, for the two-copy conditional covariance U and the exceptional-set response V, as b → 0 (Euclidean separation of order 1/b). Own kernel file Check2527.lean: 26 theorems, Lean 4.36.0, exit 0 on run 2 (run 1 failed on one unknown lemma name and is kept), axioms within propext, Classical.choice, Quot.sound; finite algebra only.
