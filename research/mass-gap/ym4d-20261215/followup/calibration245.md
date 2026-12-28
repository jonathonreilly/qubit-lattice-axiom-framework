# CA245. What the pressure estimate forces along calibrated Wilson schedules

28 December 2026 UTC. Use [SD244 §§4–5](scalar244.md) and [CC245](critic245.md) on their stated inputs, including the unselected stationary-time then spatial limit at each coupling, with the same Wilson normalization, reflection hypotheses, period margins and mean estimate. No identification of the physical tuning is assumed. Write $c_*=9/2$. The following uses Lebesgue measure on an offset parameter, with no independence across scales.

## 1. Vanishing along a set of full logarithmic density

Take inverse spacings $m=j$ at integers $j\to\infty$, deterministic $B_j\asymp\log j$, and
$$
 \beta_j(c)=B_j+c L_j,\qquad 0<c<1,\quad B_j^{-a}\le L_j\le1,
                 \quad 0\le a<1/20 .
$$
For almost every **common** $c$, on a set of $j$ of logarithmic density one, the scalar atom is zero and at every fixed $K>0$
$$
              \sup_{0<r\le K/j}\Delta(r)\longrightarrow0.             \tag{1}
$$
The set works simultaneously for every allowed choice of the limiting laws and every raw-unit linear face test. The squared norm after any diverging wait tends to zero there by SD244. In particular no subsequence of **positive upper logarithmic density**, even chosen after seeing $c$, has a convergent strictly positive buffered return in these tests. On a full schedule where just one fixed positive-time return of $U$ of CC245 converges, $\Delta(1/j)\to0$ on the whole schedule, by (1) and CC245 §3. For an arbitrary prescribed sequence $B_j\to\infty$ without the logarithmic comparison, the conclusion (1) still holds on a deterministic sparse subsequence for almost every $c$.

Indeed $X_j(c)=|\kappa(\beta_j(c))-c_*|$ has integral at most $C\log^C(2B_j)B_j^{-b}$ for $b=\min(5/24,1/20-a)>0$ by SD244 (5). Start at sufficiently large $j_0$. For the logarithmic schedule
$$
      \int_0^1\frac1T\sum_{j_0\le j\le e^T}\frac{X_j(c)}j\,dc
               \le C\log^C(2T) T^{-b}.
$$
Sum on $T=2^k$. For almost every offset the averages then tend to zero on these dyadic values, hence on all $T$ by monotonicity of the numerator. For each such offset choose increasing $T_l\to\infty$ with the average $\le l^{-3}$ whenever $T\ge T_l$. Discard $j$ with $X_j>1/l$ on $T_l\le\log j<T_{l+1}$. Up to any $T$ in that interval the discarded harmonic weight, apart from the initial segment, is at most $l\sum_{j\le e^T,\,j\ge j_0}X_j/j\le T/l^2$. Thus $X_j\to0$ on the retained set of logarithmic density one. For the arbitrary schedule choose a subsequence with summable integrals directly. At its finite-curvature points SD244 gives no atom and $S\le\kappa$. The uniform [SC33.6](scalar33.md) floor near zero then gives (1). No differentiation of a remainder enters.

If instead a prescribed real tuning $m\mapsto\beta(m)$ is continuous on a half-line and tends to infinity, and convergence is required over that **entire** half-line, every convergent buffered raw-unit linear return vanishes without an offset exception. Take pressure-good $\beta$ in successive large intervals of width one by SD244 (5). The intermediate value theorem supplies inverse images on the actual tuning tending to infinity. Apply SD244 on those indices. A match along an independently chosen sparse set of spacings does not have this quantifier.

## 2. A moving pressure excess can recur for every offset

Here is a scalar comparison outside Wilson theory. It satisfies the scalar pressure tilt **inequality**, the one-sided mean expansion, the curvature envelope, the near-zero floor and the positive spectral cone. Each fixed $0<c<1$ has recurring physical drops at $\beta_j=\log j+c$. It tests those implications only. Its pressure majorant is not asserted to be a common partition function of the comparison fields.

Let $n=\lfloor\beta\rfloor$ be sufficiently large, $N$ the power of two with $N\le n<2N$, $k=n-N$, $x=\beta-n$. Take $0\le f\le1$ continuous, equal to one on $[-3,3]$ and zero off $[-4,4]$. Write $f_n(x)=f(Nx-k)$ and $b_n=\int_0^1 f_n\le8/N$. Define a convex majorant pressure $p$ on this tail by
$$
 p(\beta)=-c_*\log\beta+d_0/\beta+q(\beta),\qquad
 q'(n+x)=n^{-2}\int_0^x (f_n(s)-b_n)\,ds .
$$
Here $d_0$ is any fixed mean coefficient. Both endpoint values of $q'$ vanish. Thus $-\beta p'=c_*+d_0/\beta+O(n^{-2})$, and off integers
$$
 \beta^2p''=c_*+2d_0/\beta+(\beta/n)^2(f_n(x)-b_n).
$$
The lower is $c_*-O(1/n)$, also for the symmetric curvature at integers. The absolute defect has integral $O(1/n)$ per unit interval, which suffices for SD244 (5) including all its shorter windows. Call $\beta$ active when $|Nx-k|\le2$ and $1/N\le x\le1-1/N$. Then $f_n$ stays one within $1/(2N)$ of $x$.

Take $v=c_*-M/n>0$ with fixed sufficiently large $M$. The centered scalar field is independent centered gamma noise of shape $v$ and unit scale plus, at active couplings only,
$$
              \alpha g\sin G_y,\qquad \alpha=1/4,\quad g=e^{-\beta},
 \qquad \widehat C_G(Q)=h_g(Q)=\big[g^2+4\sum_i\sin^2(Q_i/2)\big]^{-1}.
$$
$G$ is an independent real centered stationary Gaussian on four-dimensional cube labels. One can cap each gamma variable at $\beta$ before centering. This decreases its centered exponential moments and changes its variance by $O(e^{-\beta/2})$. Indeed shifting the capped variable to its original mean moves each value toward the shifted cap without crossing it. Subtract the tangent there from any convex exponential. The variance error follows by integrating the gamma tail. With this cap, restoring mean $-\beta p'$ even gives a nonnegative bounded field for large $n$.

For centered marks $F_y$ so defined and any real finite array $|u_y|\le1/2$ we have the precise scalar majorization
$$
 \log E e^{\sum_y u_y F_y}
 \le\sum_y [p(\beta(1-u_y))-p(\beta)+\beta u_y p'(\beta)].             \tag{2}
$$
Indeed the noise costs at most $v[-\log(1-u)-u]$ per coefficient. On $[\beta/2,3\beta/2]$, $p''(s)\ge(v+1/n)/s^2$ by choosing $M$ large. Taylor integration leaves at least $2u^2/(9n)$ after noise. At an active coupling and $|u|\le1/(4n^2)$ the segment stays inside the plateau, so an additional $u^2/2$ is available from the $n^{-2} f_n$ term. For larger coefficients the deterministic cost $\alpha g|u|$ is already paid by $2u^2/(9n)$ for large $n$. For the small coefficients together the sine sum is a centered function of independent standard normals with gradient norm $\le\alpha\|u_{\rm small}\|_2$, since the Gaussian covariance matrix has norm $\le g^{-2}$ by Parseval. Its log exponential moment is at most $\pi^2\alpha^2\|u_{\rm small}\|_2^2/8$. To see this take independent standard normal vectors $X,Y$, use Jensen to subtract the value at $Y$ instead of its mean, and integrate the derivative along $X\sin t+Y\cos t$ for $0\le t\le\pi/2$. Jensen in uniform $t$ and independence of position and velocity give the displayed cost. This proves (2).

The active covariance density, writing $v'$ for the actual noise variance and $\sigma_g^2=\int h_g$, is
$$
 S(Q)=v'+\alpha^2 g^2 e^{-\sigma_g^2}
       \left(h_g(Q)+\sum_{\ell\ge3,\ \ell\ {\rm odd}}
                           h_g^{*\ell}(Q)/\ell!\right).                \tag{3}
$$
This follows from the Gaussian characteristic function. Convolution uses normalized Haar. The sum is bounded uniformly by Young's inequality since $\sup_g\|h_g\|_{3/2}<\infty$ in four dimensions, so the triple convolution is bounded and extra factors cost bounded first norms. Inactive density is just $v'$. Thus $c_*-O(1/n)\le S\le\kappa$ at large $n$, with no atom. For the cone use the Gaussian time lags of CC245 §7. Products of $\ell$ such lags multiply the nonnegative spectral weights, add energies and add spatial angles modulo $2\pi$. The bound $|\sin(p_i/2)|\le\sinh(E_{\rm latt}/2)$ persists by the triangle inequality for sine and superadditivity of hyperbolic sine on nonnegative arguments. Noise has only lag zero. This also gives coordinate monotonicity.

For every fixed offset in $(0,1)$ take $k=\lfloor Nc\rfloor$, $n=N+k$ and $j=\lceil e^n\rceil$. Then $x=c+O(e^{-n})$ and these couplings are active for all sufficiently large dyadic $N$. Here $g=e^{-c}/j$. In (3) the leading term $g^2 h_g$ on the diagonal at $r=s/j$ tends to $e^{-2c}/(e^{-2c}+4s^2)$ for $s=1,2$, and $\sigma_g^2$ stays bounded. Thus $\limsup_j\Delta(1/j)>0$ for every offset. This defeats an eventual pointwise conclusion from the indicated inequalities alone, while respecting the full logarithmic density assertion.

[Finite controls](calibration245.py) test the slope cancellation, plateau coverage, tilt budgets and diagonal contrast. This comparison was motivated by [AN34 §1](scalar34.md) and the pressure exception and frozen-sign controls of SD244. The additional input needed for an exceptional tuned subsequence is a bound on the actual physical-frequency drop or a matching condition extending beyond that subsequence. No statement here decides the interacting match, the unselected vacuum or the physical gap.
