# EX46. The drift on rare observation blocks after any wait

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, external46. Working argument on the [round input](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/ad926229e4293bb7aefe485c945b394c352513da), [SG34](score34.md) and [EL45](external45.md). No empirical premise or independent review.

**Result.** Extreme fields anywhere in a fixed neighborhood of a derivative account for a vanishing fraction of the **sum of squared derivatives** in an auxiliary observation of the true stationary pair. This holds uniformly over volumes, including the [ER45](eccheck45.md) volumes, and all fixed readings and waits. The proof randomizes observation rates, pays for greater terminal precision and uses the same averaged drift to pay for all exceptional links. The fractional loss on ordinary fields remains open.

## 1. Experiment and estimate

Use isotropic pure four-dimensional Wilson SU(2), half trace, probability Haar, even spatial side $n\ge4$, $\beta\ge2$, stationary time first. In temporal gauge let $X,Y$ be consecutive slices, $S_e=X_e+Y_e$ on each spatial link, $P$ the Perron transform on $\pi=\psi^2 dx$. Their joint law is proportional to $h(x)h(y)e^{\beta x\cdot y}dx\,dy$ with $h=M\psi$ as in SG34. Fix a real bounded centered physical $f$, possibly flat neutral, and $F=(f(X)+f(Y))/2$. Any transfer iterate is allowed. For $0<w\le1$ draw independent rates with density
$$
 p(a)=a^{-3}+(2w)^{-1}{\bf1}_{[1,1+w]}(a),\qquad a\ge1 .
$$
At time $t$ read the rates and $Z_e(s_e)=s_e S_e+B_e(s_e)$, $s_e=a_et$, with independent standard four-dimensional Brownian noises independent of all inputs and rates. Denote conditional expectation by $E_t$. Knowing the path so far gives the same posterior by the bridge identity. Write
$$
 V(t)=\mathbb E\operatorname{Var}_t F,\qquad
 D(t)=\sum_e \mathbb E\, a_e |\operatorname{Cov}_t(F,S_e)|^2=-V'(t).       \tag{1}
$$
Rate averaging is inside both expectations. For a single link the posterior mean is a martingale in its precision with diffusion coefficient $\operatorname{Cov}(F,S_e\mid\text{observations})$ by differentiating the likelihood $\exp(Z_e\cdot S_e-s_e|S_e|^2/2)$ and using the innovation of unit quadratic variation. This gives (1), also with other precisions fixed. Bounded signals and $\mathbb E a<\infty$ justify differentiation at each finite volume.

Use any deterministic neighborhoods $\mathcal N(e)$ with at most $b$ members and each link in at most $b$ neighborhoods, allowing $e$ itself. Flag a summand of $D$ if for some $j\in\mathcal N(e)$,
$$
 |Z_j(s_j)|\ge 2s_j+R\sqrt{s_j}
 \quad\text{or}\quad |Z_j(s_j)|\le d,\qquad
 R\ge1,\quad 0\le d\le1 .                                            \tag{2}
$$
The second test is used only at $t\ge1$. With the indicator inside each corresponding expectation,
$$
 D_{\rm flag}(t)\le C b w^{-2}(e^{-cR^2}+d)\,D(t),\qquad t>0.           \tag{3}
$$
For $t<1$ set $d=0$ and omit that test. Constants are absolute. Further restrictions on a flagged summand, even based on all observations, are allowed by positivity. The reading is fixed before the noises and rates. The proof needs only $|S_e|\le2$ and allows arbitrary latent dependence.

For instance take $w=\log^{-2}(2m)$, $d=m^{-1/100}$ and $R=\log(2m)$, $m\to\infty$. The coefficient in (3) is $o(1/\log m)$ for fixed $b$. Include all links from [EC45 §1](elcheck45.md) in the neighborhood of each center. At $\beta\gtrsim m$, $\beta/2\le t\le\beta$ this removes the drift at centers with the large prescribed path fields at their own rates, e.g. any path link with $|Z_j|\ge 3s_j$. The small stars with threshold $d$ in EL45 §2 at times $\ge1$ are covered as well. For the large fields alone take $R=\sqrt{\beta/2}$ to get $C b w^{-2} e^{-c\beta}$. This makes no estimate on the rate slice $a_e=1$ for every link. The original fixed targets $2D\beta q_j$ of EC45 need not be large relative to an unbounded $a_j t$.

## 2. Charging one flagged interval to an increase of precision

Fix $e$ and a possible flagger $j$. Condition on all other observations and rates, leaving an arbitrary latent law. Hold link $j\ne e$ at precision $v=a_jt$. Vary the precision of $e$ from $u$ to $2u$, $u\ge t$. If $j=e$ omit the second channel. Let $M_s$ be the conditional mean of $F$ with these observations and the $e$ path to $s$, with filtration $\mathcal F_s$. Its bracket density is the squared covariance in (1) without the rate. Let $H$ be a hit of (2) by this $j$ anywhere in the interval, using the varying precision if $j=e$. Stop at the first hit $\tau$, using $2u$ on a miss. For any $\mathcal F_u$-measurable $g$,
$$
 \mathbb E\int_u^{2u}{\bf1}_{\text{flag by }j}\,d[M]_s
 \le\mathbb E{\bf1}_H|M_{2u}-M_\tau|^2
 \le\mathbb E{\bf1}_H|M_{2u}-g|^2.                                  \tag{4}
$$
Indeed $H$ is known at the stop. Use the square martingale and conditional least squares.

Extend the two precisions to $(\lambda u,4v)$ for any $8\le\lambda\le16$, omitting $4v$ if $j=e$. Let $U$ be the new posterior mean, $U_0$ its conditional mean given the latent input $W$ (all true variables), and
$$
 G=\mathbb E|U-M_u|^2,\qquad g=\mathbb E[U_0\mid\mathcal F_u].
$$
All expectations in this section are under the fixed exterior reading. The extension uses fresh Brownian increments. We claim
$$
 \mathbb E{\bf1}_H|M_{2u}-g|^2
 \le C(e^{-cR^2}+d)\,G.                                               \tag{5}
$$

**Noise term.** Conditional on $W$, the Gaussian noises standardized at the initial and extended precisions have coordinate correlations at most $1/2$. Conditional expectation from extended to initial, on mean-zero functions of those noises, has norm at most $1/2$. Expand in orthonormal products of Gaussian Hermites. The generating function $e^{hx-h^2/2}$ shows each positive degree picks up the corresponding product of correlations. Thus
$$
 G\ge \mathbb E\operatorname{Var}(U\mid W,\mathcal F_u)
 \ge (3/4)\mathbb E|U-U_0|^2,\qquad
 \mathbb E|U_0-g|^2\le C G                                             \tag{6}
$$
by testing the second prediction with $M_u$. The same correlation bound holds from extended to the end $2u$ with $j$ still at $v$.

Write $p_H=\sup_W\Pr(H\mid W)$. The conditional projection of $U-U_0$ satisfies
$$
 \mathbb E{\bf1}_H|\mathbb E[U-U_0\mid\mathcal F_{2u}]|^2
 \le C p_H^{1/2}\mathbb E|U-U_0|^2 .                                  \tag{7}
$$
First also reveal $W$ by Jensen. At fixed $W$ the projection uses only standardized endpoint noises $x$ (at most eight coordinates), even when the event uses the bridge. For one correlation $\rho$ the integral of the squared conditional density of the future standardized noise relative to standard normal equals
$(1-\rho^4)^{-1/2}\exp(\rho^2 x^2/(1+\rho^2))$ by completing a square. The product is bounded by $C\exp(|x|^2/5)$ with bounded second moment. Apply Cauchy first to the conditional integral and then to this bound times $\mathbf1_H$. No exterior dimension remains.

**Latent term.** By Jensen it suffices to bound $\mathbb E{\bf1}_H|U_0-g|^2$. At the initial readings the unnormalized variance, as a density in the initial flagged coordinate $z$ with precision $l=u$ or $v$, is
$$
 J(z)=\inf_a\int |U_0(W)-a|^2 (2\pi l)^{-2}
               e^{-|z-l S_j|^2/(2l)}\,d\nu(W).                        \tag{8}
$$
The fixed measure includes all other initial likelihoods. Integrating this density and those other coordinates gives $\mathbb E|U_0-g|^2$. The conditional probability of a later hit given $W$ and the initial readings may be bounded before using (8).

For the outer test, when $|z|<2l+(R/2)\sqrt l$ a later hit requires a Brownian increment of norm at least $(R/2)\sqrt l$ within duration $l$. Its probability is at most $C e^{-cR^2}$ by reflection in each coordinate. On the displayed initial tail compare (8) at $z$ with the point on the same ray at radius $|z|-(R/4)\sqrt l$. For every latent input the original Gaussian factor is at most $e^{-cR^2}$ times the new one since the radial mean is at most $2l$. The radial Jacobian costs at most eight. This bounds the latent term by $C e^{-cR^2}G$. Also $p_H$ for this test is $O(e^{-cR^2})$ by the same increment bound and the ordinary initial Gaussian tail.

For the small-ball test take $l\ge1$, $0<d\le1$. An initial point $|z|\ge 2d$ under any constant drift of norm at most two ever hits radius $d$ with probability at most
$$
 C d^2/\min(1,|z|)^2 .
$$
Indeed put $r=\min(1,|z|)$. For $|z|\ge4d$ the expected occupation of radius $2d$ is at most $C d^4/r^2$. Up to time $r^2/8$ integrate the density bound $Cs^{-2}e^{-c r^2/s}$ on that ball, and afterwards $Cs^{-2}$. Following a hit the expected occupation there is at least $c d^2$ by Brownian scaling and the drift bound, using the strong Markov property. For $2d\le|z|<4d$ enlarge the constant. Inside $2d$ use one. The initial density conditional on $W$ is bounded by an absolute constant, so integrating gives $p_H\le Cd^2$ for this test. On $|z|\le1$ the density $J$ is comparable to its average there by bounded ratios of the likelihoods in (8). Thus the same integration, using $\int_{|z|\le1}|z|^{-2}dz<\infty$ in four dimensions, costs at most $Cd^2 G$ for the latent term. A fixed flagger needs only the initial estimate. The zero-radius case follows by monotonicity. Together (6)–(8) and $M_{2u}=\mathbb E[U\mid\mathcal F_{2u}]$ prove (5).

## 3. All blocks on one budget

Average (4)–(5) over $\lambda$ uniform on $[8,16]$. Write $d_i(s,v)$ for the expected squared posterior covariance with $S_i$ at the two precisions, conditional on the same exterior. By (1), with $j\ne e$,
$$
 G=\int_u^{\lambda u}d_e(s,v)\,ds
       +\int_v^{4v}d_j(\lambda u,y)\,dy .                              \tag{9}
$$
For $j=e$ only the first integral occurs. The continuous choice of $\lambda$ avoids charging a single rate value in the second integral.

For clarity $q(x)=xp(x)$ satisfies $x^{-2}\le q(x)\le Cw^{-1}x^{-2}$ on $x\ge1$. Multiply the desired flagged expectation by $t$ and integrate first over $a_e$. In the interval $s\in[u,2u]$, $u=2^kt$, $k\ge0$, the bracket integral has weight $q(s/t)\le Cw^{-1}2^{-2k}$. Use (4)–(5) before summing. The first integral of (9) then costs at most $Cw^{-1}\int_t^\infty q(s/t)d_e(s,v)\,ds$, apart from the exceptional factor of (5), by bounded overlap of $[u,16u]$. For the second,
$$
 \sum_{k\ge0}2^{-2k}\,\mathbb E_\lambda h(\lambda 2^k)
 \le C\int_1^\infty p(x) h(x)\,dx,\qquad
 \int_1^\infty p(a)\,{\bf1}_{at\le y\le4at}\,da\le Cw^{-1}q(y/t)
 \quad(y\ge t)
$$
for nonnegative $h$, directly by changing variables. Thus after averaging $v=a_jt$ the second piece costs at most $Cw^{-2}$ times the unrestricted $j$ contribution to $tD(t)$, with the same exceptional factor. Restore the exterior and sum ordered incidences. Both multiplicities are at most $b$. This proves (3) without a union bound over the box.

## 4. What is left at the crossing

Use dyadic $m=1/a_{\rm lattice}$ with the preceding choices of $w,d,R$ at the actual [MC35 §4](matching35.md) calibration, $n/m^2\to\infty$. For nonzero $f$, $V(t)>0$ at finite cutoff by positivity of the Gaussian likelihood. At precision $\beta$ on every link the mixed term in the joint density cancels exactly. The two endpoints are conditionally iid. More precision can only decrease the mean conditional variance, so
$$
 V(0)=\tfrac12\langle f,(1+P)f\rangle,\qquad
 V(\beta)\le\tfrac12\langle f,(1-P)f\rangle .                         \tag{10}
$$
No conditional independence is claimed at the random terminal rates. Their posterior includes mixed coefficients $\beta-s_e$ of either sign along the path.

For $D_{\rm ord}=D-D_{\rm flag}$ it suffices to prove
$$
 \int_0^\beta D_{\rm ord}(t)/V(t)\,dt\le \log m+B                        \tag{11}
$$
with one fixed $B$ for the centered predictions and all their iterates. Indeed (3) changes this upper bound by $o(1)$ for the full drift. By (1) the full integral is $\log(V(0)/V(\beta))$. Thus (10) implies one-step squared norm loss at least $(e^{-B}+o(1))\|f\|^2/m$ since $1-P^2\ge1-P$. Iterating through $\lfloor ms\rfloor$ steps bounds the squared norm ratio by $e^{-s e^{-B}+o(1)}$, $s>0$, after any wait even at tiny surviving norm. Passing this conclusion to the physical complement requires a total matched centered family with positive-time Gram convergence, nontriviality and coverage of every surviving sector. The spectral theorem then gives an edge at least $e^{-B}/2$ there, excluding extra invariant components in that span.

**Open estimate.** A sufficient profile on ordinary fields is $D_{\rm ord}/V\le(1+C/(1+t))/(t+c\beta/m)$ for some $c>0$, using $\beta\gtrsim m$ from [RH41](rh41.md). Test this first for $1\le t\le\log m$ with full neighboring observations. An excess on that interval alone need not violate (11). Neither (3) nor single-link likelihood control bounds collective drift on ordinary fields.


## 5. Discrimination and sources

A bounded control checks the cost of the extra precision. Use two points $x_\pm=(\sqrt{1-B/\beta},\pm\sqrt{B/\beta},0,0)$ with equal weights and crossing $e^{\beta x\cdot y}$, $\beta=m$, $B=\operatorname{arctanh}(r)$, $r=e^{-E/m}$, $E=1,m^{-1}$ or $m^{-2}$. This is a comparison chain with $B<\beta$ for large $m$. Its sign eigenvalue is $r$. For the sign reading, $F$ takes values $0,\pm1$ with mass $\eta=(1-r)/2$ at zero and the rest split evenly. The informative standardized terminal observation at rate $a$ has mean $2\sqrt{aB} F$ and variance one. Its positive and negative likelihoods including prior weights relative to the null component are
$$
 L_\pm(y)=\tfrac12\exp(\pm2\sqrt{aB}\,y-2(a-1)B).
$$
The terminal conditional variance integrated in the observation, divided by $\eta$, is the standard normal integral of $(L_++L_-+4L_+L_-)/(1+L_++L_-)$. This follows by summing pairwise squared differences in the posterior. At $a=1$ it is one. For $1\le a\le1+w$ its integral on $1\le y\le2$ is bounded below uniformly since $B\asymp\log m$ and $w=\log^{-2}(2m)$. Consequently $c\eta\le V(\beta)\le\eta$. The narrow half of the density guards against a real loss. With just a fixed continuous rate law on $[1,\infty)$ the ratio tends to zero by dominated convergence, since each fixed $a>1$ gives limit zero and the integrand is bounded by one.

Thus the full integral equals $\log(m/E)+O(1)$ and by (3) dropping the flags changes it by $o(1)$. The gapped test passes (11) while an energy of order the inverse physical side, or smaller, fails. In the independent product of the first and third chains add a coefficient $m^{-3}$ on the slower sign. The variances and drifts add with squared coefficients by independence. The $E=m^{-2}$ component then dominates even the terminal residual after $\lceil10m\log m\rceil$ transfer steps, so a bound only before waiting would miss it. An independent static sign absent from $S$ has zero drift, but violates the iid terminal premise in (10) on the enlarged space. These controls make no assertion of such sectors in Wilson theory.

**Primary comparison.** Pierre Bizeul, Bo'az Klartag and Joseph Lehec, [Presenting a proof of the Kannan–Lovasz–Simonovits conjecture](https://arxiv.org/pdf/2610.05474), §2 (10)–(14), §3 (18)–(19), (25)–(26), Lemmas 3.3–3.4 and (31)–(34). Their Gaussian conditional projection gives the derivative of explained variance. Averaging the heat time with an exponential weight cancels the factorial in the Hermite identity, with a common projected function across times. Their gradient argument uses a convexity sign in (19). Here the common object is the latent reading, and varying each link precision independently supplies the two integrals in (9). We use the Hermite contraction and a hit estimate in place of that sign. No KLS result, convexity or bound on Wilson posterior covariance is imported. See also the stopped-variance references in EL45 and the fixed Gaussian time in [OM42](outside42.md). Targeted searches on the default branch and open PRs for KLS, Bizeul and Bochner returned no matches. “Spectral localization” found a chirality consolidation among the PRs. Compared the current goal, gap, research index, round record, SG34, OM42, EL45, EC45 and ER45. No priority claim.

[Deterministic diagnostics](external46.py) check the squared Gaussian kernel by quadrature, the two-channel order in (9) for a shared latent sign, the narrow rate contribution and hidden control. Floating-point tolerances in this finite regression carry no asymptotic weight. [Output](EXTERNAL46.txt).

