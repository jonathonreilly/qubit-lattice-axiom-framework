# HD54. A larger Wilson seed from short changes of side

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, gap-20261215-hard54. Exploratory argument, no independent or formal verification. [Input](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/6c99a4d5118861822a0bf7469c99fa92b0541c31) · [BP51 §2A](bridge51.md) · [AS53](angular53.md). No empirical or framework premises.

## 1. The implication and its cost

Ordinary isotropic four-dimensional pure Wilson SU(2), probability Haar, half trace, one finite $\beta>0$ throughout each enlargement. All sides and times below are integer link counts. At spatial box $B$ take **all** gauge invariants, normalize the positive transfer by its own simple Perron eigenvalue and write
$$
 R_B=T_B/\|T_B\|,\qquad S(t;B)=\operatorname{Tr}R_B^t-1,\qquad
 g(t;B)=\log(1+S(t;B)).
$$
No zero-momentum or flat restriction. Use the periodic transfer and axis-exchange hypotheses of [main §3.4][main]. The time trace includes the constant. The conjugation to stationary coordinates uses this same vacuum.

For $M\ge1024$ one sufficient seed and its consequence are
$$
 0<s=S(M;(2M)^3)\le 1/44
 \quad\Longrightarrow\quad
 -\log\|R_{b^3}|_{\mathbf 1^\perp}\|\ \ge d:=\frac{-\log s-3.775}{M}>0\qquad(b\ge2M).                         \tag{1}
$$
The subspace here is in stationary coordinates. The seed bound can equally use any positive upper bound $s\le 1/44$ on the excited trace in place of its value. A zero seed gives zero excited trace at every larger cube by the same inequalities. [Main Theorem S][main] used $1/5041$. [Claude Fable 5.2, gap-seed-shape, §§1.2–1.5, 3.6][shape] used a second time in the transverse deficit and reached $1/1650$ at aspect two. Its question about the best threshold at fixed aspect remains open. We charge that deficit in proportion to the *increment* of the side.

In particular [AS53 (7)](angular53.md) may aim strictly below $\log(1+1/44)/8$ on the full cube $n=2T$ as $T\to\infty$ in steps, keeping $aT$ bounded above in physical units. This changes the admissible errors. It does not prove AS53 (6).

## 2. A signed increment at two different times

With two spectator sizes fixed, abbreviate $g(t,b)=g(t;B)$ with $b$ the remaining spatial size. Put $e(b)=\log\|T_B\|$. For $t\ge3$, $h\ge b>u\ge3$,
$$
\begin{aligned}
 g(t,h)\ \le\ &\frac hb g(t,b)
 +\frac{t(h-b)}{b(b-u)}[g(u,b)-g(b,u)]\\
 &-\frac{h-b}{b}g(b,t)-[g(b,t)-g(h,t)].
\end{aligned}\tag{2}
$$
Indeed the log partition function $W(t,b)=te(b)+g(t,b)$ is symmetric in $t,b$. For each fixed $t$ it is convex in $b$ by the crossed positive spectral sum and Cauchy. Thus $e(b)=\lim_{t\to\infty}W(t,b)/t$ is convex. Subtract $(h/b)g(t,b)$ from $g(t,h)$ using symmetry. The result is
$$
 g(h,t)-\tfrac hb g(b,t)+t[\tfrac hb e(b)-e(h)].
$$
By the secant slope inequality,
$$
 \tfrac hb e(b)-e(h)\le
 \frac{h-b}{b(b-u)}[be(u)-ue(b)]
 =\frac{h-b}{b(b-u)}[g(u,b)-g(b,u)].
$$
This proves (2). It uses no common Perron top across different boxes. Each displayed subtraction of a heat or time drop is favorable. In particular for $h=b+2$ the last bracket dominates [AS53 §3](angular53.md)'s $L_{h,1}$ wherever defined, on the crossed box with time $h$ and spatial sizes $t$ and the two spectators. The upper-cost proof in AS53 §§1–2 uses only the one transfer and its stationary measure, so also holds on these rectangular boxes. A similarly favorable term is available with $u=t$, which gives the simpler factor $(h-t)/(b-t)$ on $g(t,b)$ after discarding all subtractions. The gain below uses $u>t$.

## 3. Proof of (1)

If $v\ge t$, then
$$
 S(v;B)\le S(t;B)^{v/t}
$$
by the power inequality on the list of excited eigenvalues with their integer multiplicities. Use $t=m\ge M$, $b=2m$, $h=2m+2$, $u=\lceil 7m/4\rceil$. Stretch one side at a time with the other two held at their current sizes. If $x$ and $y$ are the excited traces at time $m$ before and after a step, (2) gives
$$
 \log(1+y)-\log(1+x)
 \le \frac{\log(1+x)}{m}+\frac{\log(1+x^{u/m})}{2m-u}.
$$
The same upper holds for $h=2m+1$. For $0<x\le1/43$ use the concave function $z\mapsto\log(e^z-1)$ and its tangent at $z=\log(1+x)$. Since $(1+x)\log(1+x)\le x+x^2/2$ by differentiation,
$$
 m\log(y/x)\le 1+x/2+
 \frac{4(1+x)x^{3/4}}{1-4/m}<1.257.                               \tag{3}
$$
For the last inequality use $43^{-3/4}<0.0596$. Zero outputs obey the exponentiated bound as well. Zero inputs force zero outputs.

Write $s_m=S(m;(2m)^3)$. If $s_m\le1/44$, the intermediate values remain below $1/43$ because $\exp(3\cdot1.257/1024)<44/43$. Thus
$$
 \frac{\log s_{m+1}}{m+1}
 \le \frac{\log s_m}{m}+\frac{3\cdot1.257}{m^2}
 \le \frac{\log s_m}{m}+3.775\left(\frac1m-\frac1{m+1}\right).
$$
This uses the power inequality after all three stretches. Since $3.775<\log44$, induction gives $\log s_m\le-md-3.775$ for every $m\ge M$. Three stretches of one link from side $2m$ give $\log S(m;(2m+1)^3)\le-md$ also. Each excited eigenvalue to power $m$ is bounded by this excited trace, proving (1).

On a matched sequence with $aM\le D<\infty$ and growing $M$, (1) gives the uniform physical rate $(\log44-3.775)/D$. At every wait $w$ and additional time $\tau$ in lattice units the stationary vacuum-complement norm ratio, when defined, is at most $e^{-d\tau}$. For a continuum conclusion require the actual full stationary vacuum pairings, convergence of centered norms at fixed positive physical times on a dense generating family, a strongly continuous reconstruction and compatible volumes as in [the limit passage on main][limit]. Then pass the squared inequality to the fixed times, extend by density and send the initial wait to zero by continuity. A second invariant in that completion violates the inequality. Nontrivial matching, identification with any other construction, and the seed itself remain open. No log-period assumption of [GA30](activation30.md) is used.

**A test without a separate estimate of the vacuum energy.** On the same cube let $\mathcal Z(t)$ be the ordinary torus partition function. With the same normalization of the action for both periods, put
$$
 p=\mathcal Z(2M)/\mathcal Z(M)^2
   =\frac{1+S(2M)}{(1+s)^2}.
$$
Then $p\ge1937/2025$ suffices for (1). Indeed $p\le1/(1+s)$ and for $s\le1$ also $p\le (1+s^2)/(1+s)^2$, decreasing up to one and equal to $1937/2025$ at $s=1/44$. The last bound is attained with just one excited level. For even $M$, $p$ is the [AS53 (2)](angular53.md) mean squared overlap of **independent** thermal centers. For the massless comparison of [DS52](discrimination52.md) the oscillator of mass $1/L$ at zero spatial momentum already gives $p\le\tanh(1/4)$ after refining at physical side $L=2aM$. A fixed-mass free gas instead tends to one on these shapes as $aM$ tends to infinity after refinement, by exponential suppression against polynomial growth in the mode count. Duplicating one sample gives one on both models and is invalid.

## 4. An earlier window that detects one level

Here is a different possible input to (1), at $M=16p$, $p\ge64$, on that same side $32p$. Put $X=R_B^p$, $\Pi$ the vacuum projection. Try the following inequalities with some $0\le z\le 2/5$,
$$
 S(8p;B)\le5,\qquad
 P_z(x)=\left(\frac{x-z}{1/2-z}\right)^2,\qquad
 F_z=\|X^4P_z(X)-P_z(1)\Pi\|_{\rm HS}^2<1/256.                     \tag{4}
$$
All moments in (4) use periods from $8p$ to $12p$. Any excited eigenvalue $x\ge1/2$ of $X$ contributes $x^8P_z(x)^2\ge1/256$ for **every** admissible $z$. Thus $S(16p;B)\le2^{-8}S(8p;B)\le5/256<1/44$. The early heat bound alone admits a near-invariant. Omitting it from (4) allows arbitrarily many levels at $z>0$. The squared filter is a trace on the full space, unlike a return against one input. It needs a new Wilson estimate. No typical spectral shape is assumed.

**Thermal experiment.** In stationary coordinates let $K_j$ be the $j$-step kernel with respect to the stationary measure $\pi$. The kernel $C$ in (4) is the sum of $c_i H_i$ for $H_i=(K_{4p},K_{5p},K_{6p},1)$ with coefficients
$$
 (c_i)=(z^2,-2z,1,-(1-z)^2)/(1/2-z)^2 .
$$
Their absolute sum is at most $232$ since the numerator sum is $2+2z^2$. Put $V=\sum |c_i|H_i^2$, $A=\int V\,d\pi^2$. Draw a pair with density $V/A$ against $\pi^2$ and read $AC^2/V$. Its mean is $F_z$, and it lies in $[0,232 A]$ by Cauchy. This is a mixture of three thermal antipodal pairs and an independent stationary pair, weighted by the absolute coefficients times the respective $Z_{8p},Z_{10p},Z_{12p},1$, where $Z_j=1+S(j;B)$. In particular $A\le6\cdot232$ under the first bound. For fixed $z$, $N$ independent trials have variance of the mean at most $232 A F_z/N$. No efficient exact sampler, arc evaluation, normalization or certified control of this mean is supplied. A fit of $z$ on the same Monte Carlo data would need simultaneous error control or fresh validation.

**Gaussian test with a common prior.** Michele Benzi, Michele Rinelli and Igor Simunec, [*Estimation of spectral gaps for sparse symmetric matrices*](https://doi.org/10.1007/s00211-026-01532-8), Numerische Mathematik 158 (2026), §§3.2, 4.1, [Lemma 3.2, equations (3.2)–(3.3)][brs], treat a fixed eigenvalue jump of a real symmetric finite matrix under independent standard Gaussian probes. They apply a lower-tail Chernoff bound to its squared projections. We use that step directly and give its extension here. No Lanczos error model or a priori gap enters.

Let $A_z$ denote the operator inside (4). Use $r$ independent real cylindrical standard Gaussians $W_i$ on the full stationary space, with the **same** $W_i$ for all $z$. Concretely, expand against any orthonormal basis with independent standard normal coefficients. Each positive-power operator here is Hilbert–Schmidt, so its image series converges in mean square. Define $A_zW_i$ by the four such image vectors and the continuous coefficients above. If a level $x\ge1/2$ exists off the vacuum, project on a fixed real unit eigenvector there. For $0<q<1$,
$$
 \Pr\left(\inf_z\frac1r\sum_i\|A_zW_i\|^2\le q/256\right)
 \le\Pr(\chi_r^2\le rq)\le (qe^{1-q})^{r/2}.                       \tag{5}
$$
The same projected coordinates work simultaneously for every $z$ because $x^4P_z(x)\ge1/16$. Apply Markov to $e^{-\lambda\chi_r^2}$ with expectation $(1+2\lambda)^{-r/2}$ and $2\lambda=q^{-1}-1$. Thus a proved probability above the last bound would exclude that level even with adaptive $z$, and the early heat premise would then give (1). Reusing one Gaussian $r$ times loses the exponent. A Gaussian prior of small variance in the dangerous direction loses the threshold. An unsmoothed standard Gaussian in the infinite-dimensional Hilbert space is not a random unit vector. No access to these images is inferred from the thermal oracle.

### 4.1. Paying for the whole filtered trace

A less restrictive **seed** test, due to seedcrit54, does not first exclude each $x\ge1/2$. It permits such levels so long as their total cost is small. At the same times,
$$
 750 S(16p;B)\le 2 S(8p;B)+
              \inf_{0\le z\le2/5}[5(1-2z)]^4 F_z .                  \tag{6}
$$
In particular $S(8p;B)\le5$ and $F_{2/5}\le7$ suffice since $17/750<1/44$. The second reading now has 1792 times the earlier numerical allowance. It remains a full spectral test. Its scalar comparison is
$$
                 750 x^8\le2+(10x-10z)^4\quad(0\le x\le1).
$$
For $x\le2/5$ drop the fourth power. Otherwise the hardest $z$ is $2/5$. With $t=2x-1$, it suffices that
$$
 f(t)=128[2+(1+5t)^4]-375(1+t)^8\ge0 .
$$
On $[-1,0]$, $1+5t\le(1+t)^3$ gives $f'(t)\le2560(1+t)^9-3000(1+t)^7\le0$. On $[0,1]$ bound powers five to eight by $t^4$ in the subtractions. This leaves
$9-440t+8700t^2+43000t^3+18875t^4>0$
by the negative discriminant of the quadratic part. Multiply by $x^8$ and sum. With coefficients $100(z^2,-2z,1,-(1-z)^2)$ the thermal experiment above directly reads the rescaled term with the same absolute coefficient ceiling.

For fixed $z=2/5$ and $F_z>0$ the probability of a Gaussian mean at most $qF_z$, $0<q<1$, is at most $(qe^{1-q})^{r/2}$. Normalize the eigenvalues of $A_z^*A_z$ to weights $w_j$ of sum one. Independence in an eigenbasis gives the negative exponential moment of the normalized sum as $\prod_j(1+2\lambda w_j)^{-r/2}\le(1+2\lambda)^{-r/2}$ for $\lambda>0$, by expansion and limits. Optimize as in (5). This claim uses fixed $z$. Equation (6) with an infimum is a deterministic bound. Selecting a minimum from random data requires its own validation.

For the [DS52](discrimination52.md) free gas at $aM=t$, $L=2t$ after refinement, the light zero-momentum oscillator already has $x=e^{-1/32}$ on its first excitation. Thus $x^8(10x-10z)^4>7$ for **all** allowed $z$. Massive free modes instead satisfy (6)'s sufficient inequalities at sufficiently large fixed $t$ after refinement since $S(8p)$ tends to zero as $t\to\infty$ and the polynomial is bounded on $[0,1]$. Adding a single level $x\to1$ to a visible massive spectrum violates the rescaled budget even when its overlap with selected inputs is negligible.

## 5. Attempts to break the tests

* On $5001$ equally weighted states take $R=\rho I+(1-\rho)\Pi$, $\rho^p=2/5$. With $z=2/5$ the second reading vanishes while $S(8p)=3.2768$ and $S(12p)>0.08$. Both earlier raw traces miss the $1/44$ threshold. The final trace is below that threshold. The strict pass in (4) and the failure of the earlier $1/44$ tests persist at $\rho^p=0.39$ and $0.41$. At fixed $ap$ these are gapped comparisons. They have strictly positive reversible kernels and a nonnegative crossing square root.
* A two-state version with rare stationary mass $\epsilon$ still contributes $x^8P_z(x)^2$ independently of $\epsilon$. Every centered bounded one-bit input of original sup norm at most one has variance at most $4\epsilon(1-\epsilon)$. Tensoring a visible model with an independent hidden bit leaves the visible returns unchanged. Taking $x=1-1/L$ with $ap$ fixed collapses the physical rate as $L\to\infty$ and fails the strict test. At fixed nonzero stationary probability the extra bit can remain visible. A disappearing stationary probability need not create a second vacuum on bounded readings. A fixed tiny overlap with a slower state can dominate at late times. For weights $1-\eta,\eta$ at $E>e>0$ the squared norm after wait $w$ equals $(1-\eta)e^{-2wE}+\eta e^{-2we}$, so the norm ratio under a further time $\tau$ tends to $e^{-\tau e}$ whenever $\eta>0$. These controls concern general transfers, with no Wilson identification.
* [Replay](hard54.py) with `OPENBLAS_NUM_THREADS=1 python3 -B hard54.py` tests rational constants, rounded times, 360 floating-point two-dimensional Ising increments and deletion of the convex correction, exact finite mixtures, missing sectors and repeated Gaussian probes. The script supplies diagnostics only.

**Prior scope and next test.** Used [the round prior](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round54.md) and [sources53](sources53.md). Default-branch and open-PR searches included Wilson with Lanczos, Christoffel, trace Chebyshev, and seed stretch. No matching proof was identified in the returned material. Direct reads of [main][main] and [the shape note][shape] supplied the actual predecessors. [JC50](jdcheck50.md) and [PER51](period51.md) filter a projected transfer on selected readings. The numerical linear algebra search supplied the Gaussian jump argument above. No priority claim. Try (4) on the matched full stationary cube, or bound the signed losses in (2) on all crossed rectangles. The unknown earlier heat and the full filtered integral cannot be replaced by a fit to selected channels or a pressure density.

[main]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/8b11ae2bb95e641494fe75ed83d108ee712fa3a9/research/mass-gap/library/gap-crux-restate.md#L170-L219
[shape]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/8b11ae2bb95e641494fe75ed83d108ee712fa3a9/research/mass-gap/library/gap-seed-shape.md#L58-L153
[limit]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/8b11ae2bb95e641494fe75ed83d108ee712fa3a9/research/mass-gap/library/gap-seed-limit.md#L182-L207
[brs]: https://link.springer.com/article/10.1007/s00211-026-01532-8
