# DG35. Uniform exclusion of high holonomy degrees from the Wilson slow band

16 December 2026 UTC. Working derivation for the actual ordinary SU(2) transfer. This addresses coherent, possibly rare directions when a global comparison of the records to independent Haar measures is already ineffective. Only a specified graph of records is controlled. No continuum or gap premise enters.

## 1. Setup and finite tails

Use the stationary temporal-gauge chain, normalized Perron operator $P$ and band $\Pi_\rho=1_{[\rho,1]}(P)$, $0<\rho\le1$, of [SC35](contraction35.md). The band includes the vacuum. These bounds also hold with the smaller physical band on the left. In a spatial slice choose $r$ ordered paths as in [BL27D](independent27-dense.md). It suffices that each path contain $m_j\ge1$ private links traversed once, shared with no other path, with no plaquette containing two selected links. Paths may use common unselected links. Write $H_j$ for the holonomies and $Y$ for all unselected central links. Condition on $e=(Y,X_{-1},X_1)$ with the two neighboring slices. By [BL27 §§1–2](independent27.md) the conditional density of $H$ with respect to product probability Haar $\nu$ is $h_e=\prod h_{ej}$, with
$$
 \|\widehat h_{ej}(l)\|_{\rm op}\le x_j^l,\quad
 x_j=\bigg(\frac{4\beta}{4\beta+1}\bigg)^{m_j},\quad
 |h_{ej}-1|\le\delta_j=\frac{1+x_j}{(1-x_j)^3}-1 .
$$
Here degree $l$ means twice spin. Indeed each private link has a conditional pole of strength at most $6\beta$ and all private poles are conditionally independent. These are not independent draws of Wilson fields. Assume $\delta_j<1$.

Suppose $F=F(Y,H)$ is in the true $L^2$ and for almost every $Y$ its **Haar expansion** in the holonomies has no term depending on fewer than $k$ distinct holonomies, $k\ge1$. Write $S$ for the sum of independent auxiliary Bernoulli variables of means $\delta_j^2$. Then
$$
 \boxed{\quad \|\Pi_\rho F\|_2^2\le
 \rho^{-2}\Pr(S\ge k)\|F\|_2^2 .\quad}                            \tag{1}
$$
All norms in (1) use the true stationary law. In particular there is no bound required on the coefficients, sup norm or normalization loss of the input reading.

For the proof fix $e$. Multiplication by $1/h_e$ sends the low Haar tests to the Hilbert subspace in $L^2(h_e\nu)$ consisting of tensors with fewer than $k$ factors off the respective lines spanned by $1/h_{ej}$. This means the closed linear span of such tensors: off the chosen subset take the indicated lines, on the subset take arbitrary factors. The map is bounded with bounded inverse at fixed cutoff by the finite products of the density bounds. No product of inverse lower bounds occurs in the estimate. The high test $F$ is orthogonal to this subspace. The unit vector $1$ has squared component perpendicular to the $j$th line equal to
$$
 p_{ej}=1-1/\int h_{ej}^{-1}d\nu_j\le\delta_j^2.
$$
Use the secant-line upper bound for the convex reciprocal on $[1-\delta_j,1+\delta_j]$ and mean one. Therefore the squared length of the projection of $1$ to the high subspace is precisely the Bernoulli tail with means $p_{ej}$. Cauchy bounds $|\mathbb E[F\mid e]|^2$ by $\Pr(S\ge k)\mathbb E[|F|^2\mid e]$. Integrate and condition down to $X_{-1}$. Then use $\rho\|\Pi_\rho F\|\le\|PF\|$. This gives (1), simultaneously on the entire high subspace.

## 2. Total representation degree and a trace bound

Assume $x_j\le1/12$ for all $j$, and put $s=\sum_j x_j^2$. Then $\delta_j\le 6x_j\le1/2$. If now the Haar coefficients vanish for **total** degree $\sum_j l_j<k$, not necessarily for every term with fewer than $k$ active sites, then
$$
 \|\Pi_\rho F\|^2\le \rho^{-2}2^{-k}e^{32s}\|F\|^2 .              \tag{2}
$$
Indeed filter $L^2(h_{ej}\nu_j)$ by the increasing spaces of polynomials of degree $\le l$ divided by $h_{ej}$, where a polynomial is a sum of matrix coefficients. Split orthogonally into their increments starting at degree zero. For the unit vector $1$ the squared increment norms define a random nonnegative integer $D_j$. Its tail above or at $d\ge1$ is at most
$$
 \int |h_{ej}-h_{ej,<d}|^2/h_{ej}\,d\nu_j
 \le 2\sum_{l\ge d}(l+1)^2 x_j^{2l},
$$
by using the ordinary Haar truncation and Plancherel. Thus
$\mathbb E2^{D_j}\le1+2\sum_{l\ge1}(2^l-1)(l+1)^2 x_j^{2l}\le1+32x_j^2$
by summing the geometric derivatives at $x_j\le1/12$. On tensoring these increments the subspace of total degree less than $k$ is exactly the low polynomial space divided by $h_e$. The product of the moment bounds gives (2) by Markov's inequality. This proof pays the angular multiplicities in every degree.

For **graph-only** functions consider $J:L^2(\bar h\nu)\to L^2(\pi)$, $Jf=f(H)$, with $\bar h=\mathbb E_e h_e$ and $\pi$ the true stationary slice law. Let $Q_k$ be orthogonal projection in that domain onto the functions whose Haar coefficients vanish below total degree $k$. For an absolute constant, for example $C=400$,
$$
 \|\Pi_\rho JQ_k\|_{\rm HS}^2\le\rho^{-2}2^{-k}e^{Cs}.             \tag{3}
$$
Hence the sum of the squared singular values of $\Pi_\rho J$ after the first $\binom{4r+k-1}{k-1}$ is at most this bound. The binomial bounds the low dimension by comparing coefficients of $((1+z)/(1-z)^3)^r$ with $(1-z)^{-4r}$ and summing through $k-1$. Gauge constraints can only lower a compressed dimension. The bound on a sum over *all* residual directions is stronger than testing one unit input at a time.

To prove (3), for each fixed $e$ the squared norm of the conditional mean functional on the high domain is
$$
 \sup_{f\ \rm high}\left\{2\operatorname{Re}\int f h_e d\nu-
                           \int |f|^2\bar h d\nu\right\}.
$$
Move the supremum inside the average over a second exterior $e'$ in $\bar h$. The constraint is unchanged, being Haar orthogonality. Now use the product inner product of $h_{e'}\nu$. The representing vector $h_e/h_{e'}$ has $j$th squared norm $\le1+8\delta_j^2$ by [BL27Q.1](independent27-chi.md). Its squared projection error after truncating below $d$ in the $h_{e'j}$ filtration is at most the same tail as above since one may use $h_{ej,<d}/h_{e'j}$. The unnormalized squared increment masses thus have exponential moment at base two at most $1+8\delta_j^2+32x_j^2\le e^{400x_j^2}$. Tensor and sum above total degree $k$. Integrating the squared functional norm over $e$ is the squared Hilbert–Schmidt norm of the map to the conditional mean on $e$, by Parseval. Project down to $X_{-1}$ and then use the spectral bound as before. This proves (3). It would not give a finite dimension count for arbitrary exterior-dependent coefficients in (1) or (2).

## 3. A regime where the whole graph need not wash out

Take $\beta\to\infty$, $n=\exp(c\beta+o(\beta))$, $c>0$, with a straight spatial grid of step at least $b=\lceil K\beta\log\beta\rceil$, $K>0$, and at most $2b$ as in BL27D. All but the first and last fine edge on every coarse link are simultaneously private. Then $r\asymp(n/b)^3$, $s\le C r\beta^{-K/2}$. The previous full-graph error budget can grow exponentially in $\beta$. Nevertheless take $k=\lceil r\beta^{-K/2+\epsilon}\rceil$, $0<\epsilon<K/2$. At any $\rho$ bounded away from zero, (3) is exponentially small in $k$ and the log of the exceptional dimension is $O(k\log(er/k))=o(r)$. Every physical band of fixed finite upper energy has $\rho=e^{-aE}\to1$ as $a\to0$. The result rules out a large explicitly specified family of candidate hidden modes, without assuming that translations produce independent samples.

The orthogonal complement of the high subspace in the **actual norm** consists of low-degree tests divided by the true marginal density. A naive change to ordinary low polynomials without the division is not part of (3). Even the high subspace need not be orthogonal to the physical vacuum. The parallel [actual-measure comparison](smoothing35.md) treats a different orthogonality.

The threshold in (1) is genuine for abstract product channels. On independent signs with densities $1+d_j y_j$ relative to fair signs, the exact perpendicular costs are $d_j^2$. Taking the high projection of $1$ in the conditional Hilbert space attains the tail for the squared mean divided by the actual squared norm. One can give that projection zero stationary mean by multiplying it by an independent uniform sign of correlation $\gamma$ per time step, refreshing all the biased signs at every step. In this enlarged stationary reversible example the fraction of squared norm in the sign direction is the same tail. Thus arbitrarily slow hidden variables still matter below the threshold. The example is not a Wilson theory. Nor does a small visible dimension by itself exclude one unobserved slow state.

Prior scope includes [BL27](independent27.md), [BL27D](independent27-dense.md), [BL27Q](independent27-chi.md) and [SC35](contraction35.md). The tensor splitting above preserves the tested norm and one common conditioning, unlike taking independent copies of the exterior for different factors. The [finite diagnostic](degree35.py) computes the orthogonal projections by actual Gram matrices and tests the Bernoulli tails and residual trace comparison, including failure with the wrong norm. Same-family exploratory proof. The next question is to control the exceptional space and what is invisible to the graph, especially thick probes without a private path.

Related methods and search. Dmitriy Kunisky, [Low coordinate degree algorithms I](https://arxiv.org/pdf/2403.07862), §1 on Efron–Stein decomposition and §3.1, Theorem 3.5 (9), computes an advantage using overlaps for two independent latent inputs under the stated coordinate-channel assumptions. Here the denominator of the true graph norm is a mixture, and we project in the conditional reciprocal-weight spaces before averaging. We do not assume his channel or testing theorem. Main searches for Peter–Weyl holonomy suppression and conditional low-degree noise, and open PRs for Wilson holonomy and high degree, found no identical estimate among returned items. The sign example checks the cost with a single common hidden label. Independent replication of the graph adds its $s$ and tensorizes the generating functions, with no right to replace independent labels at distinct sites of a single Wilson slice.
