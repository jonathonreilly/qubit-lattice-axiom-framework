# A simultaneous normalized mask cost in the actual Wilson measure (TC23)

R23, 16 December 2026 UTC. OpenAI GPT-6.2, same-lineage working argument. Scope: a lower bound on the overlap cost of a particular *whole-field likelihood* implementation of simultaneous geometric comparison / scale activation, not a lower bound for every coupling algorithm or proof of a spectral gap. No continuum matching assumed. The only non-elementary earlier input is the ordinary Wilson case of D19.1 (signed-erasure fold); for the additional pressure-curvature version we use H17.3. Both are inherited working results, not independently checked.

## TC23.1. Full inhomogeneous mask cost

Let all four periods $n_i\ge4$, $V=\prod_i n_i$ and use probability Haar on the actual SU(2) links. Let $h_f=1-\operatorname{Re}U_f\in[0,2]$. Write $P_0$ for the normalized ordinary isotropic Wilson measure with all face couplings $\beta$. For a deterministic real face array $\alpha= (\alpha_f)$, let $P_1$ be the actual normalized inhomogeneous Wilson law with coupling $\beta(1+\alpha_f)$ at face f. Assume $0\le \alpha_f\le D$, all f, or $-\min(1,D)\le\alpha_f\le0$, all f; $D\ge0$. The signs must be common, and zero couplings are permitted. Put
\[
  A(P,Q)=\int \sqrt{dP\,dQ},\quad
  D_2(P\Vert Q)=\log\int (dP/dQ)^2\,dQ .
\]
There are absolute $c>0,\beta_0<\infty$ such that for *every* such array, volume, $D$ and $\beta\ge\beta_0$,
\[
 -2\log A(P_0,P_1)
 \ge c\frac{\sum_f\alpha_f^2}{(1+D)^2},\qquad
 \min_{i=0,1}D_2(P_i\Vert P_{1-i})
 \ge c\frac{\sum_f\alpha_f^2}{(1+D)^2}.       \tag{TC23.1}
\]
Also $\operatorname{TV}(P_0,P_1)\ge1-\exp[-(c/2)\sum_f\alpha_f^2/(1+D)^2]$. These compare two *actual full normalized* laws, not two unnormalized actions or two disjoint-block bridge references. It applies to any pattern of omitted homogeneous faces ($\alpha_f=-1$ on that pattern), without disjointness of its faces.

**Step 1: packed links, not independent field samples.** Every link meets six plaquettes; each contains four distinct links. The graph joining links in a common plaquette has degree at most 18, so a greedy 19-coloring gives deterministic independent classes. Set $w_e=\sum_{f\ni e}|\alpha_f|$. One class E has
\[
 \sum_{e\in E}w_e^2\ge \tfrac1{19}\sum_e w_e^2
 \ge \tfrac4{19}\sum_f\alpha_f^2.                          \tag{TC23.2}
\]
This choice is independent of all fields. Given the common complement $z=(U_e:e\notin E)$, each of the two actual conditional laws on E is a product of one-link laws. Write each SU(2) link as $u\in S^3\subset \mathbb R^4$. Each of its incident face traces is $b_{fe}(z)\cdot u$ for a unit four-vector: left/right multiplication by fixed unit quaternions and inverse on $S^3$ are real orthogonal, and the trace is the real coordinate. The two conditionals have density proportional to $e^{s_i\cdot u}$ relative to probability Haar with exact resultants
\[
 s_0=\beta\sum_{f\ni e} b_{fe},\qquad
 s_1=s_0+\beta B_e,\quad B_e=\sum_{f\ni e}\alpha_f b_{fe}. 
\]
All interpolation resultants satisfy $|(1-t)s_0+ts_1|\le6\beta(1+D)$ for $0\le t\le1$; the complement marginals are *not* prescribed equal.

**Step 2: a uniform lower Hessian for the actual conditional.** Put $F(s)=\log\int_{S^3}e^{s\cdot u}du$. Its Hessian is the covariance of the tilted $u$. For some absolute $c_0>0$,
\[
 \nabla^2F(s)\succeq \frac{c_0}{(1+|s|)^2}I_4.             \tag{TC23.3}
\]
Here is a direct proof including arbitrarily large or zero resultants. If $k=|s|\le1$, the tilted density is everywhere at least $e^{-2}$ relative to Haar; variance is the infimum over constants of the mean squared deviation, so every unit component has variance at least $e^{-2}/4$. If $k\ge1$, rotate to $s=k(1,0,0,0)$. The variable $x=1-u_0\in[0,2]$ has density proportional to $e^{-kx}\sqrt{x(2-x)}$. The normalizer is at most $\sqrt2\Gamma(3/2)k^{-3/2}$. Each interval $I_1=[1/(8k),1/(4k)]$, $I_2=[1/(2k),3/(4k)]$ has probability at least an absolute $p_*>0$: there $e^{-kx}\ge e^{-3/4}$, $2-x\ge1$, and the integrals of $\sqrt x$ on their scaled intervals are fixed positive multiples of $k^{-3/2}$. Two independent draws **of this one conditional law** in opposite intervals give $\operatorname{Var}(u_0)\ge p_*^2/(16k^2)$ by the half mean squared pair difference identity. Each transverse variance is $\tfrac13\mathbb E[x(2-x)]\ge p_* /(6k)$ by uniform rotation on its transverse $S^2$. Cross-covariances vanish by symmetry. This establishes TC23.3. In particular only a polynomial radial stiffness price occurs, not an exponential bound on a minimum probability density.

Call the exterior good at e if $|B_e|\ge w_e/2$ (always good if $w_e=0$). The affinity $a_e(z)$ of the two local conditionals equals
\[
 \exp[F((s_0+s_1)/2)-\tfrac12F(s_0)-\tfrac12F(s_1)].
\]
TC23.3 bounds it on a good exterior by
\[
 a_e(z)\le\exp(-t_e),\qquad t_e=c_1 w_e^2/(1+D)^2,         \tag{TC23.4}
\]
for an absolute $c_1>0$: strong convexity along the segment gives a midpoint loss at least $c_0\beta^2|B_e|^2/[8(1+6\beta(1+D))^2]$. Reduce $c_1$ so that $0\le t_e\le1$ for every e (since $w_e\le6D$). On a bad exterior $a_e\le1$.

**Step 3: simultaneous bad exterior control in the true isotropic measure.** All signs of nonzero $\alpha_f$ coincide. If e is bad then for *every* completion $u_e$, Cauchy and the common sign give
\[
 \sum_{f\ni e}|\alpha_f| h_f
 =w_e-\operatorname{sgn}(\alpha)B_e\cdot u_e>w_e/2 .
\]
Hence at least one incident face has $h_f>1/2$. The exterior bad event is a function of z before any completed fields are drawn. Because no face touches two selected links, for each $J\subset E$ choose distinct incident faces witnessing the event; at most $6^{|J|}$ choices. For any deterministic face set $S$ ordinary D19.1 of [defect19](defect19.md) gives the **actual normalized** bound
\[
 P_0(h_f>1/2\ \forall f\in S)
 \le e^{-\beta|S|/2}\, Z_0(S)/Z_W
 \le[C\beta^{15/8}e^{-\beta/2}]^{|S|}
\]
since $3/4+9/(2n_{\min})\le15/8$. Thus
\[
 P_{0,z}(\text{e bad for all }e\in J)\le p_\beta^{|J|},
 \quad p_\beta=6C\beta^{15/8}e^{-\beta/2}.                 \tag{TC23.5}
\]
No independence of bad exteriors or of original plaquettes is asserted. This uses D19.1 rather than multiplying its one-face consequences.

**Step 4: integrate the two *different* complement laws.** The full affinity is
\[
 \int\sqrt{dP_{0,z}\,dP_{1,z}}\ \prod_{e\in E} a_e(z)
 \le \left(\mathbb E_{P_{0,z}}\prod_{e\in E}a_e(z)^2\right)^{1/2},
\]
by Cauchy--Schwarz against $P_{1,z}$. Expand the nonnegative product in the actual $P_{0,z}$ law:
\[
 \begin{aligned}
 \mathbb E_{P_{0,z}}\prod_e a_e^2
 &\le e^{-2\sum_e t_e}\mathbb E_{P_{0,z}}
      \prod_e[1+(e^{2t_e}-1)\mathbf1_{\{e\text{ bad}\}}]\\
 &\le e^{-2\sum_e t_e}\prod_e[1+p_\beta(e^{2t_e}-1)]\\
 &\le \exp\{[-2+p_\beta(e^2-1)]\sum_e t_e\}.
 \end{aligned}
\]
In the last step use $e^{2t_e}-1\le(e^2-1)t_e$ for $0\le t_e\le1$. For all absolute sufficiently large $\beta$, $p_\beta(e^2-1)\le1$. Hence $A(P_0,P_1)\le\exp(-\sum_e t_e/2)$ and TC23.2 yields the first assertion. For $f=dP/dQ$, Holder gives $1=\mathbb E_Q f\le(\mathbb E_Q \sqrt f)^{2/3}(\mathbb E_Q f^2)^{1/3}$, i.e. $D_2(P\Vert Q)\ge-2\log A(P,Q)$. Affinity is symmetric and both finite-cutoff densities strictly positive, giving both directions. Finally the integral of the minimum of the two densities is at most their affinity. This proves TC23.1.

## TC23.2. Replication, normalization and masking

On the same whole period, the normalized likelihood is $L=dP_1/dP_0= e^{-\beta S_\alpha}/\mathbb E_{P_0}e^{-\beta S_\alpha}$ for $S_\alpha=\sum_f\alpha_f h_f$. Thus independent complete field samples are required for the usual unbiased direct importance estimator of this partition-ratio normalization: the fractional variance of the sample mean over k such experiments is exactly $(\exp D_2(P_1\Vert P_0)-1)/k$. TC23.1 gives an exponential **lower** cost for this implementation, even for same-sign sparse masks without any independent-plaquette approximation. In particular omitted-face comparison with any positive fraction of all faces on the common period has exponential cost in V, now between the actual coupled target and actual face-deleted model, without the IS22 independent-block bridge restriction. A bounded scalar comparison error with only polynomial k needs $\sum_f\alpha_f^2/(1+D)^2=O(\log k)$. Homogeneous relative displacement $\delta\in[-1,D]$ requires $6V\delta^2/(1+D)^2=O(\log k)$; at bounded D and fixed nonzero physical four-volume $V\sim a^{-4}$, a polynomial-in-$1/a$ sample budget permits at most $O(a^2\sqrt{\log(1/a)})$ relative change on that mesh. This is not a claim about maps that directly transport between laws, local or ratio estimators with paired control variates, adaptive paths of equilibrated new measures, or comparing different spaces. It bounds only common-mesh whole-field likelihood comparison.

For k independent whole copies the Hellinger affinity is $A^k$ and $D_2$ adds exactly. Reusing one field k times gives neither identity. Reusing a fixed coupling with no mask incurs zero cost, but carries no independent amplification merely from relabeling its entries. Normalization uses the genuine two full partition functions, so no scalar renormalization can eliminate the displayed bound. The result alone says nothing about the separately top-normalized thermal excess.

There is an exact gauge-invariant sufficient statistic: any common measurable readout $Y(U)$ retaining $S_\alpha$ retains the *full* normalized likelihood, and hence both costs. Even if a common map retains that scalar only to deterministic absolute error $\varepsilon/\beta$, i.e. $|\beta S_\alpha-g(Y)|\le\varepsilon$ almost surely, its marginal likelihood $L_Y=\mathbb E_{P_0}[L\mid Y]$ obeys $e^{-2\varepsilon}\le L/L_Y\le e^{2\varepsilon}$. Therefore $A(P_{0,Y},P_{1,Y})\le e^{\varepsilon}A(P_0,P_1)$. This follows by taking square roots and integrating; also $D_2(P_{1,Y}\Vert P_{0,Y})\ge D_2(P_1\Vert P_0)-4\varepsilon$ by squaring. The symmetric direction holds by the same argument with the reciprocal likelihood. Thus a putative scale/digit construction that reads the global masked-action variable accurately cannot expect an inexpensive likelihood comparison merely by forgetting the other variables. If the map genuinely removes that statistic, this obstruction need not hold at all. No such approximate uniform error assumption is inferred for a coarse physical observable.

## TC23.3. Homogeneous pressure curvature (different direct derivation)

For the all-face homogeneous shift one has the sharper ratio-dependent result, conditional on the one-plaquette moment H17.3 of [heat17](heat17.md). Write $F_\mathrm{W}(s)=\log Z(s)$. With the same kind of deterministic independent link class, select at least $4V/19$ links. At coupling $s$, given the complement, $H=\sum h_f$ has independent random link contributions $-\sum_{f\ni e}b_{fe}\cdot u_e$. The unscaled resultant $b_e=\sum b_{fe}$ satisfies $|b_e|\ge6-\sum_{f\ni e}h_f$. H17.3 implies $\mathbb E_s\sum_{f\ni e}h_f\le C/s$, so each exterior event $|b_e|\ge3$ has probability at least $1/2$ for all absolute sufficiently large s. Conditional variance per link on that event is at least $c_0 |b_e|^2/(1+s|b_e|)^2\ge c'/s^2$ by TC23.3. Law of total variance now gives, uniformly,
\[
 F_\mathrm{W}''(s)=\operatorname{Var}_{P_s}(H)\ge cV/s^2.
\]
Thus $F_\mathrm{W}(s)+cV\log s$ is convex on the full large-s range. For $b'>0,b>0$ with $b,b',2b'-b\ge\beta_0$ large enough,
\[
 D_2(P_{b'}\Vert P_b)
 =F_\mathrm{W}(2b'-b)-2F_\mathrm{W}(b')+F_\mathrm{W}(b)
 \ge cV\log\frac{b'^2}{b(2b'-b)} .                      \tag{TC23.6}
\]
This is exact normalized finite-volume pressure curvature, not stiffness of a physical Hamiltonian. No claim of an upper susceptibility or saturation. The uniform lower susceptibility is compatible with previous coarse local-action estimates and does not distinguish interacting infrared behavior.

## Proof-first transfer track: what this kills and what survives

Provisional candidate (not a theorem): transfer a low-energy Wilson witness by weighted simultaneous comparisons of its *same* readout at finitely many geometric scales, then iterated common-period lifts producing far more independent low-energy labels than a one-box upper heat budget. The precise conditional endpoint is as follows. Assume a matched finite-box positive transfer $R=T/\|T\|$ with simple top and spacing $a$, and a separate cutoff-uniform upper bound $\operatorname{Tr}R^{\lceil t/a\rceil}-1\le B$ at some fixed physical time $t>0$ and box side $s>0$. The proposed analogue would say that gaplessness permits, for every m and all sufficiently fine matched cutoffs on that *same* box (tolerance and cutoff threshold may depend on m), a gauge-invariant filtered Gram matrix $G=V^*h(R^u)V$, with $m$ columns and $h$ supported in $[e^{-aEu},1)$ for some common $E<\infty$ independent of m, satisfying $\|G-c_* I_m\|_1\le c_*m/4$ with a common $c_*>0$. This is a proposed multiplicity transfer property, not a theorem or formulation of the gap itself. Its consequence is $\operatorname{rank}G\ge3m/4$ by compressing the error to its kernel. This implies $\operatorname{Tr}R^{\lceil t/a\rceil}-1\ge (3m/4)e^{-aE\lceil t/a\rceil}$. The separate uniform upper bound contradicts it as $m\to\infty$ after the cutoff limit at each fixed m. The two conditional hypotheses would therefore exclude gaplessness. They are a precise target for the transferred proof strategy: the multiplicity implication is not automatic for a gapless model (the massless scalar control on a fixed box has finite rank below a fixed energy with zero mode removed), and the separate upper bound and transfer property are both unproved for the matched Wilson theory. The point of the test is to identify which ambitious transfer mechanism fails before investing in its conditional gap consequence. No independent contradiction from these assumptions alone without the uniform upper bound.

The raw-law activation version of that hypothesis is falsified by TC23.1: for relative mask bounded above and bounded away from zero on a positive-density face set, whole-period normalized overlap goes to zero exponentially in V even if the source and target both have a mass gap. If the transfer relies on controlled full weighted variation with bounded/costless replication across distinct couplings at a common period, the exact lower cost grows too fast for polynomial amplification. Mere Euclidean rank and tensor-additive price do not see it. Earlier H17.2 upper heat still grows like $e^{CN}$ at physical boxes; assuming a bounded heat on the required fixed box is an extra premise, likewise not a consequence of arithmetic comparison. Therefore no contradiction with gaplessness is obtained here.

For an exact massless control, take a centered scalar Gaussian lattice field with quadratic action $H=\tfrac12\langle X,(-\Delta)X\rangle$ on a finite four-torus with the constant mode removed. There are $d=V-1$ nonzero Gaussian coordinates after an orthogonal change of variables. $Z(b)=C b^{-d/2}$ exactly; the same homogeneous displacement has
\[
 D_2(P_{b'}\Vert P_b)=\tfrac d2\log[b'^2/(b(2b'-b))].
\]
This agrees with the extensive normalized overlap obstruction, although the continuum scalar gap is zero (lowest nonzero spatial momentum tending to zero in infinite space, or see gaussian8). Conversely at a fixed mesh a product of independent massive scalar oscillators has identical coupling-scale divergence when only the overall action coefficient is changed. Neither the existence nor the absence of this cost distinguishes the two. Affinity lower for a label-dependent whole-period transport that erases UV energy could differ, and requires a new proof. Next concrete attack: retain a gauge-invariant *infrared* transfer-state observable while eliminating the masked-action sufficient statistic, and quantitatively charge its projected likelihood (not full path likelihood). Test that restriction's reflected norm; AU22 already proves exterior-centered innovations are OS-null. A common physical period and truly independent complete replicas remain mandatory for probabilistic multiplicity. No continuum gap, matching, vacuum uniqueness or general compact-simple-group proof.

## Sources and prior-work boundaries

Main connector search on this date for "Wilson coupling Hellinger affinity conditional staple" and "Wilson specific heat variance lower bound" yielded no file hits, open PR search "Wilson Hellinger coupling" none. Branch grep found [heat17](heat17.md), [defect19](defect19.md), [alternative22-staples](alternative22-staples.md) on single-link resultants, [continuous22-isotropic](continuous22-isotropic.md) for one omitted singleton face / independent reference, and [match19](match19.md) on susceptibility rather than the joint mask-affinity lower estimate. Prior [reading-openai](reading-openai.md) gives exact pinned links, [reading-alpoge](reading-alpoge.md) distinguishes the sources. Targeted literature web search on normalized gauge-theory ensemble reweighting / action variance found Caselle et al., *Jarzynski's theorem for lattice gauge theory* (discussion of poor overlap), and [arXiv:1011.2727](https://arxiv.org/pdf/1011.2727) p.3–4 on staged ensembles for boundary-condition reweighting, not a theorem used here. No claim of priority or exhaustive literature search.

Read afresh at OpenAI/math original pinned d8a83e95f2784780115951f4e26343f0de305676: Euclidean intro.tex 12–118 (geometric shared index price and rank vs direct sum), Arithmetic main.tex 432–520 (identity-block norm perturbation, surviving minor lower divisibility and upper singular-value bounds), Adelic main.tex 368–459 (Theorem A.1 additive product rule and compatible norm gaps bounded by height), Simultaneous main.tex 781–864 (one closed limiting support and scale rescaling, jointly convex motion via halving unwanted midpoint coefficients), Dedekind main.tex 5813–5876 (activation, finite-place certified savings, dummy pressure subtraction, order of optimizing powers then taking common scale limit then differentiating). These are exact primary text locations, not an independent proof of the zeta result. Reused reading-openai for the binary-code Gaussian cuts $6991–7084$ and prior applications. Here the analogue is a real normalized probabilistic cost, with no p-adic place, lower divisibility or shared height supplied. No assumption about zeta zeros enters.

Separately reread Levent Alpöge's original [remark.pdf](https://alpo.ge/remark.pdf) pp.1,3,4 (web lines22–31,138–151,171–190). It describes multiplicity from chains of theta lifts of square-root depth, seesaw/common Bessel period, per-lift cost and integral averaging across characters. We retain only the design constraint that every independent lift comparison must be charged in the same actual measure. Distinct December Alpöge–Anonymous–Claude release: revisited [MIT project-zeros verification index](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html) lines0–23. At the unofficial [Deicyde mirror](https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src) revisited M40988 12–28, M29208 27–71, M71675 18–75, M56340 18–43 and M62381 21–46: exact profile integrals and nonnegative share-weight differences, arithmetic approximants involving ideal norms, square-scale comparison and ceiling of square root with $\delta<1/2$. Reused the R22 downstream nonvanishing module reading record. The reported external replay refers to that December archive; this worker neither replayed it nor verified byte identity of mirror and official archives. No lift/divisibility input is inferred for Wilson. [TC23 diagnostic](tensor23.py) checks geometric coloring, conditional vMF radial/transverse variance and midpoint costs, an exact finite normalized Hellinger control, and the Gaussian scale control. It is finite same-lineage evidence, not proof verification.
