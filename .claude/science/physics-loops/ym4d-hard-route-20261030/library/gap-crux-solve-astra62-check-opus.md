# Check 1943 of crux row 1941 (Opus)

Checker: Claude Opus 5.5. Target: `gap-crux-solve-astra62.md` (FINISH row 1941, written by gpt-6.2-astra at max effort). Branch `claude/ym4d-hard-route` at `327993838`. This is a cross-provider line-by-line check of research text. It grants no status.

Grades: HOLDS, HOLDS WITH CORRECTION, FAILS, GAP. Exact arithmetic was done by hand or with short `fractions` scripts outside the repository.

## Progress log

- Started. File created first.
- Read in full: the target note (206 lines); row 1854 sections 1-9; corrected Theorem R in check 841 section 7 and row 836 Theorem R; Corollary S3' and the dyadic thermal bound in `TheoremS.lean`; `CubicSeed.lean` (all); Lemma E' in `CubicDefect.lean`; `purity` and `passingCutoffs`; `FixedObservableWitnesses` in `Stage0.lean`; Lemma Z3 and its check; the TWIN statement and Corollary V' check; the Lean receipt for `BigBlockEdge`; Corollary W-cub of row 1934; the cited lines of the account (local copy).
- Scratch scripts (exact `fractions` arithmetic, float guides for Bessel ratios) ran outside the repository. They are not committed.

## Priority 1. Section 5

### 5a. The one-link law (CITED part): HOLDS

For unit quaternions, $\tfrac12\operatorname{tr}(UW)=u\cdot\bar w$. So each of the six plaquette half traces through $e$ is $u\cdot v_i$ with $v_i$ the conjugate staple. A gauge change acts on all six $v_i$ by the same left and right multiplication, which is orthogonal on $\mathbb R^4$. So $R=|\sum v_i|$ is gauge invariant. The conditional density of $u$ is proportional to $\exp(s\,u\cdot V)$, $V=\sum v_i$. This is the prior one-link law. The cited files exist. `gap-crux-carbon.md` Lemma 3.2 gives the Riccati equation for $I_2/I_1$ and $x(1-I_2/I_1)<3/2$. It does not give the slope bound (8).

### 5b. Slope bound (8), first proof: HOLDS

- Marginal. On $S^3\subset\mathbb R^4$ one coordinate has density proportional to $(1-t^2)^{1/2}$. With the tilt the mean is $A(x)$, and $\mathbb E[u\cdot V\mid\text{rest}]=R\,A(sR)=h_s(R)$. Then $h_s'(r)=(xA)'(x)$ at $x=sr$. So (8) is $0\le(xA)'\le1$ on $x\ge0$.
- Lower bound. $A(0)=0$ and $A'=\operatorname{Var}_x(t)\ge0$ give $A\ge0$, so $(xA)'=A+xA'\ge0$.
- Change of variables. With $y=x(1-t)$: $1-t^2=(2y/x)(1-y/(2x))$, $e^{xt}=e^xe^{-y}$, $dt=dy/x$. The density is $e^{-y}y^{1/2}(1-y/(2x))^{1/2}$ on $(0,2x)$. Correct.
- Likelihood ratio. For $a=1/(2x_2)<b=1/(2x_1)$, $(1-ay)/(1-by)$ has derivative $(b-a)/(1-by)^2>0$. The extra support of the larger $x$ lies to the right. So the family has increasing likelihood ratio, and the mean $x(1-A)$ is nondecreasing. The single-crossing argument in the note is the standard proof. Hence $(xA)'=1-g'\le1$ with $g=x(1-A)$.
- Limit and sharpness. The limit density is Gamma(3/2,1), mean $3/2$. So $g\le3/2$ and $0\le r-h_s(r)=g(sr)/s\le3/(2s)$. As $s\to\infty$, $h_s(6)-h_s(5)\to1$. Correct.

Float guide (not a proof step): on $(0,60)$ the numerical $(xA)'$ lies in $[0.005,0.99990]$, and $g(60)=1.4936$.

### 5c. Slope bound (8), second proof: HOLDS

- $\frac{d}{dt}[(1-t^2)^{3/2}e^{xt}]=[-3t(1-t^2)^{1/2}+x(1-t^2)^{3/2}]e^{xt}$. Its integral is zero, so $3A=x(1-\mathbb E t^2)$ and $A'=\mathbb Et^2-A^2=1-3A/x-A^2$. Correct.
- With $A=1-g/x$ I get $g'=1-A-xA'=3-2g+(g^2-2g)/x$. Correct.
- At $g=3/2$: $g'=-3/(4x)<0$, so $g$ cannot cross $3/2$ upward. Correct.
- At a first zero of $g'$: differentiating gives $g''=-2g'+(2g-2)g'/x-(g^2-2g)/x^2=g(2-g)/x^2>0$, since $0<g<3/2$. A first zero reached from $g'>0$ needs $g''\le0$. Contradiction. Correct. $g'(0)=1$ since $A(x)=x/4+O(x^3)$.

### 5d. U(1) at $x=2$: HOLDS (arithmetic); the selectivity reading needs CORRECTION

- For the circle, $A=I_1/I_0$ and $A'=1-A/x-A^2$, so $(xA)'=x(1-A^2)$. Correct.
- Exact terms of $7I_0(2)-10I_1(2)$, $k=0,\dots,3$: $-3,\ 2,\ 11/12,\ 1/8$. Sum $1/24$ (exact `fractions`). For $k\ge1$ the term is $(k!)^{-2}(7-10/(k+1))>0$. So $A(2)<7/10$ and $(xA)'(2)>1.02>1$. Float guide: $A(2)=0.69777$.
- Correction. The U(1) slope is not bounded by one, but it is bounded. The function $x(1-A)$ is continuous on $[0,\infty)$ and tends to $1/2$ (Laplace limit, Gamma(1/2,1)), and $x(1-A^2)\le2x(1-A)$. Float guide: $\sup_x x(1-A^2)\approx1.037$ near $x=2.48$. Thus (9) and (10) carry over to the 4D U(1) Wilson model with a factor about $1.04$ in (10). The 4D U(1) Wilson model is the standard example with a massless phase at weak coupling (literature recalled, not re-read here). So the U(1) computation shows that the **constant** one is special to $S^3$. It does not show that (9)–(10) select a gapped model. The heading "two tests of selectivity" claims more than this paragraph gives.

### 5e. Identity (9): HOLDS

- Normalisation. The consumer's `cubicDefect` is $q^4\log Z(N)-\log Z(qN)$, and $d_q=\Phi_q/q^4=N^4[p(N)-p(qN)]$. An additive constant per plaquette in the action (Wilson $1-\tfrac12\operatorname{tr}$ versus $-\tfrac12\operatorname{tr}$) adds $-6\beta$ to every $p$ and cancels. A Haar normalisation constant also cancels. So $d_q$ is convention independent. Row 701 uses normalised Haar and $\exp(-\beta A)$, so $Z(0)=1$ and $d_q(N;0)=0$. Correct.
- The factor 6. On $n^4$ there are $6n^4$ plaquettes, all equivalent under translations and the hypercubic group (side at least three). So $\frac{d}{ds}p(n)=6\,\mathbb E_n(\tfrac12\operatorname{tr}U_p)$ up to the constant that cancels. Each link lies in six plaquettes, so $\mathbb E\,h_s(R)=\mathbb E\sum_{p\ni e}\tfrac12\operatorname{tr}U_p=6\,\mathbb E(\tfrac12\operatorname{tr}U_p)$. Hence $\frac{d}{ds}d_q=N^4[\mathbb E_Nh_s(R)-\mathbb E_{qN}h_s(R)]$, with no extra factor. Correct.
- Layer cake. $h_s(0)=0$, $h_s$ is smooth, $R\in[0,6]$, so $h_s(R)=\int_0^6h_s'(r)\mathbf 1_{R>r}dr$. Integrating $s$ from $0$ gives (9). Correct.
- Cross-check with (6): $6N^4[\mathbb E_N\tfrac12\operatorname{tr}-\mathbb E_{2N}\tfrac12\operatorname{tr}]=6N^4[\bar a_{2N}-\bar a_N]$. Consistent.

### 5f. Reduction to (10) and the coupling form of $J_q$: HOLDS

- $0\le h_s'\le1$ gives $\int h_s'(H_N-H_{qN})\le\int[H_N-H_{qN}]_+$. Both signs of (8) are used. Correct.
- For any coupling, $\mathbb E(X-Y)_+=\int\Pr(Y\le r<X)dr$ and $\Pr(Y\le r<X)\ge[\Pr(X>r)-\Pr(Y>r)]_+$. The quantile coupling makes $\{X>r\}=\{U>F_X(r)\}$ and $\{Y>r\}=\{U>F_Y(r)\}$ nested, so equality holds at each $r$. The minimum is attained. Correct.

### 5g. TWIN contrast: HOLDS

- The 18 path links are distinct on side at least three (the note asks four). Setting transverse links to one and choosing the parallel link realises any six staples. Opposite pairs give $R=0$.
- With plaquette weight $((1+x)/2)^p$, a pair $v,-v$ gives $f(t)$. $\operatorname{Var}V_1=9\operatorname{Var}f$, $\operatorname{Var}V_2=3\operatorname{Var}f+6\operatorname{Cov}(f(t_1),f(t_2))$. The difference is $6(\operatorname{Var}f-\operatorname{Cov})=3\,\mathbb E(f(t_1)-f(t_2))^2>0$, since $f(1)-f(0)=1-2^{1-p}\ne0$. At $J=0$, $\frac{d}{dJ}\mathbb E_J V=\operatorname{Var}_0V$. Correct.
- $d_2(n;J_t)\ge c_1$: the astra62 check of TWIN (`gap-middle-fable-check-astra62.md`, line 148) proves $S(a;(2a)^3;J_t)\ge1/5041$ for every $a\ge3$. Theorem D(b) then gives $\Phi_2\ge\log(1+1/5041)$, i.e. $d_2\ge c_1$. Correct.
- So the scalar reduction to the law of $R$ is a property of the fundamental-character weight that TWIN does not have. See also item 5 below.

### 5h. Independent staple samples: HOLDS

- All-identity paths give $R=6>5$. Opposite pairs give $R=0<1$. Open neighbourhoods keep the strict inequalities.
- 18 links times 6 faces gives at most 108 faces. Each face term $s\cdot\tfrac12\operatorname{tr}$ has oscillation at most $2s$. For $s\le2$ the oscillation is at most $216s\le432$. The normalised conditional density on these 18 links is at least $e^{-432}$ with respect to product Haar. Correct.
- For independent $X,Y$, $\mathbb E(X-Y)_+\ge4\Pr(X>5)\Pr(Y<1)\ge4p_0^2$. On $s\in[1,2]$ this costs at least $4p_0^2N^4$ in (10). Correct.
- Scope. This excludes only proofs that bound $J_q$ through independent samples. The note says this. It does not bound $J_q$ itself.

## Priority 2. Section 6

### 6a. The cited block input: HOLDS

- Row 1854 §6 gives the included endpoint $b_*=0.50212460335\ldots$ on open squares of side at least $2^{72}$. The planar periods must be at least $N+2$ and the others at least six (§1, §4). The Opus check of row 1854 grades the criterion, the arithmetic and the transfer step HOLDS.
- `RECEIPT-BigBlockEdge.md` records a lead run on Lean 4.36.0: rc 0, and `bigBlock_edge` "does not depend on any axioms". The receipt also records a one-identifier rename (`omit` to `skipFirst`, lines 143–145) by the lead before the passing run. The note's description of the receipt is accurate. It omits the rename, which changes no logic.
- Row 1854 §8 builds left weights $w^TC\le\theta w^T$, $\theta=(1+q_{\rm upper})/2$, uniform in the periods. Positivity lets the data at $b_*$ serve every $s\le b_*$. The note uses exactly this.

### 6b. The period fold: HOLDS

- Folded law: the long-torus marginal on the links with axial start coordinate $0,\dots,N-1$. For a block in vertex layer $t\in\{1,\dots,N-2\}$ with its square perpendicular to the axis, every face meeting the block has links with start coordinates in $[t-1,t+1]\subset[0,N-1]$. The faces are the same in the two tori. The long conditional law of the block is a function of the slab links only and equals the short kernel. So the folded law is invariant under every good block heat bath. Only layers $0$ and $N-1$ fail. This is the hypothesis of Theorem R(d).
- All periods in the four folds are $N$ or $qN$. They meet the period conditions once $N\ge2^{72}+2$.
- Each intermediate torus has equal numbers of links in each orientation, so the left weights of row 1854 §8 apply on it.
- The test link keeps one orientation through all four folds. The end tori are symmetric cubes, so its law of $R$ is the law in (11).

### 6c. Seminorm count 18: HOLDS

The chord metric of row 836 has diameter 2, so it is the Euclidean distance of unit quaternions. Changing one path link changes one staple by the same chord distance, since left and right multiplication and inversion are isometries. Each of the 18 links is on exactly one path. So $|\Delta R|\le$ chord, and $\delta_\ell(\psi\circ R)\le1$ for 1-Lipschitz $\psi$. The sum over links is at most 18.

### 6d. Step count $m_N$: HOLDS

- Path links have axial midpoints in $[j-1,j+1]$ (a transverse test link has staples one layer up and one layer down).
- Bad-block links have midpoints in $[-\tfrac12,\tfrac12]$ and $[N-\tfrac32,N-\tfrac12]$. With $j=\lfloor N/2\rfloor$ the least cyclic distance is $j-\tfrac52$ ($N$ even) or $j-\tfrac32$ ($N$ odd). Both are at least $j-3$.
- One comparison step goes from an exterior input (midpoint in $[t-1,t+1]$) to a block link (midpoint in $[t-\tfrac12,t+\tfrac12]$). The change is at most $3/2$. This matches row 1854 §8 and its check.
- So nonzero terms of $C^m$ need $m\ge\lceil2(j-3)/3\rceil=m_N$. For $N\ge28$, $m_N\ge(N-7)/3\ge N/4$.

### 6e. The constant and the final bound: HOLDS

Theorem R(d) gives $|\tilde\mu(f)-\mu(f)|\le2\sum_{a\ \rm bad}\sum_{e\in B_a}[(D-K)^{-1}\delta(f)]_e$, with $(D-K)^{-1}=\sum_mC^mD^{-1}$ (check 841, R(d) corrected). A link lies in at most $D_e$ bad blocks. With $D_e\le(\max D/w)\,w_e$ and $w^TC^m\le\theta^mw^T$:
$$\sum_e D_e[C^mD^{-1}\delta]_e\le(\max D/w)\,\theta^m\,w^TD^{-1}\delta\le\rho\,\theta^m\sum_e\delta_e .$$
Summing $m\ge m_N$ and using $\sum\delta_e\le18$ gives $36\rho\theta^{m_N}/(1-\theta)$ per fold. Four folds, then $s\in[0,B]$, give $144B\rho N^4\theta^{m_N}/(1-\theta)$. This tends to zero. The bound does not depend on $q$. The test function $\psi(r)=\int_0^r\operatorname{sign}(H_{N,s}-H_{qN,s})$ is 1-Lipschitz with $\psi(0)=0$, and its mean difference is the absolute tail integral. So (11) holds.

Scope. The constants are near vacuous: row 1854's check gives $1-\theta\approx1.7\times10^{-12}$. Then $\theta^{N/4}$ is small only for $N$ far above $10^{12}$, and $N\ge2^{72}+2$ is needed in any case. The note states no size, which is correct for a limit statement.

### 6f. Bound (12): HOLDS

From (3), $d_2(N_j;\beta_{K_j})>3c/4$ eventually. From (9), (8) and (11), $\sup_{s\le B}|d_2(N_j;s)|\to0$. So eventually the gain on $[B,\beta_{K_j}]$ is at least $c/2$, and $s_j>B$. By (9) with $h_s'\le1$ and $r\in[0,6]$, $c/2\le6N_j^4(\beta_{K_j}-B)\sup_{s,r}[H_{N_j,s}-H_{2N_j,s}]$. This is (12). The note correctly says (12) gives no upper bound.

Notation. The letter $\theta$ means $c/2$ in §4 and the block contraction factor in §6. The text stays unambiguous in context, but a reader can confuse them.

### 6g. Row 1889 and check 1910: HOLDS WITH CORRECTION (citation wording)

Row 1889 line 32 states the edge $52021/100000$ on squares of side $2^{31}$. Check 1910 grades F5 HOLDS and F6 HOLDS WITH CORRECTION (scope wording only). Its verdict accepts $0.52021$ as the edge. "Accepts ... at reading level" understates check 1910. The note could use $0.52021$ for $B$. It does not need to.

## Priority 3. Sections 1–4

### Consumer statement: HOLDS

`CubicSeed.lean` defines `CubicSeedAlong L M g₀ n₀ q K` as: $n_0>0$, $2\mid n_0$, $q\ge256$, and frequently in $j$, `cubicDefect` $(\beta_{K_j})\,q\,(n_0L^{K_j})\le(q-1)/81$. `cubicDefect` is $q^4\log Z(N^4)-\log Z((qN)^4)=\Phi_q(N)$. Theorem `massGap_of_cubic` gives `HasMassGap` at `gapRate (2 q n₀)` and a unique vacuum. The note's (CUB-SEED), $N=n_0L^{K_j}$, matches. `su2_fixed_observable_gap_of_cubic` fixes all six witnesses before $n_0,q$, as the note says.

### Section 1, bound (1): HOLDS

For a positive transfer operator $\|\lambda\|_a=(\operatorname{Tr}T^a)^{1/a}$ decreases in $a$. So the pressure per site decreases in each side separately, with no divisibility. Then $p(N)\ge p((rN)^4)\ge p((qN)^4)$ and $0\le d_r\le d_q$. $\Phi_2=16d_2\le16d_q$. The derivative of $(x-1)/x^4$ is $(4-3x)/x^5$. So a pass at $q\ge256$ implies a pass at $q=256$ on the same cube.

### Section 1, bound (2): HOLDS

$d_q\le c_b$ gives $\Phi_2\le\log(1+b/5041)$, so the seed is at most $b/5041<1/5041$. Corollary S3' (`TheoremS.lean` 625–650) then gives every excited ratio on every cube of side $L\ge2N$ at most $(5041s_N)^{1/N}\le b^{1/N}$. The strict hypothesis `seed < 1/5041` holds since $b<1$.

### Section 2: HOLDS

- $\Phi_Q(H)=Q^4[F(H)-H^4p(QH)]\le Q^4D(H)$. Correct.
- Lemma Z3 (row 720, line 283; its check `gap-zd-astra.md` §6 HOLDS) gives $128s_k$ at $D_k$ and $1024s_k$ on $[D_k,2D_k)$, $s_k=q^{2^k}/5041$. The note copies these constants correctly.
- Converse: exact check $16/(81\cdot256^3)<1/(2\cdot5041)$ (true), and $\log(1+1/5041)\ge1/5042$. With $y=16(q-1)/(81q^4)$ and $b=5041(e^y-1)$, $c_b=y/16=(q-1)/(81q^4)$ and $b<1$. Correct.
- Fixed-coupling example: with $\exp(-\beta A)$, $0\le A\le12V$ and normalised Haar, $p\in[-12\beta,0]$, so $d_q\le12\beta N^4$. Then (1) gives $\Phi_q\ge q^4\Phi_2/16>(q-1)/81$ for large $q$. Correct. It needs row 701 Theorem 2 ($\Phi_2>0$ at small $\beta$ for $N\ge5$); I did not re-check that theorem.

### Section 3, passage to the limit and (3): HOLDS

- The dyadic thermal bound `intermediate_thermal` (`TheoremS.lean` 603–620) gives $\sum_{i>0}r_i^{2^kN}\le(5041s_N)^{2^k}/71\le b^{2^k}/71$ for $2^{k+1}N\le V\le2^{k+2}N$. The note uses exactly this.
- Kernel domination $|I_B(x,y)|\le\|B\|_\infty A^{w_B}(x,y)$ gives $|\langle f,I_Bg\rangle|\le\|B\|_\infty\langle|f|,A^{w_B}|g|\rangle$, so $\|I_B\|\le\|B\|_\infty$ in vacuum units. Correct.
- Positive floor. `FixedObservableWitnesses` (`Stage0.lean` 297–326) contains $0<S\,2\,X_2$ for a smooth separated pair, and a Euclidean-invariant, OS-positive Schwinger sequence for `centredOf S`. These are the inputs the argument uses. Partition of unity, a separating hyperplane, Euclidean invariance and reflection give an OS inner product of two positive-time vectors orthogonal to $\Omega$. Correct.
- (3): if the lower limit were below $c=c_{e^{-M_*n_0}}$, continuity and strict increase of $b\mapsto c_b$ give $b<e^{-M_*n_0}$ with infinitely many passes. The rate $\log(1/b)/n_0>M_*$ then contradicts $m\le M_*$. Correct.
- (4): $e^{-M_*n_0}/5041\le e^x-1\le2x=32(q-1)/(81q^4)<32/(81q^3)$. This gives the stated bound. Correct.
- $C(t)>0$: if $\|U(t/2)z\|=0$ then $\|U(t/4)z\|^2=\langle z,U(t/2)z\rangle=0$. Induction and strong continuity give $z=0$. Correct.

### Section 3, (4a) and (4b): HOLDS

- (4a), right to left: choose $k$ for $Q=256$, even $n_0\ge2^{k+1}A$. Then $H=n_0L^{K_j}\ge2^{k+1}\xi_b$, and Lemma Z3 at arbitrary side gives $\Phi_{256}(H)\le256^4D(H)\le255/81$. Correct. Left to right: $d_2(H)\le D(H)\le1024b_0^{2^k}/5041\le c_b$ at $H=2^{k+1}N_j$, so $a_j\xi_b\le2^{k+1}n_0$. Correct.
- (4b), first bound: the slab proof at $N=\xi_b$ with physical length at most $A$ gives rate at least $\log(1/b)/A>M_*$. Correct. Second bound: the witness definition contains $\beta_{K_j}/(K_j\log L)\to11/(3\pi^2)$, and $\log\xi_b\ge K_j\log L-O(1)$. Correct.

### Section 4, (5), (6), (7): HOLDS

- Row 701 (`gap-seed-sc.md` line 37) gives $|\Phi(n;\beta)|\le0.16\,n^4(12800\beta)^{e(n)}$ on $[0,1/12800]$. At $s_0=1/25600$ the factor is $2^{-e(n)}$. So $d_2(N_j;\cdot)<c/4$ on $[0,s_0]$ eventually. The infimum of the closed threshold set gives (5).
- $\frac{d}{ds}d_2=6N^4[\bar a_{2N}-\bar a_N]$ (5e above). The mean value theorem with gain at least $c/2$ gives (6). Correct.
- (7) to (PUR-io): $\beta_k\le s_j$ gives $d_2(N_j;\beta_k)\le\theta<c_1$. Theorem S gives the tail at time $u$ on side $2u$. Lemma E' (`CubicDefect.lean` `log_enlarge_side`, factor $h/(b-a)=512u/(2u-u)=512$) is applied three times. `purity` is $D(2u)/D(u)^2$ in neutral sector moments, with a top slot of weight one. So purity $\ge(9/8)^{-2}=64/81>457/625$ (exact). Side $512\cdot2^tn_0'$ is divisible by 1024. `passingCutoffs` needs exactly this. Correct.
- OPEN reverse comparison: the slope example is correct and the text claims nothing more.

### Section 4, (7a): HOLDS

The argument takes $d_2(n_i)\to0$ with $n_i\le AL^{K_i}$, lifts it by Lemma Z3 to a fixed physical side, gets (PUR-io) on the tail, and applies `su2_fixed_observable_gap_of_infinite_passing` (`Offset.lean` 701–706). That theorem returns witnesses with every $K_j$ in the given set. On those witnesses the boxes $n_i$ pass (2) for every $b<1$ at physical side at most $A$. The rates are unbounded, but $M_*<\infty$ from $0<S\,2\,X_2$. Correct. The last claim ($L^{-K}\xi_b\to0$ excluded) follows from Lemma Z3 at side $2L^K$. Correct.

## Priority 4. Section 7, citations and the summary

### Citations: HOLDS, with one wording note

- Row 1934 §3.4 (Corollary W-cub): the displayed bound is $q^4\log m_d(T_m)-\log m_d(T_{m+i})+q^4[e(\ell)+h(T_m)]+e(q\ell)$. Divided by $q^4$ it is the note's expression. Correct.
- Account, outline 26947–26965 and 26987–27011 (local copy read; I did not re-verify the revision label): stability gives $\exp\{V_*+\operatorname{Re}\mathcal E_*+C_+\ell_*^4\}$ and the floor $\exp\{V_\ell-C_-\ell^4\}$; the vacuum densities differ by at most $\delta_{\rm vac}$; the reflected trace inequality gives $0\le Z_\ell\le Z_*^{(\ell/\ell_*)^4}$. The final cell bound carries $(C_++C_-+\delta_{\rm vac})l_c^4$ per cell, which is $\ell^4$ in total. The note's summary is accurate.
- CA-I Theorem 4.33 (157073–157099): lower member with $E_-N_k$, integrated upper member $e^{E_+N_k}$. Correct.
- CA-I 2697–2713 lists "a mass gap" among results not asserted. Outline 588–599 separates decay from spectral support by an example. Correct.
- Not re-read: rows 682, 1163, 700, K2-TWIN and Theorem D(f). The files exist. No step that I graded depends on them except through statements I re-derived.

### What the summary and RESULT claim: HOLDS WITH CORRECTION

- The RESULT line is accurate on the open items: no upper bound at a fixed physical size, no calibrated pass, no continuum gap. Sections 7 ARGUED and GUESSED are labelled.
- Correction 1. "Two tests of selectivity" (§5) should read: the U(1) test shows the constant one is special to $S^3$; the bound holds for U(1) with a constant near 1.04 (float guide), so (9)–(10) also apply to U(1). The note already says (8) holds for 5D SU(2). Neither (9) nor (10) separates a gapped from a gapless Wilson-type model.
- Correction 2. "Check 1910 accepts ... at reading level" should say that check 1910 grades the edge HOLDS.
- Correction 3. The new lemmas (8), (9), (4a) have no Lean or exact-compute receipt. This check supplies exact `fractions` arithmetic for the U(1) terms, the purity constant and the constants of §2. For (8) it supplies an independent re-derivation and a float guide only.
- No claim exceeds its proof otherwise.

## Priority 5. Novelty of (9) and TWIN

- **Not new in substance.** (9) is the standard identity $\frac{d}{d\beta}\log Z=\sum_p\mathbb E(\tfrac12\operatorname{tr}U_p)$, integrated from $\beta=0$. Each plaquette mean is replaced by its one-link conditional mean $R\,I_2(sR)/I_1(sR)$ summed over the six plaquettes of a link. That conditional mean is the one-link integral already cited by the note as prior work. The layer-cake form and the quantile-coupling formula for $\int[F_Y-F_X]_+$ are standard.
- **New, as far as the lane files show.** (i) The slope bound $0\le(xI_2/I_1)'\le1$, with two short proofs. Lemma 3.2 of `gap-crux-carbon.md` has the Riccati equation and $x(1-I_2/I_1)<3/2$, but not the slope. I did not search the Bessel-ratio literature. (ii) The reading of the pressure difference as a one-sided transport distance between the two laws of one scalar $R$, with weight in $[0,1]$. (iii) Its combination with the block comparison to pay the strong-coupling interval, (11).
- **Does it read a number of the Wilson weight that TWIN lacks?** It reads a *structure*: the weight is linear in the fundamental character, so the conditional local energy is a function of $R$ alone. §5 proves TWIN lacks this. The only *number* is the slope constant one, which belongs to the tilted $S^3$. It is the same for every Wilson-type SU(2) action in any dimension, and U(1) differs only by a constant. So the identity does not read a number that separates 4D SU(2) Wilson from gapless relatives. TWIN's own RESULT line (`gap-middle-fable.md` line 282) asks for "a number of the Wilson weight". Identity (9) does not yet supply one. Any selective content must enter through an estimate of the laws of $R$, which is the open part (10).

## Grade table

| Item | Grade |
|---|---|
| 5a one-link law (CITED) | HOLDS |
| 5b, 5c slope bound (8), both proofs | HOLDS |
| 5d U(1) at $x=2$ | HOLDS (arithmetic); selectivity reading HOLDS WITH CORRECTION |
| 5e identity (9): normalisation, factor 6, $d_q(N;0)=0$, $\mathbb Eh_s(R)=6\mathbb E\tfrac12\operatorname{tr}U_p$ | HOLDS |
| 5f reduction to (10), coupling form of $J_q$ | HOLDS |
| 5g TWIN contrast | HOLDS |
| 5h independent samples, $e^{-432}$, $4p_0^2N^4$ | HOLDS |
| 6 (11): fold, seminorm 18, $m_N$, $36\rho\theta^{m_N}/(1-\theta)$, limit | HOLDS |
| 6 (12) | HOLDS |
| 6 citation of check 1910 | HOLDS WITH CORRECTION |
| 1 bounds (1), (2) | HOLDS |
| 2 equivalence and fixed-coupling example | HOLDS |
| 3 (3), (4), $C(t)>0$ | HOLDS |
| 3 (4a), (4b) | HOLDS |
| 4 (5), (6), (7) to (PUR-io), (7a) | HOLDS |
| 7 citations | HOLDS |
| Summary and RESULT | HOLDS WITH CORRECTION |
| Novelty of (9) | Standard identity in substance; (8) and the transport reading are new in the lane |

VERDICT: HOLDS WITH CORRECTION — every proved step in sections 1–6 checks, including (8) both ways, (9) with its normalisation and factor 6, (10), the $e^{-432}$ floor, (11) with seminorm 18 and $m_N=\lceil2(j-3)/3\rceil$, and (12); corrections are wording only: the U(1) test shows the slope constant, not selectivity (U(1) obeys (8) with a constant near 1.04), (9) is the standard pressure-derivative identity in one-link form, check 1910 is cited too weakly, and no new step moves the open upper bound.
