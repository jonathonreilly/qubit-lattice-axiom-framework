# Repo search

Row 2112, at `1ec93c828`. Research text, with no audit or status grant. All five local refs were searched in Markdown and TeX, including outside this lane.

| Refs and terms | Hits and scope |
|---|---|
| `origin/main` (`8b11ae2bb95e`), `pr/10114` (`f76f6c649cff`), `pr/10133` (`89faef229ff6`), `pr/10134` (`1e70c7211a2c`), `pr/10141` (`c73ad7b177d9`). Terms included `cubicDefect`, `neutralPhysicalSeed`, “cubic defect”, “neutral physical seed” and finite-size differences of the plaquette. | On all five refs the “proper-cubic defect” in `archive/notes/docs/work_history/repo/review_feedback/CUBIC_COVARIANCE_EXACT_REPAIR_TOURNAMENT_NOTE_2026-07-14.md`, line 475, is of order $k^2$ in a covariance calculation. It has no Wilson partition functions. |
| Same refs. Two-step, successive, two-pass, two-link or systematic-scan heat bath, plaquette response, conditional plaquette, balanced staple. Also ring or column susceptibility with Wilson, gauge or spin, and total or conditional covariance with staples or intermediate links. | No hits on these paired method searches. A broader scan for influence or systematic scans also found an unrelated gauge-coupling parameter scan in `docs/ai_methodology/raw/prompts_session_855ddec4.md`, line 331. |
| Main and the soft-route PRs, prerequisites. | **CITED.** Main's `research/mass-gap/library/gap-crux-restate.md` §3.4 takes a finite seed as input and propagates a gap to dyadic cubes. On PRs 10114 and 10133, `.claude/science/toe-ruleset-20261021/agents/ym4d-proof/MASS_GAP_LOCAL_BLOCK_ASTRA.md`, lines 106–149, gives the fundamental one-bond multiplier $I_2/I_1$, the square mean $1/4$ and a lower bound for a one-step centered witness. I use its normalization. Main’s `research/mass-gap/library/gap-flux-exercise-check.md`, lines 6 and 462, points to this same witness. |
| This checkout. | **CITED.** Rows 1930/1932 supply the cubic consumer. Row 2108 gives the central one-link coefficient norm and its threshold near 0.7734. Carbon (agy), row 2110, gives the four-link coefficient norm 1.6214 at one and its threshold near 0.8610. Neon (agy), row 2105, obtains the absolute Schur price 1.0552 at $1/2$. Rows 2105/2109/2111 locate the loss from discarding Haar contractions in sheet counting. [Row 2108](gap-seed1-astra62.md) · [Row 2110](gap-seed1-carbon.md) · [Row 2105](gap-newmech-neon.md) |
| Conditional spin representations in the lane. | **CITED.** The neighboring time-like links become coupled unit quaternions with identity spatial transport. This representation already occurs in the flat $O(4)$ layer comparison of row 1013. The eight-spin twisted ring of row 1753 concerns extrema of a coarse-plaquette energy. Neither source evaluates the derivative of two ordered Wilson draws below. [Lemma SLAB, row 1013](gap-invent-selective-max.md#L220) · [Row 1753](gap-cont-wellsearch-fable.md) |

The task-specific prior digest is absent. The November 8 digest identifies the soft-route witness. The item contains no separate “Repo prior work” lines. The registry assigns TWO-PER to moving-coupling transport and lists ANISO-TAIL for the spatial-coupling axis at the release electric coupling. I found no competing owner for this fixed-coupling ordered pair in the registry, open-core or FINISH. [November 8 digest](prior/repo-search-2026-11-08.md) · [Registry](open-registry.md)

**CITED.** Ethan Sussman and Levent Alpoge, with Claude and Codex, prove the one-bond eigenvalues and their ratio bound in GL3–GL4. Their plateau section leaves a gap above the invariant subspace open. CA-III, Proposition 10.7:prop-clustering-mass-gap(b), uses a positive gap as a hypothesis. Bałaban's quoted CMP 122b ultraviolet stability theorem assumes its running couplings stay in the stated small interval. None of these supplies the fixed-coupling cubic bound. [Outline, lines 2195–2239](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L2195-L2239) · [Index, GL3–GL4](sa-index/chunk-02.md#L88) · [Index, mass-gap obligation](sa-index/obligations.md#L1498) · [Plateau, lines 3712–3720](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L3712-L3720) · [CA-III, line 108223](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_III.tex#L108223) · [Bałaban quotations, §3](lit-balaban.md)

## Target and test fixed before computation

For some integer $q\ge256$ and even $n\ge4$, prove

$$
 \Phi_q(n;1)=q^4\log Z(n^4)-\log Z((qn)^4)\le(q-1)/81 .
$$

The bulk Wilson constant cancels. Row 2108 gives $\partial_\beta\Phi_q=6(qn)^4(\langle x_p\rangle_n-\langle x_p\rangle_{qn})$, with $x_p=\operatorname{Re}\operatorname{tr}(U_p)/2$. At one coupling the cubic consumer would supply the neutral seed on side $2qn$ at time $n$. A continuum conclusion has extra cutoff quantifiers. S2 permits a neutral spectator to raise the defect while leaving wall response fixed. Here the marked observable is the neutral plaquette in the defect derivative. [CubicSeed.lean, line 154](../ym4d-term/GapChain/CubicSeed.lean#L154) · [Row 2108, checked consumers](gap-seed1-astra62.md#what-the-checked-consumers-give) · [Combined skeleton, §§0a–0b](gap-crux-skeleton-combined.md)

**GUESSED.** Try to contract the sensitivity of the marked plaquette after two ordered heat baths. Redraw a neighbor $V$, then redraw the marked link $U$ using that very $V$, and average the neutral half-trace over both draws. The proposed gain comes from the law of total covariance. The response to the pins at $U$ loses precisely the variance carried by the intermediate conditional mean. A second contribution transmits the *signed* mean response of $V$. Their size after integration is the question at $\beta=1$. These are Wilson heat baths, so their composition preserves each torus's own Wilson measure.

**Precommitted falsifier.** Use the side-four periodic torus. All spatial links are identity. In one time layer $U,V$ are neighboring time-like links. The marked time-space plaquette joins $U$ to a different, fixed time-like link $A$. Hold $A$, the initial $U$ and the spatial links fixed. The five exterior staples of $U$, including $A$, sum to zero. The initial $U$ and the five other pins of $V$ sum to zero. These balances hold at the base point only. Allow a differentiable variation of every remaining exterior time-like link with quaternion speed at most one. Let $K(\beta)$ be the supremum of the absolute derivative of the averaged marked half-trace over this class. The proposed boundary comparison would need a uniform strict contraction for this read with its reference staple held fixed. The input norm is the maximum chord speed. The unaveraged half-trace against $A$ is one-Lipschitz in $U$.

Require $K(\beta)<1$. Test $1/2,4/5,1$, in that order, after checking a Haar plaquette, the character normalization and the two-draw law on an exact small case. A value $K(1)\ge1$ kills this ordered-sweep contraction, including any uniform strict bound in this norm containing these exteriors. Stop the seed attempt there and locate the supremum of the passing couplings for this test. A pass on these exteriors alone gives no bound on the two periodic means. No parameter will be selected from the results.

## Exact normalization before the test

**PROVED by hand.** Write unit quaternions as vectors in $\mathbb R^4$. Then $\frac12\operatorname{Re}\operatorname{tr}(uv^{-1})=u\cdot v$. Four independent Haar links on one square give Haar holonomy, by integrating any one link first. For Haar $X$ on $S^3$, symmetry gives $\mathbb E X=0$ and $\mathbb E XX^{\mathsf T}=I_4/4$. Rotation from $X_0$ to $(X_0+X_1)/\sqrt2$ gives $\mathbb E X_0^4=3\mathbb E X_0^2X_1^2$. Expanding $(\sum X_i^2)^2=1$ then gives $\mathbb E X_0^4=1/8$. Thus the fundamental character $\chi=2X_0$ has dimension two and $\int\chi^2=1$.

For one bond with weight $e^{sX\cdot v}$ and fixed unit $v$, GL3 with its constant $e^{-s}$ removed gives $c_0(s)=2I_1(s)/s$. Termwise differentiation of the displayed Bessel series gives $(I_1(s)/s)'=I_2(s)/s$. Thus $(\log c_0)'=r(s)=I_2(s)/I_1(s)$. Invariance under rotations fixing $v$ gives $\mathbb E X=r(s)v$. This agrees with the fundamental character multiplier since $\chi/2=X_0$. The two Haar moments give $c_0(s)=1+s^2/8+s^4/192+O(s^6)$ and $r(s)=s/4-s^3/96+O(s^5)$, in agreement with GL3's positive series. Set $r(0)=0$ by continuity. [Wilson and Haar conventions, lines 238–271](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L238-L271)

On the smallest two-draw example, draw $V$ from Haar and then $U$ with density $e^{sU\cdot V}/c_0(s)$. Integration in $V$ gives Haar marginal for $U$. The exact checks are $\mathbb E[U\cdot V]=r(s)$ and $\mathbb E[UV^{\mathsf T}]=r(s)I_4/4$. At zero coupling the two draws are independent. These checks fix both the factor $1/4$ in a response and the spin multiplicity.

## Small-torus decision

**PROVED by the hand test below.** The two-draw response passes at $1/2$ and $4/5$. It exceeds $6/5$ at $\beta=1$. This triggers the stop rule on $T_4^4$. The named cubic inequality stays open.

**ARGUED, exact rational evaluation awaiting kernel replay.** The Python run enclosed $K$ in $(0.554036,0.554037)$, $(0.940052,0.940053)$ and $(1.212626,1.212627)$ respectively. The crossing lies in $(0.844641,0.844642)$. The analytic pass and fail decisions below do not require these digits. [Exact arithmetic](../ym4d-seed1b/falsifier.py)

## The derivative of the two ordered draws

**PROVED by hand.** Write $e_j$ for a spatial lattice step. Put the time-like links $U,V,A$ above $0,e_1,-e_1$, respectively, on one time layer. With all spatial links set to identity, the plaquette across two neighboring time links $u,v$ has half-trace $u\cdot v$. Hence the marked read is precisely $U\cdot A$. The four other exterior neighbors of $U$ sit at $\pm e_2,\pm e_3$. The five exterior neighbors of $V$ sit at $2e_1,e_1\pm e_2,e_1\pm e_3$. On side four all nine moving links are distinct from each other and from the three specified links. On side three $2e_1=-e_1$ would move the fixed mark. On side two the bond to the intermediate link occurs twice. This explains the minimum period. All unused links can be set to identity. Each specified boundary is an actual point of the periodic Wilson configuration space.

Let the four and five moving unit quaternions be $a_i$ and $b_j$. With $u_0$ the initial $U$, set

$$
 g=A+\sum_{i=1}^4 a_i,\qquad h=u_0+\sum_{j=1}^5 b_j,\qquad
 \nu_z(dx)=\frac{e^{\beta x\cdot z}\,dx}{\int_{S^3}e^{\beta y\cdot z}\,dy}.
$$

The first draw has law $V\sim\nu_h$. The second has law $U\mid V\sim\nu_{g+V}$. This follows by keeping just the six plaquettes containing the link being redrawn. Other plaquettes cancel from that conditional density. At the base point $g=h=0$, $V$ is Haar, $U$ has Haar marginal, and $\mathbb E[U\mid V]=rV$, where $r=r(\beta)$.

Let $M=\mathbb E[U\cdot A]$ for these ordered draws. Differentiate their two separately normalized integrals. The integrands are smooth on compact groups, so the derivatives pass through both integrals. Differentiating in $g$ gives $\beta A^{\mathsf T}\mathbb E[\operatorname{Cov}(U\mid V)]\dot g$. Differentiating in $h$ gives $\beta\operatorname{Cov}(rA\cdot V,V\cdot\dot h)$. In particular,

$$
 \mathbb E[\operatorname{Cov}(U\mid V)]
 =\mathbb E[UU^{\mathsf T}]
   -\mathbb E[\mathbb E(U\mid V)\mathbb E(U\mid V)^{\mathsf T}]
 =\frac{1-r^2}{4}I_4 .
$$

Thus the signed derivative at the balanced point is

$$
 \dot M=\frac{\beta}{4}
 \left[(1-r^2)A\cdot\sum_{i=1}^4\dot a_i
              +rA\cdot\sum_{j=1}^5\dot b_j\right]. \tag{1}
$$

The negative term is the variance of the intermediate conditional mean. Replacing the ordered draws by a jointly sampled pair during differentiation would lose the second conditional normalizer and change (1).

**PROVED by hand.** The exact supremum fixed in the test is

$$
 \boxed{K(\beta)=\frac{\beta}{4}
       \left[\sqrt{15}\,(1-r(\beta)^2)+5r(\beta)\right].} \tag{2}
$$

Indeed, write $c_i=A\cdot a_i$. The balance gives $\sum c_i=-1$. A tangent vector of speed at most one has $|A\cdot\dot a_i|\le\sqrt{1-c_i^2}$. By Cauchy–Schwarz, $\sum c_i^2\ge1/4$ and $\sum_i\sqrt{1-c_i^2}\le2\sqrt{4-\sum c_i^2}\le\sqrt{15}$. The other five tangent vectors have total projection at most five.

Both bounds are attained together. Take an orthonormal quaternion basis $A,E_1,E_2,E_3$. Use the four pins $-A/4\pm\sqrt{15}\,E_1/4$ and $-A/4\pm\sqrt{15}\,E_2/4$. At each $a_i$ choose the unit tangent in the direction of the projection of $A$. Choose $u_0=E_3$ and the five $b_j$ equal to $-E_3,E_1,-E_1,E_2,-E_2$. Set $\dot b_j=A$. The two base sums vanish. The paths $s(t)=s(0)\cos t+\dot s(0)\sin t$ realize all nine tangents simultaneously on the torus. Substitution in (1) gives (2), including its sign. The same local assignment embeds on every even side $n\ge4$.

## Passes, failure and largest passing coupling

**PROVED by hand.** GL3–GL4 give, for $b>0$,

$$
 r(b)=\frac{b}{4+b I_3(b)/I_2(b)},\qquad
 \frac{b}{4+b^2/6}\le r(b)<\frac b4 .
$$

The elementary brackets $27/7<\sqrt{15}<31/8$ follow by squaring. Inserting these bounds into (2) decides the three tests without a numerical Bessel evaluation.

| $b$ | Exact expression, with $r=r(b)$ | Hand enclosure for $K(b)$ | Decision |
|---|---|---|---|
| $1/2$ | $[\sqrt{15}(1-r^2)+5r]/8$ | $(1/2,9/16)$ | Pass |
| $4/5$ | $[\sqrt{15}(1-r^2)+5r]/5$ | $(9/10,39/40)$ | Pass |
| $1$ | $[\sqrt{15}(1-r^2)+5r]/4$ | $(6/5,5/4)$ | Fail |

For $b=1/2$, $1/10<12/97\le r<1/8$. The bracket in the numerator exceeds $(15/4)(63/64)+1/2>4$ and is below $31/8+5/8$. For $b=4/5$, $15/77\le r<1/5$. The same bracket exceeds $(15/4)(24/25)+75/77>9/2$ and is below $31/8+1$. At $b=1$, $6/25\le r<1/4$. The bracket exceeds $(27/7)(15/16)+6/5>24/5$, since $2025>2016$. Its upper bound is $(31/8)(24/25)+5/4=497/100<5$.

**PROVED by hand.** There is a unique $\beta_*$ satisfying

$$
 \beta_*\left[\sqrt{15}\big(1-r(\beta_*)^2\big)+5r(\beta_*)\right]=4 .
$$

For nonnegative Wilson coupling, the test holds exactly for $0\le\beta<\beta_*$. The strict inequality has a supremum and no largest passing real value. To see uniqueness, $r'(b)$ is the variance of a coordinate under the one-bond tilt, which is positive at finite $b$ because its density is strictly positive on the sphere. Write $H(r)=\sqrt{15}(1-r^2)+5r$. On $[0,1/4]$, $H'(r)=5-2\sqrt{15}\,r>0$. Hence $K$ increases strictly up to $b=1$. For $b\ge1$, $r(1)\le r(b)<1$ since the tilted coordinate is strictly below one almost surely. Concavity gives $H(r(b))\ge\min(H(r(1)),H(1))>4$, so there is no re-entry.

A hand bracket for the supremum is $5/6<\beta_*<7/8$. At $5/6$ one has $1/5<180/889\le r<5/24$, giving $K<(5/24)(93/25+25/24)=14285/14400<1$. At $7/8$ the lower Bessel bound exceeds $1/5$ and $r<1/4$, giving $K>(7/32)(405/112+1)=3619/3584>1$. The largest passing member of the requested three-point test is $4/5$.

**PROVED by hand, control at $1/2$.** The same ordering with $A,u_0$ and all spatial links fixed at the values specified in the test contracts these exterior variations at $1/2$ even when the two base sums are arbitrary. The one-bond covariance has operator norm at most $1/4$. Indeed, at natural field strength $y>0$ its eigenvalues are $r'(y)$ along the field and $r(y)/y$ across the field, by differentiating the radial mean. The Bessel series gives $r(y)/y$ as half the weighted mean of $1/(k+2)$ with weights $(y^2/4)^k/[k!(k+1)!]$. Its derivative with respect to $\log y$ has the sign of $\operatorname{Cov}(k,1/(k+2))\le0$, by pairing two independent indices. Thus $r'(y)\le r(y)/y\le1/4$. The Haar case covers $y=0$.

Now $F(v)=\mathbb E[U\cdot A\mid V=v]$ has chord Lipschitz constant at most $\beta/4$. This follows by differentiating the mean in the Euclidean field $g+v$ along a straight segment. Its range has length at most $\beta/2$ on the unit sphere, so its standard deviation is at most $\beta/4$. The $g$ derivative costs at most $\beta\|\dot g\|/4\le\beta$. The $h$ derivative is $\beta\operatorname{Cov}(F(V),V\cdot\dot h)$, of magnitude at most $5\beta^2/8$ since $\|\dot h\|\le5$. At $1/2$ the sum is $21/32<1$. The balances were used to evaluate the sharper test (2) and attain its failure at one.

## Arithmetic replay and scope

**ARGUED for the decimal enclosures.** The Python calculation first expands fundamental character powers to check the Haar moments. For the enclosures, let $S_j(b)=j!(2/b)^jI_j(b)$. It sums terms $k=0,\dots,9$ of the positive series. With $z=b^2/4$ and first omitted term $t_{10}$, the omitted sum is at most $t_{10}/(1-z/[11(11+j)])$. This bounds $r=(b/4)S_2/S_1$. A separate evaluation starts $I_7/I_6$ in $[0,b/14]$ and applies $x\mapsto b/[2(j+1)+bx]$ at $j=5,4,3,2,1$, reversing endpoints each time. For the lower bound in (2) use the upper ratio in the square and the lower ratio in the linear term. Reverse those choices for the upper bound. The script checks that the continued-fraction enclosure contains the series enclosure, then locates the crossing on the millionth grid. Both evaluations use rational arithmetic throughout. [Script](../ym4d-seed1b/falsifier.py) · [Local run](../ym4d-seed1b/replay.txt)

The Lean file is for replay with Lean 4.36.0, Init only, using `decide +kernel`. Its six statements check the two integer squares bracketing $\sqrt{15}$, three pairs of rational comparisons for the table, and the two endpoint comparisons for $\beta_*$. The trusted base for those statements on successful replay is the Lean kernel and Init. Identification with the Wilson response and monotonicity use the written proof. There was no Lean executable on the local path, so kernel replay and the axiom reports are pending. The exact Python run finished in under one second with BLAS threads set to one. The sandbox denied the requested priority adjustment. [Lean source](../ym4d-seed1b/OrderedResponse.lean)

From the lane folder the replay command is `lean -M 2048 ym4d-seed1b/OrderedResponse.lean` with the specified toolchain active. The memory cap is 2 GB.

**PROVED by hand, scope of failure.** The explicit nine-link variation violates the necessary contraction even after the intermediate conditional variance is subtracted. It fits inside every even period at least four. The uniform pointwise boundary estimate therefore fails before one can compare the two equilibrium plaquette means. Its failure gives no lower bound for $\Phi_q(n;1)$. The yardstick remains the strong endpoint $123/250$ on the wide family (rows 2016/2017), the existential weak endpoint above $2^{2800}$, and no gap lemma inside the band.

RESULT: KILLED by the rule at β = 1 on the four-torus of side four. The ordered two-draw contraction fails. The named cubic inequality remains unproved and unrefuted.
