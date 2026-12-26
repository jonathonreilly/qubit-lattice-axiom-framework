# RL210b. Rare raw units and the multiplicity of the time vacuum

26 December 2026 UTC. Working arguments on the stationary isotropic pure Wilson SU(2) cylinder. This extends the bounded-word vacuum count in [TV195 (4)](thermal195.md) to local words bounded only in raw second norm. A second estimate bounds the singular values of a **row** observation, including tests concentrating on sets of arbitrarily small stationary probability. Both require upper estimates on compact rectangles for uniform conclusions. No such interacting upper is proved here.

## 1. Price of repeating a tilted pair

Use probability Haar and $\beta(1-\operatorname{Tr}U_p/2)$, the positive transfer with both spatial halves and the temporal integrations, divided by its own Perron value and conjugated to the stationary probability $\pi$ on the spatial torus of even side $s$. Denote this transition by $P$. For even $b,D$ with $8\le b\le D\le s$, put $W=b/2$,
$$
 A_s=bD^3[p(b,D,D,D)-p(\infty,s,s,s)],\qquad A=\lim_{s\to\infty}A_s .
$$
Here $p$ is the log partition per site, with the infinite-time pressure computed by the Perron value. Use [TV195 (1)–(2)](thermal195.md) as input including its normalization. In particular
$$
 0\le A\le G_b(D)+14(b/D)G_{D/2}(D),\qquad
 G_j(D)=\log\operatorname{Tr}P_D^j .                            \tag{1}
$$
All sides in one comparison have the same coupling.

Take $u\mid W$ and any symmetric probability $Q$ on **complete** rows at separation $u$, absolutely continuous with respect to $P_{0,u}(dx,dy)=\pi(dx)P^u(x,dy)$. Let $Q_0$ be its first marginal. Use finite relative entropies and put
$$
       e=D_{\rm KL}(Q\Vert P_{0,u})-D_{\rm KL}(Q_0\Vert\pi)\ge0.
$$
Form a stationary Markov chain using the disintegration of $Q$ on a grid of step $u$ with any offset. Fill each bridge with the original conditional law. For any fixed gauge-invariant record strictly inside a time cell of width $W$ and spatial box of side $D/2$, let $\widehat Q$ and $\nu$ denote its laws under this process and the compact periodic system of periods $(b,D,D,D)$. Then
$$
  D_{\rm KL}(\widehat Q\Vert\nu)
   \le \rho_s A_s+16(W/u)e,\qquad
  \rho_s=\left(\frac{s}{D\lfloor s/D\rfloor}\right)^3 .           \tag{2}
$$
Indeed pass TV195 (2) for bounded tests in $q$ successive cells to stationary time at fixed $s,q$, so the time rounding tends to one. Use the entropy variational formula on a segment covering those cells with at most $qW/u+2$ grid edges. Its divergence is the initial marginal cost plus the number of edges times $e$ by the chain rule. Conditional filling does not change the cost. The observed marginal is the same in every cell. Divide by $q$ and let $q\to\infty$ **at this side**. This is why the initial price need not be bounded uniformly and why a single unrepeated rare pair would not suffice.

For a bounded nonnegative full-row $F$ of raw norm one and a symmetric weight $0\le w\le1$, set
$$
 dQ=F(x)F(y)w(x,y)\,dP_{0,u}/Z,\quad S=F^2\pi,\quad
 d=D_{\rm KL}(Q_0\Vert S),\quad l=E_Q\log(1/w).
$$
If $Z>0$, then
$$
                   e=\log(1/Z)-d-l.                              \tag{3}
$$
Expand the logarithms, using equality of the two marginals. Integrability at zeros follows from boundedness and $t|\log t|$ there. In particular all three nonnegative charges are paid out of the *same* $\log(1/Z)$.

## 2. Rare row inputs at any fixed positive return

Let $u\ge2$, $b=4u$, and let the local observation be any gauge-invariant record of one spatial row fitting strictly in the stated box. Take real orthonormal functions $f_1,\ldots,f_r$ of that record in the actual raw norm, regarding them as functions on the whole row. If $h=r^{-1}\sum_i\langle f_i,P^u f_i\rangle>0$, then
$$
       \log r \le 2\rho_s A_s+3G_{2u}(D)+64\log(1/h).              \tag{4}
$$
First take bounded functions. Use $F^2=\sum_i f_i^2/r$, $\sigma_i=f_i/(\sqrt r F)$ on $\{F>0\}$, whose complement is $S$-null, and $w=|\langle\sigma(x),\sigma(y)\rangle|$. Complete the direction arbitrarily to a unit vector at zeros. Then $Z\ge h$, and $E_S\sigma\sigma^t=I/r$. Thus the $S\otimes S$ mean of $w^2$ is $1/r$. On the observed pair the entropy variational formula with test $\log w^2$ (truncate from below) gives
$$
        \log r-2l\le I_{\widehat Q}(X;Y)+2d,
$$
where $X,Y$ now denote the two local observations. Use the chain rule against the product of the observed $S$ marginals and data processing for $d$.

Place the two grid rows at offsets $1,1+u$ of a cell. On the compact torus the corresponding full pair density against $\pi_D^2$ is $P_D^u(x,y)P_D^{3u}(x,y)e^{-G_{4u}(D)}$, in kernel notation. Set $a(x)^2=P_D^{2u}(x,x)$. By contraction and symmetry $P_D^{3u}(x,y)\le a(x)a(y)$. Against the product of the normalized $a^2\pi_D$ laws the second moment of the compact pair density ratio is therefore at most $\exp(3G_{2u}(D))$, by the squared Hilbert–Schmidt norm of $P_D^u$. Projection to the local record can only decrease this. As in [MX46 §1](mixcritic46.md), relative entropy to this product bounds the observed mutual information above and is at most $2D_{\rm KL}(\widehat Q\Vert\nu)+3G_{2u}(D)$ by Jensen. Equations (2)–(3) give (4), dropping the remaining negative coefficients of $d,l$. Approximation in raw norm and reorthogonalization remove boundedness.

Pass through any stationary spatial limit by testing finite lists of bounded continuous functions of the local invariant record (or the entire local gauge quotient), then using density. No infinite-volume row Markov property is needed. By the spectral theorem the compressed positive return on this local space is compact, and its $r$th eigenvalue, counted from one, is at most
$$
                \exp((2A+3G_{2u}(D))/64)\,r^{-1/64}.             \tag{5}
$$
Indeed (4) bounds the rank above every fixed threshold. The same upper holds for the average of the first $r$ eigenvalues. A uniform bound on $G_{2u}(D)$ at fixed physical scales would give uniform tails for these approximation numbers, and a uniform bound on the sum of any powers strictly above 64. This does not supply common approximating vectors, a thermal upper, or (5) for arbitrary path words. See [PB210b](bands210b.md) for the two-end estimate on paths.

## 3. Counting almost invariant path directions without a probability floor

The next argument covers full local spacetime records at return tending to one. Use a sequence of the cells in §1. Assume $r$ real invariant readings $f_i$ strictly inside each such cell are orthonormal in the stationary raw law, possibly varying with all parameters. Suppose there are full-row proxies $a_i$ such that
$$
       \sum_i E(|f_i-a_i(X_0)|^2+|a_i(X_W)-a_i(X_0)|^2)=o(1).     \tag{6}
$$
If $\rho_s A_s\to\alpha<\infty$, then $\log r\le\alpha$. Approximate by bounded invariant functions for each separate system and whiten the Gram, adjusting (6) by $o(1)$. These bounds need not be uniform. In a spatial limit use finite tori realizing the finite list of approximations and proxy estimates, as detailed below.

Use $F,\sigma$ of §2 on the local readings. Under the law tilted by $F^2$ the direction law on the unit sphere has second moment $I/r$. Extract a weak limit. Its support spans the space, so choose $r$ disjoint open sets with Lipschitz functions $0\le\psi_j\le1$ supported there having strictly positive limiting second moments. The local readings $g_j=F\psi_j(\sigma)$, normalized to norm one, are supported on disjoint observable events $E_j$. Their row analogues $G_j$, using the proxies in (6), also satisfy (6) after normalization. Indeed the homogeneous map $z\mapsto |z|\psi_j(z/|z|)$, set to zero at zero, is globally Lipschitz by the triangle inequality. The normalizations stay bounded away from zero. The original probabilities of the $E_j$ may tend to zero.

For each $j$ separately take $u=W$, $F=G_j$, $w=1$ in (3). Then $Z_j\to1$, and $e_j=o(1)$. The single-cell tilt has density $G_j(X_0)G_j(X_W)/Z_j$ relative to the ordinary segment, within $o(1)$ in first norm of $g_j^2$ by (6) and Cauchy. Thus $\widehat Q_j(E_j)\to1$. Apply (2) to that indicator. Binary relative entropy is at least $\widehat Q_j(E_j)\log(1/\nu(E_j))$ minus the binary entropy of $\widehat Q_j(E_j)$, which tends to zero. Consequently every compact event has probability at least $e^{-\alpha-o(1)}$. They are disjoint under this same compact law, proving the count. This proof charges an initial rare state only once.

## 4. Arbitrarily small vacuum overlaps on a matched family

Take the stationary spatial limit first at each cutoff as in §2. Let $m\to\infty$ be the inverse spacing on a specified tuning and $a=\lceil m\rceil$. Assume convergence of reflected Grams at every **fixed** positive physical separation to those of a nonnegative self-adjoint Hamiltonian $\mathcal H$. The generators are local invariant path words with raw second norms bounded for each generator over refinement, widths $w=O(a)$ and common spatial fit for every finite list. Include the constant. Use the same front plane, padding the far end as necessary. Choose $W=T a$, $b=2W$, $T$ positive integer tending to infinity, $D=D(m,T)\ge b$ even, fitting the spatial records in the strict half box for all large $T,m$. Then on the space generated by these vectors and their positive translates,
$$
             \dim\ker\mathcal H\le
       \left\lfloor\exp\!\left(\liminf_{T\to\infty}
                   \liminf_{m\to\infty} A(m,T)\right)\right\rfloor . \tag{7}
$$
An infinite right side imposes no restriction. In particular a strict pressure upper below $\log2$ leaves just the vacuum on a total match. A total match and the pressure bound are hypotheses.

**Passage to (6).** Take any fixed finite list with linearly independent projections on the kernel. Such lists detect its dimension since positive translates have the same projection. Work first on large finite stationary cylinders. For a real linear combination $f$ let $a_f,c_f$ be its forecasts from the first and last full row of its width-$w$ interval. The reflected return is $\langle a_f,P^l a_f\rangle$. For another such $f'$,
$$
 |\langle c_f-a_f,P^l a_{f'}\rangle|
 \le\|f\|_{\rm raw}\|f'\|_{\rm raw}\sqrt{2w/(2l+1)} .            \tag{8}
$$
Indeed test $f$ against the difference of $P^l a_{f'}$ at rows $w$ and zero. Its squared norm is bounded by spectral calculus using $x^{2l}(1-x^w)\le w/(2l+1)$ on $[0,1]$. Thus at separation $t>w$ raw translated correlations $\langle c_f,P^{t-w}a_{f'}\rangle$ have the same large-lag limit as the reflected ones in the indicated iterated limits.

Average $k=\lfloor T/3\rfloor$ copies of each word starting at $a,2a,\ldots,ka$ in one cell. For each linear combination the averaged raw norm squared tends to the squared norm of the limiting vacuum projection. Indeed lags below any fixed multiple of $a$ contribute $O(1/k)$ with constant depending on that multiple, and use (8) on the rest. For fixed $T$ all large lags can be squeezed between positive reflected returns at fixed physical times $M$ and $3T$ once the lag exceeds $Ma$ plus the width. Take refinement first, then $T\to\infty$, then $M\to\infty$. The front proxy $k^{-1}\sum_{j=1}^k P^{ja}a_f$ is the exact conditional forecast of the average at row zero. Its norm squared and its return at separation $W$ converge to the same value by the same squeeze on the *sums* of lags. This proves (6) after whitening the finite nonsingular limiting Gram by polarization.

All squeezes use finitely many finite-time tests for fixed $T,M$. One may choose $T$ along the outer lower limit, $m$ along the inner one and arbitrarily large finite sides approximating the raw and reflected tests, with $\rho_s\to1$, $A_s-A\to0$. Take bounded continuous invariant approximations on each fixed local record first if needed. Reflected errors are bounded by raw errors using contraction. No uniform convergence at time tending to infinity, pointwise control on a rare reading or transfer of a changing proxy to the limit is required. Apply §3 along this diagonal to obtain (7).

**Decision and adverse tests.** Keep the compact pressure margin in the vacuum problem. For matching, bound the compact heat in (5) and identify an actual nonvanishing family exhausting the retained row directions. A varying rank-one projection can escape every fixed finite set of tests. A static additional color of any fixed positive probability, however small, costs $\log 2$ for a two-color identity transfer. In contrast a single collapsing mode changes a pressure *density* by a vanishing amount. A simple vacuum is compatible with a continuous positive spectrum reaching zero. Equations (4) and (7) cannot supply the missing fixed-time decay. The arguments are exploratory and depend on the stated reflection and pressure estimates. [Finite diagnostics](rare210b.py) test the tilt identities, rare normalization and endpoint estimate, without checking the Wilson limit.
