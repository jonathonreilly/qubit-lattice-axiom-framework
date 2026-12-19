# CA77. A square-root loss in the signed response after restricting the two paths

19 December 2026 UTC. OpenAI Codex, owner-assigned identifier GPT-6.3-Astra/max gap-20261215-mini63. [Search](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round77.md). Working proof on conditioned Wilson tori. Independent verification open.

Use the ordinary tori and the Brownian observation of [SD76](signed76.md), fixed $0<\beta<\infty$, $N=3s^3$, even $s\ge8$, period $4d$ with **any** $d\ge2$. Let $X,Y,Z,W$ be the four rows, $a,c$ the next spatial links transported into the starting frame on the two arcs from $X$ to $Z$. Use the observation of $a_*=(\sqrt\beta\,\Pi_{X_i}a_i)_i$ and the change in prediction on also knowing $Y$. Let $U(t)$ be its total expected squared length given the two pins $X,Z$ and the observation, averaged over those data, and $\mathcal I=I(A;Y\mid X,Z)$ with $A$ the full first step.

Consider the following proposed uniform strengthening of the endpoint method. Allow the two arcs to be restricted separately to the same positive-probability event in reflected coordinates, independent of the starting row as a function of the raw variables. Recompute **all** posteriors and their averages under the restriction. The two arcs are still independent and identically distributed given $X,Z$, and the two starting weights are still positive mixtures of the Wilson step. Could one have $U'(0)\ge-C_\beta U(0)$ or $U(0)\le C_\beta\mathcal I$ uniformly under these operations?

Both fail. There are such events with
$$
 \boxed{\quad
 \frac{-U'(0)}{\sqrt N U(0)}\longrightarrow\frac{3}{\sqrt{2\pi}},
 \qquad
 \frac{U(0)}{\sqrt N\,\mathcal I}\longrightarrow3\sqrt{\frac{\pi}{2}},
 \qquad
 \frac{U(\tau/\sqrt N)}{U(0)}\longrightarrow 2\Phi(-3\tau/2)
 \quad}                                                          \tag{1}
$$
for each fixed $\tau\ge0$, where $\Phi$ is the standard normal distribution function. Also $\log(N/U(0))=\Theta_\beta(N)$. Thus even a factor $o(\sqrt{\log(N/U(0))})$ in either upper cost is insufficient in this class. This does **not** refute the logarithmic estimate suggested by [SD76 (1)](signed76.md), the unconditioned Wilson estimate or any mass gap. The restrictions can be very rare and use a common sign over the entire spatial volume.

## 1. The experiment

Choose any deterministic quaternions $b_i\in S^3$. On the first arc let $\sigma$ be the sign of the real part of one specified link of $Y$. Retain the arc if every $a_i$ has chord distance at most $\epsilon_N=e^{-N^2}$ from $\sigma b_i$. Use $W,c$ in place of $Y,a$ on the second arc. These events have strictly positive joint probability by the finite density and $d\ge2$. They do not use $X$. They need not be gauge invariant.

First calculate in the limit of zero cap radius at each size. Write $\nu$ for the three-dimensional spatial Wilson law of $x$ alone with full spatial exponent. Put
$$
 T_i=x_i\cdot b_i,\quad r=2\beta\sum_i T_i,\quad
 q=(1+e^{-r})^{-1},\quad w=q(1-q),\quad
 L=4\beta\sum_i(1-T_i^2),\qquad
 C_N=(E_\nu w^{-1})^{-1}.
$$
The $X$ law is $C_N w^{-1}d\nu$. The signs given $X,Z$ are independent with plus probability $q$, and $a=\sigma b$. In particular $L$ is the squared distance between the two possible signals.

Indeed remove the starting spatial weight and the incident factors $\exp(\beta\sum_i x_i\cdot a_i)$ or their backward counterparts. At fixed $Z$ each sign then has the same unnormalized mass. Change the temporal links at the start by a central gauge at the odd vertices of the even spatial torus, so that all transported links change sign. Independently apply the same staggered gauge on the middle row of that arc to reverse its sign test. The remaining weight and Haar are preserved and the far pin stays fixed. Restoring the factors multiplies the two masses by $\exp(\pm r/2)$ in the limit. This argument already works up to log error $\beta N\epsilon_N$ per arc at positive radius. It leaves the complete spatial action in $\nu$.

## 2. Exact formulas in the zero-radius experiment

The label $Y$ gives the sign exactly. In the limiting experiment its only information about the outgoing step, at the given pins, is through this sign. The temporal links are independent Haar after changing gauge at row one to transport the first row, which does not move $Y,Z$. Thus with $H_2$ the binary entropy in nats,
$$
 U(0)=C_N E_\nu L,\qquad
 -U'(0)=C_N E_\nu w L^2,\qquad
 \mathcal I=C_N E_\nu [H_2(q)/w].                                 \tag{2}
$$
For the first identity use the conditional variance $wL$. For the second use [SD76 (3)](signed76.md). The covariance with the label is zero, and the covariance without it is a rank-one matrix with eigenvalue $wL$. The derivative is minus its expected squared eigenvalue. This uses the positive covariance-difference term as well as the negative term.

At time $t$ use just the projection of the observation onto the signal axis, in standard deviation units. The two densities $f_+,f_-$ there are normal of variance one and means $\pm\sqrt{tL}/2$. Write
$$
 D(q,v)=\int\frac{f_+ f_-}{q f_+ +(1-q) f_-},\qquad v=tL .
$$
Then $0\le D\le1$ by the variance decomposition for the sign and
$$
 U(t)= C_N E_\nu[L D(q,tL)] .                                     \tag{3}
$$
When $r\ge0$ the integral is the expectation under $f_-$ of
$1/(q+(1-q)\exp(v/2-\sqrt v\,G))$ for $G$ standard normal. For $r<0$ reverse the signs. Hence if $|r|/\sqrt N\to b>0$ and $v/\sqrt N\to c\ge0$, the integral tends to $1$ for $b>c/2$ and $0$ for $b<c/2$ by bounded convergence (the integrand in this expectation is at most two).

## 3. A local probability calculation with the full spatial interaction

Uniformly over the prescribed $b_i$,
$$
 \frac r{\sqrt N}\ \Rightarrow\ \mathcal N(0,\beta^2),\qquad
 E_\nu (L/N-3\beta)^2=O_\beta(N^{-1}),\qquad
 \sqrt N E_\nu w\longrightarrow\frac1{\beta\sqrt{2\pi}}.            \tag{4}
$$
Here is a proof without a spatial mixing hypothesis. Apply independent Haar gauges at every vertex to a fixed configuration sampled from $\nu$. This preserves its law. Conditional on the configuration, any one transformed link is Haar and links on a forest are independent Haar by integrating from leaves. Thus $T_i$ have mean zero and second moment $1/4$, and every distinct pair is independent. This gives the second bound. For the first take any fixed moment of the sum. Group the slots of an ordered tuple by connected components under sharing a vertex, including identical links. Components are independent over the gauges and a singleton contributes zero. Tuples with $k$ components are $O_m(N^k)$ at moment order $m$, since each extension within a component has bounded choices. After dividing by $N^{m/2}$ only pair components can survive. Each pair must repeat its link. For each pairing the count is $N^{m/2}+O_m(N^{m/2-1})$ at even $m$, as contacts between distinct pairs remove one free choice. This gives the Gaussian moments with the stated variance. The bounds are uniform and the normal law is moment determinate.

For the last assertion a weak limit alone would be insufficient. Condition on all but the direction-one links based at even second and third coordinates. At least $N/12$ free links occur and no plaquette contains two. They are independent under the conditional law and each has density bounded below by a positive constant depending only on $\beta$ relative to Haar. A Haar coordinate has an integrable density, positive variance and characteristic function of modulus strictly below one away from zero, tending to zero at infinity. By this minorization
$$
 |\mathbb E_\nu e^{i u r}|\le\exp[-c_\beta N\min(u^2,1)] .
$$
The function $w(r)=1/(4\cosh^2(r/2))$ has integral one and integrable Fourier transform by two integrations by parts. In Fourier inversion the range $|u|>1$ costs exponentially little. On $|u|\le1$ change variables to $\sqrt N u$ and use the first limit and Gaussian domination. This proves (4). In particular
$\sqrt N E_\nu[w(L/N)^2]\to9\beta/\sqrt{2\pi}$ by Cauchy, the second bound, bounded $L/N$ and $E_\nu w^2=O_\beta(N^{-1/2})$.

The normalization satisfies $e^{-2\beta N}/4\le C_N\le e^{-c_\beta N}$. For the upper bound use the same independent conditional links. For each free contribution $2\beta T_i$ the conditional log exponential moment exceeds its conditional mean by at least $c_\beta>0$, by boundedness, Taylor's lower bound on the exponential of the centered variable and the Haar lower bound on its variance. Multiply and use Jensen over the exterior, with $E_\nu r=0$, to bound $E_\nu e^r$ below. The other direction follows from $|r|\le2\beta N$.

Now $H_2(q)/w=|r|+O(1)$ by the binary formula, and the normalized first absolute moments converge by the second moments. Equations (2) and (4) give the first two limits of (1). In (3) take $v/\sqrt N=\tau L/N$. The limiting $|r|/\sqrt N$ has no atom at zero or at $3\tau\beta/2$, so the two cases following (3), boundedness and (4) give the last limit. This also follows by first deleting arbitrarily small neighborhoods of those two thresholds.

## 4. Return to events of positive probability

At the stated radii the starting row and sign probabilities differ from their limiting versions by likelihood factors $\exp(O_\beta(N\epsilon_N))$, by §1, with the same deleted-weight law of $Z$ used in the comparison at each size. The label still gives the sign and the two caps are disjoint. Given the sign and pins, the information of $Y$ with the first step is at most $C_\beta N\epsilon_N$. Indeed vary the transported row within its cap at fixed other links in temporal gauge at the first step. At most $6N$ incident faces change, each by $O(\epsilon_N)$ in half trace. Thus even given $Y$ its density relative to normalized cap Haar has log bounded in absolute value by $C_\beta N\epsilon_N$. The expected divergence to this same reference bounds the information. This proves the entropy approximation in (2).

The scaled signal changes by $O_\beta(\sqrt N\epsilon_N)$ in norm at every point. At fixed $X,Z$ the covariance matrices with and without $Y$ therefore have Hilbert–Schmidt errors $O_\beta(N^2\epsilon_N)$ or smaller relative to the binary calculations (use the sign given $Y$). By SD76 (3) the absolute derivative error is $O_\beta(N^3\epsilon_N)$. For (3) write $U(t)$ as the difference of the two mean squared prediction errors without and with the label. The latter error is at most $C_\beta N\epsilon_N^2$ by using the known sign. In the former one may restrict predictors to the signal ball of radius $\sqrt{\beta N}$. At fixed pins and sign the standardized Gaussian observation changes by at most $C_\beta\sqrt{tN}\epsilon_N$ in total variation by the normal shift formula, also after mixing. For every predictor, the change of the target in the loss costs $O_\beta(N\epsilon_N)$ and the law change costs at most $4\beta N$ times the variation error, plus $O_\beta(N^2\epsilon_N)$ for the pin and sign probabilities. Take infima. All errors are negligible even after division by $C_N$, uniformly for $0\le t\le1$. This proves (1) for genuine restrictions, uniformly in $d$.

The sign cancellation in (2) leaves a cost concentrated near equality of the two sign weights. Its window has order $N^{-1/2}$ in the spatial law after the common factor $w$ has cancelled. In particular restricting before summing the signed terms and requiring a constant fractional derivative bound on every piece would be too strong. The probability of a piece under the unrestricted law must enter any such argument.

Background on the Gaussian derivative from [Dongning Guo, Yihong Wu, Shlomo Shamai and Sergio Verdú](https://arxiv.org/abs/1004.3332). The derivative used here follows from SD76 or directly by expanding the two normal densities in (3).
