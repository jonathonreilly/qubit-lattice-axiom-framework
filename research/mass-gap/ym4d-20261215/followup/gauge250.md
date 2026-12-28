# GH250. Remove temporal gauge charges and bound the remaining conditional heat

28 December 2026 UTC. Four-dimensional isotropic pure SU(2), probability Haar, $\beta\ge2$, periodic spatial side $s\in8\mathbb N$, $V=s^3$, $N=3V$. Use the action $\beta(1-\operatorname{Tr}U_p/2)$ per face. Let $T$ on all spatial rows have kernel
$$
 e^{-W(x)/2-W(y)/2}\prod_{i=1}^N e^{\beta(x_i\cdot y_i-1)}
$$
where $W$ is the spatial action and the dot product is quaternion. Let $\Pi$ average the spatial vertex gauge group $\mathcal G=SU(2)^V$. The kernel commutes with $\Pi$ and is positive semidefinite by the exponential series. It has the same Perron root $\lambda$ as $T\Pi$ by strict kernel positivity and gauge invariance. The ordinary normalized Wilson heat is $Z_n=\operatorname{Tr}(T\Pi)^n/\lambda^n$ for integer $n\ge2$. No matching or empirical estimate is used.

## 1. An absolute upper on all unwanted gauge sectors

Use the unprojected trace $Z_n^u=\operatorname{Tr}T^n/\lambda^n$. For an absolute $c>0$ put $z=e^{-cn/\beta}$. Then
$$
 \boxed{\quad 1\le \frac{Z_n^u}{Z_n}
         \le \left(\frac{1+z}{(1-z)^3}\right)^V .\quad}           \tag{1}
$$
In particular the logarithmic cost is $O(Ve^{-cn/\beta})$ for $n\ge\beta$. This includes all dimensions, multiplicities and arbitrarily long waits. It is a statement about local gauge charges. The winding sectors of [CP247](attack247.md) are gauge invariant and are **not** removed.

Fix any cyclic array of rows $x_j$. Define the probability density on $\mathcal G$
$$
     p_j(g)=\frac{T(x_j,gx_{j+1})}{\int T(x_j,hx_{j+1})\,dh}.
$$
The denominator is precisely the projected kernel. Average the unprojected integrand over independent gauge changes $h_j$ at each row, preserving the trace. The increments $h_j^{-1}h_{j+1}$ are independent Haar up to the last, which is determined by ordered product one. Thus the ratio of averaged to projected integrands equals $(p_1*\cdots*p_n)(1)$, the density at the identity of the product of independent draws with the displayed laws. This identity retains all normalizers.

In an irrep with vertex dimensions $d_v\ge1$ the norm of each Fourier matrix is at most
$$
 \prod_v \left(\frac{I_{d_v}(6\beta)}{I_1(6\beta)}\right)^{1/2}
     \le \exp\left(-\frac{c}{\beta}\sum_v(d_v-1)\right).            \tag{2}
$$
Indeed, condition on the odd vertices. Each even vertex is then an independent quaternion with linear field of norm $\le6\beta$ from the six incident edges. A single such group integral gives a unitary times the scalar $I_d(H)/I_1(H)$ for field length $H$, using the SU(2) character $\sin(d\theta)/\sin\theta$ and Haar angle density $2\sin^2\theta/\pi$ as in [AR250 §6](all250.md). Use the continuous limit at zero. Taking norms gives the product on even vertices. Interchanging parities gives another bound on the **same matrix**. Take their geometric mean.

For completeness, $I_{\ell+1}(H)/I_\ell(H)$ for integer $\ell\ge1$ is the mean of $u$ in density proportional to $e^{Hu}(1-u^2)^{\ell-1/2}$ on $[-1,1]$. Expand the exponential and integrate even powers by the beta integral to obtain a constant times $H^{-\ell}I_\ell(H)$ for the normalizer, then differentiate the series. The mean increases in $H$ by its variance. It decreases in $\ell$ since weighting by $1-u^2$ decreases the expectation of the increasing function $|u|\tanh(H|u|)$ of $|u|$. At $\ell=1$, $1-Eu\ge c/H$ for $H\ge1$ by scaling $H(1-u)$, restricting the numerator to $[1/2,1]$ in the scaled variable and bounding the denominator by a gamma integral. Multiply the successive ratios to prove (2).

Fourier inversion on the compact product group bounds the absolute deviation of the identity density from one by
$$
 \prod_v\left(\sum_{d\ge1}d^2 z^{d-1}\right)-1 .
$$
The sum converges absolutely by (2), and equals $(1+z)/(1-z)^3$ per vertex. Integrate the upper and use the commuting positive operators for the lower of (1).

There is a level statement as well. On the isotypic space with these dimensions, the operator norm of $T/\lambda$ is at most the last exponential in (2). To see it, view $f(hx)$ as a function of $h$ on the gauge group, at almost every $x$. It is supported on the indicated Fourier type by the isotypic projector. At $hx$ the output $(Tf)(hx)$ is an integral over $y$ of the projected kernel times $\int p_{x,y}(g) f(hgy)\,dg$, by a Haar change of $y$. The latter contracts the group second norm by (2). Take the triangle inequality in the group norm then the $L^2(d x)$ norm and use $\|T\Pi\|=\lambda$. Haar invariance gives the original norms. There is no assumption of free gauge action or density bound on eigenfunctions.

## 2. Keep only the common directions in a short-range pressure calculation

Use [AR250 §§2–4](all250.md) on the **spatial Gibbs weight alone**, taking zero temporal fields in that proof. Multiply both mixture laws by $\int e^{-W(x)}dx$. This gives a finite submeasure $\alpha$ on directions $u=(u_i)_{i=1}^N$, all radii $K\beta$ with $K$ fixed sufficiently large, such that
$$
 e^{-\varepsilon-W(x)}\,dx\ \le\ 
    \int \prod_i\mu_{K\beta u_i}(dx_i)\,d\alpha(u)
          \ \le\ e^{-W(x)}\,dx,\qquad
 \varepsilon=CN e^{-c\beta K^{4/3}}.                               \tag{3}
$$
No stationary end or unknown Perron vector enters $\alpha$. In fact the $d=1$ case needs just the independent conditional face tails (4) there and the normalized spherical exit formula. This changes the prior from AR250. Insert (3) at every row of the **unprojected** trace. The log cost is between zero and $n\varepsilon$ by positivity. There is now one factor per spatial link, a one-dimensional ring conditional on the entire array of directions.

Here is a uniform finite-window computation of those factors. Fix $R\ge1$, $n\ge2R+3$, and for link $i$ and bond $j$ use the interval of rows $[j-R,j+1+R]$ lifted cyclically. Within this interval give each $X_t\in S^3$ its indicated base probability $\mu_{K\beta u_{ti}}$. Tilt the product by
$$
         \exp\left(\tau\beta \sum_{t\,:\,t,t+1\ {\rm in\ interval}}
                                (X_t\cdot X_{t+1}-1)\right)
$$
and normalize, using only consecutive pairs on the open interval. Denote expectation by $E_{\tau,i,j,R}$. Set
$$
 L_{ij,R}=\beta\int_0^1 E_{\tau,i,j,R}(X_j\cdot X_{j+1}-1)\,d\tau,\quad
 A_{n,R}=\int\exp\!\left(\sum_{i,j} L_{ij,R}\right)
                            \prod_{j=1}^n d\alpha(u_j),\qquad
 p_R=\lim_{b\to\infty} b^{-1}\log A_{b,R}.
$$
Hold $s,\beta,R,K$ fixed in this pressure limit. It exists since the summands lie in $[-2\beta,0]$ and have range $2R+2$. Removing the wrapping terms costs $O(\beta N(R+1))$, and cutting an open interval changes its log partition by at most that amount across a single cut. Add this constant for subadditivity and use the linear lower from the total mass of $\alpha$.

With $\theta=6/(K-2)<1$, uniformly over the directions,
$$
 \boxed{\quad \left|\log Z_n-(\log A_{n,R}-np_R)\right|
 \le V\log\frac{1+z}{(1-z)^3}
       +2n\varepsilon + C nN\beta\theta^R .\quad}                  \tag{4}
$$
In contrast to a comparison of ordered eigenvalues at different powers, the physical heat **period is unchanged**. The bulk free energy is subtracted with the same prior and the same range.

## 3. Conditional decay without a boundary term of order the spatial volume

At one site the conditional field is $K\beta u+\tau\beta(x_-+x_+)$, of length at least $(K-2)\beta$ even along a linear interpolation of either neighbor in the unit ball. For any chord-1-Lipschitz $f$, differentiating its expectation in a unit field direction gives a covariance at most $1-|E X|^2$ in modulus. Indeed the variance of each test is bounded by this number by independent duplication. In a field of length $H$, $1-|E X|^2\le 2E(1-u_0\cdot X)\le3/H$ for its unit axis $u_0$. The density of $y=1-u_0\cdot X$ is proportional to $e^{-Hy}\sqrt y\sqrt{(2-y)_+}$ on the positive half-line. The decreasing last weight lowers the gamma mean. The conditional influence in chord Lipschitz norm is therefore at most $3/(K-2)$ per neighbor.

For clarity, average one-site conditional updates uniformly on the interval of size $l=2R+2$, with the two exterior neighbors either fixed or absent. The vector of coordinate Lipschitz constants of an updated test after this averaging is bounded entrywise by
$$
 D\delta,\qquad D=(1-1/l)I+C_0/l ,
$$
where $C_0$ has $3/(K-2)$ at neighboring pairs and zero elsewhere. Updating a coordinate removes its old influence and transfers at most the indicated fractions to each neighbor. The two averaged update operators differ in sup norm on that test by at most $2/l$ times the sum of its endpoint constants. Their respective Gibbs laws are invariant. Telescope the iterates, noting that oscillation decays to zero since $\|D\|_1<1$. The difference of the two expectations is at most twice the sum of endpoint entries of $(I-C_0)^{-1}\delta$. For the central dot product the first $R$ powers of $C_0$ give zero there, and the remaining sum is $O(\theta^R)$. This is a Lipschitz estimate, without a small worst-case total variation influence.

Conditioning a ring on its exterior and averaging proves the same error for the central dot product. Now turn on **all** temporal interactions at once from $\tau=0$ to one. At zero the conditional ring partition is exactly one. The derivative of its log is the sum of the $\beta$ times dot-product-minus-one expectations on the ring. The preceding comparison bounds the error of replacing the log by $\sum_j L_{ij,R}$ by $C n\beta\theta^R$ per link. Opening the ring once and just discarding the seam would leave a much larger error. Multiply the pointwise comparisons before integrating the common directions. This bounds $|\log\operatorname{Tr}T^n-\log A_{n,R}|$ by $n\varepsilon+C nN\beta\theta^R$. Dividing the same estimate at length $b$ by $b$ and taking $b\to\infty$ compares $\log\lambda$ to $p_R$, since $T$ is compact with finite squared trace. Subtracting proves (4) using (1).

## 4. What survives the elimination

Let $\mathcal C_i$ be one conditional ring factor at full coupling. Put $D=\sum_j(1-u_{ji}\cdot u_{j+1,i})$. There are absolute constants such that
$$
 -C n/K-\beta D\ \le\ \log\mathcal C_i\
                 \le -(1-C/K)\beta D .                            \tag{5}
$$
For the lower use Jensen at zero interaction, where the mean is $a u_{ji}$ with $1-a^2\le 3/(K\beta)$. For the upper write $X_j=u_{ji}+\delta_j$. Expand the negative squared differences in the exponential and discard $-\frac\beta2\sum|\delta_j-\delta_{j+1}|^2$. The linear tilt has coefficients $b_j=\beta(u_{j-1,i}+u_{j+1,i}-2u_{ji})$, with $\sum |b_j|^2\le8\beta^2 D$. Its mean is $2\beta(1-a)D$. The Hessian of the single-site log normalizer is a covariance of operator norm at most $3/((K-4)\beta)$ along each tilt, by §3. Taylor's formula after factoring the independent expectations proves (5).

The size of the leading interaction therefore survives even though the conditional correlation length is bounded. A crude replacement by just the nearest-neighbor action spends order $nN/K$ already in the lower allowance. This is too expensive after the pressure subtraction at the intended fixed $K$.

At inverse spacing $m\to\infty$, $\beta\asymp\log m$, $L=s/m\to\infty$ and $s\le m^{b_0}$, take $n/m\sim C_*\log L$. For any fixed $a>0$ choose sufficiently large **fixed** $K$ then $R=\lceil C_a\log m\rceil$, with constants depending also on the running and side bounds. Equation (4) then costs $O(m^{-a})$ on the whole log heat. This leaves the absolute upper
$$
                 \log A_{n,R}-np_R\le L^{\delta+o(1)},\qquad 0\le\delta<1
                                                                    \tag{6}
$$
at exactly [GA30.5](activation30.md#limits-and-discrimination)'s period. The projection estimate (1) does not need a lower bound on $\beta/\log m$. The fixed cap in (3) does need the specified joint limit for this error budget by [BO250](cap250.md).

## 5. Controls, costs and decision

Even with no spatial interaction beyond a common binary label, a finite-range time model can violate (6). At each mode take independent fair labels at every row as the base. Weight an adjacent pair $u,v=\pm1$ by $1+r u v$, $r=e^{-g/m}$. The pressure is zero by the eigenvalues $1,r$, and the log excess is $\log(1+r^n)$. Extra conditionally independent coordinates with normalized product law give exactly zero range error. For modes $0<|j|_\infty\le L$, $g_j=2\pi|j|/L$, the sum is $\ge c(L/\log L)^3$ by the cube of [AR250 §6](all250.md). Taking $1+g_j$ passes (6) at $C_*>3$. A lone mode $g=1/m$ or $g=0$ costs at most $\log2$ in either case while its normalized retention after any wait tends to or equals one. These examples change the law and isolate the missing input. The conditional contraction in §3 cannot be used on the common directions without a new estimate.

For independent numerical reads at fixed directions one may sample a uniform $\tau$ and a normalized open interval conditional on it. A single contribution lies in $[-2\beta,0]$. To estimate the sum at $nN$ positions to additive tolerance $h$ and failure probability at most $\eta$, $\lceil\beta^2 nN/(\eta h^2)\rceil$ independent samples **per position** suffice by summing variances and Chebyshev. This presumes exact conditional draws. It gives no such estimate for the integrated exponential or its pressure. Independent replication of the *whole* cylinder integrates fresh common directions each time. Reusing a single array across replicas computes a different moment.

For the comparison step see Patrick Rebeschini and Ramon van Handel, [Comparison Theorems for Gibbs Measures](https://arxiv.org/pdf/1308.4117#page=8), Corollary 2.6 and its derivation from Theorem 2.4. Here the spaces are compact, updates are continuous, chord distance bounded and powers of the influence matrix vanish, with the finite proof in §3. Compare [NT238b](posterior238.md), [VC239](variance239.md) and [LT215](letters215.md). The last uses finite cubature and erasure marks. Here the directions are continuous and the conditional estimate is uniform for every direction array. Searches on main at AR250's revision for gauge charged transfer, temporal holonomy character, gauge nonsinglet and Wilson Dobrushin, the open Wilson PR search and a targeted literature search did not locate (1) in the returned material.

The simultaneous comparison in [AR250 §7](all250.md) applies here to the **same** matrix after two different conditionings in (2), and to the same pressure before and after cycle closure in (4). The multiplicity $d^2$ is paid at inversion, whereas the cost of eliminating the conditional chains is paid at every temporal position. Neither arithmetic source supplies a pressure cancellation. [RC250](review250.md) tests why a loss from subnormalization alone is unsafe.

**Decision.** At this scaling retire nontrivial local gauge types and long memory of the conditionally independent link chains as possible sources of a large log heat. Attack (6) with the true spatial direction law. Specifically bound the change of the log integral when closing a long cylinder compared with twice its length, retaining the $L_{ij,R}$ terms crossing both cuts and summing the resulting pressure differences to infinite length. For $a_j=\log A_{2^j n,R}$ this sum is $\sum_{j\ge0}2^{-j-1}(2a_j-a_{j+1})=a_0-np_R$ by telescoping. The sign of each difference is not assumed. The same bound on a first difference alone need not control hidden levels. Keep the centered test after arbitrary waits, the charged sign comparison, the unselected vacuum and interacting matching separate. Same-family working derivation and [finite checks](gauge250.py). No physical gap or general group result.

## 6. A single joined pair suffices for the absolute heat test

The infinite sum in §5 can in fact be avoided for (6). Use the original positive transfer for this step. Define
$$
 B_{n,R}=2\log A_{n,R}-\log A_{2n,R},\qquad
 E_n=V\log[(1+z)/(1-z)^3]+2n\varepsilon+C nN\beta\theta^R .
$$
By (4), $|B_{n,R}-(2\log Z_n-\log Z_{2n})|\le2E_n+E_{2n}$. All eigenvalues of the original normalized transfer lie in $[0,1]$, with one constant slot, so
$$
       \log Z_n\le B_{n,R}+2E_n+E_{2n},\qquad
       B_{n,R}\le2\log Z_n+2E_n+E_{2n}.                           \tag{7}
$$
There is no spectral assumption on the truncated direction model. This is a comparison of the joined and separate partition functions, not a loss of correlation on doubling the wait. A single extra static sign with a bounded log contribution can pass both heat bounds.

Let $F_0$ denote the sum of the $L_{ij,R}$ on two separate $n$-circles and $F_1$ the sum after splicing them to one $2n$-circle by interchanging the two closing successors. Use the **same** $2n$ direction rows for both. Put $\Delta=F_1-F_0$, and tilt the base product of $\alpha$ by $e^{F_0+t\Delta}$ with its actual normalization. Then
$$
           B_{n,R}=-\int_0^1 E_t\Delta\,dt,\qquad
                  |\Delta|\le B=C N\beta .                       \tag{8}
$$
Indeed the derivative of the log partition is $E_t\Delta$. The two closing bonds cost at most $2\beta$ each per link. For a common bond at distance $d$ from the nearest cut, the two windows agree out to distance $d-1$ or through the whole window. For $1\le d\le R+1$ condition on the exterior of the common interval and compare both expectations to the open one by §3, using the trivial bound at zero radius. This costs $C\beta\theta^{d-1}$, with only a bounded number of bonds at each distance. Summation gives the claimed bound **without** an $R$ factor.

Since $\partial_t E_t\Delta=\operatorname{Var}_t(\Delta)\ge0$, a uniform left sum with $J=\lceil4B/h\rceil$ intervals has deterministic absolute error at most $h/2$. Use $l=\lceil4 B^2/(\eta J h^2)\rceil$ independent exact draws per point, independently across points. Chebyshev gives total error at most $h$ except with probability $\eta$. This does not price producing a tilted draw. There is no uniform cancellation from bounding (8) absolutely. On the binary controls **with every $g>0$** its integral is minus $\sum_j [2\log(1+r_j^n)-\log(1+r_j^{2n})]$. It passes at the stated massive scaling and fails for massless dispersion by (7) with zero errors. At $g=0$ the integral alone misses a support jump, as detailed in [EP251](endpoint251.md).

**Revised next test.** Keep one pair and bound the signed integral (8) from below by $-L^{\delta+o(1)}$ for some $\delta<1$. Compare the two sides of the tilt at $t$ and $1-t$ with the shared interactions retained before taking absolute values. The uniform bound $C N\beta$ is much too large. The full physical edge and the separate vacuum and matching obligations remain open.
