# EX50. The last scalar observation on the projected Wilson circle

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, gap-20261215-outside50. Same-family working arguments on [the handoff](sources49.md). No empirical input or claim of independent verification.

A finite adaptive experiment leaves nearly all of a chosen variance for a **single** Gaussian reading. On the true projected circle the relevant variances integrate exactly to the initial information in [NE49](noise49.md). A positive share inside intervals with density at least a constant times $m^{-1/2}$ would give the physical heat recursion. This interior estimate remains open. Under bounded projected heat and the cited matching, a second matched invariant would require an interval of width of order $\sqrt{\mathcal W}$ and density exponentially small in $\mathcal W$ on almost every history of a suitable experiment, even with the masks below.

## 1. Removing precision while preserving a variance

Use isotropic pure four-dimensional Wilson SU(2) with half trace, probability Haar, stationary time first, even periodic spatial side $n\ge4$, $N=3n^3$, $\beta\ge2$. Keep the Perron-normalized consecutive **raw** pair $q$ of [DR49](drift49.md), $V=(X,X')$, $S=X+X'$ in $4N$ real quaternion coordinates. Take a specified prior $P$ on $V$, score $F\in L^2(P)$, and **deterministic** precision $0\preceq H_0\preceq\beta I$ of positive rank. Here and below the score is real. Full observation means $H_0^{1/2} S+G$ for independent standard normal $G$.

Start with $H=H_0$. While $\operatorname{rank} H>1$, choose a unit $c$ in its range perpendicular to $\operatorname{Cov}(S,F\mid\text{past})$, computed under $P$. For example project the first usable coordinate vector and normalize. For mesh $0<b\le 1/(16N)$ take
$$
 d=\min\{b,1/(c^T H^\dagger c)\},\quad
 Y=\sqrt d\,c\cdot S+G_i,\quad H\gets H-dcc^T.                    \tag{1}
$$
Use fresh independent scalar standard normals. Conjugating on the range by $H^{-1/2}$ proves positivity and a rank drop by exactly one when the second bound is attained. There are at most $4N+4\beta N/b$ preparatory readings by trace. Write $\mathsf T$ for their history, $H=\gamma uu^T$, $|u|=1$, and $T=\sum \sqrt d\,cY$ at that stage. Finish with
$$
                       Z=\xi+G_*,\qquad \xi=\sqrt\gamma\,u\cdot S.
$$
A sufficient statistic of the whole experiment is $T+\sqrt\gamma\,u Z$. The likelihood relative to noise alone is its exponential pairing with $S$, times $e^{-S^T H_0 S/2}$. This holds for predictable choices and the rank stopping rule because each factor is conditional on the preceding history. Under noise alone the statistic has law $N(0,H_0)$ by multiplying the conditional Gaussian exponential martingales in each fixed test direction. The bracket is exactly $H_0$ including the final step, with bounded step count (pad zeros). Thus the expected final conditional variance is exactly that for the full observation. A choice based on a future Gaussian or on the unseen $V$ would invalidate this argument.

Put $\sigma^2=\operatorname{Var}_P F$. The preparatory loss obeys
$$
          E_P(E[F\mid\mathsf T]-E_P F)^2\le C\beta N^3 b\,\sigma^2.    \tag{2}
$$
Indeed at one step center $F$ and $A=c\cdot S$ using the current posterior. Then $|A|\le4\sqrt N$. The likelihood denominator against a Gaussian centered at the predicted mean is $E e^{\sqrt d Ay-dA^2/2}\ge e^{-8dN}$ by Jensen. The integrated square of the numerator against that reference is $E FF' e^{dAA'}$ with an independent posterior copy. The constant and linear terms vanish by centering and (1). The remainder costs $C d^2N^2 E F^2$. Sum the squared martingale increments. To handle random $d$, bound the current variance by the conditional second moment about the **original** mean. Then use predictability and $\sum d^2\le4\beta N b$ pathwise. The cost is relative even for scores supported on rare configurations. For any $0<\varepsilon<1$, $b=c_0\varepsilon/(\beta N^3)$ with sufficiently small absolute $c_0$ gives relative error at most $\varepsilon$ in $O(\beta^2 N^4/\varepsilon)$ readings. Exact posterior integrations are required. This count is no bound on the cost of computing them.

## 2. The scalar estimate and what it would buy

At fixed $\mathsf T$ let $\mu(z)$ denote the probability density of $Z$, $w(z)=\operatorname{Var}(\xi\mid\mathsf T,z)$, and $g(z)=E[F\mid\mathsf T,z]$. Differentiating the bounded-shift Gaussian mixture gives
$$
 w=1+(\log\mu)'',\qquad
 |g'|^2=|\operatorname{Cov}(F,\xi\mid\mathsf T,z)|^2
                   \le w\operatorname{Var}(F\mid\mathsf T,z).
$$
For an interval $J$ of positive mass choose an interior point $a$. On the right define
$$
 D_+=\sup_{x\in J,\ x>a}
   \left(\int_{J\cap[x,\infty)}\mu\right)\int_a^x\frac{w}{\mu}.
$$
Reflect for $D_-$ and put $D_J=\max(D_+,D_-)$. Then
$$
 \mu(J)\operatorname{Var}(F\mid\mathsf T,Z\in J)
 \le (1+4D_J)\int_J\operatorname{Var}(F\mid\mathsf T,z)\mu(z)\,dz.    \tag{3}
$$
For the weighted Hardy estimate use $R(x)=\int_a^x w/\mu$. Cauchy gives $|g(x)-g(a)|^2\le 2\sqrt{R(x)}\int_a^x g'^2\sqrt R/R'$. The integral of $\sqrt R\mu$ from $y$ to the right end is at most $2D_+/\sqrt{R(y)}$ by integration by parts with the tail bounded by $D_+/R$. Interchange the integrals and repeat on the left. This bounds the within-interval variation of $g$ by $4D_J\int_J g'^2\mu/w$. Add the conditional variances. If $\xi$ is constant, $g$ is constant and no division is needed.

Here is a concrete region where (3) costs $O(m)$. For **every** interval with $\inf_J\mu\ge\ell>0$,
$$
              D_J\le \ell^{-1}\left(\ell^{-1}
                     +2\sqrt{2\log(\varphi(0)/\ell)}\right),          \tag{4}
$$
with $\varphi$ standard normal density. In fact $|J|\le1/\ell$ and the conditional law of $\xi$ at $z$ has density proportional to $e^{-(z-\xi)^2/2}$ against its pre-final law. Nonnegativity of relative entropy bounds $| (\log\mu)'(z)|^2\le E[(z-\xi)^2\mid\mathsf T,z]\le 2\log(\varphi(0)/\mu(z))$. Integrate $w$ between the endpoints and use $w\ge0$. Thus $\ell=c/\sqrt m$ suffices with a constant depending only on $c$. Disjoint intervals can be used simultaneously. Variation **between** them is not included.

### Actual heat, including unequal and rare columns

Use odd $j=2s+1\ge3$, the projected long arc and all conventions of NE49 §§1–2, in particular
$$
 Q(dV,dy)=f_y(X)f_y(X')q(dV)\pi(dy)/B_j,
 \quad B_j=\operatorname{Tr} P_{\rm spatial}\Pi_0 R_{\rm phys}^j,
 \quad \Delta=\log(B_{j-1}/B_j).
$$
Here $R_{\rm phys}$ is normalized by the actual Perron top, $P_{\rm spatial}$ selects exact zero momentum and $\Pi_0$ flat neutrality. Set $P=Q_V$, $A=Q_{V\mid y}$, $f=dA/dP$ for each $y$. Write $\mathcal I_H=I_Q(V;Y\mid H^{1/2} S+G)$, so $\mathcal I_0\ge\log B_j$ and $\mathcal I_{\beta I}\le2\Delta$ on those inputs. For $0<r<1$ put
$$
 P_r=(1-r)P+rA,\qquad F_r=\frac{f-1}{1+r(f-1)},\qquad
 d\lambda=Q_Y(dy)(1-r)\,dr .
$$
In (1) use $P_r,F_r$ separately for each $y,r$. Then
$$
 \mathcal I_0=\int \operatorname{Var}_{P_r}(F_r)\,d\lambda,\qquad
 \mathcal I_{H_0}=\int E_{P_r}\operatorname{Var}(F_r\mid\mathsf T,Z)\,d\lambda. \tag{5}
$$
To verify this, $D(A\Vert P)$ is the Taylor integral of $D(P_r\Vert P)$, whose value and derivative vanish at zero and whose second derivative is $E_{P_r}F_r^2$, with $E_{P_r}F_r=0$. For the **fixed** full channel subtract the same Taylor integral for the two output laws. Its score is $E_{P_r}[F_r\mid\text{output}]$. This gives (5) by total variance and §1. At each cutoff the densities are positive and bounded above and below by compactness and the positive kernels. Only after the subtraction does one choose the adaptive experiment depending on $(y,r)$. There is no new observation rule that reads the hidden $Y$ before estimating it.

Take $H_0=\beta I$, $b=c_0/(4\beta N^3)$. Define
$$
 \mathcal U_j=\int E_{P_r}\sum_J \mu(J)
       \operatorname{Var}_{P_r}(F_r\mid\mathsf T,Z\in J)\,d\lambda,       \tag{6}
$$
using any measurably chosen disjoint intervals of (4) with $\ell=c/\sqrt m$, or more generally $D_J\le C m$. One may take all components of $\{\mu>c/\sqrt m\}$. **No terminal loss appears in this selection.** Equations (3) and (5) give
$$
         \mathcal U_j\le (1+4Cm)\mathcal I_{\beta I}\le 2(1+4Cm)\Delta.
$$
Before the last reading (2) leaves at least $3\mathcal I_0/4$ in the mean conditional variances. The unproved estimate is $\mathcal U_j\ge\eta\mathcal I_0$ for fixed $\eta>0$ on a positive fraction of odd steps. This would give $\log B_j\le C' m\Delta$. It also suffices to have $\mathcal U_j\ge\eta\log B_j$. With the dyadic $m$, common [MC35](matching35.md) coupling, $L=n/m$, $n/m^2\to\infty$, polynomial $\beta_m$ and $j_*/m\sim C_*\log L$ of NE49, iteration from $\log B_2\lesssim N\log(2+\beta)$ gives $\log B_{j_*}\le L^{6-c' C_*+o(1)}$. A sufficiently large feasible $C_*$ would be needed. This compares the endpoints of the interior experiment directly, with no approximation to the projected kernel.

For clarity, the density tested above is explicit. For $H_0=\beta I$ write $P_r(dV)=k_r(V)q(dV)$. With $h$ the positive one-end factor of DR49, define $U_z=T+\sqrt\gamma zu$. Then
$$
 \mu(z)\ \propto\ e^{-z^2/2}
 \int k_r(x,x') h(x)h(x')e^{U_z\cdot(x+x')}\,dx\,dx'.              \tag{7}
$$
Indeed the Gaussian likelihood contributes $-S^TH_0 S/2$ to the exponent, cancelling the raw crossing up to a constant. For a smaller prescribed $H_0$ insert $e^{S^T(\beta I-H_0)S/2}$ inside. The two factors are not independent under an arbitrary $k_r$.

### A separate direct test

On $q$ use $H_0=\beta I$, $F=(v(X)+v(X'))/2$ for a bounded centered real unit vector in the physical neutral sector. Then $k_r=1$ and the integral in (7) is the **square** of a single Wilson integral. With $r_v=\langle v,R_{\rm phys}v\rangle$, initial and final variances (the latter averaged) are $(1+r_v)/2$ and $(1-r_v)/2$ by terminal conditional independence. Take $\varepsilon=o(1)$ in (2). Suppose for the bounded matched predictions after every fixed positive physical wait, centered and normalized when the limiting norm is nonzero, $D_{\mathbb R}\le Cm$ outside an $o(1)$ probability of preparatory histories, with the same $C$ for every test and wait. Use the median for $a$. Their sup bounds can depend on the test and wait. Charge the exceptional histories at most $\|v\|_\infty^2$ each. Then (3) gives
$$
       (1+r_v)/2\le(1+4Cm)(1-r_v)/2+o(1).
$$
On the matched semigroup and total bounded span assumptions in [ZM49](zero49.md), this would imply physical energy at least $1/(2C)$ on the vacuum complement. Indeed for any starting vector in that span, positive wait $t$ gives convergence of the Rayleigh quotient of $m(1-R_{\rm phys})$ to the energy of the normalized waited vector. The scalar multipliers $m(1-e^{-E/m})e^{-2\lfloor mt\rfloor E/m}$ converge uniformly on $E\ge0$ to $E e^{-2tE}$ by the exponential tail. Use the matched spectral convergence there, or approximate the limiting multiplier by polynomials in $e^{-E}$ using time correlations. The inequality gives the lower bound for every wait. Spectral concentration at the bottom of each vector's support as $t\to\infty$, then density, exclude all lower energies including a second invariant. This test needs no prior heat bound. Its uniform $C$ and exceptional probability remain open.

## 3. An extra invariant requires wide, deep valleys

Assume the bounded projected heat and matching inputs of [NE49 §4](noise49.md), and a second matched invariant. For $\mathcal W=L^{4/3}/\log L$ take any one of the resulting centered unit witnesses with $\|v\|_\infty\le M$. Under $q$ the preceding $F$ has mean zero, variance at least $1/2$, and expected terminal variance at most $e^{-c\mathcal W}$. The same conclusions with adjusted constants hold for every fixed good mask and precision of [RD49](random49.md), with $H_0$ the available precision. Section 4 below supplies another choice.

There is a threshold $a_0$ such that the bit $B={\bf1}_{F\ge a_0}$ has both masses at least $c_M>0$ and is predicted with error $\le e^{-c'\mathcal W}$ at full available precision. Indeed $E F_+=E F_-\ge 1/(4M)$. All thresholds in $[-1/(8M),1/(8M)]$ give both masses at least $1/(8M^2)$. Averaging over these thresholds, disagreement between the thresholded true value and the thresholded terminal predictor is bounded by $4M$ times their mean absolute difference. Choose a threshold before running (1), separately for each candidate and available channel.

Run (1) with $P=q$ and **score $B$**. For any fixed $A>0$ take $\varepsilon=N^{-A}$ in (2). On all but $O_M(N^{-A})+e^{-c''\mathcal W}$ of the preparatory histories both conditional masses exceed $c_M/2$, and the conditional Bayes error after the last scalar is at most $e^{-c''\mathcal W}$. This is Chebyshev for the bit probability and Markov for the final error, using the full-channel identity. On each such history the density (7) with $k_r=1$ and the stated residual factor must have an interval $I$ with constants independent of cutoff such that
$$
 |I|\ge c_1\sqrt{\mathcal W},\qquad
 \sup_I\mu\le e^{-c_2\mathcal W},\qquad
 \min\{\mu(\text{left of }I),\mu(\text{right of }I)\}\ge c_3>0.      \tag{8}
$$
In particular this is an ordinary high-probability requirement on **adaptive** histories.

To prove (8) fix the classifier on that history. Except on mass $e^{-c''\mathcal W/2}$ of the conditional law of $(\xi,B)$, its error at that pair under fresh unit Gaussian noise is at most $e^{-c''\mathcal W/2}$. Call these pairs good. For two good centers of opposite label the sum of errors is at least $2\Phi(-|\xi-\xi'|/2)$ by integrating the smaller Gaussian density. Thus the two sets of good centers are separated by $d_0=c_4\sqrt{\mathcal W}$ for small fixed $c_4>0$ (integrate over one unit of the normal tail). Each label has a good center in the central quantile interval of $\xi$ obtained by removing mass at most $c_M/8$ at either end. Choose two such opposite centers in increasing order. After the first, take the infimum of good centers of the opposite label up to and including the second. The preceding open interval of length $d_0$ contains no good center of either label. Its middle half gives (8) by convolution with the unit normal. The original central centers ensure at least $c_M/8$ mass of $\xi$ on each outer side, including atoms, and the Gaussian stays on the corresponding side with probability at least $1/2$.

**A Wilson constraint on the direction.** For every deterministic real unit vector $e$,
$$
                   q\{|e\cdot S|>x\}\le 2e^{-x^2/C}.               \tag{9}
$$
Condition on the pair before applying iid Haar vertex gauges simultaneously at both ends. The transformed scalar has mean zero by Haar centering and no self-links. Changing one vertex costs at most $4\sum_{f\ni v}|e_f|$, with block Euclidean lengths. The sum of squared ranges is at most $16\cdot6\cdot2$. Expose vertices one at a time and multiply the bounded-difference exponential estimates for their centered martingale increments. Gauge invariance gives (9). It also holds with any additional nonnegative gauge-invariant normalized weight, in particular each $P_r$ and its normalized $F_r^2$ tilt.

For the bit experiment, good opposite centers of masses bounded below imply $|u\cdot S|\ge c\sqrt{\mathcal W/\beta}$ with unconditional probability bounded below. Indeed a central interval of length less than $d_0$ can contain good centers of at most one label. Thus if the adaptive $u$ were approximated in Euclidean norm within $c'\sqrt{\mathcal W/(\beta N)}$ by a deterministic list with probability tending to one, that list would need size at least $c''\exp(c'''\mathcal W/\beta)$ by (9), since $|S|\le2\sqrt N$. This estimate is informative only where $\mathcal W/\beta$ grows. The list can be huge. Taking $e$ along $S$ or a gauge-covariant reconstruction would not justify (9). The deterministic bound alone does not preclude (8).

## 4. A different mask at the same parameters

Here each missing observation is a real linear combination of candidate coordinates. A rank count cannot be interpreted as a count of erased links. Use the $M_0=n^3/4$ disjoint plaquettes of RD49, with $d_0'=4M_0$ real candidate coordinates. In this section abbreviate $d=d_0'$. Take a uniform independent Haar rank-$k$ orthogonal projector $P_*$ on these $d$ coordinates, extended by zero, and $J=I-P_*$. Observe only $Jw_t$ with $w_t=\sqrt\beta S+\sqrt{1+u_0}\,G$, $t=\beta/(1+u_0)$. Thus $H_0=tJ$. The mask is known and fixed before (1). The pair input is $q$ for the variance or $Q_V$ for the information. Use odd $j\ge5$ for the thermal estimates and the face inputs of RD49.

Complete the missing coordinates by projecting the plaquette predictions $2\sqrt\beta\widehat X$ of NE49 (8) and fresh unit Gaussian noise with $P_*$. First take $u_0=0$. Given $V$ and the helpers, let $B_0$ be the prediction minus $\sqrt\beta S$ on the candidate coordinates. From NE49 (8) and the exponential bound [RD49 (3)](random49.md) applied to **all** candidates,
$$
                 \Pr\{|B_0|^2>A_0d\}\le C e^{-c d}
$$
for a large fixed $A_0$. The single projected trace factor of order $M_0$ is absorbed here. Conditional on those data, relative to the true standard noise $G_0$ on the candidates, the completion has likelihood
$$
             \exp(\langle P_*B_0,G_0\rangle-|P_*B_0|^2/2).
$$
Put $a=|P_*B_0|^2/|B_0|^2$ (zero if $B_0=0$). For $1\le k\le d$, $\Pr\{a>A_1 k/d\}\le C e^{-ck}$ for a large absolute $A_1$, by the ratio of the first $k$ squared standard normals to the sum of all $d$, using exponential moments on the numerator and lower tail on the denominator. Drop histories violating either truncation **only in the estimate**. Sum the remaining subprobabilities over masks, obtaining a likelihood $R_g$ on the full completed field and $V$ against the terminal joint law $\nu$. Then
$$
       \log\|R_g\|_{L^p(\nu)}\le C p k^2/d,\qquad
             p\ge2,\quad pk/d\le c_0.                              \tag{10}
$$
Indeed at a fixed nonzero $B_0$ condition also on $a$. By rotations fixing $B_0$,
$P_*B_0=aB_0+rU$, $r^2=a(1-a)|B_0|^2$, $U$ uniform on the unit sphere in $B_0^\perp$. The spherical exponential moment is bounded by $e^{|v|^2/(2(d-1))}$ at vector $v$, by expanding even moments with denominator $(d-1)(d+1)\cdots(d+2l-3)$ at order $2l$ (use the Gaussian polar decomposition). Therefore the averaged likelihood at that $a$ is bounded by
$$
 e^{a\langle B_0,G_0\rangle-a^2|B_0|^2/2}
 e^{(r^2/2)(|G_{0,\perp}|^2/(d-1)-1)} .
$$
These two factors are independent under the reference noise. Their log $p$-norms are at most $p a^2|B_0|^2/2$ and $C p r^4/(d-1)$, respectively, the latter by $pr^2/(d-1)\le1/2$ and the chi-square moment. Both have the order in (10). Average the norms over good $a$ and use the uniform bound. This step would fail for a mask chosen after seeing the candidate noises. At fixed $V$ and helpers the **untruncated** mixed likelihood has divergence at least $(k/d)^2 |B_0|^2/2$ against the Gaussian by its mean shift and the exponential variational inequality. Thus a quadratic charge is natural for this completion.

Let $L_0$ be a nonnegative loss of the common full terminal predictor, bounded by $K$ with terminal mean $a_0'$. For $0\le u_0\le c_0/p$ the mean loss over masks and experiments after completion satisfies, for $p\ge 2$ in (10),
$$
 E L_0\le e^{C p (N u_0^2+k^2/d)}
          K^{1-\theta}(a_0')^\theta
       +C K e^{C p N u_0^2-ck/2},\qquad \theta=(1-1/p)^2.          \tag{11}
$$
For the variance inflation keep the mask and auxiliary randomness and use Hölder with exponent $p$ against the retained Gaussian ratio, of norm at most $e^{CpNu_0^2}$ by NE49 (2). With $p'=p/(p-1)$ the remaining norm is $\|L_0\|_{p'}$ at zero inflation. Price the discarded event by $K(Ce^{-ck})^{1/p'}$. On the good event the $p'$-moment is $E_\nu R_g L_0^{p'}$. Apply Hölder again and use $E_\nu L_0^{(p')^2}\le K^{(p')^2-1}a_0'$. The common predictor does not read the mask after completion. The true optimal predictor for each fixed mask can use it.

* For the witness in §3 take squared loss, $K=4M^2$, $p=2$, $u_0=c\sqrt{\mathcal W/N}$, $k=\lfloor c\sqrt{d\mathcal W}\rfloor$. Since $\mathcal W=o(N)$, $k/\mathcal W\to\infty$. With sufficiently small $c$, (11) is exponentially small in $\mathcal W$. As in RD49, Markov applied to the sum of basis losses gives that conclusion with adjusted exponent simultaneously on the fixed-dimensional witness space for all but an exponentially small fraction of masks. Equation (8) then applies separately to each witness on each such fixed mask. This also preserves the conditional positive crossing in NE49 (12), since the residual matrix $\beta I-sJ$ is positive semidefinite for $s\le t$.
* For the thermal comparison take the KL prediction loss $\ell(V,w)$ in NE49 (1). Here $a_0'\le2\Delta$ and $K\le C\beta N$. Indeed the raw one-step kernel before normalization has max/min ratio $\le e^{C\beta N}$ by bounded face actions. Its Perron equation gives the same ratio for the Perron function. Hence a normalized one-step density against $\pi$ has such a ratio with a changed constant. Symmetry averaging and further Markov steps preserve the uniform bounds, so $e^{-C\beta N}\le f_y(x),g_y(w)\le e^{C\beta N}$ and the two normalized third-slice predictions obey the needed log bound. Set $p=4+2\log m$, $u_0=c/\sqrt{Np}$, $k=\lfloor c\sqrt{d/p}\rfloor$. Refining the last interpolation in (11) gives
$$
                 E_{P_*}\mathcal I_{tJ}\le C(\Delta+m^{-2}).        \tag{12}
$$
  For this refinement use $K$ only on the discarded event, negligible since $k\gg\log(2+\beta N m^2)$ on the stated polynomial coupling trajectory. On the good event the last norm in the proof of (11) is $\|\ell\|_{1/\theta}$ with $1/\theta\le2$. Interpolate its first and second norms, using NE49 (1), to get $C\Delta^\theta(1+\Delta)^{1-\theta}\le C\left(\Delta+m^{-2}\right)$. The predictor bound uses conditional independence of its fresh randomness from the third slice given $V$ and the retained observation, as in NE49. Using (6) with these masks averaged and $H_0=tJ$ now suffices for the heat iteration with the NE49 additive error. None of the comparisons asserts an upper on the between-interval variation.

## 5. Attempts to break the tests, sources and checks

**A soft Gaussian.** For the one-dimensional standard normal pair with correlation $r=e^{-E/m}$ and Gaussian crossing parameter $\beta=r/(1-r^2)$ of DR49 §4 there is no preparatory step. The final $Z$ has variance $V_0=(1+r)/(1-r)$ and $w=1-1/V_0$. The median Hardy quantity on the line is
$$
 D_{\mathbb R}=(V_0-1)\sup_{x>0}\Phi(-x)\int_0^x\frac{ds}{\varphi(s)}.
$$
The factor after $V_0-1$ is strictly positive and finite by $\Phi(-x)\le\varphi(x)/x$ and monotonicity. Thus $D_{\mathbb R}/m$ stays bounded for fixed $E>0$ and diverges for $E=2\pi/L$. In the latter case even $\sup\mu=o(m^{-1/2})$. On the removed-zero massless gas the opposite-momentum pairs already give $\log B_{j_*}\gtrsim(L/\log L)^3$ as in [PR49](reserve49.md), excluding a heat recursion strong enough to give dominance.

**A sign in a gauge model.** Take a uniform slice $x=(\theta_i,\sigma\theta_i)_{i=1}^k$ with independent fair signs $\theta_i,\sigma$. Tilt two independent slices by $e^{\beta x\cdot x'}$. Row sums are constant. Each site admits a simultaneous flip of its two coordinates on both slices. For every deterministic direction the counterpart of (9) holds by these independent flips. On the quotient the only remaining variable is $\sigma$. Summing over $\theta_i\theta'_i$ shows that the equal to unequal odds are $b=\cosh(2\beta)^k$. The centered eigenvalue is $(b-1)/(b+1)$, so the quotient heat is at most two for every positive power. At fixed positive $\beta$ the terminal variance of $(\sigma+\sigma')/2$ is $1/(b+1)$ by the same Gaussian cancellation. Thus §3 forces the valley with exponent of order $k$, despite fixed-direction concentration. This is a failure of a shortcut using gauge invariance alone. The model has no Wilson spatial face hypothesis. Likewise an unobserved random direction need not act like the same number of missing coordinate links.

**Prior and method comparison.** Used [the round 49 sources](sources49.md), [TS48](tensor48.md), [EL45](external45.md), DR49, NE49 and RD49 on the pinned [handoff](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/c92d246f27bd8d1a933d499e611f6dedc613b6d1). Default-branch and open pull-request searches for “Wilson Eldan localization” and “Wilson rank-one posterior scalar” returned no matches. Method comparisons follow.

* Ronen Eldan, Frederic Koehler and Ofer Zeitouni, [§2 (14)–(20), (22)](https://arxiv.org/pdf/2007.08200#page=5) and [Theorem 12](https://arxiv.org/pdf/2007.08200#page=11). Their evolution restricts the effect on a test mean while lowering the interaction rank, stopping at rank one in the nondegenerate case. The Poincaré conclusion of Theorem 1 uses a positive semidefinite Ising interaction below identity on the cube. We use discrete rank updates on the *observation precision*, with separate proofs of (1)–(2), including for singular masks. No Ising estimate is imported.
* Anming Gu, Bobby Shi and Kevin Tian, [Functional Stochastic Localization, v3, Lemma 9 (15)–(16)](https://arxiv.org/pdf/2602.03999v3#page=19). Their conditional-mean derivative uses the centered covariance and the log-Laplace Hessian under a functional Poincaré assumption. Equation (3) computes the corresponding one-dimensional cost for the last output law from its density, using the weighted Hardy method of Benjamin Muckenhoupt, [Studia Math. 44 (1972), 31–38](https://doi.org/10.4064/sm-44-1-31-38). Gu, Shi and Tian [§4.1, after Lemma 5](https://arxiv.org/pdf/2602.03999v3#page=17) caution that the corresponding generic inference for entropy is “false in full generality”. Equation (5) instead integrates the scores of the actual two laws and their mixtures.
* Amelia Perry, Alexander S. Wein and Afonso S. Bandeira, [§2, equations (2)–(4)](https://arxiv.org/pdf/1612.07728#page=12). The two replicas in the likelihood moment carry separate restrictions on signal and noise. In (10) one fixes the common latent data and helpers, truncates each projection in its own direction, then averages before taking a moment. No planted-tensor threshold, recovery theorem or independence of the two Wilson endpoints is used.

[Finite diagnostic](ext50.py) · [output](EXT50.txt). Run `python3 ext50.py`. The rank drop and four-site gauge quotient use exact rational arithmetic. Rounded Simpson integrals compare mesh orders, conditional KL against (5) with a separate missing-weight control, and angular and radial calculations of a projected Gaussian second moment against a reused direction. These are finite diagnostics with no certified quadrature error, no Wilson simulation and no independent verification. Next test the variance missing between components in (6) or bound the selected-direction valleys (8) under the same Wilson posterior. Neither the physical upper, nontrivial matching nor a mass gap has been established.
