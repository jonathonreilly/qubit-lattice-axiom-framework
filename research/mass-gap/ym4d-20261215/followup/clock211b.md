# HC211b. The common two-end prediction and a hidden choice of reading time

26 December 2026 UTC. Working arguments. Use [LP211b §1](localize211b.md)'s actual stationary isotropic Wilson SU(2) path at any fixed spatial side $s\ge8$ and $\beta>0$. Write $P$ for the self-adjoint row transition on $L^2(\pi)$, positive semidefinite with constant top one. The temporal integration, both spatial half weights and the true Perron value are essential. The comparison first addresses **every** row direction, then the more restrictive hypotheses of [GA30](activation30.md). No physical heat upper at logarithmic tuning is known here.

## 1. An additive floor and what a joint prediction costs

For integer $R\ge1$ put $X=X_{-R},U=X_0,Y=X_R$ and $V_0 v=v(U)$. Take any contraction $Q$ on the stationary path fixing all functions of $X$ and all functions of $Y$. Its adjoint fixes them too by equality in the contraction bound. This includes every restricted product in LP211b. Put $Jf=f(X)+f(Y)$. Then
$$
   J^*J=2(I+P^{2R}),\qquad J^*V_0=2P^R,\qquad
   K_0=V_0^*Q^*QV_0\ \succeq\ \frac{2P^{2R}}{I+P^{2R}} .          \tag{1}
$$
Project onto the range of $J$, fixed pointwise. Thus
$$
 S=2(2I-K_0)^{-1}-I=\sum_{j\ge1}2^{-j}K_0^j \succeq P^{2R}
$$
by inverse order. In particular $\operatorname{Tr}P^{2Rp}\le\operatorname{Tr}S^p$ for integers $p\ge1$ by ordered eigenvalues, interpreting divergent upper traces as infinite. This does not require power monotonicity in operator order.

For the deterministic restricted Wilson schedules on full raw rows, a common held central spatial link gives infinite trace by its nonatomic law. Conversely if all central links are redrawn, $QV_0$ is Hilbert–Schmidt. In sampling order, group central links by last redraw. Conditional on all other links the density of any such group against Haar is at most $e^{12\beta}$ per link by the six incident costs. Mixing over other redrawn links preserves this bound. Successive conditioning bounds the final row density given the starting path by $e^{12\beta N}$ for $N=3s^3$ links. The stationary row density is at least $e^{-12\beta N}$ by the same specification. Thus the kernel against $\pi$ is bounded, giving $\operatorname{Tr}K_0\le e^{24\beta N}$ using that it is a probability kernel before squaring. This estimate is far too large for the physical test.

For finite traces,
$$
   2^{-p}\operatorname{Tr}K_0^p\le\operatorname{Tr}S^p\le\operatorname{Tr}K_0^p.
$$
There is a single random exponent $n$ in $S^p$, with mass $\binom{n-1}{p-1}2^{-n}$ for $n\ge p$, mean $2p$. Cutting after $m'\ge p$ loses at most the corresponding tail **fraction** of the trace by monotonicity of $\operatorname{Tr}K_0^n$. For a product of independent systems the exponent is common to them all. Drawing it separately on each factor changes the operator.

For example take $N=\lfloor L^3\rfloor$ independent stationary symmetric signs of one-step eigenvalue $e^{-1/m}$, $R=m/10$ with $10\mid m$, $p=\lceil15\log L\rceil$, and $\rho=e^{-1/5}$. The true log heat is $N\log(1+\rho^p)=O(1)$. If $Q$ fixes the **whole joint** observation $(X,Y)$, then $K_0$ dominates prediction from it. Indeed the conditional mean of each middle sign is $\sqrt{\rho}(X_i+Y_i)/(1+\rho)$. The joint prediction Gram has eigenvalues $(2\rho/(1+\rho))^j$ with binomial multiplicities, by independence. Hence
$$
 \log\operatorname{Tr} S^p\ge N\log(1+(2\rho/(1+\rho))^p)-p\log2
      =L^{3-15\log((1+e^{1/5})/2)+o(1)}.
$$
The exponent exceeds one by $\log\cosh(1/10)\le1/200$. Even a full redraw given the ends fails GA30.5 at this aspect despite a genuine gap. This is a comparison, not Wilson evidence.

## 2. A signed repair and an adverse replication

Let $B$ be prediction on $(X,Y)$. On the triple define
$$
 C=E[\,\cdot\mid X,U]+E[\,\cdot\mid Y,U]-E[\,\cdot\mid U],\qquad
 Z=BCB,\qquad Q=Z^n B.
$$
On the whole history the same formula for $C$ works. Conditional independence of $X,Y$ given $U$ makes it an orthogonal projection. It fixes $U$ readings and each end separately. On endpoint functions the fixed space of $Z$ is the additive span. In fact $Ce=e$ makes $e(x,y)$ a sum of two one-arm functions at almost every fixed $u$. Strictly positive continuous densities on compact finite-volume rows give equivalence to the product law with bounded ratios, so one such $u$ suffices. The reverse inclusion is immediate. Thus $Z^n B$ converges strongly to this projection at fixed cutoff by spectral calculus, without a uniform rate. On $V_0$ the limiting Gram equals (1)'s floor by time symmetry. A signed draw costs total absolute coefficient three per $C$, even when the number of spatial factors grows.

For independent signs as above the correction works at depth $n=\lceil\log_2 p\rceil$. On a single paired sign let $a=\rho/(1+\rho)$. In the basis $(X_i,Y_i)$ the maps $B E[\,\cdot\mid X,U]$, $B E[\,\cdot\mid Y,U]$ and $B E[\,\cdot\mid U]$ act on coefficients by
$$
 (u,v)\mapsto(u+av,av),\quad (au,v+au),\quad (a(u+v),a(u+v)).
$$
Each map is used in tensor product on the active coordinates of a Walsh monomial. Expand the product of differences into $3^n$ words, **one common word** per term. Starting from $(1,1)$ the smaller coefficient after $j$ steps is at least $a^j$ and the sum drops by at least $(1-2a)a^j$ on the next step. Thus the final sum is at most $1+\rho+(1-\rho)a^n$. By the triangle inequality and the starting prediction coefficient $\sqrt\rho/(1+\rho)$, the eigenvalue of $K_0$ on degree $j$ is at most
$$
  9^n [\rho(1+(1-\rho)a^n/(1+\rho))^2]^j .
$$
The row Gram is diagonal by independent simultaneous sign flips. The log heat of $S^p$ is at most $np\log9+N\log(1+\rho^p e^{2pa^n})$. This restores the subpower bound for the displayed gapped comparison. It is not a replication gain for arbitrary positive transfers.

**Failure at arbitrary prescribed depth.** In fact prescribe $n=n(m,L)$ finite, set $R=m\ge2$, $p=\lceil2\log L\rceil$, and use [TR209b §§2–3](trees209b.md) with $b=m$, radius $r=2m$, degree parameter $d$ arbitrarily large at each fixed $m,L$, and $D=d^{10(r+2)}$ base vertices. The proof there still applies. With $j=\lceil\log D\rceil$, the displayed trace and degree failure bounds tend to zero, and the expected cyclic fraction is at most $(r+1)^3 d^{2r+1}/D$, so we may take cyclic fraction at most $1/d$. The positive symmetric stochastic kernel has one nontrivial eigenvalue $1-1/m+O(j/\sqrt d)$ and all others at most $Cj/\sqrt d$. The centered sign is decoded from the unique shortest path between the ends with squared error at most
$$
      \epsilon_d=4[1/d+r(44j/\sqrt d+2/d)].
$$
Use $M=\lfloor L^3\rfloor$ independent copies. At each fixed $m$ for all large $L$, $2mp>20(r+2)$, so $2D(Cj/\sqrt d)^{2mp}$ can be made arbitrarily small. The other term $M(1-1/m)^{2mp}\le L^{-1}$. Choose $d$ sufficiently large that the product log heat at $2mp$ tends to zero with $L$ and its centered norm at $m$ tends to $(1-1/m)^m$, then to $e^{-1}$ on refinement.

Every one of the $2^M$ orthonormal sign monomials at zero has prediction error in norm at most $\sqrt{M\epsilon_d}$ by multiplying the sign decoders and taking a union bound. $C$ fixes the entire central row. Comparing each operation with the original input and telescoping contractions gives $\|QV_0v-V_0v\|\le(2n+1)\sqrt{M\epsilon_d}$ on every such monomial. We may choose $d$ to make this $o(1/p)$ as well. Since $x/(2-x)\ge x^2$ on $[0,1]$, spectral Jensen on each diagonal entry gives $\log\operatorname{Tr}S^p\ge M\log2-o(1)$. The same failure applies if one replaces $C$ by just the first conditional expectation and uses $K_0$ directly. The local alphabet grows with the volume in this example. The construction does not establish such decoding for fixed local Wilson laws.

## 3. A common hidden time eliminates the false surviving norm

Now take **even $R\ge2$**. Use exactly the same endpoint requirements on $Q$ as in (1) but replace $V_0$ by
$$
     Vv=\tfrac12[v(X_{-R/2})+v(X_{R/2})],\quad
     K=V^*Q^*QV,\quad x=P^R .
$$
This is averaging the *input function* before taking the square. In a sampling interpretation the two appearances of $V$ use independent fair choices, each one shared across all spatial coordinates. Revealing the choice and using it twice for the same time erases the following gain. We have
$$
  \frac{x(1+x)^2}{2(1+x^2)}\ \preceq\ K\ \preceq\ \frac{1+x}{2},\qquad
  I-x\ \preceq\ 2(I-K)\ \preceq\ 3(I-x).                          \tag{2}
$$
Indeed $V^*V=(I+x)/2$, $J^*V=P^{R/2}(I+x)$, and the two ends still have $J^*J=2(I+x^2)$. For the second assertion the difference of twice the two outer operators in the first is $(1-x^2)/(1+x^2)\le2(1-x)$. This works for all row inputs after any wait. No ceiling on the number of updates is needed and even joint endpoint recovery of the whole internal path cannot break the first loss inequality. The loss includes the intrinsic averaging loss. It does not prove a lower bound for the loss from updates alone.

Set $T=(2K-I)_+$ by spectral calculus. The part of $2K-I$ strictly above zero is compact since it is bounded above by the compact $x$ as a quadratic form. More explicitly every spectral subspace above a positive threshold has finite dimension by min-max. With eigenvalues in decreasing order and zeros padded,
$$
        [1-3(1-x_i)]_+\ \le\ t_i\ \le\ x_i ,\qquad
        t_i\ge x_i^6\quad(x_i\ge5/6).                              \tag{3}
$$
The last estimate follows from $\log(1-3y)\ge-6y$ for $0\le y\le1/6$. We are comparing ordered levels without claiming that positive part is operator monotone. For $p\ge1$ this gives
$$
   \sum_{x_i\ge5/6} x_i^{6p}\ \le\ \operatorname{Tr}T^p\
        \le\operatorname{Tr}P^{Rp}.                                \tag{4}
$$
For example on the preceding large-alphabet graph take $R=2m$ and the same $p$, so that the actual upper in (4) tends to one. The fixed-time decoder can work over this longer interval too, by prescribing that range before choosing the alphabet. On gapped independent signs the upper passes at sufficiently large $Rp/(m\log L)$. An extra sign of physical energy $L^{-2}$ gives $t_1^p\to1$ at $R\asymp m$, $p\asymp\log L$. A static bit contributes another exact one. A massless free Bose gas without its zero oscillator has at least $c(L/\log L)^3$ modes with energy $\le c'/\log L$. Restrict to occupations zero and one with **total** physical energy $\le m\log(6/5)/R$ when using the lower side of (4). Even the one-particle levels alone give a diverging trace at this aspect. The logarithm of a truncated trace need not have the full Bose growth.

For an absolute whole-complement test take $R/m\to h>0$ with $p\to\infty$ of order $\log L$. If $\operatorname{Tr}T^p-1\le e^{-\gamma p+o(p)}$, $\gamma>0$, first in the spatial limit at every sufficiently large fixed cutoff with uniform $\gamma$, (3) gives
$$
       \limsup_{L\to\infty}\|P^R|_{\mathbf1^\perp}\|
                        \le1-(1-e^{-\gamma})/3 .                  \tag{5}
$$
The number $h$ concerns refinement. At fixed cutoff $R$ is fixed. This excludes arbitrarily late hidden signals and would pass to a strongly continuous total matched completion on the same limits. No such upper or match is obtained here.

## 4. Which weaker log test can still be used

In [GA30.1–4](activation30.md) use $u\ge t$, $u\ge3Rp$, and write $D$ for its positive activated operator to avoid conflict with $B$. In that notation $\operatorname{Tr}D\le1$, $\operatorname{Tr}D^2\le(Cr/M)^{3r}$ on one actual torus. Split the trace against $P^u$ at $P^R=5/6$. Cauchy on the high-eigenvalue part, (4) and the trace bound on the rest give
$$
 c_t^{ru/t}\le\operatorname{Tr}DP^u
   \le (Cr/M)^{3r/2}\sqrt{\operatorname{Tr}T^p}+(5/6)^{u/R}.        \tag{6}
$$
The two readings of the operator need not share eigenvectors. For $m\to\infty$, physical size $L=s/m\to\infty$, $2u/m\sim C_*\log L$, $t/m\to T_*>0$, use the bounded support and translation hypotheses of GA30. Choose even $r$ as there with $\log r/\log L\to\delta<1$, $rR\le A m$ and $\log\operatorname{Tr}T^p=o(r\log L)$. Taking the indicated root and then upper limits in (6) gives
$$
   \limsup c_t\le\exp[-T_*\min(3(1-\delta)/C_*,\log(6/5)/A)].
$$
This route needs no convergence at growing physical time. For growing $r$ it needs a shorter $R$, and is available only when the integer constraints fit. For fixed $r$ it allows $R\asymp m$ and log trace $o(\log L)$. A massless Bose control already violates that latter hypothesis by the one-particle count. For growing $r$, at $R\le A m/r$ and $u\ge3Rp$, choose $\lfloor c r\rfloor$ distinct modes of energies $\le 1/\log L$ among the above cube, with $c$ small absolute. Their total lies below the cutoff eventually, and $6Rp/m\le C\log L$. The combinatorial multiplicity gives log trace at least $c_1 r\log L$ after the $O(r)$ Boltzmann price. This violates the same hypothesis. As in GA30, the conclusion addresses differenced vectors, with extra hypotheses for total positive energies. It need not exclude a static sector.

**Decision.** Retire any inference of an adequate heat exponent solely from repeated conditioning with a known central time. The signed repair works on signs but fails after graph replication. Retain (2) for a whole-space comparison and (6) only with its explicit discarded term. The known covariance $V^*V$ itself contains $P^R$. Proving the required upper from that identity would be circular. Seek an absolute estimate on the positive spectrum of the measured contraction above $1/2$, including its multiplicities and all off-diagonal terms. [Checks](clock211b.py) test noncommuting matrices, the shared words and a tree. No independent or formal verification, empirical claim or continuum identification.
