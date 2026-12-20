# ES100. Entropy and a conditional square on the two opposite readings

20 December 2026 UTC. Same-lineage working argument on [OC99](opposite99.md) and [CG98](comparison98.md), input 71f722725. Independent review open. No framework premises.

Use one ordinary finite period-$B$ Wilson circle as in OC99, even $B\ge6$, even spatial side $s\ge8$, $V=s^3$, $\beta>0$. Take the full transfer $R=T/\|T\|$, $G_b=\log\operatorname{Tr}R^b$ for real $b\ge2$, $D_B=2G_B-G_{2B}$. Distinguish the terminal reading $G$ from log traces. In OC99 write $U=U_u=uA+W_u$, $G=U_\beta$, $Z$ for the other terminal reading, and $I_u$ for the integral with its original square-root tilt. Set
$$
 \delta_B=-B G'_B,\qquad
 0\le\delta_B\le\min\{B(G_{B-1}-G_B),\,2(G_{B/2}-G_B)\}.
$$
The bounds follow from convexity. At finite side all these derivatives exist by the summable positive transfer spectrum, omitting zero eigenvalues.

Use $\gamma=\gamma_\beta$ on the opposite reading and the ordinary posterior of OC99 (3),
$$
 f_g(z)=\sqrt{dP(Z\mid G=g)/d\gamma(z)},\quad
 \rho_u=E[|f_G\rangle\langle f_G|\mid U],\quad H_u=\sqrt{\rho_u}.
$$
The square root is an operator on $L^2(\gamma)$. Its Hilbert-Schmidt kernel gives a **probability** $|H_u(z,z')|^2\,d\gamma(z)d\gamma(z')$ with both marginals $P(Z\mid U)$. Indeed testing the first marginal against a bounded multiplication $M$ gives $\operatorname{Tr}M\rho_u$, and the second follows by symmetry. Define
$$
 m_u(z)=E[A\mid U,Z=z]-E[A\mid U],\qquad
 Q_u= E\iint |m_u(z)-m_u(z')|^2 |H_u(z,z')|^2\,d\gamma(z)d\gamma(z').
$$
All vector squares sum over the real coordinates of all starting links. The following bounds hold with natural logs and $S(\rho)=-\operatorname{Tr}\rho\log\rho$,
$$
 \boxed{\begin{aligned}
 G_B &\le \mathsf I(G;Z)\le S(\rho_0)=G_B+\delta_B,\\
 D_B-I_u &\le E S(\rho_u)
        \le \mathsf I(G;Z\mid U)+\delta_B-\tfrac16\int_0^u Q_w\,dw,\\
 \mathsf I(G;Z\mid U)+\tfrac16\int_u^\beta Q_w\,dw &\le E S(\rho_u),\\
 \int_0^\beta Q_w\,dw &\le 6\delta_B .
 \end{aligned}}                                                     \tag{1}
$$
At $u=\beta$ the posterior is pure. The two entropy comparisons supplement the factor two of OC99 (2), which can still be stronger when the remaining information is very small.

## 1. Normalization and entropy

Let $d=B/2$ and $L$ send a label function $v$ to $\int L_g v(g)\,d\gamma(g)$ using the seam vectors of OC99. Thus $LL^*=T$. The joint square-root density is the kernel of
$$
  C=(L^*T^{d-1}L)/\sqrt{\operatorname{Tr}T^B}
    =(L^*L)^d/\sqrt{\operatorname{Tr}T^B}.
$$
It is pointwise positive. In particular $\rho_0=C^*C$ has the nonzero spectrum of $R^B/\operatorname{Tr}R^B$, giving the displayed entropy. Testing $C$ against the two marginal square roots gives the affinity of the joint and product laws, at most $\|C\|=e^{-G_B/2}$. Jensen on the log likelihood gives $\mathsf I(G;Z)\ge G_B$. By OC99 (3),
$$
 D_B-I_u=-2\log E\sqrt{\operatorname{Tr}\rho_u^2}
      \le E[-\log\operatorname{Tr}\rho_u^2]\le E S(\rho_u).
$$
The last inequality is Jensen on the eigenvalues sampled with their own weights.

## 2. The loss between two precisions

For $0\le a<b<\beta$ we prove
$$
 E S(\rho_a)-E S(\rho_b)
 \ \ge\ \mathsf I(U_b;Z)-\mathsf I(U_a;Z)
                      +\tfrac16\int_a^b Q_w\,dw ,                    \tag{2}
$$
Here $U_w=wA+W_w$ and all expectations use one circle.

The Brownian bridge given $G$ is independent of the history and $Z$. The posterior of $G$ at $U=h$ is therefore proportional to its original law times the bridge density of $h$ given $G$. Differentiating its log in $h$ gives the centered score
$$
 \xi_j=((G)_j-h_j)/(\beta-u)-E[A_j\mid U=h].
$$
Here $(G)_j$ is coordinate $j$ of $G$. The subtracted term follows from independent Brownian increments given the history. We use
$$
 D_j=\partial_{h_j}\rho_u=E[\xi_j |f_G\rangle\langle f_G|\mid U=h].
$$
In particular for multiplication $M_j$ by component $m_{u,j}$ one has
$\operatorname{Tr}D_jM_j=\operatorname{Tr}\rho_u M_j^2=E[m_{u,j}(Z)^2\mid U=h]$.
Indeed conditioning the score again on $Z$ gives $m_{u,j}(Z)$ by the same increments. The path up to $u$ contains no further information beyond $U$, by Brownian bridging. Thus each finite compression of $\rho_u$ is a martingale. Its diffusion coefficients are the corresponding compressions of $D_j$ by Itô's formula, since the readings have identity quadratic variation. Equivalently subtracting the integral of the conditional drift $E[A\mid U]$ gives a continuous martingale of identity quadratic variation in the observation filtration. All differentiations on compact subintervals of $0<u<\beta$ follow from the Gaussian bridge with bounded signal and unit trace of the columns. At zero one can use the likelihood proportional to $\exp(h\cdot G/(\beta-u)-u|G|^2/[2\beta(\beta-u)])$, continuous at $(0,0)$.

In finite dimensions the negative entropy drift of such a matrix martingale with coefficients $D_j$ is
$$
 \tfrac12\sum_j \operatorname{Tr} D_j\mathcal L_\rho^{-1}D_j,\qquad
 (\mathcal L_\rho M)_{ik}=\ell(p_i,p_k)M_{ik},
 \quad \ell(x,y)=\frac{x-y}{\log x-\log y}
$$
in an eigenbasis of $\rho$ with eigenvalues $p_i$. Use the continuous equal-argument value and zero at a zero argument. Invert only on the positive support. This Hessian follows by differentiating $\log\rho$ using the resolvent integral, whose derivative on an entry multiplies by $\int_0^\infty [(p_i+t)(p_k+t)]^{-1}dt$. For self-adjoint tests $M_j$ the negative drift is at least
$$
 \tfrac12\sum_j\left\{
 2\operatorname{Tr}D_j M_j-\operatorname{Tr}\rho M_j^2
                     +\tfrac13\|[\sqrt\rho,M_j]\|_{HS}^2\right\}.     \tag{3}
$$
Complete the square against $\mathcal L_\rho$, then use
$\ell(x,y)\le(x+y+4\sqrt{xy})/6$. For positive arguments this is $\sinh t/t\le(\cosh t+2)/3$, $t=\tfrac12\log(x/y)$, by the power series. The arithmetic mean minus this upper bound is $(\sqrt x-\sqrt y)^2/3$. The same argument allows tests mixing the support and kernel since the logarithmic mean vanishes there.

### Finite approximation

Take increasing finite-rank eigenprojections $P_n$ of $\rho_0$ tending strongly to identity, including null directions as needed. Apply (3) to the trace-one matrix martingale
$$
 \Phi_n(\rho)=P_n\rho P_n\ \oplus\ \operatorname{Tr}((1-P_n)\rho),
$$
using coefficients $\Phi_n(D_j)$ and tests $P_n M_jP_n\oplus0$. The posterior law on $G$ is equivalent to its original law for every finite reading below $\beta$, so each finite support is constant. Stop before its least positive eigenvalue drops below a threshold. Let the threshold decrease to zero, using continuity on compact intervals, bounded finite entropy and nonnegative exact drift. This integrates the exact drift and hence its lower bound (3).

For any density matrix $\rho$, $\Phi_n(\rho)$ converges in trace norm to $\rho\oplus0$ on the enlarged space, and
$$
 S(\Phi_n\rho)\le S(\rho)+h_2(\operatorname{Tr}((1-P_n)\rho))
$$
with binary entropy $h_2$. Split each eigenvector into the projected vector and the erasure outcome. The entropy of this ensemble's mixture is bounded by the entropy of its weights, by diagonal Jensen on its Gram matrix. Use concavity of binary entropy for the splits. Also $E S(\rho_u)\le S(\rho_0)$ by diagonal Jensen in the $\rho_0$ basis and $E\rho_u=\rho_0$. Lower semicontinuity by Fatou on ordered eigenvalues now gives convergence of expected entropies at each endpoint. Compressed derivatives converge in trace norm, the tests strongly with uniformly bounded norms, and the matrix square roots in Hilbert-Schmidt norm. For the last claim use operator-norm convergence by continuous functional calculus, hence weak Hilbert-Schmidt convergence on the bounded unit sphere by testing finite ranks, and convergence of the squared norms, all equal to one. The right side of (3) therefore passes to the limit. Its expectation is dominated on $[0,b]$ by a constant depending on the finite geometry and $b$, since $\|D_j\|_1\le E[|\xi_j|\mid U]$. No infinite-dimensional Itô formula is required.

The integrated first two terms of (3) give $\tfrac12\int_a^b E|m_w(Z)|^2\,dw$. This equals the information difference in (2). Indeed the density of the reading with or without $Z$ specified solves the forward heat equation with diffusion $1/2$ and drift the corresponding posterior mean of $A$. The gradient of the log density ratio is the difference of the means. Differentiating the relative entropy and integrating by parts gives half the squared difference as in [RP95 §2](sparse95.md), with bounded signal in place of unit length. The commutator term gives exactly $Q_w/6$ by multiplication of the kernel. This proves (2).

Let $b\uparrow\beta$, dropping $E S(\rho_b)\ge0$. The mutual information tends to $\mathsf I(G;Z)$ by weak lower semicontinuity of relative entropy and data processing through the bridge. The difference with information at $u$ is $\mathsf I(G;Z\mid U)$. Taking $a=u$, or $a=0$ and $b=u$, proves (1) with the endpoint interpretations above.

## 3. Removing opposite links under the actual Wilson law

For each component $j$ of the starting signal choose a set $S_j$ of at most $k$ spatial links on the opposite seam, with unrestricted positions. One has
$$
 \boxed{\quad
 \int_0^\beta \sum_j E\operatorname{Var}\big(m_{w,j}(Z)
                \mid U_w,Z_{S_j^c}\big)\,dw
                      \ \le\ 6 e^{20\beta k}\delta_B .
 \quad}                                                              \tag{4}
$$
The sets may depend measurably on $(w,U_w)$, before inspecting $Z$. Only the cost of one such deletion per coordinate occurs. For a common deterministic set $S$ this also gives $\mathsf I(G;Z_S\mid Z_{S^c})\le3e^{20\beta k}\delta_B$ by subtracting the two Gaussian information derivatives. The variation estimate with a different deletion for each component is useful even where the latter bound is large for a single set.

Fix $u,U,j$ and write $z=(c,x)$, $c=z_{S_j^c}$. In this proof $m=m_{u,j}$ is scalar, $M$ its multiplier, $p(c,x)$ the conditional density of $Z$ and $p_c(x)$ its density given $c$, all against the respective Gaussian references. We claim
$$
  \rho_u((c,x),(c,y))
        \ \ge\ e^{-10\beta k}\sqrt{p(c,x)p(c,y)} .                  \tag{5}
$$
On these fibers take the kernel defined by the integral of $f_G(z) f_G(z')$ under the posterior of $G$. Divided by the marginal square roots it is the affinity of the laws of $G$ given the two readings of $Z$ at this fixed $U$.

Keep the temporal plaquette joining the two copies of each selected link. Delete instead the two outer temporal faces per link and the spatial plaquettes in both rows touching both the selected set and its complement. There are at most $2k+8k=10k$ deleted faces. Transport the second row by the joining temporal links. The retained spatial plaquettes entirely on the selected set are unchanged by this vertex gauge, the joining terms are simply dot products of the two copies, and the transformed prior is product Haar. Consequently all retained terms involving selected variables depend only on those two transported arrays. The selected reading $x$ is independent of $(G,U,c)$ in the deleted law. Use the actual seam frames here, with no extra unintegrated common gauge. The independent gauge representation has the same law after rotating the two rows together. Restoring the shifted Wilson weight multiplies by a factor between $e^{-20\beta k}$ and one, before normalization. Consequently the two posteriors of $G$ arise from a common probability $\pi$ by normalizing weights $a,b$ in that same interval, by conditioning the restoration factor. Their affinity is at least $e^{-10\beta k}$ since $\sqrt{ab}\ge e^{-10\beta k}\max(a,b)$ and $\max(\pi a,\pi b)\ge\sqrt{\pi a\,\pi b}$. This proves (5) almost everywhere in $(c,x,y)$ with the repeated exterior. Disjoint seam ends and the locality of the spatial action enter here.

On each fiber define the skew operator $K$ with kernel
$$
 K_c(x,y)=\sqrt{p_c(x)p_c(y)}\,[m(c,x)-m(c,y)].
$$
Its squared operator norm is the conditional variance $v(c)$ of $m$ on that fiber, by centering and using the orthogonal vectors $\sqrt{p_c}$ and $(m-E[m\mid c,U])\sqrt{p_c}$. Put $v=E[v(c)\mid U]$. Then $\|K H_u\|_{HS}^2\le v$ by the marginal identity. Using (5),
$$
 2e^{-10\beta k}v
 \ \le\ \operatorname{Tr} K^*[M,\rho_u]
 \ \le\ 2\sqrt v\,\|[M,H_u]\|_{HS}.
$$
Indeed expand the trace against the rank-one mixture for $\rho_u$ and integrate the fiber kernels. This gives the squared difference of $m$ times $\sqrt{p_c(x)p_c(y)}\rho_u((c,x),(c,y))$, integrated against product references in $c,x,y$. Boundedness of $m$ and Cauchy justify the integration, without restricting an arbitrary almost-everywhere kernel to a null diagonal. The upper follows from $[M,\rho_u]=[M,H_u]H_u+H_u[M,H_u]$ by trace Cauchy and skew adjointness of $K$. Squaring after cancellation, including $v=0$ by inspection, and summing proves (4).

## 4. What vanishes and what would still be needed

At each fixed $\beta$ the integral of $Q_w/V$ tends to zero, taking space first then even $B\to\infty$, by the second bound on $\delta_B$ and the decreasing spatial pressure limit as in [WP99 §5](winding99.md). Indeed at fixed integer $b\ge2$ spatial tiling at side $l$ gives a log partition error per site $O_\beta(b/l+bl/s)$ from the deleted faces and fringe. The norm pressure has a limit too since $0\le G_b\le G_2\le C_\beta V$ by the bounded action and the constant trial vector. Thus $(bV)^{-1}\log\operatorname{Tr}T^b$ approximates $V^{-1}\log\|T\|$ uniformly within $C_\beta/b$. At fixed side the sum of the integrals of $Q_w$ over dyadic periods starting at an even $B\ge 6$ is bounded by $12G_2$ before division by $V$, by telescoping. This controls changes between two linked draws of the opposite label. For independent posterior draws the analogous integrated price on $[u,\beta]$ would be $4\mathsf I(G;Z\mid U)$.

For instance a lower comparison
$$
 \int_u^\beta Q_w\,dw\ \ge\ 2\kappa\int_u^\beta E|m_w(Z)|^2\,dw
$$
with $\kappa>0$ independent of the sizes at fixed coupling and fixed $u>0$ would give $\mathsf I(G;Z\mid U)\le3\delta_B/(2\kappa)$. Along arbitrarily small such fixed precisions this would imply zero residual by OC99 and the Gaussian capacity bound $\mathsf I(U;Z)\le u E|A|^2/2$. This lower comparison is **open**. A diagonal state in a finite label basis gives $Q=0$ for every multiplier, even one with positive variance. For a strictly positive two-label example mix equally the rank-one states of $(\sqrt{1-\epsilon},\sqrt\epsilon)$ and its reversal. The marginal is uniform, and for the multiplier $(1,-1)$ the squared commutator tends to zero as $\epsilon\downarrow0$ while the variance stays one. This is a test of the proposed comparison on abstract states only. The Wilson kernel, spatial locality and the actual multipliers would have to enter a proof. No physical exponential rate, matched construction or vacuum uniqueness follows.


## 5. An entire strip and logarithmically many deletions

One can resample the **whole** opposite reading with a common pair of surrounding readings. This also gives a stronger estimate for the unconditioned choice of deletions in (4). Write $B=2d$, take integers $w\ge1$, $2\le l<d-w+1$, and put
$$
 P=L^*L/\|T\|,\qquad
 \mathcal R_w=(Y_{d-w},Y_{d+w}),\qquad
 C_w=\frac{w(G_l-G_B)}{d-w+1-l}.
$$
Here $Y_i$ are the seam labels on the length-$B$ circle with kernel $P$ and reference $\gamma$, so $Y_0=G$, $Y_d=Z$. For $Z'$ drawn independently from $P(Z\in\cdot\mid\mathcal R_w)$ given the two surrounding labels, the following hold
$$
 \begin{aligned}
 \int_0^\beta E|m_u(Z)-m_u(Z')|^2\,du
 &=2\int_0^\beta\sum_j E\operatorname{Var}(m_{u,j}(Z)\mid U_u,\mathcal R_w)\,du\\
 &\le 4\mathsf I(G;\mathcal R_w\mid Z)\le8 C_w.                     \tag{6}
 \end{aligned}
$$
The same upper holds if any fixed portion of $Z$ is retained and the rest resampled given that portion and $\mathcal R_w$, by reduction of conditional variance. This includes an independent mask with arbitrary retention probabilities. The two surrounding labels are still shared.

Indeed generate the terminal sum readings on all seams with independent common Haar vertex gauges on each seam and independent Gaussian noises. Integrating the time links and gauges with the endpoint likelihoods replaces each crossing by $|L_{Y_i}\rangle\langle L_{Y_i}|$ as in OC99. This gives the product of the $P$ kernels divided by $e^{G_B}$. Separate common gauges at disjoint seams can be absorbed by the row gauges. In particular the starting signal and the two opposite readings have their original joint law. Use the starting Brownian path for $U_u$, conditionally a bridge given $G$ independent of all other labels.

The kernel $P$ is positive semidefinite, pointwise positive, of norm one and has the same nonzero spectrum as $R$. Set $q_j=\mathsf I(Y_1;Y_j\mid Y_0)$. Then [IC94 (2)](incident94.md) gives
$$
 q_j\le (G_l-G_B)/(j-l)\qquad(l<j<B).
$$
For clarity, opening at $Y_0$ gives monotonicity in $j$. On the path from $0$ to $B-l$, replace the return kernel of length $l$ by the product of the square roots of the actual single-label densities at its ends. This trial has normalizer at most one by the norm bound. Positive-kernel diagonal Cauchy and Jensen against each marginal give divergence at most $G_l-G_B$. The Markov trial pays at least $\sum_{j=l+1}^{B-1}q_j$ by the chain rule, since each added label contributes at least its information with the first given the previous one. The Gaussian reference poses no integrability issue at fixed geometry. The log of $P$ has at most linear growth in the two label norms by the bounded link sums.

Starting from $Z$, add the labels at distance $k=1,\ldots,w$ on both sides, one at a time. The information each adds about $G$ is at most $q_{d-k+1}$. Indeed its immediate inner neighbor and $G$ together separate it from the other earlier labels. Conditioning on these earlier labels in addition to the inner neighbor therefore subtracts a nonnegative information. The resulting bound is $\mathsf I(G;\mathcal R_w\mid Z)\le2 C_w$.

Given $\mathcal R_w$, the outer labels including $G$ and its bridge are independent of $Z$. Moreover
$$
 E[A\mid U_u,\mathcal R_w,Z]
 =\frac{E[G\mid U_u,\mathcal R_w,Z]-U_u}{\beta-u}
 =E[A\mid U_u,\mathcal R_w]\qquad(u<\beta).
$$
The outer equalities follow by independent future noise increments given the signal and other seam data. Thus the integral of the squared difference of the predictions from $(U_u,\mathcal R_w)$ and $(U_u,Z)$ is $2\mathsf I(G;\mathcal R_w\mid Z)$, by subtracting the information derivatives of §2 for the labels $(\mathcal R_w,Z)$ and $Z$. Projecting the latter prediction onto $(U_u,\mathcal R_w)$ can only reduce this error. This proves (6).

### Remove the surrounding labels on chosen fibers

Take $w=1$, $2\le l<d$ and write $\alpha_k=2\Phi(-2\sqrt{\beta k})$ with $\Phi$ the standard normal distribution function. For the sets in (4),
$$
 \boxed{\displaystyle
 \int_0^\beta\sum_j E\operatorname{Var}(m_{u,j}(Z)\mid U_u,Z_{S_j^c})\,du
             \ \le\ \frac{4(G_l-G_B)}{\alpha_k(d-l)} .}              \tag{7}
$$
To prove this fix $u,U_u,j$ and the exterior $c$ as in §3. Given $\mathcal R_1=r$ as well, the conditional distribution of $x=Z_{S_j}/\sqrt\beta$ is a mixture of unit Gaussians with means of length at most $2\sqrt{\beta k}$. Indeed the neighboring readings may share rows, but they use separate noises. The selected noises remain independent conditional on the raw links, all gauges and the given data. Two unit Gaussians with means separated by $D$ have overlap $2\Phi(-D/2)$ by bisecting the line of centers and integrating each smaller half. Integrating independent choices of their means and using concavity of the minimum shows that any two of the conditional mixtures have common mass at least $\alpha_k$.

Let $K$ map functions of $x$ to their conditional expectations given $r$ on this fiber. Its adjoint conditions in reverse. The positive self-adjoint Markov operator $K K^*$ on $r$ contracts oscillation by at least the factor $1-\alpha_k$ in the sense $\operatorname{osc}(K K^*g)\le(1-\alpha_k)\operatorname{osc}g$, by the common mass bound and averaging. Hence its norm on centered second moments is at most $1-\alpha_k$. Indeed for bounded centered $g$, the supremum norm of its $n$th iterate is at most $(1-\alpha_k)^n\operatorname{osc}g$ by stationarity. The spectral theorem excludes any spectral mass of $g$ above this bound on the spectral radius, and bounded centered functions are dense. Thus the variance of $m_{u,j}$ given $U_u,c$ is at most $\alpha_k^{-1}$ times the average variance given $U_u,c,r$ by total variance. Discard $c$ in this last conditioning after averaging and sum in $j$. Now (6) with $w=1$ gives (7).

The fiber argument also allows a different adaptive reveal order for each coordinate, stopping with at most $k$ links hidden. Include the choices in the transcript conditioned on in (7). Each decision must use only $U_u$, independent coins and revealed values. For each fixed coin outcome and reveal transcript the unrevealed law is the same conditional law as for the corresponding fixed set, since the decisions depend only on what was disclosed. Conditioning on that transcript is dropped before using (6).

At fixed $\beta$ take $l=\lfloor d/2\rfloor$ for large $d$. The upper in (6) divided by $V$ is $o(w/B)$ for $1\le w\le d/4$ after space first, then $B\to\infty$. Since $\alpha_k^{-1}\le C(1+\sqrt{\beta k}) e^{2\beta k}$ by integrating the normal density on an interval of length $(1+2\sqrt{\beta k})^{-1}$ beyond its threshold, (7) divided by $V$ tends to zero even at
$$
               k=\left\lfloor
                  \frac{\log B-\frac12\log\log B}{2\beta}
                 \right\rfloor .
$$
This includes every choice of those positions. It allows information encoded jointly over much larger sets. Neither inequality proves contraction to independent posterior samples.

### A hidden sign that survives

On a different label space with standard normal reference in dimension $n$, use the positive kernel proportional to $\sum_{\sigma=\pm1} e_\sigma\otimes e_\sigma$, normalized at its top, with $e_\sigma(y)=\exp(\sigma\sum_i y_i-n)$. The two functions have unit norm and inner product $e^{-2n}$. Each sign change of the bond labels around the circle costs that factor, and conditional on the signs the readings are independent unit Gaussians with coordinate means equal to the sum of the two adjacent signs. This realizes the starting Brownian channel at terminal precision one. At fixed even $B$, as $n\to\infty$, only the two constant words retain positive probability. Both opposite readings recover the common fair sign with vanishing error by the sign of the coordinate sum. Thus their information tends to $\log 2$, bounded above by the entropy of the bond list and below by that of the two decoded signs in the limit. But $G_l-G_B\to0$ since the only other positive normalized eigenvalue is $(1-e^{-2n})/(1+e^{-2n})$. The conditional redraw (6) tends to zero and the independent redraw has integrated cost tending to $4\log 2$. This rules out a size-uniform comparison under these abstract kernel assumptions. The effect is subextensive and the model is nonlocal.

[Exact controls](entropy100.py) and [output](ENTROPY100.txt) test the positive label factorization, opposite pairs, commutator and variance obstruction. They do not justify any infinite limit.
