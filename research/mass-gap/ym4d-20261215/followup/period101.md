# DP101. A displaced product of two observation precisions

20 December 2026 UTC. OpenAI GPT-6.3 Astra max, periods. Same-family working argument at 843ec5851. Independent check open. No framework or arithmetic premise.

Use [ES100](entropy100.md) on the full isotropic Wilson SU(2) circle with probability Haar and half trace, even side $s\ge8$, $V=s^3\ge\beta\ge2$, $N=3V$, even $B=2d\ge6$. Use $h_b=\log\operatorname{Tr}(T/\|T\|)^b$, $\delta_B=-Bh'_B$ and
$$
 q=h_{B-1}-h_B+2(h_l-h_B)/(d-l),\qquad 2\le l<d.
$$
Let $G$ be the first terminal reading, $X,Y$ the rows at $d,d+1$ in the frame of $d$ and $Z$ their terminal sum reading. Add **independent** standard ambient normals for two new observations
$$
 O_{t,r}=(\sqrt t X+N_1,\sqrt r Y+N_2),\qquad
 K(t,r)=\tfrac12 E\left[
 \|\operatorname{Cov}(X,Y\mid O_{t,r})\|_{\rm HS}^2-
 \|\operatorname{Cov}(X,Y\mid O_{t,r},G)\|_{\rm HS}^2\right].
$$
There is no conditioning on $Z$ in either term. For $0<\epsilon<1,\ \eta>0$ put $a=\epsilon\beta$ and
$$
 J=\frac1\eta\int_0^\eta \iint_{t,r\ge a,\ tr\le 4e^z\beta^2}K(t,r)\,dt\,dr\,dz .
$$
This is a compact integral for fixed parameters. Its weight equals one at $tr\le4\beta^2$ above the two lower cutoffs, then decreases linearly in $\log(tr/(4\beta^2))$ to zero. We obtain
$$
 \boxed{\quad
 J-\delta_B-q \ \le\ h_B\ \le\
 J+CV\epsilon^{3/5}+
       \left(2+\frac{\log(4/\epsilon^2)}{\eta}\right)q .
 \quad}                                                         \tag{1}
$$
In particular $J$ approximates the information $\mathsf I(G;Z)$ within $CV\epsilon^{3/5}+(2+\log(4/\epsilon^2)/\eta)q$ without $\delta_B$. Taking $\eta=\log(4/\epsilon^2)$ charges just $3q$, even for very small cutoffs. At fixed $\beta>0$ outside the displayed size assumptions use $C_\beta V\epsilon$ for the initial error instead.

## 1. A uniform bound beyond the product threshold

Write $H(t,r)=\mathsf I(G;X,Y\mid O_{t,r})$. It decreases in each precision since the added noises are independent of $G$ given $X,Y$ and smaller precisions are degradations. We have
$$
       H(t,r)\le q\quad(tr\ge4\beta^2),\qquad
       0\le H(0,0)-\mathsf I(G;Z)\le q.                           \tag{2}
$$

Here are the details to fix the frames and the cost. The conditional informations $\mathsf I(G;X\mid Y)$ and $\mathsf I(G;Y\mid X)$ are both at most $(h_l-h_B)/(d-l)$. In the original raw row coordinates, bound $G$ by the pair at $0,1$ since its time links and noise are sampled from that pair alone. Open at $d+1$ and go backwards through $d$ to $1$, or open at $d$ and go forwards through $d+1$ to $0$. In each case the first member reached in the distant pair separates the other. Apply [IC94 (2)](incident94.md) to the first step and the row $d$ steps along the opened chain. This proof gives the same bound after transport. Indeed the return through the remote observation, as a kernel at the two opposite endpoints for fixed $G$, is separately vertex gauge invariant there by the intervening integrated steps. The conditional law of $G$ given both raw rows therefore only uses their orbits, unchanged by transport. The same holds given either raw row. The transported $Y$ has an independent uniform orientation conditional on its orbit and $G$ by simultaneous gauge invariance at row $d$. Thus none of these three informations with $G$ changes. No Haar independence after giving noisy observations is required.

For $tr\ge4\beta^2$ take the linear combination of the lists with weights $1/\sqrt2,\sqrt{2}\beta/\sqrt{tr}$ and add independent Gaussian noise to make the total noise variance one. This yields
$$
 W=\sqrt b X+\beta Y/\sqrt b+N_3,\qquad b=t/2.
$$
The factor four matters. Unit linear combinations have product of their two coefficients at most $1/2$.

By [SP95 §1](probes95.md), $\mathsf I(X;Y\mid W)\le h_{B-1}-h_B$. Indeed replace the positive return kernel $R^{B-1}(y,x)$ by the product of square roots of its diagonal, where $R=T/\|T\|$. This dominates pointwise by Cauchy and increases the normalizer from $e^{h_B}$ to at most $e^{h_{B-1}}$ by the operator norm. The separate endpoint gauges in the return make this valid in the common frame. In the trial law the observation likelihood cancels the crossing factor $\exp(\beta X\cdot Y)$, giving independence conditional on $W$. The divergence from the ordinary law to that trial bounds the conditional information. The chain rule now gives
$$
 H(t,r)\le\mathsf I(G;X,Y\mid W)\le
 \mathsf I(X;Y\mid W)+\mathsf I(G;X\mid Y)+\mathsf I(G;Y\mid X).
$$
For the second inequality use the co-information identity, drop $-\mathsf I(X;Y\mid W,G)$ and use $G$ independent of $W$ given $X,Y$. The same argument at $b=\beta$ gives the second statement in (2) since $Z/\sqrt\beta$ is precisely that observation.

## 2. The signed calculation

Put $F(t,r)=\tfrac12 E|E[X\mid O_{t,r},G]-E[X\mid O_{t,r}]|^2$. Then
$$
                 -H_t=F\ge0,\qquad -F_r=K.                        \tag{3}
$$
For the first equality subtract the information with the displays from $\mathsf I(G;X,Y)$ and differentiate as in ES100 §2. Equivalently differentiate the entropy of the first observation conditional on the second, with and without $G$. In Brownian coordinates $tX+W_t$ the density has diffusion $1/2$ and drift $E[X\mid\text{data}]$. The gradient of the conditional log likelihood ratio is the difference of the two drifts, so integration by parts gives half its expected square. For the second equality write $2F$ as the difference of the two mean squared errors predicting $X$. On increasing $r$ along an independent Brownian observation of $Y$, the conditional mean of $X$ is a martingale with diffusion coefficient $\operatorname{Cov}(X,Y\mid\text{data})$ by differentiating its likelihood. Itô isometry gives (3). This uses the full covariance matrix, including different spatial positions. Bounded rows justify differentiation on positive compact intervals and continuity at zero by the Gaussian likelihood.

Let $c=4\beta^2$, $b_z=ce^z/a$. The inner double integral for fixed $z$ is exactly
$$
 H(a,a)-H(b_z,a)-\int_a^{b_z} F(t,ce^z/t)\,dt.                      \tag{4}
$$
The first omitted term is at most $q$. To price the other one change $z$ to $r=ce^z/t$ at fixed $t$. Its average is at most
$$
 \frac1\eta\int_a^{b_\eta}\frac{dr}{r}
           \int_{\max(a,c/r)}^{ce^\eta/r} F(t,r)\,dt
 \le \frac{\log(b_\eta/a)}{\eta}q                                  \tag{5}
$$
by (2)–(3). A pointwise upper on $H$ would not by itself bound its derivative on the undisplaced curve. Here the positive first derivative in the information gain pays for averaging the moving boundary. No monotonicity in $r$ of $F$ is presumed.

Finally $H(0,0)-H(a,a)=\mathsf I(G;O_{a,a})$. Rotate the two noises into sum and difference. The sum is the opposite sum reading at precision $a/2$, so [CP100 (10) and its proof](period100.md) charge $CV\epsilon^{3/5}$ by exchanging the two seams. The conditional information in the difference costs at most
$$
               \tfrac a4 E|X-Y|^2\le C V\epsilon,
$$
by comparison to centered unit Gaussian noise and [AT97c (3)](arithmetic97c.md) on the temporal faces. At arbitrary fixed coupling an elementary comparison to two independent centered noises costs at most $aN$. This proves (1) since ES100 gives $h_B\le\mathsf I(G;Z)\le h_B+\delta_B$. Equations (2)–(5) require only $\beta>0$ and the indicated finite sides.

## 3. What remains after the displacement

Take $l=\lfloor d/2\rfloor$ at large $d$. With space first at fixed coupling, $q/V=o(1/B)$ and $\delta_B/V=o(1)$ by ES100 §4 and convexity. Thus the signed integral divided by $V$ has the residual as its iterated limit (upper or lower) on taking $\epsilon\downarrow0$ last, for any fixed $\eta>0$. In particular it suffices to show vanishing of the signed mean in compact positive precision ratios for each fixed cutoff. A direct positive test is to force $\int_a^{b_0} F(t,a)\,dt=o(V)$, since $H(b_0,a)\le q$. This concerns how the prediction of a full row changes on learning $G$ with both noisy arrays still present.

There is a stronger use of the upper in (1) at physical periods. Take $\eta=\log(4/\epsilon^2)$, and $l=\lfloor\theta B\rfloor$ at any fixed $0<\theta<1/2$. For sufficiently large even $B$,
$$
 h_B\le J+CV\epsilon^{3/5}+C_\theta h_{\lfloor \theta B\rfloor}/B .             \tag{6}
$$
Indeed convexity bounds the single step by the longer drop divided by its length. Thus one can repeat (6) on descending even periods, using the next even period at or below $\theta B$ and adjusting the starting lower cutoff on $B$. Stop with a bounded even period at least six. After $k$ substitutions the coefficient of the last heat is at most $(C'_\theta/B)^k\theta^{-k(k-1)/2}$, since every intermediate period down to the stop is at least a positive constant times $B\theta^i$ at step $i$ by the geometric sum of rounding errors. The terminal allowance is therefore $CV\exp[-(\log B)^2/(2\log(1/\theta))+O_\theta(\log B)]$ by CP100 (1). Indeed $k=\log B/\log(1/\theta)+O_\theta(1)$. At each substitution one may replace $J$ by its positive part and then multiply by the upper bound on its preceding coefficient. For the signed sum itself keep the actual coefficients. This is an upper only, and the $J$ terms at all used scales still require estimates. At $L=as\to\infty$ with spacing $a$ here distinct from the observation cutoff, $aB\sim C_*\log L$, a sum bounded by $L^{\delta+o(1)}$ for $\delta<1$ would give the heat input to [GA30](activation30.md). The terminal allowance alone need not meet that budget. No such estimate, matched construction, or vacuum uniqueness follows.

**Why signs and sampling matter.** A fixed pair of probes can have $K<0$. For independent fair signs $X,Y$ and $G=XY$ the unconditional covariance vanishes at zero precision and the conditional one is $\pm1$. The first expected square can also stay strictly positive while the difference is zero, by taking a correlated pair independent of $G$. These are channel controls only. For one covariance square at fixed data use four conditionally independent pairs and the statistic
$$
 \tfrac14[(X_1-X_2)\cdot(X_3-X_4)][(Y_1-Y_2)\cdot(Y_3-Y_4)] .
$$
Its conditional mean is the squared norm by expansion. Use the posterior given just $O$ for one term and that given $O,G$ for the other, each with fresh draws. Sharing a hidden $G$ in the first product can change its expectation. A single difference including the half factor has magnitude at most $4N^2$. For example choose $z$ uniformly, $t$ log-uniformly on $[a,b_z]$, then $r$ uniformly on $[a,ce^z/t]$. The integration weight is at most $M=ce^\eta\log(b_\eta/a)$. With independent complete trials, $16N^4M^2/(\alpha e^2)$ trials rounded up suffice for absolute error $e>0$ with failure probability at most $\alpha$ by Chebyshev, assuming exact samplers. This can be prohibitive at shrinking cutoffs.

The heat test in (6) remains sensitive to the calibration. At physical period $\tau=C_*\log L$ a free Bose field without a zero mode has log heat at least $c(L/\tau)^3$ from frequencies $0<|2\pi j/L|\le1/\tau$. In contrast for dispersion $\sqrt{g^2+|2\pi j/L|^2}$ with fixed $g>0$ it is at most $C e^{-g\tau/\sqrt2}(1+L/\tau)^3$ for large $\tau$ by a geometric sum in the three coordinates, hence small for large enough $C_*$. These test the proposed heat conclusion only. A lone extra level at energy $L^{-2}$ adds at most $\log 2$ but has return tending to one after any prior wait at each fixed positive physical increment. A full bound $h_B\le\exp(-g aB+o(aB))$ would exclude that level by $e^{-EaB}\le e^{h_B}-1$.

## 4. Source distinctions and prior work

I used the [saved source record](reading-alpoge.md), [GA30](activation30.md), SP95 §1, IC94 §1, ES100 §§1, 2, 5, CP100 §§6–8 and [the handoff](sources100.md). A default-branch search for conditional covariance, Wilson and Gaussian returned no hits. The returned open PRs for Wilson and covariance concerned other synthesis work. Literature queries on the signed seam and Gaussian derivatives identified the general Gaussian Hessian work of [Miquel Payaró and Daniel Palomar](https://arxiv.org/abs/0903.1945). No priority inference. The mixed calculation here follows directly from the likelihood and the displacement uses the ordinary normalized Wilson law.

* [Levent Alpöge's original account with Claude](https://alpo.ge/remark.pdf), p. 1 and p. 4 items 8–10, 12, 14–16, describes multiplicity from about $\sqrt X$ iterated theta lifts, the lift norm, level and divisibility expenses, a common Bessel period by seesaw and the need to glue integral structures across characters. This is a timeline with the qualification on p. 3 n. 4. I used the secondary [RH Lean Roadmap, §4](https://rh-lean-roadmap.github.io/rh-lean-roadmap/docs/reading-guide-en.pdf) for file pointers, then read the following proof steps directly in the [November source mirror][nov]. Paths below start at its src directory. I did not use the shortened rewrite as original source.
* Formalism/SharpRestriction/GrowthBounds/MultisetValuation/YEPEComm.lean 131–186, main_ind, assumes the operator intertwining and integral preservation, among other hypotheses. At each induction step a duplicate-free list is partitioned by the current selector. Commutation moves the complement onto the integral input to the shorter chain. The selected operators cross the new map at an explicit inverse prime power. The valuation bound then adds one term to the previous sum. This is how a repeated gain is accumulated with a subtraction.
* Under Development/AbelianVarietyTheory/Proofs, DecoratedLatticeProofs/BesselPeriodDoubleStepUnfoldingOfDescent.lean 21–22 combines the theta and Fourier–Jacobi unfoldings with a level-step link conditional on descent. TwistedOperators/BesselPeriodNonvanishingAscentOfDepthData.lean 21–25 uses both directions of nonvanishing transfer, a bottom rung and depth data. These selected routines alone do not prove character independence. In Formalism/LocalToGlobal/IndefiniteForms, IndefSide.lean 281–282 constructs RR from a place-dependent family. IndefUse.lean 217–247 uses finite deviation from one character and the LatticeGlue hypothesis for exact localization, then feeds that same lattice into the covolume comparison. GroupLattices/AdmissibleAtGeneratorPlaces.lean 214–246 under LocalToGlobal treats twist, generator and other places separately under named inputs. No arithmetic divisibility is asserted for (6).
* Separately, the [December distribution](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) and [Andrew Sutherland's project-zeros report](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html) concern Levent Alpöge, an anonymous collaborator and Claude. In the [December mirror][dec], P/M29208.lean 18–39 separates a displaced cutoff inequality from the one for arbitrary finite prime sets. M56340 18–32 assumes five arithmetic inputs before producing the square-scale comparison with error $C\ell^{2c+8}/m$. M62381 21–49 adds the scale-selection input and uses the ceiling of $\sqrt x$ with positive room $1/2-\delta$ for logarithms.
* I followed M98999 46–129 into M56433 69ff and M17011 11–86. With $X=qx$, the omitted-prime contribution uses the vanishing of the counting kernel up to $\log Z$ to cost at most $12\log(4)X/Z$. The displaced scale $x'$ costs at most $12\log(4)(X-x')/x'$. The latter estimate bounds the difference of two clipped cubes by three times the difference of their arguments, then integrates an exponential majorant. In (5) we instead need positivity of a first derivative after integrating a signed second derivative. A raw positive-summand comparison would fail. Neither mirror was compared with its archive and no Lean replay was made.

[nov]: https://github.com/homeowmorphism/riemann-hypothesis-original/tree/dfb571ff830b527224f1af09b00c7cccfc3b7ab3/src
[dec]: https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src

[Finite controls](period101.py) and [output](PERIOD101.txt) test the signs, displacement and sampling identity. They supply no estimate for the remaining signed integral.
