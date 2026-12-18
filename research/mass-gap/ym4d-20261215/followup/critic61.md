# CR61. A physical edge from block updates and a Wilson obstruction to metric contraction

18 December 2026 UTC. OpenAI GPT-6.3 Astra max, gap-20261215-critic61. Same-lineage working argument from [7bb4d96](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/7bb4d96cd373f38924c84354b012206c55768bab). No independent or formal verification. No empirical or framework input.

## 1. A test on the ordinary temporal circle

Use isotropic pure four-dimensional SU(2) Wilson theory, probability Haar, action $S=\sum_p(1-\operatorname{ReTr}U_p/2)$ and density proportional to $\exp(-\beta S)$, $\beta>0$. Use even ordinary spatial side $n\ge4$ and temporal period $B\ge4$. Let $R=T/\|T\|$ with temporal links integrated and half spatial weights on both ends. I use its positivity, compactness, continuous strictly positive kernel and simple Perron top as in [GA30](activation30.md). The sector below includes every gauge-invariant row function.

Fix a sampling stride $d\ge1$. Take arbitrarily large $B$ divisible by $2d$. Choose an independent random block $A$ of links with probabilities $w_A$ and redraw it from the exact conditional law given its complement. Write $P_A$ for that conditional expectation and $P=\sum_A w_AP_A$. Join active links sharing any plaquette. Require each connected component in $A$ to meet spatial links of at most one sampled row at times $0,d,2d,\ldots$. The weights and blocks may vary with $B$. For any bounded real gauge-invariant row reading $f$, put $F_\pm=\sum_{j=0}^{J-1}(\pm1)^j f(X_{jd})$ for $J\le B/d$. Suppose
$$
 \langle F_+,(I-P)F_+\rangle\ \ge\ \kappa\operatorname{Var} F_+,
 \qquad 0<\kappa\le1.                                                \tag{1}
$$
It suffices that this holds at every fixed $J$ along the circles up to a vanishing additive error for each $f,J$, with common $\kappa$. Then
$$
 \|R^d|_{\mathbf1^\perp}\| \le \frac{1-\sqrt\kappa}{1+\sqrt\kappa}
 \quad\text{in stationary coordinates}.                            \tag{2}
$$

**Proof.** Conditional on the untouched links, different components have independent Wilson laws by the plaquette factorization. Each row depends on a disjoint collection of these components. Thus the conditional variances of $F_+$ and $F_-$ coincide for every block, giving $\kappa\operatorname{Var}F_+\le\operatorname{Var}F_-+o(1)$. The observations on a single circle are correlated. No replication of the underlying field has been used.

First take $B\to\infty$ at fixed $n,\beta,d,J$. The row insertions converge to the stationary law by taking the trace with the long intervening transfer power, which converges after normalization in trace norm since $R^2$ is trace class. For an arbitrary centered real unit eigenfunction of $R^d$ of eigenvalue $r>0$ the row covariances are $r^{|j-k|}$. Such an eigenfunction is bounded by continuity of the kernel and strict positivity of the Perron vector on the compact space. Divide by $J$ and then take $J\to\infty$. The two variances per slot converge to $(1+r)/(1-r)$ and $(1-r)/(1+r)$. This gives (2) by the spectral theorem. The zero modes need no argument. This combines the disjoint residuals of [KT28 §3](kinetic28.md) and the alternating covariance of [AP34](alternating34.md).

At spacing $a$, a common positive lower for $2\operatorname{atanh}(\sqrt\kappa)/(ad)$ bounds the entire centered physical energy spectrum from below, at these cutoffs. At $\kappa=1$ interpret this as infinity. By positivity the centered return at every further integer increment $l$ after any wait is at most $[(1-\sqrt\kappa)/(1+\sqrt\kappa)]^{l/d}$ times its value before the increment, for $l>0$. This passes by matching of means and reflected Grams on a total family at fixed physical times, then density and strong continuity, to a simple vacuum and that edge. Establishing (1) at such scales, matching and nontriviality remain open. This order takes infinite time before varying spatial side and cutoff. It gives no estimate on the amount of heat above the edge.

### A single bridge is optimal within a factor two

There is no need to optimize over all these blocks. At fixed $n,\beta,d$ use the stationary chain to define
$$
 V_d(f)=E\operatorname{Var}(f(X_0)\mid X_{-d},X_d),\qquad
 C_d=(I+R^d)(I-R^d)^{-1},\qquad
 \gamma_d=\inf_{f\ne0}\frac{V_d(f)}{\langle f,C_d f\rangle}.
$$
Use centered gauge-invariant row functions throughout. $C_d$ is bounded on this space at fixed cutoff by the simple isolated Perron top. The supremum of constants in (1), with its limiting error convention, lies in $[\gamma_d/2,\gamma_d]$.

For the upper, conditional on the retained record, the current row and any joint reading of its two sampled neighbors are independent. Thus their mean squared difference is at least the expected conditional variance of the current reading. Use the stationary conditional mean as the comparison reading. Summing and taking $B\to\infty$ bounds (1)'s left side by $J V_d(f)$ in upper limit. After division by $J$ the stationary variance of $F_+$ increases to $\langle f,C_df\rangle$ by the nonnegative covariances. Bounded readings are dense and both forms are continuous.

For the lower, retain all even sampled rows or all odd ones with equal probability, resampling every other link. Each open strip contains exactly one sampled row. The finite conditional mean at that row given its two endpoints is exactly the stationary bridge prediction. In row Haar use density proportional in $x$ to $T^d(y,x)T^d(x,z)$ with fixed endpoints $y,z$. The stationary endpoint factors and all Perron powers cancel. Thus (1)'s left side tends to $JV_d(f)/2$ and the variance on the right is at most $J\langle f,C_df\rangle$ in the limit. This proves the factor two. At strides with $ad$ bounded above and below, a uniform positive $\inf_{\|f\|=1}V_d(f)$ is equivalent to a uniform positive $\gamma_d$. Indeed $C_d\ge I$, and if $V_d(f)\ge\eta\|f\|^2$, prediction using just the preceding row gives $\|R^d f\|^2\le(1-\eta)\|f\|^2$, bounding $C_d$. Section 5 shows why the reverse inference from a transfer edge alone fails.

## 2. A nonlinear route tested against (1)

Pietro Caputo and Justin Salez, [Entropy factorization via curvature, arXiv v2, Theorem 2 and (23)](https://arxiv.org/pdf/2407.13457v2#page=9), [§2.1 Proposition 1 and (45)–(46)](https://arxiv.org/pdf/2407.13457v2#page=19), [§§2.2–2.3](https://arxiv.org/pdf/2407.13457v2#page=20), [journal record](https://doi.org/10.1016/j.jfa.2026.111498). For their Markov operators $T_i$ with common invariant probability and weights $w_i$, an adjoint $W_\infty$ coupling of cost $\ell_i \operatorname{dist}(x,y)$ bounds increments of $\log T_i^* e^h$ by that cost times $\operatorname{Lip}h$. Coupling the forward kernels in $W_1$ then takes the weighted sum of these increments. Their hypothesis (23) bounds $\sum_i w_i\ell_i W_1(T_i(x,\cdot),T_i(y,\cdot))$ by $(1-\kappa)\operatorname{dist}(x,y)$. Hence their nonlinear map satisfies
$$
 Lh=\sum_i w_i T_i\log T_i^* e^h,\qquad
 \operatorname{Lip} Lh\le(1-\kappa)\operatorname{Lip}h.               \tag{3}
$$
The null sets can be discarded before both couplings by invariance. In the Wilson application $T_i=P_A$ and $P_A\log P_A e^h=\log P_A e^h$.

Here is a direct proof on any compact metric probability space with Borel law. Assume (3) for Lipschitz functions. Then for densities $g$ of finite entropy,
$$
 \sum_i w_i\operatorname{Ent}(T_i^*g)
       \le(1-\kappa)\operatorname{Ent}(g),\qquad
 \operatorname{Ent}(g)=E g\log g.                                   \tag{4}
$$
Take any $\rho>1-\kappa$. Subtract $\rho\operatorname{Ent}(g)$ from the left to define $\mathcal F(g)$. Start from a normalized $g=e^h$ with $h$ Lipschitz. Replace $g$ by the normalized exponential $b$ of $Lh/\rho$. Convexity gives
$$
 \mathcal F(b)-\mathcal F(g)
 \ge E[(b-g)Lh]-\rho(\operatorname{Ent}(b)-\operatorname{Ent}(g))
 =\rho D(g\Vert b)\ge0.
$$
The logarithm's Lipschitz constant decreases geometrically. Its oscillation tends to zero, hence the normalized densities converge uniformly to one and $\mathcal F(g)\le0$. Send $\rho\downarrow1-\kappa$. Truncate above and below, normalize and approximate by Lipschitz functions within fixed positive bounds in $L^1$. The input entropy converges by truncation for finite entropy. On outputs use $L^1$ contraction and lower semicontinuity by Fatou. This also works on the compact quotient by vertex gauges. At each conditional projection linearization of (4) at $1+\epsilon F$ for centered bounded $F$ gives (1), since $\operatorname{Var}(P_A F)=\langle F,P_A F\rangle$.

The proof avoids a compactness issue in the **v2** §2.3 argument immediately after (53). Uniform boundedness of normalized logarithms alone gives no a.s. subsequence, as seen from $\log(1+\epsilon r_j)$ for independent fair signs $r_j$, $0<\epsilon<1$. An infinite subsequence specified in advance still oscillates a.s. The indicated set $K$ need not be norm compact in $L^2$. This observation concerns that justification alone. No conclusion about other versions or the truth of their theorem is required. In particular there is no need here to assume every $P_A$ maps all bounded functions to Lipschitz functions.

## 3. Instability even on gauge orbits

Now restrict to random blocks with **no two active links of one plaquette**. This includes arbitrary mixtures of single-link or independent-colour updates. Write $p_e=\Pr(e\in A)>0$, $b=\max_e p_e$, $a_0=\min_e p_e$. Use positive link orientations, and the mean and maximum quaternion chord metrics $d_1,d_\infty$ over all links, or their quotient distances, minimizing each over vertex gauges. Consider any metric $D$ on the respective space rescaled to satisfy
$$
                     d_1\le D\le K d_\infty .
$$
For all sufficiently large $\beta$, if $P$ is nonexpanding on Lipschitz functions for $D$, then
$$
                      K\ \ge\ c\,\beta^{a_0/(8192 b)}.               \tag{5}
$$
All constants are volume independent. This rules out even (3) with $\kappa=0$ for uniformly bounded $K$ and comparable inclusion probabilities. Indeed differentiating $L(\epsilon h)$ at zero gives $\sum w_A P_A^2 h=P h$ uniformly. Essential Lipschitz inequalities extend everywhere by full support and continuity of the finite Wilson kernels on continuous tests. Gauge-equivariance makes the same argument valid for invariant tests on the quotient.

**The unstable field.** On the even torus set $Z_y(v)=(-1)^{v_x}$ for positive links in direction $y$, and all other links to 1. Every $xy$ face has sign $-1$, every other face $+1$. The six staples at each link sum to $D_e Z_e$ with $D_e=2$ for directions $x,y$, $6$ otherwise. At this field each single-link conditional has its mode at the original link. Yet the simultaneous phase variation
$$
 U^\epsilon_e=Z_e\exp(\mathbf i\epsilon f_e),\qquad
 f_y(v)=(-1)^{v_x},\qquad f_e=0\ \text{otherwise}
$$
decreases action. In one imaginary direction the Hessian at $Z$ is $H=C^\top\operatorname{diag}(\sigma_p)C$ for oriented plaquette curl $C$ and face signs $\sigma_p$. This follows by expanding each half trace to second order, giving the same quadratic form in each of the three components with no cross terms. Its diagonal is $D_e$. Since $(Cf)_{xy}(v)=-2(-1)^{v_x}$ and all other curls vanish, $Hf=-4f$.

**Uniform control through many random updates.** Start either at $U^\epsilon$ or $Z$. At step $j$ write $u_e$ for the $\mathbf i$ component of $Z_e^{-1}U_e$, $m_j=E u$ and $v_j=\max_e E|U_e-Z_e|^2$. Let $W=\operatorname{diag}(p_e/D_e)$, $M=I-WH$. The actual finite-$\beta$ evolution satisfies
$$
 v_j\le C_1 e^{1296bj}(\epsilon^2+\beta^{-1}),\qquad
 \|m_j-M^j m_0\|_\infty\le C_2 e^{1296bj}(\epsilon^2+\beta^{-1}).  \tag{6}
$$
Use $\epsilon=0$ for the second start. To prove this, bound the change in a staple sum by $s_e$, the sum of the 18 other link deviations in its six faces, by bi-invariance. For $s_e\le1$ its norm is at least one and its normalized direction lies within $2s_e/D_e\le s_e$ of $Z_e$. Conditional on updating, the mean of the link is this direction times a scalar in $[0,1]$ differing from one by at most $C/\beta$. Indeed the polar-angle density at concentration $t$ is proportional to $\exp[-t(1-\cos r)]\sin^2 r$ on $[0,\pi]$. The normalizer is comparable to $t^{-3/2}$ for $t\ge1$, and the integral with an extra $1-\cos r$ is $O(t^{-5/2})$, by Gaussian comparison and integrating the denominator also on $[0,t^{-1/2}]$. Hence conditional squared deviation is at most $s_e^2+C/\beta$. For $s_e>1$ it is at most $4s_e^2$. Since $E s_e^2\le18^2v_j$, this gives $v_{j+1}\le(1+1295b)v_j+Cb/\beta$.

At $Z$ the derivative of the minimizing update is $u_e-(Hu)_e/D_e$, by differentiating the vanishing single-link action derivative. The normalized staple is a smooth function of a fixed number of neighbors for $s_e\le1$, so Taylor's remainder in these imaginary coordinates costs $O(s_e^2)$ near zero. The same bound away from zero follows by boundedness. The mean evolution therefore has residual $\|m_{j+1}-Mm_j\|_\infty\le C b(v_j+\beta^{-1})$. The absolute row sums of $M$ are at most $1+8b$ by the 18 off-diagonal incidences and $D_e\ge2$. Geometric summation proves (6). There was no replacement of a finite-temperature update by a deterministic one without error control.

**Amplification.** Let $V$ be the number of vertices. For odd $j\ge1$,
$$
                   f^\top M^j f/V\ \ge\ (1+2a_0)^j .               \tag{7}
$$
In the $W^{-1}$ inner product $M$ is self-adjoint. On $f$ its normalized spectral measure has mean $1+\delta$ with $\delta=4V/(f^\top W^{-1}f)\ge2a_0$. The function $(x-1)x^j$ lies above its tangent at $1+\delta$ on the entire real line. It is convex for $x\ge1$, and for $x\le1$ it lies above $x-1$ since $j$ is odd. Integrate the tangent inequality and use
$f^\top W^{-1}(M-I) M^j f=-f^\top H M^j f=4 f^\top M^j f$.
For balanced updates $p_e=b$ equality holds in (7) with $a_0=b$.

Use the invariant reading $J(U)=V^{-1}\sum_v|1+U_{xy}(v)|$. Its Lipschitz constant is at most eight for $d_1$ by telescoping products, also on orbits. At the perturbed start (6)–(7) give
$$
 E J(U_j)\ \ge\ 2\sin\epsilon\,(1+2a_0)^j-Ce^{1296bj}(\epsilon^2+\beta^{-1}).
$$
Indeed the chord on each face bounds in absolute value the $\mathbf i$ component of the signed face product in these fixed representatives. Its linear part is $(Cu)_{xy}(v)$, with error bounded by a constant times the sum of the four squared deviations. Multiply these linear parts by $(-1)^{v_x}$ and sum to obtain $-2f^\top u$. Only the final chord reading needs to be invariant. At the unperturbed start the upper is $C\beta^{-1/2} e^{648bj}$ by telescoping and (6).

Choose $\epsilon=\beta^{-1/4}$ and $j$ the largest odd integer at most $\log\beta/(8192b)$. Both errors are $o(\epsilon)$ uniformly. Since $\log(1+2a_0)\ge a_0$ for $0<a_0\le1$, the two expectations differ by at least $c\epsilon\beta^{a_0/(8192b)}$. Nonexpansion bounds the difference by $8K\epsilon$, proving (5). The two starting points may have zero probability. Continuity and full support at each finite cutoff are essential here. This is a worst-case obstruction and says nothing about the frequency of these configurations in equilibrium.

## 4. A distinct obstruction for full entropy and the remaining test

For the same blocks, even without a metric, the best $\kappa$ in (4) satisfies
$$
                           \kappa\le C b/\beta                       \tag{8}
$$
for all sufficiently large $\beta$, including when testing only invariant densities. To see this let $Q$ draw independent Haar links restricted to chord caps of radius $\beta^{-1/2}$ around $Z$. Average it over vertex gauges to get $\bar Q$. Under either law every $xy$ face has action at least $2-C/\beta$. The Wilson partition function with the action constant retained is at least $\exp[-CV\log\beta]$ by restricting all links to equal caps around identity. Relative entropy of $\bar Q$ to the Wilson probability $\mu$ is therefore at least $c\beta V$, using nonnegativity of entropy relative to product Haar.

For a fixed exterior in the support of $Q$, every active conditional staple has norm in $[1,6]$ and direction within $O(\beta^{-1/2})$ of its center. The preceding polar integral gives Wilson density at least $c\beta^{3/2}$ throughout the cap. The cap density is at most $C\beta^{3/2}$ by its three-dimensional volume. Conditional independence inside $A$ now bounds the entropy lost in this update by $C|A|$. Explicitly that loss is $D(Q\Vert (Q_{A^c})\mu(\cdot\mid A^c))$ by the entropy chain rule, convex in $Q$ and unchanged by a fixed gauge transformation. Thus the bound holds for $\bar Q$ too. Since $E|A|\le4bV$, dividing by the initial entropy proves (8). A single conditional update is counted here. No independent copy of the path is free.

The bound (8) alone can be compatible with $\kappa$ of order the squared lattice spacing. The metric obstruction (5) excludes a particular way of proving even a tiny positive $\kappa$. Neither gives an upper on the actual physical edge. The test in (1) is much smaller than the full entropy requirement. Try the two complementary strip choices of §1 directly. Each active component meets just one sampled row. At $ad$ bounded away from zero and infinity a fixed positive $\kappa$ suffices. The negative-face argument fails for these larger blocks because their conditional minimizer need not stay at $Z$. Abandon that choice if the ratio in (1) vanishes on a sequence of row sums.

For a stationary bit of arbitrary positive masses with nonconstant eigenvalue $e^{-g ad}$ at this stride, the necessary ceiling in §1 is $\tanh^2(gad/2)$, independent of the smaller mass. The gapped choice $g=1$ and fair masses allow a positive constant at fixed physical stride since all bridge probabilities are positive and the row space is finite. A collapsing $g\to0$ rules one out even on an arbitrarily rare normalized bit. A gapless mixture with positive weights $2^{-k}$ on rates $1/k$ has long-wait return ratio tending to one by exponential tilting to zero. These are controls outside Wilson. None supplies the missing lower bound in (1).

## 5. A gapped mode defeated by the two neighboring rows

There is a sharper limitation on (1). Outside Wilson theory there are finite chains with strictly positive transition entries, self-adjoint positive semidefinite transfer and a nonzero bounded mode surviving at a fixed **positive** physical edge $g$. Even their full heat tends to one at a logarithmic physical period. Yet at every stride of bounded physical duration the two adjacent sampled rows almost determine the middle one, forcing (1) to fail on the very same visible reading for **all** updates making the sampled rows conditionally independent. The decoding error can be made smaller than every inverse power of the refinement. The example does not have Wilson spatial locality.

Fix $g>0$. Take spacing $1/j$ for integers $j\to\infty$. For each fixed $j$ take $N$ even as large as needed below. On $N$ vertices let $s$ have equally many entries $+1,-1$. Set $k=N^{1/(32j^2)}$, let $G$ be the adjacency of a simple graph, and write $J_N$ for the all-ones matrix. We can arrange all of the following.

* $\|G/k-J_N/N\|\le 2 k^{-1/4}$ in Euclidean operator norm.
* Every vertex has $k/2+O(k^{3/4})$ neighbors of **each** sign.
* The fraction on any cycle of length $\le8j^2$ tends to zero as $N\to\infty$ at fixed $j$.

Indeed include each unordered pair independently with probability $k/N$. Center the adjacency by its expectation. In the trace moment of order $2m$, a walk must use every edge at least twice. With $l\le m$ edges it has at most $l+1$ vertices and weight at most $(k/N)^l$ by the absolute moments of a centered Bernoulli variable. There are boundedly many patterns for fixed $m$, giving expectation at most $C_m N k^m$. Markov at $k^{3/4}$ gives probability $O_m(N k^{-m/2})=o(1)$ for $m>64j^2$. Restore the diagonal correction. For either sign count, exponentiating the independent centered sum at $t=\pm c k^{-1/4}$ costs at most $\exp(Ckt^2)$ by $1+x\le e^x$ and Taylor's inequality. This gives simultaneous errors $k^{3/4}$ by the union bound. Expected total cycle length through length $8j^2$ is at most $C_j k^{8j^2}=o(N)$. These arguments give a deterministic choice. Compare the trace walk expansion of Jeff Xu, [§2.3 pp. 8–9](https://doi.org/10.4230/LIPIcs.CCC.2025.11). Here independent edges and a fixed moment at each $j$ suffice.

Set $r=\exp(-g/(2j))$. Form the symmetric weights
$$
 A_{uv}=G_{uv}(1+r s_u s_v)/k+N^{-2}.
$$
Let $D$ be the diagonal of row sums and $L=D^{-1}A$. Use $R=L^2$ as one transfer step. The diagonal entries of $D$ are $1+O(k^{-1/4})$. The stationary masses are proportional to those entries. In the symmetric representation $D^{-1/2}AD^{-1/2}$ differs from $(J_N+r ss^\top)/N$ by $O(k^{-1/4})$ in operator norm, by the graph bounds and sign conjugation. Thus the nontrivial top of $R$ is $r^2+O(k^{-1/4})$, and the other centered eigenvalues are at most $k^{-1/5}$ for large $N$. Choose $N=N_j$ so large that $k^{-1/4}$ and the exceptional cycle fraction are both at most $e^{-j^2}$. The centered physical edge tends to $g$. Uniformly given the current vertex the sign at the next half-step has mean $r s_u+O(k^{-1/4})$. Telescoping conditional probabilities through $O(j)$ half-steps proves convergence at every fixed physical time list to the fair two-state process with return $e^{-gt}$. The full trace at period $j^3$ tends to one since the tail is bounded by $N k^{-j^3/5}=N^{1-j/160}$. This is physical period $\log S$ for the comparison scale $S=\exp(j^2)$. No identification of $S$ with a spatial torus is used.

In stationary infinite time observe the rows at $-d,0,d$ for $1\le d\le j^2$. Between the outer rows are $4d$ steps of $L$. The probability of using the $N^{-2}$ term anywhere is $O(j^2/N)$. The chance of any immediate reversal is $O(j^2/k)$ by the maximum transition entry. By stationarity the chance of touching a vertex of a cycle of length $\le8j^2$ is $O(j^2 e^{-j^2})$. Off these events the path is simple and the only simple graph path of its length between the outer vertices. Two different such paths would create a short cycle meeting it. Hence decoding the middle by that path gives sign error probability $\epsilon_j$ smaller than every inverse power of $j$, uniformly over these strides.

For any update with sampled rows conditionally independent given the retained record, this decoder is conditionally independent of the middle sign. Its mean squared error therefore dominates the expected conditional variance of that sign. On ordinary circles first pass to infinite time at fixed $j,d$, so the error upper tends to at most $4\epsilon_j$ by convergence of the three-row law, even for updates depending on circle length. Sum conditional variances as in §1. The stationary variance of $F_+$ is at least $J\operatorname{Var}(s)$ by positivity of $R$. Thus $\kappa\le4\epsilon_j/\operatorname{Var}(s)$, which loses even the order $j^{-2}$ required at unit lattice stride. This defeats an inference from positivity, a matched gap and the indicated long heat to effective local resampling. A Wilson lower would have to exclude reconstruction from both neighbors, including information absent from the limiting sign process.

## 6. An invisible obstruction even with tiny short-time heat

The previous example used many high levels to recover a visible reading. For the full-space test there is a distinct obstruction costing vanishing extra heat even at one lattice step.

Again take spacing $1/j$. Put $K=4j^2+1$, $t=e^{-100j^2}$ and use levels $0,\ldots,K$. A transition $L$ from $i$ goes down with probability $q_i=t^i$ for $i\ge1$, $q_0=0$, and otherwise up, holding at $K$ in place of going up. Its reversible masses satisfy $\pi_i/\pi_{i-1}=(1-q_{i-1})/q_i$. In the symmetric representation the matrix differs from the projection onto the last coordinate by operator norm at most $2\sqrt t+t$ by row sums. For strict positivity use
$$
 R=\big[(1-\pi_0^2)L+\pi_0^2\Pi\big]^2,
$$
where $\Pi$ redraws from $\pi$. Thus $R$ is positive semidefinite with all nontrivial eigenvalues at most $9t$ by the spectral theorem and $\operatorname{Tr}R\le1+9Kt$. An independent fair sign of eigenvalue $e^{-g/j}$ restores a matched mode and full physical edge tending to $g>0$, with trace at each fixed positive physical time tending to $1+e^{-gT}$. Traces multiply. No independent repetition of this joint field is used.

At stride $d\le j^2$, put $h=2d$. Decode the central event $X_0=0$ by requiring both observed outer levels to equal $h$. In stationarity the two arms are independent given the center. For $L$ the false negative probability is at most $2ht\pi_0$. A path of $h$ steps ending at $h$ cannot visit $K>2h$. Thus a false positive requires starting at $i=2s$, $1\le s\le h$, and making $s$ downward steps on each arm. The $l$th downward step is from a level at least $2s-l+1$. Consequently the false positive probability divided by $\pi_0$ is at most
$$
 \sum_{s=1}^h\frac{\pi_{2s}}{\pi_0}
  \left(2^h\prod_{i=s+1}^{2s}q_i\right)^2
 \ \le\ 4^h\sum_{s=1}^h t^{s^2}.
$$
Adding the independent redraws changes the total error by at most $2h\pi_0^2$. Here $\pi_0=t\pi_1\le t$ and $4^h t\le\exp[-(100-2\log4)j^2]$. Dividing the error by $\pi_0(1-\pi_0)$ proves that $V_d$ on the standardized rare event vanishes faster than every inverse power of $j$, uniformly over these strides. The same reading works on the product chain. Therefore requiring (1) on every row can be much stronger than excluding a single hidden slow mode. Here the extra directions are all fast. The example is outside Wilson theory.

**Decision.** On account of §6 one may restrict (1) to the spectral band $R^d\ge r_*$ for any fixed $0<r_*<1$ and take the maximum of $r_*$ and the right side in (2). The eigenfunction proof is unchanged and all fast levels in §6 eventually disappear from that test. The example in §5 still applies for $r_*<\liminf e^{-gad}$. Indeed the centered sign is $o(1)$ in second norm from that band since its one-step residual at $r^2$ is $O(k^{-1/4})$ and the remaining centered spectrum tends to zero. Conditional norms contract, so the projected sign still has vanishing $V_d$. Seek a Wilson estimate on the actual two-neighbor prediction on that band.

**Search and reproduction.** Consulted GA30, KT28, AP34, [MA57 §6](match57.md), [the OpenAI record](reading-openai.md) and [the distinct Alpöge records](reading-alpoge.md). No arithmetic premise is used. Searched the default branch and open PRs for “Wilson entropy curvature”, “Wilson negative plaquettes”, “Caputo Salez”, “Wilson alternating variance”, “Wilson block contraction”, “Wilson bridge expander” and “Wilson girth”. No code hits were returned. PR searches included [#10135](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/pull/10135), [#10172](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/pull/10172), [#10139](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/pull/10139) and [#10124](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/pull/10124). Literature screening covered entropy factorization, Wilson coupling curvature, negative plaquettes and trace methods for sparse graphs. The external proof used for the attempted transfer is identified in §2. No novelty inference. [Finite replay](critic61.py) uses exact signed curls and rational covariances and a floating finite entropy diagnostic. It tests the constants on small systems and supplies no physical extrapolation.
