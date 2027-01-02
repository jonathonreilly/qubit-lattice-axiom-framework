# Check of row 1709: library/gap-largen-build-astra62.md (FINISH row 1731)

lead: anthropic/claude-opus-5-5 laptop subagent

Started Sat Nov 28 18:40:33 UTC 2026. Checked by Claude Opus 5.5; author of the checked file gpt-6.2-astra max.

## Plan

1. Read the checked file in full (526 lines).
2. Section 1: exact tangent equation; Theorem 4 (inequality (6) gives clustering and a transfer gap), including the Langevin-time to spatial-decay conversion and the transfer-matrix step.
3. Section 2: where the rank enters, (5) and (8).
4. Lemma 5 and its counterexample (exact check).
5. Sections 4-6: (13), Theorem 14, bound (18).
6. Section 7: (21), (23), (24).
7. Section 8: beta_tr = 2/lambda, the 1/48 window, U(1) high-charge test, SU(2) branching factor.
8. Verdict per item, labels, RESULT line.

Status: complete (see end).

## Progress log

- 18:41Z. Read the checked file in full (lines 1-527 at the time of reading).
- Exact guide checks in the scratchpad (sympy 1.14 and fractions, run outside the repo; they are guides, not proof steps):
  - c1.py: identities (3), $\sum_a[X_a,[X_a,v]]=-2v$ and $\sum_aX_a^*X_a=(1-N^{-2})I$, exactly at $N=3$ with generic symbolic matrices. All true.
  - c2.py: the alternating Gauss mode on a side-4 torus has $d^*dv=16v$ at every link; the sign field $z$ gives lower sign $-1$ on every plaquette; constants of Lemmas 6, 7, 8 and 13.
  - c3.py: constants of Theorems 10, 14, 19, 20, Corollaries 15, 17, 21 and Section 8.

## Verdicts

Scope note. I checked each step against my own recomputation. Where I did not redo a count term by term, I say so. "Exact guide" means a scratchpad computation with sympy or fractions. Floats appear only where I say "float guide". No step below rests on a float.

### 1. The exact tangent equation (Lemma 1, equations (1)-(3))

**Verdict: HOLDS. Label: PROVED.**

- Metric and drift. With $\langle X,Y\rangle=-N\operatorname{Tr}(XY)$, the derivative of $\operatorname{Re}\operatorname{Tr}(AU_ee^{tX})$ is $\operatorname{Tr}(X(h-h^*)/2)$. So $\nabla\Phi$ at $e$ is $-(2/\lambda)\sum_p\pi(h_{p,e})=b_e$. The sign and the factor $2/\lambda$ are correct.
- Identities (3). I rederived both from the $u(N)$ basis $iH_j/\sqrt N$ minus the unit central vector $iI/N$. The exact guide at $N=3$ confirms (3), $\sum_a[X_a,[X_a,v]]=-2v$ and $\sum_aX_a^*X_a=(1-N^{-2})I$.
- Intertwining. I recomputed one link with $[D_X,D_Y]=D_{[X,Y]}$. The fibre rotation $-[X,v]/2$ gives $Y^2J_F=D_X^2D_vF-D_XD_{[X,v]}F+\tfrac14D_{[X,[X,v]]}F$. The Casimir commutes with $D_v$. This gives $\sum_aD_{X_a}D_{[X_a,v]}=\tfrac12\sum_aD_{[X_a,[X_a,v]]}$. Then $\sum_aY_a^2J_F=D_v\Delta F+\tfrac12J_F$, as the note states. The vertical $-v/2$ cancels the extra term. The drift identity $D_v(D_bF)=D_b(D_vF)+D_{D_vb+[v,b]}F$ is correct with this bracket sign. So $\mathcal G_NJ_F=J_{\mathcal LF}$.
- Equation (2). The martingale argument on $J_{P_{t-s}F}(U_s,v_s)$ with localization and the exponential length bound is standard and complete at fixed volume. The $U$-marginal of the lifted diffusion is the Langevin diffusion. Thus (2) holds.

### 2. Locality and finite-time factorization (Lemma 2, equation (4))

**Verdict: HOLDS. Label: PROVED.**

- $|\pi(C)|\le|C|$ because $\pi$ is an orthogonal projection in the real Hilbert-Schmidt product. Differentiation of the four factors gives $|D_vb_e|\le\sum_fJ_{ef}|v_f|$, with $J_{ee}=12/\lambda$. Row sums are $(2/\lambda)\cdot6\cdot4=48/\lambda$.
- The commutator and the Stratonovich rotation preserve each length. The Metzler comparison gives $|v(t)|\le K_t|v(0)|$ componentwise.
- $J$ is symmetric and $(J^n)_{ef}=0$ for $n<d(e,f)$. So $(K_{2t})_{ef}\le e^{-\rho d}e^{2c_\rho t}$. The covariance formula $P_T(FH)-P_TFP_TH=2\int_0^TP_s\Gamma(P_{T-s}F,P_{T-s}H)\,ds$ is correct for $\mathcal L=\Delta+D_b$. The word bounds $jk/(c_0N^{2\eta})$ and $jk(e^{2c_0T}-1)/(c_0N^2)$ follow from $L\le j/N$.

### 3. Where the rank enters (Lemma 3, equation (5); equation (8))

**Verdict: HOLDS. Label: PROVED.**

- The drift has rank-independent coefficients. So only the two horizontal insertions produce $N^{-2}$ terms. At most $d_w^2$ ordered letter pairs occur with coefficient mass at most one each. A tangent letter gives $-[X_a,v]/2$, with mass one. The remainder of one contraction has mass one (first identity) or two (second identity). Thus the mass is at most $2d_w^2|c_w|$.
- Each product is at most $(|v_f|^2+|v_g|^2)/2$. The sum over translates of one fixed offset is $E$. So $|\sum_x(\mathcal Rq)_x|\le2\sum_w|c_w|d_w^2E=D(q)E$.
- Equation (8). If $N\ge\sqrt{2D(q)/\delta}$ then $D(q)/N^2\le\delta/2$. With $Q\le bE$ this gives $\mathcal G_NQ\le-(\delta/2)E\le-\delta Q/(2b)=-2\kappa Q$. This step is the only use of large rank in Theorem 4. The bound holds pointwise on all $(U,v)$.

### 4. Theorem 4 (clustering and transfer gap from (6))

**Verdict: HOLDS (conditional on (6)). Label of the implication: PROVED. Label of (6) itself: GUESSED, as the note says.**

- Ellipticity. Trace squares are nonnegative at every rank. Lattice differences telescope on a torus with $M>2R+5$. So $aE\le Q\le bE$.
- Langevin-time decay. Dynkin and Gronwall on the lifted diffusion give $\mathbb EQ_t\le e^{-2\kappa t}Q_0$, so $\mathbb EE(v_t)\le(b/a)e^{-2\kappa t}E(v)$. With (2) and Jensen, $|\nabla P_tF|\le\sqrt{b/a}\,e^{-\kappa t}\sup|\nabla F|$. The factor $N^2$ in the primal length cancels on both sides.
- Conversion to spatial decay. $\operatorname{Cov}_\mu=2\int_0^\infty\mu\Gamma(P_tF,P_tH)\,dt$. On $[0,T]$, (4) with $\rho=1$ gives $L(F)L(H)e^{-r+2c_1T}/c_1$. On $[T,\infty)$, the contraction gives $(b/(a\kappa))e^{-2\kappa T}\sup|\nabla F|\sup|\nabla H|$, and $\sup|\nabla F|\le L(F)$. The choice $T=r/[2(c_1+\kappa)]$ makes both exponents $-mr$ with $m=\kappa/(c_1+\kappa)$. The constants in (7) are correct. On $I$, $c_1=48e/\lambda-1/2>0$.
- Small cubes. The bound $|\operatorname{Cov}|\le2\|F\|_\infty\|H\|_\infty$ with the crude diameter bound gives $C=2e^{m(8M_*+4)}$. This is correct. The diameter bound is generous but valid.
- Transfer matrix. I checked the kernel. The temporal plaquette is $\operatorname{Re}\operatorname{Tr}(X_{xy}h_yY_{xy}^*h_x^*)$. The kernel $\exp(c\langle X,Z\rangle_{\mathbb R})$ is positive definite by the power series and the Schur product theorem. It is gauge invariant, so it commutes with the gauge projection. Thus $T$ is a positive compact operator with a strictly positive continuous kernel. Jentzsch's argument gives a simple top eigenvalue with a strictly positive eigenfunction. For $F=\psi_j/\psi_0$, the limit $P\to\infty$ of the periodic correlation is $(t_j/t_0)^n$. The slice distance is at least $n$. Proof: give a spatial link at time $t$ level $2t$ and a temporal link from time $t$ level $2t+1$. Links on one plaquette differ by at most two levels. Then $n$th roots give $t_j/t_0\le e^{-m}$.
- Two small gaps, both routine. (a) The extension of Theorem 4 to boxes with unequal periods is asserted, not written. All ingredients are local, so the extension holds. (b) The transfer statement needs time periods greater than $M_*$ before $P\to\infty$. The note says so.

**Separation test (Section 2, last paragraph). HOLDS AFTER CORRECTION.** The mathematics holds: the gap of $\exp(K\cos2\theta)$ tends to zero, and a uniform gradient contraction would bound the gap below. Correction: the example has no rank. The text should say "a contraction uniform in the parameter $K$", not "a rank-uniform tangent contraction".

### 5. Lemma 5 and its counterexample (scalar weights fail for $0<\lambda\le24$)

**Verdict: HOLDS. Label: PROVED.**

- Configuration. $U_f=\operatorname{diag}(W_f,\pm I_2)$ has determinant one. All six $h_{p,e}$ have lower block $-I_2$. Then $D_vh_{p,e}=-v_e$, so $D_vb_e=(12/\lambda)v_e$. The lower block of $b_e$ is scalar, so $[v_e,b_e]=0$. Hence $\partial_v[k]|v_e|^2=2(12/\lambda-1/2)|v_e|^2$. Links with $v_f=0$ contribute zero. Rotations preserve $|v_e|^2$. This gives (9).
- Averaging. Each unmarked trace on the embedded field differs from its rank-$n$ value by at most $4/N$. The leading polynomial of $\mathcal La_e$ has rank-independent coefficients, including the scalar subtraction in $b$. So $\mathcal L_Na_e(U)=\mathcal L_na_e(W)+O(1/N)$ uniformly in $W$. Stationarity of the rank-$n$ Wilson law gives $\mu_n(\mathcal L_na_e)=0$. With $a_e\ge a$ the average is at least $(24/\lambda-1)a-O(1/N)\ge-O(1/N)$. Equation (8) demands at most $-\delta/2$. This is a contradiction for large $N$. At $\lambda=24$ the argument still works.
- Gauss-constraint version. Exact guide: the sign field gives $-1$ on every plaquette, and the mode $(-1)^{|x|}a_iX$ with $a=(1,-1,0,0)$ has $d^*dv=16v$ at every link. So $D_vb=(32/\lambda)v$ and the growth factor is $64/\lambda-1$. The divergence vanishes because $\sum_ia_i=0$ and the lower transports are trivial. HOLDS through $\lambda=64$.
- Lemma 6 (matrix weight and its counterexample). HOLDS. Exact guide: at $\lambda=1,2$ the negative-sign bound is $-22.08$ and $-35.58$; the positive-sign bound is $-24.25$ and $-12.25$; both are below $-1/4$. I rederived the $96E$ bound: three short links give $4E$ each; link $e$ gives $(1+\sqrt2)^2E\cdot4\le36E$. The flipped distant link makes $P_e=0$ and gives $\mathcal G_NQ\ge(24/\lambda-1)E$.

### 6. Sections 4-6

**Lemma 7, (10). HOLDS. PROVED.** The difference term is at most $2(\sum|u|)(\sum|v|)$ per plaquette. Cauchy-Schwarz over six plaquettes gives $8\sqrt{6ES}$. Completing the square uses $(32\sqrt6)^2=6144$.

**Lemma 8, (11). HOLDS. PROVED, with one count ARGUED.** The identity $B=|u|^2-|u-Tu|^2/4$ and the loss of $|u|^2$ per exclusive link are correct. The final arithmetic holds: $\epsilon2^{19}=1/8$, $\epsilon(s-4)>6144$, total at most $-5E/8$. I did not redo the coefficient count behind $|\mathcal G_NS|\le2^{19}E$ term by term; only its arithmetic $192\cdot1650<2^{19}$. The noncentral counterexample after Lemma 8 HOLDS.

**Lemma 9, (12). HOLDS. PROVED.** Conditional integration by parts, the Herbst-type moment bound and $|A-A_0|\le2j^2/N^2$ are correct.

**Theorem 10. HOLDS. PROVED.** The bound $A_e=A_{0,e}+F_e/N^2$ is exact. The gradient constants $1/N$ and $(1+24/\lambda)/N$ are correct. The rank condition gives $p^{1/19}\le1/36$, so $18p^{1/19}\le1/2$.

**Lemma 11. HOLDS (read, not rederived in full).** The operator-norm counterexample is correct: three staples $I$ and three $-I$ give a Haar conditional law and residual $-h$.

**Corollary 12, (13). HOLDS. PROVED.** Compactness of the countable product of disks gives subsequential limits. Positivity and the trace rules are closed conditions. Each leading residual $A_0$ is a continuous polynomial in finitely many coordinates. By (12) integrated over the exterior, $A_0\to0$ in probability. The Portmanteau bound on open sets gives $A_0=0$ almost surely in the limit. The products in (13) are evaluated on the same sample, as the note states. The scope is correct: (13) says nothing about uniqueness or factorization.

**Lemma 13, (14) and (15). (15) HOLDS, PROVED. (14) HOLDS, with the count for $|\mathcal G_N^2E|\le2^{20}E$ ARGUED.** Right-translation invariance with $v$ fixed gives $\mathbb ED_v^2\Phi=-\mathbb E(D_v\Phi)^2$. With $\mathcal G_NE=-E+2D_v^2\Phi/N^2$ this gives (15). The Taylor step gives $1-t+2^{20}t^2\le1-t/2$ for $t\le2^{-22}$.

**Theorem 14, (16) and (17). HOLDS. PROVED.** I recounted (17): $4^4$ ordered choices; each term is at most $V^2(T_i+T_j)/2$; the sum is $64V^2\sum_{e\in p}T_e$; times $2N/\lambda$ and six plaquettes gives $768NV^2T/\lambda$. The symmetric Taylor bound uses $768/24=32$. With $s^2=\lambda\alpha/(128V^2)$ the gain is exactly $\lambda\alpha^2Nr_v/512$ (exact guide). Each half of the event moves by a Haar-preserving shift. With $\mathcal G_NE/E=-1+2D_v^2\Phi/(NT)$, the instance $\alpha=1/4$ gives exponent $\lambda Nr_v/8192$.

**Corollary 15, (18). HOLDS. PROVED.** On the orbit $U_ee^{sv}$ the action is $c+a\cos(s-\varphi)$, since every incident plaquette is linear in $U_e$ and $e^{sv}$ has eigenvalues $1,e^{\pm is}$. The half-turn $U_e(I-2P_+-2P_-)$ has determinant $(-1)^k=1$ because $k$ is even. It maps $x=D_v^2\Phi$ to $-x$ and raises $\Phi$ by $2x$. Haar invariance gives $\nu(-dx)=e^{2x}\nu(dx)$, and disjointness gives (18). At $k=2$, $\alpha=1/4$: $2\alpha Nk=N$, so the bound is $(1+e^N)^{-1}$. The path bound and the plaquette-star reads hold by the same nonadjacent selection as Theorem 10.

Two precision notes, not errors. (a) Bound (18) holds at every $\lambda>0$; "at $\lambda=1$" in the summary is an instance, not a restriction. (b) **HOLDS AFTER CORRECTION** for the summary sentence (line 15). It reads "suppresses adverse curvature ... with probability at most $(1+e^N)^{-1}$". Correct wording: "the conditional probability of adverse curvature ($D_v^2\Phi\ge NT/4$) in a prescribed two-colour plane is at most $(1+e^N)^{-1}$".

**Simultaneous adaptive one-link bound. HOLDS. PROVED.** $\|W-I/N\|_1\le2(1-r_v/N)$ and $\|P_0/k_0-I/N\|_1\le2/N$ are correct. The curvature shift is at most $(24/\lambda)(1/384+1/N)\le1/8$. Then (18) with $\alpha=1/8$, $k=k_0$ gives $(1+e^{Nk_0/4})^{-1}$.

### 7. Section 6 (21) and Section 7 (23), (24)

**Lemma 16, (19), (20). HOLDS. PROVED.** The gain bound needs $s^2\le\lambda\alpha/(128V_0^2)$, which gives at least $\alpha s^2NT_0/4$. In (20), $\operatorname{Tr}A^j=0$ for $j<g$ because $O$ and $B$ are block diagonal. Also $|\operatorname{Tr}A^j|\le hL^j$. Injectivity follows from $d(e^A,e^B)\le\|A-B\|$ and the Lipschitz bound on $v$.

**Corollary 17, (21). HOLDS. PROVED.** $T=mk$, $V=1$, $L\le2$. The real rank of $\operatorname{ad}_{Z}$ is at most $2Nk$. The only cycle has length $m\ge3$, so $g=3$ is valid. Exact guide: with $s=1/512$, the Jacobian cost $2(2s)^3/(3(1-2s))$ is at most $(32/3)s^3$, which is at most half the gain $s^2/16$. The net exponent is $s^2/32=2^{-23}$. The survival of (15) is correct because $\operatorname{Tr}A_s$ and $\operatorname{Tr}A_s^2$ vanish for every $s$, so $\log|\det DF_s|=O(s^3)$.

**Theorem 19, (23). HOLDS. PROVED.**
- The truncation density $\det(I-ZZ^*)^{N-2r}$ is the known Życzkowski-Sommers law. I rechecked the column induction. The exponents telescope exactly to $(\det C_r)^{N-2r}$ (exact guide at $r=5$, $N=17$).
- The saddle $s_i=2c_i/(1-c_i^2)$ is correct. Since $s(15/16)=480/31>12$, $c_i<15/16$.
- Concavity: $-F''\ge\|Y\|^2/2$ from $B\le2I$; $-F''\le2048\|Y\|^2$ on the $1/32$ ball from $B\ge I/32$. The loss difference is $3\varepsilon^2/16\ge\varepsilon^2/8$. The tilt factor ratio is at most $e^{48r^2}$. The volume ratio gives $2r^2\log(128\sqrt r/\varepsilon)$.
- Eigenvalues at $C$ are $s_i(c_i\pm1)/2$. The least is $-c_i/(1+c_i)\ge-15/31$. The Sylvester bound gives $\|R_Z-R_C\|\le8\varepsilon$; both square roots exceed $1/8$ (exact guide). Weyl's inequality gives the shift $60\varepsilon$. Then $-1/31+120\varepsilon\le-1/62$ (exact guide).

**Theorem 20, (24). HOLDS. PROVED.**
- The realization gives $A=(12/\lambda)(\lambda/16)I=\tfrac34I$ on $I$. Two eigenvalues with real part at most $-7/10$ give normalized curvature at least $21/40$, so $\mathcal G_NE/E\ge1/20$.
- I rederived the partition-function lower bound: field mean $N^2\gamma^2/2$, interaction $-N(N-1)\gamma^2/4$, entropy cost at most $N\log2$.
- Exact guide: $(7/8)^{128}<2^{-16}$; $\binom{256}{128}/4^{128}\ge1/257$; the gap $2^{-11}-2^{-16}-2^{-13}\ge2^{-12}$; both branches of the square subtract at least $2^{-32}$; $(9/64)N^2/(N-1)\le N/2$.
- The upper bound, the $U(N)\to SU(N)$ comparison with cost $e^{2\gamma\pi N}\le e^{5N}$, and the open-set remark hold.
- Precision note, not an error. Bound (24) is vacuous (right side $0$) until $2^{-32}N^2>N(\log N+7)$, at about $N\approx1.4\times10^{11}$ (float guide). The phrase "every even $N\ge8192$" is true but carries no content below that value. "Tends to one" is correct.

**Corollary 21, (25). HOLDS. PROVED.** Exact guide: $-1/62+24/4096<-1/124$; $1/124-1/1024\ge1/200$; $1/20-(51/20)/128>1/40$; $1/40-1/1024\ge1/80$; the remainder is at most $t/1024$ for $t\le2^{-30}$.

**Lemma 18, (22), and the reciprocal-read paragraph. Not checked in full.** One spot check holds: at $h=I$, (22) gives $4(N^2-1)/\lambda^2$.

### 8. Section 8

**Coupling conversion. HOLDS. PROVED.** $\beta_{\rm tr}=2/\lambda$ gives coefficient $N\beta_{\rm tr}$. $c_0=48/\lambda-1/2<0$ if and only if $\lambda>96$, that is $\beta_{\rm tr}<1/48$. The target $[1,2]$ gives $\beta_{\rm tr}\in[1,2]$, about 48 to 96 times outside the window.

**The 1/48 match to Shen-Zhu-Zhu. Arithmetic HOLDS; the convention match is CITED and UNVERIFIED here.** Main's `research/mass-gap/library/prior/gap-lit.md` line 17 reports $|\beta|<1/(16(d-1))$ for $SU(N)$, which is $1/48$ at $d=4$. That digest does not state the action normalization. The note's phrase "in its $\beta N$ convention" is therefore not supported by the digest. The structural match holds in this note's normalization: Ricci $1/2$ against Hessian row sum $24\beta_{\rm tr}=8(d-1)\beta_{\rm tr}$.

**U(1) high-charge test. HOLDS. PROVED.** The brackets vanish on a circle, so the $-v/2$ and the transport gain vanish. The map $\theta\mapsto q\theta$ pushes Haar to Haar link by link. The charge-$q$ law of the powered links is exactly the charge-one law at the same coefficient.

**SU(2) branching factor. HOLDS. PROVED.** At $N=k=2$, $\alpha=1/4$: $2\alpha Nk=2$, so (18) gives $(1+e^2)^{-1}$. The factor $18(1+e^2)^{-1/19}>1$ is equivalent to $18^{19}>1+e^2$, which holds since $e^2<8$. (Float guide: the factor is about $16.09$.) The measure-zero remark on $SU(2)\subset SU(N)$ holds.

**Lean locators. CITED, checked present.** `GapChain.Offset.su2_fixed_observable_gap_of_infinite_passing` is at line 701 of `lean/gapchain/GapChain/Offset.lean`. `PurIo.lean` has $457/625\le$ purity at side$/512$.

## Overall

- No item FAILS.
- Corrections, all of wording: (i) the line-15 summary of (18) ("suppresses ... with probability at most" should say the adverse-curvature probability is at most $(1+e^N)^{-1}$; it holds at every $\lambda>0$); (ii) "rank-uniform" in the separation test should be "uniform in $K$"; (iii) "in its $\beta N$ convention" is not supported by the cited digest.
- Not rederived term by term: the coefficient counts behind $|\mathcal G_NS|\le2^{19}E$ (Lemma 8) and $|\mathcal G_N^2E|\le2^{20}E$ (Lemma 13); Lemma 18.
- Scope confirmed. The only unproved input of Theorem 4 is (6), and it is GUESSED. Lemmas 5, 6 and 8 exclude three candidate forms. I found no general obstruction to (6) and no proof that one exists. The mass gap at $\lambda\in[1,2]$ remains open, as the note says.
- Provenance. Checked by Claude Opus 5.5 (laptop subagent), one pass. Exact guides in the session scratchpad: c1.py, c2.py, c3.py. They are outside the repo and are not proof steps. This is a cross-provider check of a gpt-6.2-astra max author file. It is not an independent proof of (6).

Status: complete, 2026-11-28.

RESULT: Row 1709 checked line by line by Claude Opus 5.5; no item FAILS. HOLDS: tangent equation (1)-(3) (exact sympy check at N=3), Lemma 2 (4), (5), (8), Theorem 4 with its Langevin-to-spatial conversion and transfer-matrix gap (conditional on GUESSED (6)), Lemma 5 and the Gauss variant (exact d*dv=16v), Lemma 6, (13), Theorem 14, (18), (21), (23), (24), Section 8 (beta_tr=2/lambda, 1/48, U(1), SU(2) factor 18(1+e^2)^(-1/19)>1). Corrections, all wording: line 15 misstates (18), which holds at every lambda; "rank-uniform" should be "K-uniform"; the SZZ "beta N convention" is not in the digest. (24) is vacuous below N about 1.4e11. Counts in Lemmas 8 and 13 and Lemma 18 were not rederived.
