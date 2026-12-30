# AR290. A single compact row and the sum of all conditional link losses

30 December 2026 UTC. Working proof building on [BD289](bond289.md). [Finite diagnostics](angular290.py). Same-lineage review only. No empirical input.

## 1. The Wilson estimate

Use pure isotropic four-dimensional Wilson SU(2), probability Haar, cost $\beta(1-\operatorname{Tr}U_p/2)$ per positive face, spatial side $s\ge4$ periodic, $\beta\ge1$. Keep both spatial half weights $M_0=e^{-S/2}$ and the time-link integration. On invariant functions the latter can be removed by carrying the next row into the first frame. Denote the transfer divided by its true top by $R$, with positive levels $1=\rho_0\ge\rho_1\ge\cdots$ on invariants.

Use $h=\Omega$ the positive unit Perron vector, or $h^2(x)=R^j(x,x)/Z_j$ on the ordinary period $j\ge2$, $Z_j=\operatorname{Tr}R^j$. Put $b=M_0h$ and $B=\langle h,Rh\rangle$. On one pair the density is proportional to
$$
 b(X)b(Y)\exp(\beta\sum_e X_e\cdot Y_e).
$$
Write $P$ for the conditional operator of the second row given the first, with levels $\sigma_i$ on invariants. Its stationary marginal is $h Rh/B$ against Haar. For Perron endpoints it is the true Markov transform of $R$. The periodic choice gives a different operator.

Let $K_r$ be normalized convolution by $\exp(r x\cdot y)$ on every unit three-sphere independently. For $r\ge\beta$ there is a positive Markov convolution $Q_r$ with $K_r Q_r=K_\beta$. Insert one row $z$ by disintegrating this product. Its density and predictions are
$$
 p_r=\frac{(K_rb)(Q_rb)}{\langle b,K_\beta b\rangle},
 \qquad F_r=\frac{K_r(b f)}{K_rb}.
$$
There is no power of the one-link normalizer in these quotients. Write $D_r(F)=\sum_e E_{p_r}\operatorname{Var}_{p_r}(F\mid z_{\ne e})$. Every summand resamples a whole link at its actual conditional law. For every invariant $f$,
$$
 \boxed{\quad
 \int_{\beta^2}^{2\beta^2} D_r(F_r)\,\frac{dr}{r}
 \le C(1+\beta)^C e^{2\beta}
          \big(\|f\|^2-\|P f\|^2\big),\qquad
 \|P f\|^2\le\|F_r\|_{p_r}^2\le\|f\|^2 .\quad}                    \tag{1}
$$
The unmarked norms use the stationary marginal of $P$. The constants do not depend on side, period or the number of links. The covariance version of the second inequality holds for any family by testing combinations.

For the [UV235 §1](outside235.md) tuning $\beta/\log m\to 11/(3\pi^2)$, take **Perron endpoints**, any centered unit survivor $u=P^w v/\|P^w v\|$ at any integer wait $w\ge0$, and put $f=P^M u$, $M/m\to A>0$. Then
$$
 \int_{\beta^2}^{2\beta^2} D_r(F_r)\,\frac{dr}{r}
 \le m^{-1+22/(3\pi^2)+o(1)}(1-\|P^M u\|^2).                      \tag{2}
$$
Indeed $(1-x)x^M\le(1-x^M)/M$ for $0\le x\le1$, applied to $P^2$. On the whole band $\rho_i\ge e^{-C_0/m}$, (1) for unit $f$ already has right side $m^{-1+22/(3\pi^2)+o(1)}$. These are simultaneous quadratic form inequalities into the integral of row spaces. They do not choose a common favorable $r$ for arbitrarily many separate vectors. They leave open a mode predicted almost perfectly after deleting *any one* link.

## 2. Radial factorization and the full heat

Let $L_{r,e}$ be the nonnegative one-link gradient operator for $p_r$ with the other links fixed, using the unit round metric. Define the form sum and increasing invariant levels, including zero,
$$
 A_r=\sum_e\left(\sqrt{r^2+1+15\beta+L_{r,e}}
                      -\sqrt{r^2+1+15\beta}\right),\qquad
 \nu_i(r)=\lambda_i(A_r).
$$
On a fixed finite row each density is smooth positive. Comparing the forms $\lambda/(a+\lambda)$ to Haar by their infimum formula in §4 and integrating gives comparison of the sum to the corresponding free sum up to finite density ratios. Here one uses $\sqrt{d+\lambda}-\sqrt d=\pi^{-1}\int_d^\infty\frac{\lambda}{a+\lambda}\frac{\sqrt{a-d}}a\,da$, $d>0$, by elementary integration. Hence compact resolvent and finite heat for positive time follow from the free spherical harmonics. One can take min-max over a countable smooth core averaged over gauge. Continuity of the positive density in uniform norm gives local comparison and measurability by the same infima. The different $L_{r,e}$ need not commute.

For every finite prefix and either choice of endpoint one has
$$
 \sum_{i<k}-\log\sigma_i\ \ge\ \int_\beta^\infty\sum_{i<k}\nu_i(r)\,\frac{dr}{r}.
                                                                         \tag{3}
$$
Put $d\alpha=\beta\,dr/r^2$, a probability. For the periodic choice at $j$,
$$
 \boxed{\quad \log Z_j-j\log B\le
   \int_\beta^\infty \log\operatorname{Tr}_{\rm inv}
                 e^{-j(r/\beta)A_r}\,d\alpha .\quad}                  \tag{4}
$$
The inequality holds for Perron endpoints too. In (4) the same spectral weights can instead be kept through all radii, yielding the stronger upper $\log\sum_i \exp[-j\int \nu_i(r)dr/r]$. The small-$\lambda$ coefficient of the scaled one-link function $(r/\beta)(\sqrt{r^2+1+15\beta+\lambda}-\sqrt{r^2+1+15\beta})$ is $(1+O(1/\beta))/(2\beta)$ uniformly over the radii. No added coordinates, tail subtraction, or power of the volume enters (3)–(4).

For clarity, the passage from $\sigma$ to $\rho$ can be made before any differentiation. Let $\phi_i$ denote the orthonormal Haar eigenvectors of $R$. Compress $P$ to the span of $\phi_i/h$, $i<k$. With the common mass $B$ restored, the metric matrix is $H_{il}=\int\phi_i\phi_l Rh/h$ and the bilinear matrix is $\operatorname{diag}(\rho_i)$. The determinant of the orthonormalized compression is at most $\prod_{i<k}\sigma_i$ by min-max. Thus $\sum_{i<k}(-\log\rho_i+\log H_{ii})\ge\sum_{i<k}-\log\sigma_i$ by Hadamard. Average prefixes using decreasing weights $w_i=\rho_i^j/Z_j$ and Jensen, with $\sum w_i H_{ii}=B$ by the diagonal formula. At fixed row $Rh/h$ is bounded above and away from zero. Finite energy follows from $j\ge2$ and trace class. For Perron endpoints $P$ already has the desired spectrum. Subtract $j$ times the resulting energy lower from the entropy of $w$ and apply the scalar Gibbs inequality, once after integrating the levels or once at each radius. This proves (4) given (3).

For Perron endpoints (3) with $k=2$ directly gives $-\log\rho_1\ge\int\nu_1(r)dr/r$. For the periodic endpoint at $j=pM$, integer $p\ge2$, the same excited-weight division as [BD289 (6)](bond289.md) gives
$$
 -\log\rho_1^M\ge \frac{p-1}p M\int_\beta^\infty\nu_1(r)\frac{dr}r
                              -\frac{\log Z_M}{p}.                     \tag{5}
$$
Indeed after dropping $-\log B$ and dividing by $(Z_j-1)/Z_j$, the mean excited energy is at least the integral and at most $\log[(Z_M-1)/(Z_j-1)]/((p-1)M)$ by Jensen. The long period there absorbs this last price. No lower bound on the surviving weight was used.

## 3. A positive factor for every radius

We give details because fractional powers of an arbitrary positive kernel need not preserve pointwise positivity. Compare the extension energy of Mateusz Kwaśnicki and Jacek Mucha, [§3.1, Theorem 3.1 and proof of (3.3)](https://arxiv.org/pdf/1707.02475#page=6). There the equation is a string equation with a locally integrable nonnegative weight and the variation has zero boundary value. Here we compute the specific half-line resolvent. This is related to the infinite divisibility of the spherical von Mises–Fisher kernel studied by Hartman, Watson and Kent. No divisibility theorem is required.

On harmonics of degree $k$ the one-link multiplier of $K_r$ is $I_{k+1}(r)/I_1(r)$. Indeed the zonal harmonic is $\sin((k+1)\theta)/((k+1)\sin\theta)$ and Haar angular density is proportional to $\sin^2\theta$. Integration by parts gives the stated modified Bessel ratio. For $\lambda=k(k+2)$ put
$$
 y_\lambda(x)= I_{\sqrt{1+\lambda}}(r e^{-x})/I_{\sqrt{1+\lambda}}(r),
 \qquad m_r(\lambda)=-y_\lambda'(0),\qquad
 J_r(\lambda)=m_r(\lambda)-m_r(0).
$$
Use the same definition for real $\lambda\ge0$. The Bessel equation gives $-y_\lambda''+(1+r^2e^{-2x}+\lambda)y_\lambda=0$ on $x>0$, with value one at zero and exponential decay at infinity. For the Dirichlet half-line operator $D=-\partial_x^2+1+r^2e^{-2x}$ the difference is $y_\lambda-y_0=-\lambda(D+\lambda)^{-1}y_0$. Green's formula and the spectral measure of $y_0$ give
$$
 J_r(\lambda)=\lambda\langle y_0,y_\lambda\rangle
              =\int_{[1,\infty)}\frac{\lambda a}{a+\lambda}\,d\mu_r(a),
 \qquad m_r'(\lambda)=\int_0^\infty y_\lambda(x)^2\,dx
                 \ge\frac1{2\sqrt{1+r^2+\lambda}}.                    \tag{6}
$$
The derivative follows by the same identity at two parameters. The lower uses $y_\lambda\ge e^{-\sqrt{1+r^2+\lambda}x}$ by the maximum principle. All measures may be integrated in $r$ since the potential is locally norm-continuous and $y_0$ continuous in $L^2$.

The derivative in $\log r$ of the logarithm of the multiplier is $J_r(\lambda)$. The multiplier tends to one at infinity by concentration at the identity. Thus for $\beta\le r_1<r_2$ the multiplier ratio at $r_1$ over $r_2$ is $\exp[-\int_{r_1}^{r_2}J_u(\lambda)\,du/u]$. It defines a probability convolution. Indeed $\lambda/(a+\lambda)$ is $I$ minus the exponential-time spherical heat $a/(a-\Delta)$. Truncate the integral of rates $a\,d\mu_u\,du/u$ to finite mass, exponentiate as a compound Poisson average, then pass to a weak limit on the compact group. The harmonic coefficients determine that limit. Take $r_1=\beta,r_2=r$ and multiply over links for $Q_r$. All factors commute with the vertex action. Here the convolution factors are independent, while the weighted row is not a product.

## 4. Loss for the single intermediate row

Set $g=K_rb$, $l=Q_rb$, $N=\langle b,K_\beta b\rangle$, $H=\sqrt{p_r}$. Differentiate in $\log r$ so $g,g F_r$ evolve by $+\sum_e J_r(-\Delta_e)$ and $l$ by its negative. For smooth real $f$, the derivative of $\|F_r\|^2_{p_r}$ is the sum and integral with weights $a\,d\mu_r(a)$ of
$$
  N^{-1}\int l(x)g(y)(F_r(x)-F_r(y))^2\,dx\,U_a(x,dy),
 \qquad U_a=a/(a-\Delta_e).
$$
Indeed this follows by expanding the derivative of $l(g F_r)^2/g$ and using symmetry. Differentiation on compact radius intervals holds on smooth data by (6), $J_r(\lambda)\le\lambda\|y_0\|^2$, and harmonic expansion. By reversal and arithmetic-geometric mean the displayed expression is at least twice
$$
 \mathcal J_a(F)=\tfrac12\int H(x)H(y)(F(x)-F(y))^2\,dx\,U_a(x,dy)
$$
at $F=F_r$. No independence of the other links was used.

In one link $\operatorname{Hess}\log b\ge-5\beta I$. Indeed $b$ contains the full spatial weight (four staples), times either a positive mixture of linear exponentials with field norm at most $\beta$ by the Perron equation, or the square root of a positive mixture with fields of norm at most $2\beta$ by exposing the two incident times. The logarithmic Hessian of an integral adds a positive covariance. The same lower holds after convolution by mixtures of isometries, and hence for $\log H$. Thus $\Delta_e H\ge-15\beta H$ and
$$
 q=(U_a H)/H\ge q_0=a/(a+15\beta)
$$
by positivity of the resolvent. There is an exact variational identity
$$
 \mathcal J_a(F)=\inf_v\int p_r\big[q(F-v)^2+(q^2/a)|\nabla_e v|^2\big].
$$
In fact put $G=U_aH$, $u=Gv$. Integration by parts gives $\int (u^2+|\nabla_e u|^2/a)=\int GH v^2+G^2|\nabla_e v|^2$. Completing the square in $u$ yields $\int GH F^2-\langle HF,U_a HF\rangle$, as required.

Replace $q$ by $q_0$ in this infimum. Minimizing by spectral calculus for $L_{r,e}$ gives the lower multiplier
$$
 \frac{q_0\lambda}{a+15\beta+\lambda}
 =\frac{15\beta+\lambda}{a+15\beta+\lambda}-\frac{15\beta}{a+15\beta}.
$$
Integrating by (6) yields $m_r(15\beta+\lambda)-m_r(15\beta)$, bounded below by the square-root difference in $A_r$. In particular
$$
 \partial_{\log r}\|F_r\|_{p_r}^2\ge2\langle F_r,A_r F_r\rangle_{p_r}.   \tag{7}
$$
At $r=\beta$ the prediction is $Pf$ and at infinity it tends to $f$ in the stationary marginal, by the approximate identity and the harmonic limit for $Q_r$. Equivalently one has the conditional projections of $f(X)$ from the chain $X,z,Y$. This proves the norm assertions. For (3) take the first $k$ orthonormal $P$ eigenvectors. Their prediction Gram goes from $\operatorname{diag}(\sigma_i^2)$ to the identity. Orthonormalizing by the inverse Gram square root in (7) bounds the derivative of its log determinant below by $2\sum_{i<k}\nu_i(r)$, proving (3). The factor two cancels. No exchange of a spectral ordering and an integral of eigenfunctions is needed.

## 5. Paying once for all link conditionals

Fix $\beta^2\le r\le 2\beta^2$. We prove a lower $c(1+\beta)^{-C}e^{-2\beta}$ on **each conditional** one-link gradient gap of $p_r$, independent of the other links. Direct comparison with Haar using the oscillation of the full potential loses the exponent.

Both $b$ and any partial convolution of it as above have one-link log Lipschitz constant at most $5\beta$ in chord distance. This follows from the fields in §4 and isometric averaging. Convolving a bounded number of coordinates by $K_r$ then changes a value by at most a fixed factor in either direction. Indeed for a single centered draw at chord distance $d$ from its pole the exponential moment $E\exp(5\beta d)$ is bounded. The radial measure is proportional to $d^2(1-d^2/4)^{1/2}e^{-rd^2/2}\,dd$ on $[0,2]$. Scale by $\sqrt r$ and integrate the denominator up to one in the scaled coordinate. Jensen gives the inverse comparison too.

For a given link $e$ with variable $x$ omit the convolutions in $K_rb$ on that link and all links sharing a spatial plaquette with it. There are at most thirteen omissions. Now the four spatial staples at $e$ are fixed. The result as a function of $x$ is
$$
   \exp(\beta U\cdot x)\,d_1(x),\qquad |U|\le4,
$$
where $\log d_1$ extends to a convex function with slopes of norm at most $\beta$ on the unit ball. Indeed this holds for the mixture or square root in §4, and integration in the remaining variables preserves log convexity and the slope bound by Hölder and pointwise comparison. In the *other* factor $Q_rb$ insert one convolution $K_{r,e}$. Its cost is again bounded. The product $K_{r,e}Q_r$ equals $K_{\beta,e}$ times the untouched other $Q$ factors. This gives a second log convex $d_2$ with slopes at most $\beta$. All comparisons were on unnormalized densities and are uniform for every exterior.

Consequently the conditional law is within polynomial density factors of a mixture of probability densities proportional to $e^{a\cdot x}$ with $|a-\beta U|\le2\beta$. To see this take tangent planes of $\log(d_1d_2)$ on a sphere net of mesh $(1+\beta)^{-1}$ and polynomial cardinality. The maximum approximates the convex function from below to a fixed additive error by Lipschitz continuity. The sum of the exponentials is between the exponential of the maximum and the cardinality times that value. Normalize each component and then the mixture.

Every component has a uniformly bounded Poincaré constant. In polar coordinates about its field the radial weight $\sin^2\theta\, e^{|a|\cos\theta}$ increases then decreases (solve $2\cos\theta=|a|\sin^2\theta$). Compare the spherical mean at each radius with its value at the radial mode. Cauchy along the interval to the mode and integration on either monotone piece cost at most $\pi^2$ times the radial derivative integral. The angular variance uses the round two-sphere Poincaré constant $1/2$, and the angular metric contributes $\sin^{-2}\theta\ge1$ to the energy.

Two components with fields $a,d$ overlap in probability mass at least $c(1+\beta)^{-3}e^{-2\beta}$. In fact a unit $z$ exists with
$$
 \max\{|a|-a\cdot z,\ |d|-d\cdot z\}\le |a-d|/2\le2\beta .
$$
Minimize on the ball first. By linear minimax the value is the maximum over $t\in[0,1]$ of $t|a|+(1-t)|d|-|ta+(1-t)d|$, at most $2t(1-t)|a-d|$ at each $t$ by the triangle inequality. Lift the optimizing projection to the sphere orthogonally to both fields. On a cap of radius $(1+\beta)^{-1}$ there, both densities have the stated exponential lower up to a constant, using $|a|,|d|\le6\beta$. If the overlap is $\eta$, multiplying the squared difference of the two component means by $\eta$ bounds it above by twice the sum of component variances, by integration against the common subdensity. Average over two independent mixture indices. Total variance and the polynomial density comparisons now give the asserted one-link gap.

The multiplier in $A_r$ is increasing and at this lower level costs at least $c(1+\beta)^{-C}e^{-2\beta}$ after adjusting the polynomial, since $r\le2\beta^2$. The conditional kernel of $L_{r,e}$ consists of constants in $e$. Summing the form lower and integrating (7) proves (1), first for smooth data and then by $L^2$ contraction and density. This is where the number of links disappears. A separate estimate by the full variance loss for each link would have multiplied that loss by $3s^3$.

## 6. What a hidden state can still do

A concrete falsifier of the inference from small total conditional losses to vacuum simplicity is a noisy common bit. At size $n$ let a fair sign produce $n$ independent signs with error $1/4$. Under its row law let $f$ be the majority for odd $n$. Changing one bit can matter only when the other $n-1$ tie. Thus $D(f)\le n(\sqrt3/2)^{n-1}$ by the central binomial bound, while $\operatorname{Var} f=1$. Both the gapped and gapless alternatives can have this same row law. For instance use the reversible positive kernel with density $1+q f(x)f(y)$ relative to this row, with $q=e^{-1/m}$ or $e^{-1/m^2}$. On the sole positive centered mode the fixed physical interval ratios differ even though every conditional row loss agrees. This is a control for the last inference only.

The decisive heat input in (4) would be a right side strictly below $\log(10/9)$ at side $2M$, even $M$ and $M/m\to A\in(0,\infty)$. By [OR263 (1)](orbit263.md) that suffices for uniform loss on every larger cube. At $j/m\sim A\log L$ on the larger physical side $L=s/m\to\infty$ a bound $L^{\delta+o(1)}$, $\delta<1$, instead supplies [GA30.5](activation30.md) on its matching hypotheses. A zero-deleted massless free Bose field has order $(L/\log L)^3$ independent modes of bounded exponent there and fails the latter log heat upper. A single collapsing positive level by itself already defeats the fixed-aspect upper, and the right side of (5) cannot be uniformly positive in that case. These statements concern the required transfer consequences. They do not identify Gaussian actions with the angular interpolation.

**Decision.** Keep (3)–(5) for the full heat and the long preparation. On the stationary path, test a lower of order $1/m$ on the integral of $\langle F_r,A_r F_r\rangle$ for unit survivors after $M$ more steps whose squared norm is at least $1/2$. By (7) and the scalar estimate of §1 a fixed positive coefficient would already give uniform interval loss. Restrict to the small total conditional losses (2), without removing a mode on the basis of its overlap with chosen words. The common bit requires controlling collective motion. A uniform interacting lower, a matched nontrivial total construction and unselected vacuum uniqueness remain open. The physical passage needs stationary time, spatial volume at each cutoff, convergence of means and translated Grams on a total family at fixed physical times, then refinement as in [JS289 §1](joint289.md). No general-group conclusion follows.
