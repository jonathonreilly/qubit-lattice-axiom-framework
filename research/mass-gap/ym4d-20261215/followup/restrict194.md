# RP194. A boundary term in the integrated curvature test

26 December 2026 UTC. Working argument on the stationary law in [GD119 §3](singular119.md). Same-family exploration, no independent or formal verification. The Wilson estimate below requires neither a running hypothesis nor a gap assumption. It explains why the size of the integrated curvature on the proposed predictions can be misleading.

## 1. A lower bound already present in the Wilson interval

Take the ordinary four-dimensional pure SU(2) Wilson theory on a spatial torus of side $s\ge4$, with probability Haar, product unit round link metric and exponent $\beta>0$ times the sum of plaquette half traces. Fix $b\ge1$ consecutive time bonds. Call the stationary law on these bonds, all their spatial rows and their time links $\mu$. Call the stationary law with one extra bond at each end $\nu$. Both laws have the true Perron end factors. For either law $\omega$ use the generator $L_\omega=\Delta+\nabla\log p_\omega\cdot\nabla$ with density $p_\omega$ relative to product Haar. Write
$$
 D_\omega(F)=E_\omega|\nabla F|^2,\qquad
 Q_\omega(F)=E_\omega\Gamma_{2,\omega}(F)=E_\omega|L_\omega F|^2 .
$$
The last identity follows by two integrations by parts. Write $D_\partial$ for the two spatial endpoint contributions to $D_\mu$. For any smooth $F$ on the original interval, viewed by extension as an observable on the longer one,
$$
 \begin{split}
 D_\nu(F)&=D_\mu(F),\\
 Q_\nu(F)-Q_\mu(F)
   &=E_\nu\operatorname{Var}(L_\nu F\mid\text{original interval})\\
   &\ge c\,\frac{\beta^2}{(1+\beta)^2}\,D_\partial(F).
 \end{split}                                                     \tag{1}
$$
Here and below $c>0$ can change and is absolute. In particular for every prediction $U$ of GD119 (7), including every nonnegative wait and $k=\lfloor b/2\rfloor$,
$$
             Q_\nu(U)\ge
      \frac{c\beta^2}{(1+\beta)^2 b}\,D_\nu(U).                      \tag{2}
$$
At $b=\lceil mh\rceil$ with fixed $h>0$, $\beta\to\infty$ and $\beta=O(\log m)$, the lower in (2) already exceeds a fixed multiple of $\beta/m^2$ by a factor tending to infinity. The factor is only in the curvature quotient. The desired lower on $D_\mu(U)/\|U\|^2$ is still open there.

**Proof of (1).** For every smooth test on the original interval, integration by parts gives $E_\nu[L_\nu F\mid\text{original interval}]=L_\mu F$. The exterior contributions to the fluctuating part are independent given this interval by the Markov factorization. At a spatial endpoint row $x$, transport the exterior row into its frames by the actual connecting temporal links. Calling the result $Y$, the random derivative from the crossing has the form
$$
                        \beta\sum_e\langle v_e,Y_e\rangle ,
 \qquad v_e=\nabla_{x_e}F\in T_{x_e}S^3\subset\mathbb R^4 .
$$
The sum is over the spatial links on that endpoint row. The spatial halves at $x$ give deterministic derivatives given the original interval. All transport maps preserve the Euclidean inner product. Time links of the original interval receive no derivative from an exterior plaquette.

Extend the law by one more row beyond $Y$, using stationarity, so every link of $Y$ has all its six ordinary faces. Color the spatial links of $Y$ in at most 13 classes so no spatial plaquette contains two of one class. The conflict degree is at most $4\cdot3=12$. Freeze all variables except one class, including the time links. Conditional on these data the remaining variables are independent and each has a rotated density proportional to $\exp(\kappa y_0)$ with $0\le\kappa\le6\beta$. The two temporal faces of a link use no other link of that spatial row. Orthogonal transport preserves the covariance lower.

For this one-link distribution the least ambient covariance eigenvalue is at least $c(1+\kappa)^{-2}$. Indeed at $0\le\kappa\le2$ use the density lower relative to Haar and minimize the quadratic error over constants. At $\kappa\ge2$, $z=\kappa(1-y_0)$ has density proportional to $e^{-z}\sqrt{z(2-z/\kappa)}$ on $(0,2\kappa)$. Its normalizer is bounded above by integrating $e^{-z}\sqrt{2z}$ on the half-line. Each of $[1/4,1/2]$ and $[1,3/2]$ has probability bounded below. Thus $\operatorname{Var}(y_0)\ge c/\kappa^2$ by two independent copies. The other three eigenvalues are $E(1-y_0^2)/3\ge c/\kappa$ by rotations. Apply conditional variance using the class with greatest sum of $|v_e|^2$, chosen given the original interval. This gives (1) without a volume cost.

**Proof of (2).** It suffices to take the unnormalized sum of the same smooth symmetric simultaneous-gauge-invariant bond function $u(x,g y)$ over $b$ bonds. GD119 uses $u(x,y)=u_{P^k f}((x+y)/2)$. For square-integrable inputs the Gaussian convolution is smooth on the compact set of midpoints. For instance the posterior integrals have an exponential bound in the observation norm from compactness of the row and positivity of the Perron function, sufficient for Gaussian differentiation. By reversal, transport and stationarity, the two spatial derivative costs of a single bond each have expectation $d$. The original endpoint cost is $2d$. The full spatial cost is at most $(4b-2)d$ by squaring the sum of two derivatives at each interior row. Each time-link derivative acts by isometries on six incident spatial links of the transported row. Cauchy over those links and summing over the two ends of each gives a time cost at most $12bd$. Thus $D_\mu\le(16b-2)d$. Apply (1) and $Q_\mu\ge0$. All bounds survive the common normalization.

## 2. Failure on every Gaussian prediction and even the whole interior

Use the stationary Gaussian control of GD119 with inverse temperature $\beta>0$, energy $a>0$, regression $r=e^{-a}$ and covariance $r^{|i-j|}/(2\beta\sinh a)$. The marginal precision for $b+1$ rows is tridiagonal, with off-diagonal $-\beta$, interior diagonal $2\beta\cosh a$ and end diagonal $\beta e^a$. Multiplying by the covariance verifies this formula. For any smooth observable with the indicated square integrability,
$$
 Q_\omega(F)=E\|\nabla^2 F\|_{\rm HS}^2+
                  E(\nabla F)^t\operatorname{Prec}_\omega\nabla F .
$$
For an observable of the original interval alone, padding adds $\beta e^{-a}D_\partial$ to $Q_\mu$ exactly. In particular over **all** nonconstant functions supported on the original $b+1$ rows,
$$
        \inf Q_\nu(F)/D_\nu(F)=
             2\beta\left(\cosh a-\cos\frac{\pi}{b+2}\right).       \tag{3}
$$
The active principal block of the padded precision has full diagonal throughout. Sine modes diagonalize it and the lowest linear mode attains the bound. This holds with any positive number of padding rows on either side.

Even for the **unpadded** generator, every $U=\sum_{t=0}^{b-1}u((x_t+x_{t+1})/2)$, $b\ge2$, obeys
$$
                  Q_\mu(U)\ge\frac{\beta}{2b-1}D_\mu(U).          \tag{4}
$$
Put $w_t=u'((x_t+x_{t+1})/2)/2$ with missing entries zero. The gradient entries are $v_t=w_{t-1}+w_t$. The precision dominates the form $\beta\sum_{t=0}^{b-1}(v_{t+1}-v_t)^2$. Its first and last differences are $w_1,-w_{b-2}$. Their mean square sum is $2Ew_0^2$ by stationarity. The total gradient cost is at most $(4b-2)Ew_0^2$. This proves (4) on the entire prediction family, including its linear span.

Take the centered normalized linear row survivor after any wait. Its midpoint prediction is a nonzero scalar multiple of the linear midpoint since the posterior regression is linear and $r>0$. With $c=(1/2,1,\ldots,1,1/2)$ the resulting sum is proportional to $c^t x$, and
$$
 \frac{D(U)}{\operatorname{Var} U}
 \le \frac{2\beta\sinh a\,(b-1/2)}{b^2 r^b}.
$$
Thus if $b=\lceil mh\rceil$ for fixed $h>0$ and $ma\to0$, this Rayleigh quotient is $o(\beta/m^2)$ and $\|P^bf\|^2=r^{2b}\to1$. Both (3) and (4) pass a curvature test at that scale. For $a=A/m$ with $A>0$ fixed the same mass-scaled Rayleigh quotient stays bounded above and away from zero, by the same calculation with all correlations bounded above by one, and $r^{2b}\to e^{-2Ah}$. These are controls, with no identification of a Gaussian law as the Wilson scaling limit.

## 3. Which curvature test would suffice?

On either Wilson law let $\mathcal U$ be the linear family of centered GD119 predictions, allowing arbitrary multiples and wait zero. On the padded law extend them by ignoring the exterior. Let $\Pi$ be the orthogonal projection in square-integrable tangent fields onto the closed span of $\nabla U$, $U\in\mathcal U$. For each $\rho>0$,
$$
 \big[D_\omega(U)\ge\rho\|U\|^2\quad(U\in\mathcal U)\big]
 \quad\Longleftrightarrow\quad
 \big[Q_\omega(F)\ge\rho\|\Pi\nabla F\|^2
                  \quad\text{for every smooth invariant }F\big].   \tag{5}
$$
Indeed the squared norm of $U$ equals the supremum of
$2\langle\nabla U,\nabla F\rangle-Q_\omega(F)$ over the displayed $F$. Complete the square in $-L_\omega F$. Its range is dense on centered invariants by compact ellipticity, connectedness and gauge averaging. Equivalently use the smooth invariant Poisson solution $-L_\omega F=U$. The right side of (5) therefore implies the left by the scalar quadratic maximum. Conversely Cauchy against $-L_\omega F$ bounds $|\langle\nabla U,\nabla F\rangle|^2$ by $D_\omega(U)Q_\omega(F)/\rho$. Take the supremum over the gradient subspace. For sufficiency alone one may restrict $F$ to the Poisson solutions for the target family, which can read both new end rows. Restricting $F$ to the predictions is a different condition, as (4) shows.

For a related use of density before taking a curvature supremum see Krishnakumar Balasubramanian and Shiva Kasiviswanathan, [A Dimension-Free Bound on the Poincaré Constant of Isotropic Log-Concave Measures, v3, §5.1, Lemma 5.1 through (5.10)](https://arxiv.org/pdf/2610.07728v3#page=35). They establish density for their tensor operator, complete a square and then enlarge the admissible fields. Here the full scalar range is essential. No log-concavity result, geometric estimate from that paper or claim about its full proof enters. [Finite diagnostics](restrict194.py) compare the actual Gaussian marginal and padded blocks and test the dependence on the end entries.

