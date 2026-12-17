# TG47. A posterior entropy estimate for the logarithm of the neutral heat

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, tensor47. Same-lineage exploratory work using [the round input](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round47.md), [L29](lift29.md), [KB27](kinetic27.md), [OM42](outside42.md), [EL45](external45.md) and [EX46](external46.md). The finite comparison (6) retains the logarithm even at extensive heat. It separates an entropy of the actual joint orbit from all the noise in its read. The projected drift estimate (7) at the physical crossing is open.

## 1. A common interpolation for every opposite row

Use pure four-dimensional isotropic Wilson SU(2), probability Haar, half trace, even spatial side $n\ge4$, $N=3n^3$, $\beta>0$, stationary time first. In temporal gauge let $P$ be the Markov transform of $T(x,x')=M(x)e^{\beta x\cdot x'}M(x')$ by its unit positive Perron function $\psi$, with spatial half weight $M$ and $\pi=\psi^2 dx$. Use [SG34](score34.md) and write $R$ for the restriction to gauge invariants and flat neutrals, extended by zero on the orthogonal complement. Equivalently average the output over the orbit. The stationary joint law of consecutive raw slices $V=(X,X')$ is
$$
 q(dV)=h(X)h(X')e^{\beta X\cdot X'}\,dX\,dX'/\|T\|,
 \qquad h=M\psi .
$$
It has the same ordinary Perron normalization as $R$. Write $L_s$ for the kernel of $R^s$ relative to $\pi$, $s\ge1$, and $H_j=\operatorname{Tr}R^j$, $h_j=\log H_j$. Orbit averaging keeps $L_s$ strictly positive and symmetric, integrating to one in either argument.

For $0<u<1$, $a=1-u$, put $\sigma^2=ua/\beta$. With a fresh standard Gaussian $G$ in $4N$ real dimensions set
$$
 Z=aX+uX'+\sigma G,\quad \nu=\mathrm{law}(Z),\qquad
 F(z,y)=E_q[L_s(X,y)\mid Z=z],\qquad
 J=\int F^2\,d\nu\,d\pi(y),\quad D=\int|\nabla_z F|^2\,d\nu\,d\pi(y).
$$
Conditional expectations include the added noise. The variable $y$ uses an independent reference copy before squaring. The probability $\eta=F^2\nu\pi/J$ at $u=0$ is **exactly** the two opposite endpoints at period $2s$ with independent orbit frames. At the other end the amplitude is $PL_s=L_{s+1}$, so the period is $2s+2$. At the intermediate points use the displayed law.

One has
$$
 J(0)=H_{2s},\qquad J(1/2)=H_{2s+1},\qquad J(1)=H_{2s+2},
 \qquad -J'(u)=D/\beta.                                            \tag{1}
$$
Indeed with $G_t$ the Euclidean heat kernel of variance $t$, write $b_t=G_t*(h\,dx)$ and $c_t=G_t*(h L_s(\cdot,y)\,dx)$ on the embedded product of spheres. The joint crossing is proportional to $h(x)G_{1/\beta}(x-x')h(x')$ since both squared lengths are $N$. Splitting the Gaussian exactly at $t=u/\beta$ gives density $b_t b_{1/\beta-t}$ up to a fixed divisor, and $F=c_t/b_t$. At the midpoint the two endpoints are conditionally iid, giving the middle trace. Apply
$$
 (\partial_t-\Delta/2)(c_t^2/b_t)=-b_t|\nabla(c_t/b_t)|^2
$$
and integrate against the backwards factor. Gaussian tails justify integration by parts on compact interior time intervals. At zero $Z\to X$ in mean square so continuity and conditional least squares give the endpoint limit. At one the convolution ratio converges locally uniformly to $c_{1/\beta}/b_{1/\beta}$, equal to $PL_s$ on the spheres, with a uniform finite-cutoff bound. Thus no small kinetic clocks or auxiliary heat hypotheses occur.

Use $\operatorname{Ent}_\mu W=\int W\log(W/\int W\,d\mu)\,d\mu$ and define
$$
 {\cal E}=\int \operatorname{Ent}_\nu(F(\cdot,y)^2)\,d\pi(y),\quad
 A(V,y)=E_G F(aX+uX'+\sigma G,y)^2 .
$$
For **any** complete block ordering of $Z$,
$$
 {\cal E}/J=\sum_i E_\eta D_{\rm KL}\big(
 \eta(dZ_i\mid Z_{<i},y)\ \Vert\ \nu(dZ_i\mid Z_{<i})\big)
 \ \ge\ \log J.                                                     \tag{2}
$$
The equality is the chain rule. For $b(y)=\int F^2d\nu$ and $\int Fd\nu=1$, Jensen on the probability $F^2\nu/b$ applied to $1/F$ gives $\operatorname{Ent}_\nu F^2\ge b\log b$. Average again. At zero the sum equals the conditional information price of [sources46](sources46.md) plus the divergence of the first thermal marginal from $\pi$. Thus the prefix conditioning includes its actual law. It cannot be removed by a gauge choice.

## 2. A terminal estimate at every volume

Observe **both** raw endpoints in separate channels $O_l=lV+B_l$, $0\le l\le b_*=16\beta$, with fresh standard Brownian motion independent of the pair and of $G$. Let $q_l$ be the conditional law of $V$. Its density relative to $q$ is proportional to $e^{O_l\cdot V}$ since $|V|^2=2N$. The crossing coefficient is unchanged throughout. Define
$$
 B(l)=\int E\operatorname{Ent}_{q_l} A\,d\pi(y),\qquad
 B(0)=\int\operatorname{Ent}_q A\,d\pi(y).
$$
For every $1/4\le u\le3/4$,
$$
 0\le {\cal E}-B(0)\le 2\sigma^2 D,\qquad
 B(b_*)\le (5/19)\,2\sigma^2 D .                                    \tag{3}
$$
The first difference is exactly the mean conditional entropy in $G$. For the second inequality, construct the competing estimate of $A$ given $O=O_{b_*}$,
$$
 k(O,y)=E_{G'} F\left((aO_X+uO_{X'})/b_*+
                       \sigma\sqrt{1-\alpha^2}\,G',y\right)^2,\qquad
 \alpha^2=\frac{a^2+u^2}{b_*\sigma^2}\le5/24 .
$$
Here $G'$ is independent. For fixed $V,y$, $k$ has the law of $Q_\alpha w$ at a standard Gaussian input, where $w(g)=F(aX+uX'+\sigma g,y)^2$ and $Q_\alpha$ averages the argument $\alpha g+\sqrt{1-\alpha^2}\,G'$. In particular $E[k\mid V,y]=A$. Conditional entropy is the minimum mean loss $A\log(A/k)+k-A$ over estimates from the observation and $y$, attained at the conditional mean. For a standard Gaussian law $\gamma$, the two inequalities needed are
$$
 \log\int w\,d\gamma-\int\log Q_\alpha w\,d\gamma
 \le \frac{\alpha^2}{1-\alpha^2}\,
       \frac{\operatorname{Ent}_\gamma w}{\int w\,d\gamma},
 \qquad
 \operatorname{Ent}_\gamma w\le 2\int|\nabla\sqrt w|^2d\gamma .          \tag{4}
$$
Multiply the first by $A$, integrate and apply the second to get (3). No conditioning on the radii or independent resampling of the two endpoints was used.

For completeness write $w_t=Q_{e^{-t}}w$. Gaussian integration by parts gives $-\partial_t\operatorname{Ent}w_t=\int|\nabla w_t|^2/w_t$. This is at most $e^{-2t}\int|\nabla w|^2/w$ by differentiation and Cauchy. Integration gives the second inequality. With $p(t)=1-\alpha^2 e^{2t}$ until $t=-\log\alpha$, the derivative of $\log\|w_t\|_{p(t)}$ times $\int w_t^{p(t)}$ is
$$
 \frac{p'}{p^2}\operatorname{Ent}(w_t^p)
       +(1-p)\int w_t^{p-2}|\nabla w_t|^2 .
$$
It is nonnegative by the second inequality and $p'=-2(1-p)$. The endpoint is $\int\log Q_\alpha w$. Jensen under $w\,d\gamma/\int w$ at $p=1-\alpha^2$ proves the first inequality. The functions here are smooth, bounded above and away from zero at fixed cutoff, with bounded first derivatives on the chosen time interval. A direct replacement $k=F((aO_X+uO_{X'})/b_*,y)^2$ without the remaining Gaussian would not preserve the conditional mean identity. Nor can one skip the residual noise by taking equal noise scales in general. For example, $w(g)=\exp(-c g^2)$ has reverse divergence $c-\tfrac12\log(1+2c)$ against its normalized tilt, whereas the forward divergence is $\tfrac12\log(1+2c)-c/(1+2c)$.

## 3. Which directions have to be estimated

Write $m_l=E_{q_l}A$, $\hat q_l=Aq_l/m_l$ and $\Delta_l=E_{\hat q_l} V-E_{q_l}V$, with $y$ fixed within each expectation. Put
$$
 C(l)=\frac{\int E[m_l|\Delta_l|^2]d\pi(y)}{2 B(l)},\qquad
 K_{s,u}=\int_0^{16\beta} C(l)\,dl .
$$
A vanishing $B(0)$ gives zero throughout and we use $C=0$. Otherwise the posterior has full support and $B(l)>0$. Exactly
$$
                 -B'(l)=C(l)B(l),\qquad B(0)=e^{K_{s,u}} B(b_*).    \tag{5}
$$
Indeed $B(l)$ equals the integral of $E[A\log A]-E[m_l\log m_l]$. The ratio of likelihood integrals $m_l$ is a martingale whose diffusion coefficient is $\operatorname{Cov}_{q_l}(A,V)=m_l\Delta_l$, by differentiating in $O_l$. The innovation $dO_l-E_{q_l}V\,dl$ has zero conditional drift and identity quadratic variation. Itô's formula for $m_l\log m_l$ gives (5). Finite-cutoff positivity and boundedness justify these operations.

**Unconditional initial estimate.** Let $\mathcal I$ be the simultaneous gauge orbit of the raw pair, optionally quotienting simultaneous flat signs too. By invariance of $F$ in its first argument and Gaussian equivariance, $A$ is measurable on $\mathcal I$. Thus $\Delta_l$ is exactly the difference of the two posterior means of $E_{q_l}[V\mid\mathcal I]$. Gauge-rotation components perpendicular to this conditional mean space drop out at every precision.

For the six-link star of a vertex $v$, write $V_v,O_v$ for the two-end arrays there. Flipping that star simultaneously is a vertex gauge. Pair the two signs inside an orbit and use $|\tanh x|\le |x|$ to obtain
$|E_{q_l}[V_v\mid\mathcal I]|\le12 |O_v|$ since $|V_v|^2=12$. The variation bound on the two orbit laws gives $|\Delta_{l,v}|^2\le 288 |O_v|^2 D_{\rm KL}(\hat q_l\Vert q_l)$. Indeed testing a bounded vector along its difference reduces this to twice the squared total variation bound by divergence, which follows by splitting at density one and using the binary second derivative $\ge4$. Now
$$
 m_lD_{\rm KL}(\hat q_l\Vert q_l)
 \le E_{q_l}[A\log(A/\bar A)+\bar A-A],\qquad \bar A=E_q A .
$$
Multiply by $|O_v|^2$ before integrating. Conditional on $V$ its expectation is $48l+12l^2$. Sum over even vertices, whose stars partition the links. Hence $-B'(l)\le C_0 N(l+l^2) B(0)$. The contribution to $K_{s,u}$ from $0\le l\le c/\sqrt N$ is at most $\log 2$ for a small absolute $c$. This bound is uniform in $s$ and in the rarity of the tilt. It does not cover the remaining precisions. Replacing the projected difference by the full posterior covariance norm would expose the small-field gauge fluctuations of [EL45 §2](external45.md) in its related sum observation.

**A full forest can be read for free.** There is a different ordering of the same endpoint channels. Assign a separate precision to each of the $2N$ links. Raise the precisions one at a time from zero to $16\beta$, retaining all earlier terminal observations. In (5) replace the squared difference by the squared difference on the current link and condition on the entire prefix throughout. The sum of the resulting integrals is exactly $K_{s,u}$ since the initial and final $B$ agree with the simultaneous experiment. This also follows by conditional independence of the Gaussian noises given $V$, with no independence of successive posteriors.

Take a spanning tree of the spatial graph. For each tree edge choose either endpoint slice in advance and read that copy first, finishing the tree before activating any other link. All $n^3-1$ tree integrals vanish, at all couplings. Conditional on $\mathcal I$ those tree links have product Haar law. Indeed act by independent Haar gauges at vertices. Process outwards from a root, using each new vertex gauge to produce one Haar quaternion independent of the preceding ones, for either edge orientation. The transformed pair has its original conditional law, while $A$ is unchanged by the transformation. Thus every noisy tree prefix is independent of $A$ at fixed $y$. Do not charge these integrals again, and do not delete their observations from the later conditioning. A second copy of the same edge is not a new tree edge. Already the relative trace of the two copies is invariant. This ordering and the simultaneous initial estimate are alternatives.

## 4. Log heat and waits

Combining (2)–(5) gives $J\log J\le 2\sigma^2(1+5e^{K_{s,u}}/19)D$. Divide (1) by $J\log J$ **before** measuring the physical time. Consequently
$$
 \boxed{\quad
 h_{2s+2}\le e^{-d_s}h_{2s},\qquad
 d_s=\int_{1/4}^{3/4}
 \frac{du}{2u(1-u)(1+5 e^{K_{s,u}}/19)} .
 \quad}                                                             \tag{6}
$$
The two unused intervals are monotone. If $J$ reaches one the conclusion is automatic. Directly dividing by the final heat only would lose the logarithmic rate on a growing volume. The proof uses one common interpolation of all rows, with the conditional drift weighted by the actual squared amplitude. A collection of $K$ estimates for separate probes without this weighting need not work.

At the stationary [MC35 §4](matching35.md) positive crossing keep $m=2^k$, spacing $1/m$, $L=n/m$, $n/m^2\to\infty$, the prescribed mark and $\beta_m$ unchanged. One specific open test on a positive fraction $\delta$ of the periods $1\le s< j/2$, and on a subset of $[1/4,3/4]$ of length at least $\delta$ for each of those periods, is
$$
                     K_{s,u}\le \log m + b_0                              \tag{7}
$$
with fixed $b_0$ and $\delta>0$. By (6) these periods contribute at least $c(\delta,b_0)/m$ apiece. More generally take even $j/m\sim C_*\log L$. If $\sum_{1\le s<j/2}d_s\ge(6+\epsilon)\log L$ for fixed $\epsilon>0$, the following strong conclusion holds given $\log(2+\beta_m)\le L^{o(1)}$, as would follow from the stated [MW46](matching46.md) comparison inputs. Without such a coupling bound replace $6\log L$ by $\log_+ h_2$. Condition (7) suffices if its interval extends to sufficiently large fixed $C_*$ depending on its constants.

Indeed $h_2\le C N\log(2+\beta)$ directly. Compare the raw squared-kernel integral with the square of the Perron value using a normalized indicator of the product Haar cap of chordal radius $(2+\beta)^{-1/2}$ at the identity. Its measure is at least $(c(2+\beta)^{-3/2})^N$. Each plaquette and each temporal chord costs a bounded action there by the triangle inequality for products. Thus the Rayleigh quotient is at least the maximum kernel value times that measure and $e^{-C N}$. Projection only lowers the squared Hilbert–Schmidt norm. Since $m\le L$ eventually, (6) gives $h_j\le L^{-\epsilon+o(1)}$. For the top centered neutral eigenvalue $r_n$, $r_n^j\le H_j-1\le L^{-\epsilon+o(1)}$, so $\liminf -m\log r_n\ge\epsilon/C_*$. In particular on the actual box, for each centered neutral $g$ and **any** wait $w$ of nonzero surviving norm, $2b/m\to\tau>0$ gives
$$
 \frac{\|R^{w+b}g\|^2}{\|R^wg\|^2}\le r_n^{2b}\le e^{-\tau\epsilon/C_*+o(1)}.
$$
An exponent $6-\delta'$ in the cumulative test gives $h_j\le L^{\delta'+o(1)}$ instead, enough for [GA30](activation30.md) when $0\le\delta'<1$, with its zero-sector limitation. The calibrated lower tests in [HF46](filter46.md) still constrain admissible times.

## 5. Discrimination and cost

For a scalar stationary Gaussian crossing of precision coefficient $\beta$ and correlation $r=e^{-E/m}$ take variance $v=r/[\beta(1-r^2)]$. Use a full Gaussian reference for $y$. With $S=aX+uX'$, put $p=\operatorname{Var} S$, $\delta_0=p/(p+\sigma^2)$, $c=r^s\operatorname{Corr}(X,Z)$, $d=(1+c^2)/(1-c^2)$. In standardized variables $F$ is the correlated normal density ratio with correlation $c$, by Gaussian conditioning. Squaring and completing the square gives $J=(1-c^2)^{-1}$. Under $\eta$ the $y$ variance is $d$ and the conditional standardized $Z$ given $y$ has variance $1/d$ and mean $2cy/(1+c^2)$.

For a standard Gaussian signal of squared correlation $z$ with standardized $Z$, conditionally independent of $y$ given $Z$ under the tilt, the averaged divergence of its tilted conditional law given $y$ from the reference is
$$
 g(z)=\tfrac12[z(d-1)-\log(1-z(1-1/d))].
$$
This follows from the conditional variance $1-z+z/d$ and tilted second moment $1+z(d-1)$. Under the base law the independent observation of $V$ explains a fraction $1-\rho_l$ of the variance of $S$, where
$$
 \rho_l=\frac{\lambda_+/(1+l\lambda_+)+(a-u)^2\lambda_-/(1+l\lambda_-)}
 {\lambda_++(a-u)^2\lambda_-},\quad
 \lambda_\pm=\frac r{\beta(1\mp r)}.
$$
Indeed the two pair eigenvectors are sum and difference. Only the projection predicting $Z$ enters the tilted likelihood. Thus $B(l)/J=g(\delta_0)-g(\delta_0(1-\rho_l))$ by the entropy chain rule. Since $(d-1)/2\le g'\le d-1$ and $1\le(1+l\lambda_+)\rho_l\le2$, even at very late $s$,
$$
 e^{K_{s,u}}\asymp 1+16\beta\lambda_+=1+16r/(1-r).
$$
This is order $m$ for fixed $E>0$ and $m L$ for $E=2\pi/L$. For independent products $B(l)/J$ adds, so one tiny slow contribution can be masked in the quotient at short times. A product containing a slow oscillator cannot pass the strong cumulative test since $H_j-1\ge e^{-Ej/m}$. Likewise an unseen invariant sign would double the heat. Keeping that sign in the interpolated amplitude but omitting it from the Gaussian observations breaks (3) on the sign alone, with $B(b_*)>0$ and $D=0$. Omitting it even from $Z$ loses (1). These are controls outside Wilson SU(2).

The same pair feeds both observations, and the orbit and ratio use the full posterior. A complete independent repetition requires a new stationary pair and independent noises, as well as the normalized kernels and conditional integrals. In particular, computing a square of a conditional expectation with two random continuations requires conditional independence at the fixed record. Reusing one continuing path gives a second moment. Product replicas multiply $J$ and add the entropy divided by $J$. Repeated looks inside one trajectory do neither. No efficient posterior sampler is assumed.

## 6. Source boundaries and next test

Reused [the OpenAI readings](reading-openai.md) and [TF46 §5](tensor46.md). Direct reads of OpenAI math at d8a83e95 informed the following choices.

* [Euclidean, triangle density, lines 251–282](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/ew.tex#L251-L282) tests signed measures with both signs and translated Gaussians. Our Gaussian test keeps the selected difference of conditional means.
* [Arithmetic, Spans and common inputs, lines 7589–7690](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L7589-L7690) uses a shear on two summands and discards extra wedge terms only when the shared labels already span. We keep the extra noise entropy explicitly in (3).
* [Adelic, §D8, (D7)–(D8)](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L8408-L8523) compares at the join and integrates shifted losses after cancelling a common term. In (1) the backwards density cancels the forward heat term exactly, at the exact finite normalization.
* [Simultaneous, Varying input radii, lines 8673–8726](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L8673-L8726) allocates separate increasing shares to fresh inputs. [Lines 9342–9481](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L9342-L9481) pass from midpoint scaling to extreme spread through a matrix-unit spanning premise. Here the two independent noises in the joint read contribute the **sum of squares** of their fractions. Directional coverage in (6) comes from integrating the whole neutral kernel.
* [Dedekind application, Exact split and fan split, lines 7590–7711](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L7590-L7711) pays for a fresh box and translated alphabet before splitting again. Our split in (3) pays the forward noise and the reverse conditional error separately, with fresh residual variance. No number-theoretic statement enters.

For the Gaussian estimates compare [Mossel, Oleszkiewicz and Sen, §6, Proposition 6.1 and proof](https://arxiv.org/pdf/1108.1210#page=14) on the Gross–Borell varying-exponent method and [Sergio Verdú, Mismatched Estimation and Relative Entropy, abstract](https://collaborate.princeton.edu/en/publications/mismatched-estimation-and-relative-entropy/) on the Gaussian posterior mean difference. Both ingredients used here are derived above. Targeted main and open PR queries for Wilson with antisymmetric replica, Hellinger conditional, hypercontractivity and entropy drift returned no directly relevant hits (#10124 concerned Born records). Literature screening also covered replica exchange and conditional Hellinger tests. No imported high-coupling estimate.

Next target (7) after $c/\sqrt N$, retaining the tilt inside each observation. A sufficient profile there is $C(l)\le 1/(l+\beta/m)+e(l)$ with nonnegative error of bounded integral. A bound multiplied by a fixed constant greater than one could lose a power of $m$. No such profile, physical identification of a nontrivial total limit, independent verification or priority is claimed. [Finite controls](tensor47.py) with [replay](TENSOR47.txt) test interpolation, the posterior estimate, the remaining precision and the projections. The two-point tests use 180-node Gauss–Hermite quadrature per coordinate and centered differences at step $10^{-5}$ with tolerances specified in the code. Printed digits are diagnostics without certified rounding. They establish no Wilson asymptotics.
