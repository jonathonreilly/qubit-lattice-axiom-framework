## Repo search

FINISH row 1941. Checkout `636118422`. The target-specific prior note is absent. The lead’s 8 November search covered main and four YM4D PRs. Its local-block hit bounds a one-step plaquette correlation.

CITED. Main at `8b11ae2bb` has the earlier pressure argument in `research/mass-gap/library/gap-crux-restate.md`, §§3.1 and 3.4. It bounds the thermal sum by the factor-two defect and propagates a sufficiently small sum. On PR 10114 the two files are in `.claude/science/toe-ruleset-20261021/agents/ym4d-proof/`. `MASS_GAP_LOCAL_BLOCK_ASTRA.md` 106–149 gives a lower bound at one step. `MASS_GAP_TARGET.md` 79–109 leaves the uniform infrared estimate open. A search for the literal seed names and Lean declaration on main and the four PR trees found no supplier outside this lane. The open registry has rows for particular transports, including TWO-PER and VIR-DOWN. Neither owns the cubic test studied here.

CITED. Ethan Sussman and Levent Alpoge, with Claude and Codex as authors of their text, use Balaban’s construction. At revision `31a47c543775`, outline lines 588–599 and 31859–31882 distinguish positive spectral support from decay of a correlation. CA-I 2697–2713 lists “a mass gap” among the conclusions it leaves out. The outline index, chunk 01 and chunk 29, and the corresponding rows of `obligations.md` identify these passages. Row 1930 and its check 1932 give the conditional cubic consumer. Row 839 already gives the four nonnegative terms in the cubic defect. Row 1934, §3.4, spends the wrapping error on the smaller torus with coefficient $q^4$ and leaves (EB-cub*) open.

## Target and outcome

The target is a mass gap for the fixed-observable continuum limit of four-dimensional Wilson SU(2). The purity and cubic tests are sufficient for the cited Lean consumer. I found a necessary lower bound on the first lattice size that passes the cubic test. The corresponding upper bound at the calibrated couplings is open. This research note grants no status.

I use the ordinary cubic partition functions because the transfer estimates propagate a single small defect to larger cubes. The same pair must pass on infinitely many cutoffs of the chosen witnesses. [Cubic consumer](../ym4d-term/GapChain/CubicSeed.lean).

## 1. The cost of increasing the second side

Write $F_\beta(n)=\log Z_\beta(n^4)$, $p_\beta(n)=F_\beta(n)/n^4$ and $d_q(N)=\Phi_q(N)/q^4=N^4[p_\beta(N)-p_\beta(qN)]$. Thus $\Phi_q(N)=q^4F_\beta(N)-F_\beta(qN)$. The original test is $\Phi_q(N)\le(q-1)/81$ for fixed $q\ge256$, fixed even $n_0>0$, and $N=n_0L^{K_j}$. Both cubes have the same $\beta=\beta_{K_j}$ at the test. All lattice sides in this argument are at least three.

**PROVED by hand.** For integers $2\le r\le q$,
$$
0\le d_r(N)\le d_q(N), \qquad \Phi_2(N)\le16d_q(N). \tag{1}
$$
For fixed spectator periods, write the partition function with period $a$ as $\sum_i\lambda_i^a$ with the multiplicities of the positive transfer operator. If $b\ge a$, divide all the $\lambda_i$ by $(\sum_i\lambda_i^a)^{1/a}$. Each resulting number lies in $[0,1]$, so the sum of its $b$th powers is at most one. Thus $(\log Z)/a$ decreases as the period increases. Exchange axes and increase all four sides in turn. This proves (1) without any divisibility between $r$ and $q$. The trace and axis exchange are the Wilson identities in `lean/gapchain/GapChain/Assembly.lean` 22–39 and `TheoremS.lean` 447–484. The one-period monotonicity is prior work.

In particular, a passing $q\ge256$ implies a passing $q=256$ on the **same smaller cube at the same cutoff**. Indeed $(x-1)/x^4$ has derivative $(4-3x)/x^5<0$ for $x\ge2$. This removes a search parameter for the bare test. A power of the blocking factor can still be useful to evaluate the larger partition function from the account.

**PROVED, conditional rate at the cutoff.** Fix $0<b<1$. If
$$
d_q(N)\le c_b:=\tfrac1{16}\log(1+b/5041), \tag{2}
$$
then the ordinary transfer on every spatial cube of side $V\ge2N$ has excited eigenvalue ratios at most $b^{1/N}$. The proof uses the *small* pair $N,2N$ only as an inequality. Theorem D(b) gives $s_N:=\sum_{i>0}(\lambda_i/\lambda_0)^N$ on spatial side $2N$ at most $\exp(\Phi_2(N))-1$. Thus $5041s_N\le b$. Corollary S3′ in `TheoremS.lean` 602–650 bounds each excited ratio to the power $N$ by $5041s_N$. This includes multiplicities and a possible zero seed. The input and output of interest can still use only the account's cubes $N,qN$. No estimate of a label sum on side $2N$ is needed. The inequality gives a lattice rate $\log(1/b)/N$.

## 2. A weaker test on the same two cubes

**PROVED given the cited finite-volume estimates.** Fix the witness cutoffs $K_j$, let $a_j=L^{-K_j}$ and take $N_j=n_0/a_j$ with $n_0$ a fixed positive even integer. Assume (2) at infinitely many $j$ for one $b<1$, $b>0$. Even the integers $q_j\ge2$ in (2) may vary. For each fixed $Q\ge256$ the original (CUB-SEED) then holds on these same cutoffs at a fixed enlarged physical side.

Here is the choice of side. For each fixed bare coupling put $D(H)=F_\beta(H)-H^4\inf_{v\ge3}p_\beta(v)$. By (1), $\Phi_Q(H)\le Q^4D(H)$. Lemma Z3 of row 720 gives
$$
D(2^{k+1}N)\le128(5041s_N)^{2^k}/5041 .
$$
For any $H\in[2^{k+1}N,2^{k+2}N)$ its bound is $1024(5041s_N)^{2^k}/5041$. These estimates include zero seed. The argument sums the factor-two defects at larger scales, after bounding the four rectangular thermal terms at each scale. [Row 720, §3.1](gap-phys-seed.md) and [check of Lemma Z3, §6](gap-zd-astra.md).

Choose $k$ so large that $1024 Q^4 b^{2^k}/5041\le(Q-1)/81$. At $H=2^{k+1}N_j$ the original test now passes. If $n_0=2L^m$ and the two output cubes must be from the account, use $H=L^hN_j$ with a fixed $h$ such that $L^h\ge2^{k+1}$ and choose $Q$ to be an allowed power of $L$. The interval containing $H$ then has index at least $k$. The choice of $h$ is independent of $j$. This proves the physical implication by the existing `massGap_of_cubic`. For fixed $q\ge256$, the original bound implies (2) with some $b<1$. Indeed $16(q-1)/(81q^4)<16/(81\cdot256^3)<1/(2\cdot5041)$ and $\log(1+1/5041)\ge1/(5041+1)$. Take $b=5041(\exp[16(q-1)/(81q^4)]-1)$. Thus the criterion changes the required accuracy at a named pair. With freedom to increase the physical side, the two existence tests are equivalent.

**PROVED on actual Wilson tori at fixed parameters.** The two inequalities at a *prescribed* pair have different strength. Fix $N=6$ and $b=1/2$. The normalized Haar integral and $0\le A\le12V$ on a cube of volume $V$ give $0\le d_q(N)\le12\beta N^4$ for every $q$. Choose $\beta>0$ so small that this upper bound is less than $c_b$ and $\Phi_2(N)>0$. The latter is possible by the positive leading coefficient for $N\ge5$ in row 701, Theorem 2. Now choose $q$ with $(q-1)/(81q^4)<\Phi_2(N)/16$. By (1) the row-1930 bound fails. Inequality (2) holds. This is an example for the Wilson action itself. This fixed-coupling argument supplies no witness on the calibrated sequence. [Finite-cutoff action, outline 248–278](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L248-L278) and [row 701 and its leading-coefficient check](gap-seed-sc-check.md).

## 3. A lower bound from one nonzero observable

Use one fixed set of release witnesses $K,v,\nu,S,X_2,X_4$. Write $U(t)$ for time translation on its OS Hilbert space and $\Omega$ for its vacuum. All limits below are along *these* $K_j$. No uniform convergence in the physical box size is assumed.

**PROVED, passage of (2) to this limit.** If (2) holds infinitely often, the limit has a gap at least $m=\log(1/b)/n_0$, in the semigroup sense of `Stage0.lean` 177–185. Keep each good cutoff fixed while taking its volume limit. Write $A=T/\lambda_0$ for the ordinary transfer on the spatial cube of side $V$ and $P$ for its top projection. The seed bound makes the top simple, since it counts all but one of the eigenvalue slots. The bound of §1 gives $\|A^g-P\|\le b^{g/N_j}$ for $g\ge1$.

The long arc of the periodic time circle has vanishing trace-norm error. Choose $k$ with $2^{k+1}N_j\le V<2^{k+2}N_j$. For any fixed integer $w$, eventually $V-w\ge2^kN_j$. Then
$$
\|A^{V-w}-P\|_1\le \sum_{i>0} r_i^{2^kN_j}\le b^{2^k}/71\longrightarrow0 .
$$
The last bound is `TheoremS.lean` 602–621. Here $r_i$ are the excited ratios and $w$ includes both insertions and their separation. A bounded insertion $B$ on $w_B$ layers gives an operator $I_B$ in vacuum units with $|I_B(x,y)|\le\|B\|_\infty A^{w_B}(x,y)$, by integrating the positive real kernel. Hence $\|I_B\|\le\|B\|_\infty$ on the slice. For two fixed insertions and $g$ empty layers between them, replacing the long arc by $P$ in the periodic trace has error tending to zero by the displayed trace-norm bound. The denominator $\operatorname{Tr} A^V$ tends to one. Each one-insertion mean differs from its matrix element on the top slot by a quantity tending to zero. Both use the same $P$ at each $V$. Subtract their product. The remaining matrix element has $A^g-P$ between the insertions. Its absolute value is at most $\|B\|_\infty\|C\|_\infty b^{g/N_j}$. This bound holds in each infinite-volume limit at the cutoff. This is the ordinary periodic slab argument of row 700, §§2–4. [Row 700](gap-seed-limit.md).

A fixed compactly supported test at this cutoff reads finitely many bounded plaquette functions. Its norm and the number $w_0$ of layers that its support and its reflection occupy can depend on $j$ and the test. For a physical time $t=(2n+1)a_j$ there are at least $t/a_j-w_0$ empty layers once the supports separate. The loss $b^{-w_0/N_j}$ is independent of $n$. The finitely many overlapping times have finite bounds. The common-torus identity `Stage3b.cutoff_product_witness` identifies the subtracted product of means with the one in the cutoff covariance. Sum over the finitely many terms of each positive-time test combination. This gives exactly `ExpClusters` at $m$ on the good cutoffs since $a_jN_j=n_0$. Its prefactor may depend on $j$ and the test. Stage 2 removes the prefactor through reflection positivity and moment convergence. Its `massGap_of_expClusters` gives the stated rate on the same limit. This use does not interchange long time and the cutoff limit. [Stage 2](../lean/gapchain/GapChain/Stage2.lean).

**PROVED, positive floor.** The fixed-observable witness supplies a nonzero centred two-point function on two smooth tests with compact disjoint supports. Here is why that supplies a nonzero vector orthogonal to $\Omega$. Split each test with a finite smooth partition of unity into balls of radius less than one eighth of the distance between the original supports, centered on those supports. Bilinearity leaves at least one nonzero pairing. The two balls in that pairing are strictly separated by their perpendicular midplane. Rotate and translate this plane to time zero. Reflect the negative-time test. By Euclidean invariance and the definition of the OS form, the original pairing is an inner product of the resulting two positive-time vectors. Both are orthogonal to $\Omega$ since the one-point functions are centred. In particular one can fix a unit vector $z\perp\Omega$. This argument uses the smooth nonzero witness and the Euclidean-invariant full-moment representative for the same $S$, at the six chosen witnesses. [Release witness definition, lines 296–325](../lean/gapchain/GapChain/Stage0.lean).

Strong continuity at zero permits a fixed $t_*>0$ with $\|U(t_*)z\|>1/2$. Put $M_*=-\log\|U(t_*)z\|/t_*$. This is finite and nonnegative. A semigroup gap $m$ implies $m\le M_*$. The vector and $M_*$ are fixed *before* $n_0,q$. For every fixed positive even $n_0$,
$$
\liminf_{j\to\infty} d_2(N_j)
\;\ge\; \frac1{16}\log\!\left(1+\frac{e^{-M_* n_0}}{5041}\right)>0. \tag{3}
$$
If the inequality failed, choose $0<b<e^{-M_*n_0}$ with infinitely many $d_2(N_j)\le c_b$, using continuity and strict increase of $c_b$. The rate just proved would exceed $M_*$. By (1), (3) holds also for $d_{q_j}(N_j)$ for *any* sequence of integers $q_j\ge2$. The lower constant concerns the selected limit. It need not be uniform over different release witnesses. Row 682 already bounds a continuum gap from a ratio of reflected correlations. Row 1163 gives finite-box low levels under extra cylinder hypotheses. Formula (3) puts the upper bound to work in the opposite direction on the **bare cubic defect** along the release witnesses. [Row 682, §5](gap-transport-check.md) and [row 1163, bound (13)](gap-solve10-astra62.md).

In particular, if the original (CUB-SEED) holds, its $n_0,q$ must obey
$$
\frac{1}{16}\log\!\left(1+\frac{e^{-M_*n_0}}{5041}\right)
\le\frac{q-1}{81q^4},\qquad
M_*n_0\ge3\log q-\log(32\cdot5041/81). \tag{4}
$$
For the second bound put $x=16(q-1)/(81q^4)<1/2$. From $e^{-x}\ge1-x$ obtain $e^x-1\le x/(1-x)\le2x$. Exponentiating the first inequality gives (4). Thus a fixed smaller physical cube has a finite upper limit on passing enlargement factors. In particular a cutoff error tending to zero for the **whole** normalized defect at that cube is incompatible with the release. A wrapping *error* tending to zero is compatible with (3). The kept integral can carry the positive floor.

**PROVED, a bound in terms of one correlation.** Take the positive-time test vector $z$ just constructed. Normalize it and put $C(t)=\langle z,U(t)z\rangle$. This is a reflected two-point function divided by its value at zero. It is positive at every finite $t$. In fact, if $C(t)=\|U(t/2)z\|^2=0$, repeated halving gives $U(t/2^k)z=0$, contrary to strong continuity. A gap $m$ implies $C(n_0)\le e^{-mn_0}$. Thus the right side of (3) is also valid with $C(n_0)$ in place of $e^{-M_*n_0}$, by the same choice of $b$. This form uses the continuum observable itself.

### The first lattice size that passes

**PROVED for the selected release witnesses.** Fix any $0<b<1$. At each bare coupling let $\xi_b(\beta)$ be the least integer $n\ge3$ with $d_2(n;\beta)\le c_b$. Set it to $+\infty$ when the set is empty. Then
$$
 \text{(CUB-SEED) for some fixed }n_0,q
 \quad\Longleftrightarrow\quad
 \liminf_j a_j\,\xi_b(\beta_{K_j})<\infty .                                        \tag{4a}
$$
If the right side holds, fix $A>0$ such that $a_j\xi_b\le A$ infinitely often. Choose $k$ from §2 for $Q=256$, and choose one even $n_0\ge2^{k+1}A$. On those cutoffs $H=n_0/a_j\ge2^{k+1}\xi_b$. The arbitrary-side version of Lemma Z3 in §2 proves the original bound at $H$, without divisibility by $\xi_b$. Conversely (CUB-SEED) gives (2) with some $b_0<1$ at its prescribed smaller side. Lemma Z3 gives $d_2(H)\le D(H)\le1024 b_0^{2^k}/5041$ at $H=2^{k+1}N_j$. Choose $k$ so this is at most the prescribed $c_b$. Hence $a_j\xi_b\le2^{k+1}n_0$ on the passing cutoffs. The dyadic first thermal seed already appears in [the compactness argument, C2 and Lemma UF](gap-compact-rigidity-max.md). Here the minimum uses the two *bare cubic pressures* at arbitrary integer sides.

There is a one-sided answer for this length. If $M_*>0$, then
$$
 \liminf_j a_j\xi_b(\beta_{K_j})\ \ge\ {\log(1/b)\over M_*},\qquad
 \liminf_j {\log \xi_b(\beta_{K_j})\over\beta_{K_j}}\ \ge\ {3\pi^2\over11}.         \tag{4b}
$$
If the first inequality failed, choose $0<A<\log(1/b)/M_*$ with $a_j\xi_b\le A$ infinitely often. Run the slab proof of §3 at the integer $N=\xi_b$ on those cutoffs. Its rate there is at least the fixed $\log(1/b)/A>M_*$, a contradiction. For $M_*=0$ the same proof excludes every finite $A$, so the first lower limit is infinite. In either case $a_j\xi_b$ is eventually bounded below by a positive constant. Take logs and use the release's $\beta_{K_j}/(K_j\log L)\to11/(3\pi^2)$ to get the second bound. The slope comes from the release. The earlier mass upper bound of row 682 has the same exponential scale. Equality of leading slopes for $\log\xi_b$ would still allow $\log\xi_b-K_j\log L\to+\infty$. The open half of (4a) is a bounded *physical* size on an infinite subsequence. [Release witness and slope](../lean/gapchain/GapChain/Stage0.lean) and [row 682, §5](gap-transport-check.md).

## 4. Where the pressure crosses a threshold

**PROVED, a crossing and a signed response.** Keep the smaller physical side $n_0$ and the witnesses of §3. Let $c$ be the right side of (3), set $\theta=c/2$, and take $s_0=1/25600$. Write $d_2(N;s)$ to display the bare coupling. For large $j$ there is a first real $s_j$ with
$$
s_0<s_j<\beta_{K_j},\qquad d_2(N_j;s_j)=\theta,\qquad
d_2(N_j;s)<\theta\quad (0\le s<s_j). \tag{5}
$$
The finite Haar integrals have positive values and depend continuously on real $s$ by bounded convergence on compact intervals. They equal one at zero. Row 701, Theorem 1(iii), gives $\Phi_2(N;s)\le(4/25)N^4(12800s)^{4N}$ for $N\ge4$, uniformly on $[0,s_0]$. Its right side tends to zero. Equation (3) gives $d_2(N_j;\beta_{K_j})>3c/4$ eventually. Take the minimum of the closed threshold set on this compact coupling interval. This argument uses no monotonicity in $s$. [Row 701, Theorem 1](gap-seed-sc.md).

Let $\bar a_N(s)$ be the mean of one plaquette action on the cube of side $N$. Translation and axis symmetry give six equivalent plaquettes per site. By differentiating under the bounded integral, the derivative of $d_2$ is $6N^4[\bar a_{2N}(s)-\bar a_N(s)]$. This is Theorem D(f) of row 697 divided by 16. Eventually $d_2(N_j;s_0)<c/4$. Integration from $s_0$ to $\beta_{K_j}$ gives at some $s\in(s_0,\beta_{K_j})$
$$
\bar a_{2N_j}(s)-\bar a_{N_j}(s)\ \ge\
\frac{c}{12N_j^4(\beta_{K_j}-s_0)}. \tag{6}
$$
This is a lower bound for the real Wilson law at an intermediate coupling. It tests a proposed estimate that makes the whole response vanish faster than this scale at every coupling. The upper estimate needed by (2) is a bound for the **signed integral** at the release root and one freely chosen physical size.

**PROVED, what comparison would suffice.** Suppose there is one integer $h\ge0$ and infinitely many of the indices in (5) for which $K_j>h$ and
$$
\beta_{K_j-h}\ \le\ s_j . \tag{7}
$$
The couplings on both sides of this comparison are now specified by measurements. At cutoff $k=K_j-h$ take the physical side $n'_0=n_0L^h$. Its smaller lattice cube still has side $N_j=n'_0L^k$. From (5), $d_2(N_j;\beta_k)\le\theta$. Here $\theta<c_1=\log(1+1/5041)/16$, so choose one $0<b<1$ with $\theta\le c_b$. These $k$ need not be the original witness sequence. The following transfer to (PUR-io) handles that issue.

At any such $k$, put $u=2^tN_j$, $V=512u$. Theorem S gives the full thermal tail at time $u$ and spatial side $2u$ at most $b^{2^t}/5041$. Enlarge the spatial sides in turn from $2u$ to $512u$. For each side Lemma E′ multiplies the **log of one plus the tail** by at most $512u/(2u-u)=512$. Therefore the final log is at most $512^3 b^{2^t}/5041$. Choose $t$ once so that this is at most $\log(9/8)$. The full tail is at most $1/8$. Lemma BR bounds the neutral tail by the full tail on every release cube of side $V$. In periodic-vacuum units the neutral sector contains a top slot of weight one, so its purity is at least $(1+1/8)^{-2}=64/81>457/625$. The physical side $512\cdot2^t n'_0$ is divisible by 1024 and $u=V/512$. This proves (PUR-io) for these calibration parameters. For the parameters supplied by the offset theorem, its infinite set of passing cutoffs is exactly the input to `Offset.su2_fixed_observable_gap_of_infinite_passing`. This proof also applies directly if (2) is supplied at infinitely many raw calibrated cutoffs. [Lemma E′](../ym4d-term/GapChain/CubicDefect.lean), [BR](../ym4d-term/GapChain/CubicSeed.lean) and [neutral trace ratio](../lean/gapchain/GapChain/Purity.lean).

**OPEN, the reverse comparison.** Equation (5) locates the first crossing below the original root. To use it, (7) needs a bound from the other side. The release gives a leading slope for the bare reference coupling. Even granting that same leading slope for the pressure crossing would be insufficient. For $a>0$ the numbers $ak$ and $ak-\sqrt{k}$ have the same slope, but $a(k-h)>ak-\sqrt{k}$ eventually for every fixed $h$. These numbers test the inference about slopes only. The release's bounded offset between its own stopping rules does not compare either one to (5). [Calibrated slope, `PurIo.lean` 353–379](../lean/gapchain/GapChain/PurIo.lean) and [trajectory check](sa-ym4-lean-trajectory-check-astra62.md).

**PROVED, a consequence for all raw cutoffs.** Use the $L,M,g_0$ supplied by the offset theorem. Its cutoff selection supplies positive roots in every infinite set, so all sufficiently late roots are positive. For every fixed $A>0$,
$$
 \liminf_{K\to\infty}\ \inf_{3\le n\le A L^K,\ q\ge2}d_q(n;\beta_K)>0 .            \tag{7a}
$$
Suppose the lower limit were zero. Choose increasing $K_i$ and integers $3\le n_i\le A L^{K_i}$ with $d_2(n_i;\beta_{K_i})\to0$, using (1). Eventually these boxes pass (2) with $b=1/2$. As in (4a), fix one even physical side large enough that Lemma Z3 gives (2) there with $b=1/2$ on the same tail. The enlargement and BR argument after (7) then give one fixed physical side for (PUR-io). Apply the offset theorem to precisely this infinite tail. It supplies full release witnesses with **every selected cutoff in the tail**. On those witnesses, for each $b>0$ with $b<1$, the original boxes $n_i$ eventually pass (2) with this $b$. Their physical sides are at most $A$. The slab proof gives a gap at least $\log(1/b)/A$ on the same nontrivial limiting space for every such $b$, contradicting its finite $M_*$. This proves (7a). It gives no common numerical lower constant across calibrations. It also excludes $L^{-K}\xi_b(\beta_K)\to0$ on any subsequence. If this happened, Lemma Z3 at the fixed physical side 2 would give $d_2(2L^K;\beta_K)\to0$ on that subsequence. This uses the offset theorem's own choices of $M,\delta$. [Offset theorem](../lean/gapchain/GapChain/Offset.lean).

## 5. A Wilson-specific test using six staples

**CITED.** On each cube keep the same link $e$. Each of its six plaquette half traces is $u\cdot v_i$, with $u$ the link and $v_i$ its oriented three-link staple, written as unit quaternions. Put $R=|\sum_{i=1}^6 v_i|$. Under a gauge change the two endpoints act by a common orthogonal map on the staples, so $R$ is gauge invariant. Conditional on the other links, $u$ has density proportional to $\exp(s\,u\cdot\sum_i v_i)$ on the unit three-sphere. This one-link law and the first moment estimates for it are prior work. [B1 of the separation note](gap-sepinput-max.md), [Lemma 3.2 of the block analysis](gap-crux-carbon.md) and [Z2 of the local-energy check](gap-zeng-check-astra.md).

**PROVED, a sharp slope bound.** Let $A(x)$ be the mean of $t$ under density proportional to $e^{xt}\sqrt{1-t^2}$ on $[-1,1]$. This is the marginal of one coordinate on the tilted three-sphere by spherical coordinates. Set $h_s(r)=r A(sr)$. Then
$$
0\le h_s'(r)\le1 \quad (s\ge0,\ 0\le r\le6).                                      \tag{8}
$$
Symmetry gives $A(0)=0$. Differentiation of the bounded integral gives $A'(x)=\operatorname{Var}_x(t)$, hence the lower bound. For $x>0$, substitute $y=x(1-t)$. The density of $y$ is proportional to
$$
 e^{-y} y^{1/2}\left(1-\frac{y}{2x}\right)^{1/2}{\bf1}_{0<y<2x}.
$$
For $x_2>x_1$ the ratio of the second density to the first increases on their common support. Indeed its squared variable factor is $(1-y/(2x_2))/(1-y/(2x_1))$, which increases in $y$. The extra support lies to the right. After normalization the density difference changes sign at most once, from minus to plus. Multiplying by $y$ minus the crossing point and integrating shows that its mean increases. That mean is $x[1-A(x)]$. Thus the derivative of $x A(x)$ is at most one. This proves (8), including the endpoints by continuity. The same densities converge in their first moment to density proportional to $e^{-y}y^{1/2}$ on $(0,\infty)$ by domination. Its mean is $3/2$ by integration by parts. In particular $0\le r-h_s(r)\le3/(2s)$ for $s>0$. The difference $h_s(6)-h_s(5)$ tends to one, proving sharpness. The bound on $1-A$ also follows from the cited Lemma 3.2.

A second proof checks the slope directly. Integrating the derivative of $(1-t^2)^{3/2}e^{xt}$ gives $A'=1-3A/x-A^2$. For $g=x(1-A)$ the equation gives $g'=3-2g+(g^2-2g)/x$, with $g(0)=0,\ g'(0)=1$. Since $A<1$, $g>0$ at positive $x$. At a first upward hit of $3/2$ the formula would give $g'=-3/(4x)<0$. Thus $g<3/2$. At any first zero of $g'$ its derivative would be $g''=g(2-g)/x^2>0$, impossible when reached from positive values. Hence $g'>0$, proving strict upper slope at finite positive field.

**PROVED, pressure from one scalar comparison.** Write $H_{n,s}(r)=\Pr_{n,s}(R>r)$ for the periodic Wilson law. Conditioning and the symmetries of the cube give $\mathbb E_{n,s}h_s(R)=6\mathbb E_{n,s}(\tfrac12\operatorname{tr}U_p)$. Differentiate the two finite Haar integrals as in (6). Use $h_s(R)=\int_0^6 h_s'(r){\bf1}_{R>r}\,dr$. The result is an exact signed identity,
$$
d_q(N;\beta)=N^4\int_0^\beta\!\!\int_0^6
 h_s'(r)[H_{N,s}(r)-H_{qN,s}(r)]\,dr\,ds.                                        \tag{9}
$$
It includes the entire normalization of the partition functions since $d_q(N;0)=0$. Put $J_q(N;s)=\int_0^6[H_{N,s}(r)-H_{qN,s}(r)]_+\,dr$. By (8), a sufficient upper estimate for (2) is
$$
 N^4\int_0^{\beta_K} J_q(N;s)\,ds\le c_b.                                         \tag{10}
$$
Here $J_q$ is the minimum of $\mathbb E[(X-Y)_+]$ over couplings of the two laws of $R$. Indeed $(X-Y)_+$ measures the length of the set $Y\le r<X$. At each $r$ its expected indicator is at least $[H_N-H_{qN}]_+$. Using the same uniform $(0,1)$ variable in the two generalized inverse distribution functions makes the threshold events nested, giving equality at all thresholds. This comparison uses the length of a single staple sum. The separate [rank ladder](ladders/RANK.md) compares total actions.

**PROVED, two tests of selectivity.** For the Wilson circle group the upper slope one fails. Its tilted coordinate is $t=\cos\varphi$, and $A=I_1/I_0$ is its mean. Integrating the derivative of $\sin\varphi\, e^{x\cos\varphi}$ around the circle gives $A'=1-A/x-A^2$ for $x>0$. Thus $(xA)'=x(1-A^2)$. At $x=2$, expand $e^{e^{i\varphi}}e^{e^{-i\varphi}}$ in its absolutely convergent Fourier series. Its constant and first coefficients are $I_0=\sum_{k\ge0}1/(k!)^2$ and $I_1=\sum_{k\ge0}1/[k!(k+1)!]$. The first four terms of $7I_0-10I_1$ sum to $-3+2+11/12+1/8=1/24$, and all later terms are positive. Hence $A(2)<7/10$, and $(xA)'|_{x=2}>2(1-49/100)>1$.

For the narrow-well SU(2) weight of Theorem TWIN, take three opposite pairs of staples. The six paths have distinct parallel links, so all such assignments are realizable on a cube of side at least four. They have $R=0$. Put $f(t)=((1+t)/2)^p+((1-t)/2)^p$ for $p\ge2$. Three collinear pairs give the one-link exponent $J V_1$, $V_1=3 f(t_1)$. Three orthogonal pairs give $J V_2$, $V_2=f(t_1)+f(t_2)+f(t_3)$, where $t_i$ are quaternion coordinates. The Haar means coincide. Permutation symmetry gives $\operatorname{Var}(V_1)-\operatorname{Var}(V_2)=3\mathbb E[(f(t_1)-f(t_2))^2]>0$, since $f(1)\ne f(0)$. At $J=0$ these variances are the derivatives of the respective conditional means under $e^{J V_i}$. Thus even the mean local energy at small positive $J$ distinguishes the two exteriors with $R=0$. TWIN's transition also gives $d_2(n;J_t)\ge c_1$ at every $n\ge3$, by its thermal lower bound and Theorem D(b). K2-TWIN proves the obstruction for transport across this coupling. On a five-dimensional SU(2) Wilson cube the radial bound (8) still holds with eight staples. A four-dimensional estimate must also control their laws. [TWIN and its thermal check](gap-middle-fable-check-astra62.md) and [K2-TWIN](gap-middle-solve-fable-check-astra62.md).

**PROVED, independent staple samples cannot pay (10).** Take $1\le s\le2$ and cubes of side at least four. There is a $p_0>0$, independent of side and of $s$, for which $\Pr(R>5)$ and $\Pr(R<1)$ are both at least $p_0$. For the first event set the links on all six paths to the identity. For the second use the opposite pairs above. Small open neighborhoods of the two assignments still give the respective strict inequalities by continuity. Their product-Haar masses are positive and independent of the side, since the paths have the same local geometry. At most 18 links and hence at most 108 incident faces are involved. Conditional on the outside, the Wilson log weight on these links has oscillation at most $2s\cdot108\le432$. Its normalized density relative to their product Haar measure is at least $e^{-432}$. Take $p_0$ to be this number times the smaller neighborhood mass. Independent samples from the two tori consequently give $\mathbb E[(X-Y)_+]\ge4p_0^2$. Their upper estimate in (10) would cost at least $4p_0^2N^4$ on this interval alone whenever $\beta_K\ge2$. The calibrated couplings eventually exceed two by the cited slope theorem. An estimate of the difference of the two laws can still be small. Uniform concentration estimates for each law followed by independent sampling lose that difference.

## 6. The part of the staple comparison paid by known block estimates

**PROVED using the cited block comparison.** Let $B=b_*$ be the included rational endpoint of row 1854, §6, with planar block side $P=2^{72}$. For the actual periodic Wilson measures,
$$
 \lim_{N\to\infty}\ \sup_{q\ge2}
 N^4\int_0^B\int_0^6 |H_{N,s}(r)-H_{qN,s}(r)|\,dr\,ds=0.                         \tag{11}
$$
Here and below $q$ is an integer. The block result previously treated plaquette means. Its input is a finite planar square with a comparison matrix whose weighted column sums are at most $\theta<1$, uniform for $0\le s\le B$. It needs two spectator periods at least $P+2$ and the remaining periods at least six. These hold on every box used below once $N\ge P+2$. The exact arithmetic for this choice of $B$ is recorded in the existing Lean 4.36.0 receipt for `bigBlock_edge`. It uses kernel reduction of natural numbers, imports only `Init`, and reports no axioms for that declaration. The block and comparison arguments are hand proofs. [Row 1854, §§6, 8](gap-strong-bigblock-astra62.md), [analysis check](gap-strong-bigblock-astra62-check-opus.md) and [kernel receipt and rerun command](../lean/strongedge/RECEIPT-BigBlockEdge.md).

To prove (11), lengthen the periods $N$ to $qN$ one axis at a time. At each step take the long torus and keep the positive links whose starting coordinates along this axis run from 0 to $N-1$. Read them on the short torus. A block in any layer $1,\ldots,N-2$, with its planar square perpendicular to this axis, has the same conditional kernel in the two tori. Its faces and exterior links are in the retained slab. Conditioning first on the long exterior and then on the retained exterior proves this claim for the folded law. Only blocks in the two end layers can fail. This is the period fold of row 1854, §8.

Place the link for $R$ in the middle layer $j=\lfloor N/2\rfloor$. The 18 path links have axial midpoints in $[j-1,j+1]$. Changing one link changes its staple by at most the chord distance of that change. Inversion and left and right multiplication preserve distances of unit quaternions. For any real 1-Lipschitz $\psi$, the sum of single-link seminorms of $\psi(R)$ is at most 18. A comparison step moves axial midpoint by at most $3/2$. The distance to an end-block link is at least $j-3$, so at least $m_N=\max(0,\lceil2(j-3)/3\rceil)$ steps are needed.

In the notation of row 1854, let $D_e$ be the number of translated blocks covering link $e$, $C=D^{-1}K$ its comparison matrix and $w^TC\le\theta w^T$ its positive left weights. There are four orientation weights and cover counts. They depend on the square but are independent of the periods. Put $\rho=(\max_e D_e/w_e)(\max_e w_e/D_e)$. In Theorem R(d) use $(D-K)^{-1}=\sum_{m\ge0}C^mD^{-1}$. Each end-block link is counted at most $D_e$ times. Powers below $m_N$ cost zero since they cannot reach the support. In each higher power the sum over these links is bounded by $\rho\theta^m$ times the sum of the single-link seminorms. Including the factor two of R(d), one fold costs at most $36\rho\theta^{m_N}/(1-\theta)$. Four folds cost at most four times this. [Corrected R(d)](gap-blockcrit-check-astra.md).

Use $\psi(r)=\int_0^r\operatorname{sign}(H_{N,s}(y)-H_{qN,s}(y))\,dy$. It is 1-Lipschitz. Its mean difference is exactly the absolute tail integral in (11). Since $m_N\ge N/4$ eventually, $144 B\rho\,N^4\theta^{m_N}/(1-\theta)\to0$. This proves (11). The same implication applies at any endpoint with the stated block matrix and a fixed square. Row 1889 reports the wider written endpoint $52021/100000$ on squares of side $2^{31}$. Check 1910 accepts its finite-square boundary split at reading level. No band endpoint changes here. [Row 1889, §6](gap-strong-planar-astra62.md) and [check 1910, F5–F6](gap-strong-planar-astra62-check-opus.md).

In particular the first crossing in (5) has $s_j>B$ eventually. Equations (3), (8), (9) and (11) show that a deficit of at least $c/2$ must be gained between $B$ and $\beta_{K_j}$. On that remaining interval the supremum over $s,r$ of the signed difference $H_{N_j,s}(r)-H_{2N_j,s}(r)$ is at least
$$
       \frac{c}{12N_j^4(\beta_{K_j}-B)}.                                          \tag{12}
$$
This locates a finite-volume effect and fixes its sign somewhere above the controlled interval. It gives no upper bound on the integral there.

## 7. Check the remaining interval against the account

**CITED.** In row 1934, put $\ell=2L^m$, $q=L^i$ and let $d$ be the reached terminal datum. Divide its Corollary W-cub by $q^4$. The resulting upper bound for $d_q$ is
$$
 \log m_d(T_m)-q^{-4}\log m_d(T_{m+i})
       +e(\ell)+h(T_m)+q^{-4}e(q\ell).
$$
This is conditional on that corollary's label and locality inputs. Here $h$ is the log cost of wrapping histories on the smaller torus. By §2 a bound of $c_b$ for this sum suffices along the required cutoffs. On a fixed physical cube the combined defect has the positive lower bound (3). A theorem that makes only a wrapping correction vanish can be consistent with (3). The difference of the two kept integrals still needs an estimate on the same parameters. [Row 1934, §§3.4–4.1](gap-wrap-fable.md).

**CITED.** The Sussman–Alpoge finite-reference estimate bounds a vacuum-density difference by $\delta_{\rm vac}$. Its separate upper and lower stability bounds leave $(C_++C_-+\delta_{\rm vac})\ell^4$ for a reference cube of physical side $\ell$ after removal of the common density. The reflected trace inequality has the sign $Z_{q\ell}\le Z_\ell^{q^4}$ at zero source. CA-I Theorem 4.33 gives an integrated upper bound with an error per last-scale site and a lower bound on the retained domain, under the hypotheses stated there. Neither cited bound supplies the size in (2). The use of Balaban's construction here is through the account. [Outline 26947–26965, 26987–27011](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L26947-L27011) and [CA-I, Theorem 4.33](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_I.tex#L157073-L157099).

**ARGUED.** A possible use of the local comparison is to match the periodic laws of the staple length through the remaining interval. The Wilson conditional law gives the exact weight in (9). Estimate (11) pays the initial interval and (12) fixes a minimum positive response on the rest. A cutoff-uniform *upper* estimate at a freely chosen fixed physical size is missing. The independent coupling already costs order $N^4$ on a fixed interval. On the account route the missing datum is the upper estimate for the kept integrals together with the wrapping budget. Neither search produced that input.

**GUESSED.** The signed integral in (9) may pass (2) on sufficiently large fixed physical cubes. Discarding its negative part in (10) could cost more than the available margin. No bound for that loss is established above.

## Summary

The calibrated two-volume test holds for some fixed pair exactly when the first lattice size satisfying (2) stays bounded in physical units on an infinite subsequence. Its physical size has a positive lower limit. On the witness sequence its logarithm in lattice units grows at least as fast as $(3\pi^2/11-o(1))\beta_{K_j}$. The nonzero reflected correlation gives the lower bound (3) on the defect itself. Increasing the enlargement factor at a fixed physical size makes the original test harder.

The six-staple identity (9) gives a signed comparison of the actual Wilson measures. The established planar comparison pays the absolute cost on the strong-coupling interval (11). Equations (7) and (10) give two possible upper estimates on the remaining range. I did not prove either one at the calibrated roots. The new arguments are by hand. The two derivations of (8) use a change of variables and a differential equation. The earlier integer certificate used in (11) can be rerun from `lean/strongedge` with `lean -j1 -M 4000 BigBlockEdge.lean`. I did not run a new Lean check.

RESULT: OPEN for both calibrated seeds and the continuum mass gap. PROVED, given the release and cited transfer results, the necessary lower bounds (3), (4b) and (7a), the first-size equivalence (4a), and the Wilson staple comparison (9)–(12). The missing result is an upper bound at a fixed physical size on infinitely many calibrated cutoffs. No counterexample to the Wilson crux or flaw in the consumer was found.
