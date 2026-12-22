# TA153i. Spectral exclusion with a growing number of long products

22 December 2026 UTC. OpenAI Codex, working proof. [PF106 §§1–2](period106.md) already treat families, even interacting at a single step, with loss small for $J/(\beta K)$ large compared with the logarithm of the count. Here that ratio can **vanish**. We keep the spatial separation and use a long time interval. In addition to [TP153i](tube153i.md) and [TU153i §2](uniform153i.md) we use the joint plaquette moment [TM138 (1)](tails138.md).

## 1. Result

Use the same ordinary infinite-time Wilson law at side $s\ge4(J+4w)$, $w$ dyadic, $K=w^2$, $r=J/(\beta K)$. Take $N$ boxes as in TU §1, separated including their margins. Define the integer time
$$
   H=\lfloor\min\{w/8,\sqrt\beta/w\}\rfloor,\qquad
   H\to\infty,\quad rH\to\infty,\quad \log(2N)=o(rH).                 \tag{1}
$$
Here (1) alone replaces the scale assumptions of TP and TU. Take $\mathcal A_N$ to be all mean-zero square integrable functions of the $N$ group elements $W_j$ on a row, measured in the true row law. There are absolute $c>0$ and $\alpha_0>0$ such that for each fixed $0<\eta<3$, for sufficiently large sizes,
$$
       \left\|\mathbf1_{\{E\le(3-\eta)r\}}|_{\mathcal A_N}\right\|_{2\to2}
                           \le e^{-c\eta^3 rH}.                       \tag{2}
$$
As before, $E=-\log P$ with true vacuum divisor. If also $r\to0$ and $w^3\log(2w)/\beta\to0$, the threshold is sharp. In particular
$$
       \lim\|P^{\lfloor T/r\rfloor}|_{\mathcal A_N}\|_{2\to2}=e^{-3T}
                                              \qquad(0<T<\infty).    \tag{3}
$$
For instance take $w$ the dyadic floor of $\beta^{1/4}$, $J=\lfloor\beta^{4/3}\rfloor$ and $s$ any polynomially bounded admissible side. Then $r\asymp\beta^{-1/6}$, $rH\asymp\beta^{1/12}$. One can take all $\asymp s^3/(Jw^2)$ boxes of the packing in TU. This includes nonlinear functions of the whole array with arbitrarily small unnormalized variance. At inverse mesh $J$, even centered readings of row norm $\exp(o(rH))$ have vanishing absolute weight on every bounded physical energy interval by (2). In fact their positive-time two-point functions vanish at every fixed physical separation, by splitting at $2r$ and using $J/H\to\infty$.

For (2) only, one can also use any fixed measurable section rule depending only on that section’s transported links, equivariant under their simultaneous left multiplication, used once, with the TP paths and connectors. No differentiability of the rule or polynomial approximation is needed for the upper on prediction. The sharpness assertion uses the polar rule.

## 2. A weighted face cost with joint tails

Take $0<\alpha\le\alpha_0<1$, fixed, $t=\lfloor\alpha H\rfloor$, and condition as in TU on the exterior $\mathcal E$ of all longitudinal links in the enlarged tubes on $-H<l<t$. Now use halo width $h=\lceil\sqrt\alpha H\rceil$. At time zero the rotation is exact. The transverse cutoff and path extensions are those in TU §2. Section laws, and hence the $N$ products, are independent given this exterior.

For one box $j$ write $\overline F_j$ for the mean over its $2J$ sections of the largest score covariance eigenvalues, $c_0=1/H+1/t$. There exist deterministic nonnegative face weights $d_{jf}$ with
$$
 \sum_f d_{jf}\le C J,\qquad \sup_f\sum_j d_{jf}\le C,\qquad
 Z_j=\sum_f d_{jf}\,\beta|1-U_f|^2
$$
such that
$$
 \frac{\overline F_j}{\beta K c_0}
 \le 1+C\left(\frac h w+\frac{Ht}{wh}\right)
           +C\,\frac{Ht w^2}{\beta}\,\frac{\mathbb E[Z_j\mid\mathcal E]}{J}.
                                                                      \tag{4}
$$
Here and below constants do not depend on $\alpha$.

To see the weights, count all internal transverse neighbor bonds over the enlarged section at each time. The discrepancy of the axes with the multiplier difference removed is bounded by a constant times a sum of at most $Cw$ face chords. These are the unit-width strips of TU §2 tiled by individual faces, including the time strip. Use the same list with one more face for the Hessian term $|1-U|$ of TP §2. Its squared-sum bound by Cauchy is $Cw$ times the sum of squared chords on that list. Each list has bounded multiplicity per face **up to repetitions across stages**. Even if one face occurs throughout a list, its count is at most $Cw$. For each occurrence add $1/(K(H+t)w)$ to its weight. There are at most $C K(H+t)$ lists per section, so each section contributes total weight at most $C$. Each contributing face is either in the source plane (including the time rails there) or a longitudinal face of that section. It can receive weight from only boundedly many sections because the longitudinal positions are distinct within a tube and the transverse supports with their margins are separated between boxes. This proves both weight bounds. The sum of the random parts of the Hessian costs is bounded after conditioning by $C K(H+t)w^2\mathbb E[Z_j\mid\mathcal E]$. The temporal and deterministic cutoff terms are as in TU (5), giving (4). The weights use only geometry. In particular the plaquette of a moving longitudinal link is not treated as exterior data.

Put $Y_j=\mathbb E[Z_j\mid\mathcal E]$. For some absolute $M,c_1>0$, every subset $I$ of boxes obeys
$$
  \Pr(Y_j>MJ\ \text{for all }j\in I)\le e^{-c_1 J|I|}.               \tag{5}
$$
Indeed for small fixed $a>0$, conditional Jensen gives
$\mathbb E e^{a\sum_{j\in I}Y_j}\le\mathbb E e^{a\sum_{j\in I} Z_j}\le e^{C J|I|}$.
For the second inequality use $|1-U_f|^2=2(1-\operatorname{Re}U_f)$ and TM138 (1) on an arbitrary subset of faces with coefficient $1/4$. To see the weighted version, include each face independently with probability $8a\sum_{j\in I}d_{jf}\le1$ and apply Jensen over the subset before taking the field expectation. The expectation of $2^{\#\text{selected}}$ is at most $\exp(8a\sum_{j\in I,f}d_{jf})$. Take $M$ sufficiently large. This argument uses the unconditional face moment on the stationary cylinder. It needs no tail estimate at arbitrary fixed boundary values.

## 3. Product densities in the presence of exceptional boxes

Call $j$ good when $Y_j\le MJ$. On these boxes (4) gives
$$
     \overline F_j\le\beta K c_0(1+C_0\sqrt\alpha)
$$
for sufficiently large sizes at fixed $\alpha$, since $H\le w/8$ and $H^2w^2\le\beta$. Conditional on $\mathcal E$, the matrix coefficient bound of TP (7) and the convex averaging of TU (6) then give
$$
 \|\mathbb E[\pi_n(W_j)\mid\mathcal E]\|
 \le \left(1+\frac{\lambda_n b}{J}\right)^{-J},\qquad
 b=\frac{rt}{(1+t/H)(1+C_0\sqrt\alpha)},\quad \lambda_n=n(n+2).
$$
Here $b\to\infty$ and $b/J\to0$. Thus the density on the group with respect to Haar differs from one in supremum norm by at most
$$
 \sum_{n\ge1}(1+n)^2(1+\lambda_n b/J)^{-J}
       \le C(1+3b/J)^{-J}
       \le C\exp(-(3-C_2\sqrt\alpha)rt)=:\delta.                    \tag{6}
$$
Use the matrix Fourier expansion, with one dimension factor for inversion and one for trace. After factoring out the $n=1$ term, $b/(1+3b/J)\ge1$ eventually, so a third binomial term gives a summable majorant. The last estimate uses $\log(1+x)\ge x-x^2/2$. These bounds do not assume class symmetry at the conditioning.

For every box, even a bad one, one can instead rotate just at zero with the same axes and no halo motion. Directly bounding each face second derivative by $4\beta$ gives $\overline F_j\le C\beta K$ for this different score. Thus its density differs from one by at most
$$
   \sum_{n\ge1}(1+n)^2(1+c\lambda_n r/J)^{-J}
                    \le C(1+r^{-3/2})=:B .
$$
Use the constant and third binomial terms and sum $(1+n)^2/(1+c n^6r^3)$ by splitting at $1/\sqrt r$. In (1), $B\le C(1+H^{3/2})$ eventually.

Let $k$ be the conditional density of the entire array and $D$ the number of bad boxes. Independence gives
$$
             \|k-1\|_\infty\le (1+\delta)^N(1+B)^D-1 .
$$
In taking the second norm of this bound it is essential to charge multiple bad boxes jointly. From (5), by expanding the product,
$$
  \mathbb E(1+B)^{2D}\le
       (1+((1+B)^2-1)e^{-c_1 J})^N .
$$
Since $J/(rH)=\beta K/H\to\infty$, $\log(2N)=o(rH)$ and $\log(1+B)=o(J)$, the second norm of $(1+B)^D-1$ is at most $e^{-c_1J/4}$ eventually. Here use $(x-1)^2\le x^2-1$ for $x\ge1$. Consequently
$$
  \left(\mathbb E\|k-1\|_\infty^2\right)^{1/2}
      \le C N e^{-(3-C_2\sqrt\alpha)rt}+C e^{-c_1J/4}               \tag{7}
$$
for $\alpha_0$ small enough. This also bounds the deviation in supremum norm of the unconditional density by averaging. In particular the Haar and true row norms on the observation space are uniformly equivalent with ratio tending to one.

## 4. Spectral projections

Take a unit vector $g\in\mathcal A_N$. Its conditional prediction from $\mathcal E$ differs from its Haar mean by at most (7) in second norm times its Haar norm. Its Haar mean is bounded the same way by centering. Conditioning down to the endpoint row $X_t$ and using reversibility gives the same bound up to an absolute factor for $\|P^t g\|_2$. On $E\le(3-\eta)r$, the multiplier is at least $e^{-(3-\eta)rt}$. Choose $\alpha=c_3\eta^2$ with $c_3$ small enough for $\alpha\le\alpha_0$ and $C_2\sqrt\alpha\le\eta/4$. For each fixed $\eta$, $rt\sim c_3\eta^2 rH$ and $\log(2N)=o(rH)$, proving (2). The starting size can depend on $\eta$.

The upper limit in (3) follows by (2) and then $\eta\downarrow0$. For the lower limit use TU (10) for the first character on any one box. Its hypotheses hold since $rw\to\infty$. This proves (3).

The rate in (2) concerns the projection of the indicated row functions. The measurement discards the relative configurations inside the sections and much of the spatial row. It cannot control arbitrary functions that also read the exterior. In particular a low eigenvector orthogonal to this array would escape the test. The two physical pressure uppers, vacuum simplicity and continuum identification remain separate.
