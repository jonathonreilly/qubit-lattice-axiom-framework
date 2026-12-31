# HR319. Recovering the normalized Wilson crossing from ordinary central-row moments

31 December 2026 UTC. Working argument with [finite controls](recover319.py). On the population polynomial Gram of [PR318](product318.md) a finite matrix recovers the heat and purity at the **same** period to any fixed inverse power, without an independent long-period law. The raw empirical projection must take negative values below an explicit count. A different projection attains exponential accuracy at exponential sample count under [RC270](roots270.md). No absolute compact margin, empirical result or independent verification.

## 1. A finite matrix with no period shift

Use four-dimensional isotropic pure Wilson SU(2), probability Haar, action $\beta(1-\operatorname{Tr}U_p/2)$ per positive face, both spatial half weights and integrated time links. Let $s\ge4$ be the periodic spatial side, $V=s^3$, $b\ge2$ even, $l=b/2$, $\beta>0$. On the full invariant row space take $R=T/\|T\|$, extended by zero, and $Z_t=\operatorname{Tr}R^t$. For the Haar density $D$ of the two opposite rows on the ordinary $b$-circle set
$$
 A(x,y)=\sqrt{D(x,y)}=\frac{R^l(x,y)}{\sqrt{Z_b}} .
$$
The equality uses the nonnegative kernel on each of the two arcs. The square root is **pointwise**. Thus $\|A\|=Z_b^{-1/2}$ and $\operatorname{Tr}A^4=Z_{2b}/Z_b^2$. These identities use neither a measured Perron function nor a stationary approximation.

Let $P$ be Haar-orthogonal projection on one row onto real quaternion polynomials of degree at most $d$ **per link**. Use restriction to the spheres and quotient by null polynomials. Define
$$
 \begin{gathered}
 n=6V,\qquad h_d=1+\sqrt{\binom{d+4}{4}},\quad
 \chi=h_d e^{18\beta}2^{-d/4},\qquad \delta=(1+\chi)^n-1,\\
 \widehat D=(P\otimes P)D,\qquad H(x,y)=\sqrt{\widehat D(x,y)},\qquad
 M=P H P .
 \end{gathered}
$$
Suppose $\delta\le1/4$. The projection commutes with both independent gauge actions since a fixed change of frame acts orthogonally and linearly on each quaternion. Consequently $\widehat D$ is obtained from just the central invariant moments of degree $d$, i.e. the column against the constant in the full Gram when the degree cap is at least $d$. Gauge averaging any test polynomial preserves the cap. The compressed matrix entries of $H$ are ordinary Haar integrals of a specified function. The row dimension is at most $\binom{d+4}{4}^{3V}$. No efficient integration or good conditioning is presumed.

We have pointwise $\widehat D/D\in[1-\delta,1+\delta]$. For the operator norm and **every** even Schatten norm $a\ge2$,
$$
 \boxed{\quad \|M-A\|_a\le2\delta\|A\|_a,\qquad
  \|A\|_{2k}=\frac{Z_{kb}^{1/(2k)}}{\sqrt{Z_b}}.\quad}                 \tag{1}
$$
Use $a=\infty$ for the operator norm. In particular the following are lower certificates for the actual unshifted statistics,
$$
 \frac{\lambda_{\max}(M)}{1+2\delta}\le Z_b^{-1/2},
 \qquad \frac{\operatorname{Tr}M^4}{(1+2\delta)^4}\le
             \frac{Z_{2b}}{Z_b^2}.                                      \tag{2}
$$
The simultaneous upper certificates replace $+$ by $-$. The second lower can use the whole spectrum even if the first would miss the sufficient threshold $.79^{1/4}$. For example a single excited weight $x=.13$ at time $b$ gives $1/(1+x)^2<.79<(1+x^2)/(1+x)^2$. We need no positivity assertion for the spectrum of $M$.

At inverse spacing $m$, $\beta\ge a_0\log m$ with $a_0>0$, and $s$ at most polynomial in $m$, choosing $d=\lceil C\beta\rceil$ gives $\delta\le m^{-J}$ for any prescribed $J>0$ and all sufficiently large $m$, with $C$ depending on the polynomial growth bound, $a_0,J$. This can increase the degree constant in PR318. The calculation applies to its full population data. It does not assume an empirical Gram is relatively accurate.

### Proof of the relative projection

For a single link write $E_i=P_i-I$. The projection has sup norm at most the square root of the dimension. Indeed the sum of squares of any real orthonormal basis is constant by left translation and its integral equals the dimension. Cauchy gives the bound, so $\|E_i\|_{\infty\to\infty}\le h_d$.

Consider $F=D$ or $A$. In either case use the ordinary circle or open arc integral defining it, with all factors independent of the observed coordinates left unchanged. Fix any nonempty subset $S$ of the $n$ endpoint links. At most $6|S|$ faces touch $S$. Holding every other link fixed, the product of the affected factors after dropping scalar constants is
$$
 W=\prod_f e^{\beta c_f u_f},\qquad
 0<c_f\le1,\quad u_f=\operatorname{Tr}U_f/2,\quad |u_f|\le1 .
$$
At this stage the time links have their original real group values. Each $u_f$ has total degree at most four by quaternion multiplication and linear conjugation. In the absolutely uniformly convergent exponential expansion a term of total order $j$ has degree at most $4j$ in $S$. Every monomial of that term is killed by $\prod_{i\in S}E_i$ unless it has degree greater than $d$ in **every** selected link. Thus surviving orders require $4j>d|S|$. The sum of the sup bounds of those orders is at most
$$
 \sum_{4j>d|S|}\frac{(6\beta |S|)^j}{j!}
                 \le 2^{-d|S|/4}e^{12\beta |S|}.
$$
Divide by $W\ge e^{-6\beta |S|}$ after applying the operator norm bound. Integrate the unchanged positive factors to get $|(\prod_{i\in S}E_i)F|\le\chi^{|S|}F$. Expanding $\prod_i(I+E_i)$ now gives $|(P\otimes P)F-F|\le\delta F$. This simultaneous estimate avoids paying the norm of every unrelated link for each local tail.

Thus $|H-A|\le\delta A$ and $|PAP-A|\le\delta A$ pointwise. For a real symmetric kernel $L$ with $|L|\le\delta A$, positivity bounds the operator norm by $\delta\|A\|$. Integrating the cyclic product of $2k$ kernels bounds $\operatorname{Tr}L^{2k}$ by $\delta^{2k}\operatorname{Tr}A^{2k}$. These kernels are bounded at the fixed parameters. Apply the triangle inequality to $P(H-A)P+(PAP-A)$ and contraction by the orthogonal projections to prove (1). For the first upper certificate in (2) use the top Rayleigh vector of $A$ in the two-sided operator error, treating $M$ as zero on the orthogonal complement.

## 2. A pressure lower and the independent product

There is a one-sided scalar trial without a band cutoff. Let $g(t)=\log Z_t$. For any integer $k\ge1$ form the positive cyclic integrals
$$
 L_k=e^{-(4k+1)\delta}\,
          \frac{\operatorname{Tr}H^{2k+1}}{\operatorname{Tr}H^{2k}} .
$$
Pointwise $e^{-\delta}\le H/A\le e^\delta$ by the density bound. The corresponding quotient for $A$ is $Z_{(k+1/2)b}/(\sqrt{Z_b} Z_{kb})$. Since $g$ decreases convexly by spectral Hölder,
$$
 \boxed{\quad
 \tfrac12 g(b)\le -\log L_k
 \le \tfrac12 g(b)+\frac{g(b)-g((k+1/2)b)}{2k-1}
                     +2(4k+1)\delta .\quad}                             \tag{3}
$$
Indeed interpolate the middle time $kb$ between $b$ and $(k+1/2)b$. All cycles use the same recovered kernel. The trace quotient for $H$ uses its nonnegative **entries**. No log-convexity of the signed spectrum of $H$ was assumed. The coefficient of the interpolation loss is attained to leading order among positive transfers by the [TR319 §3](triangle319.md) family with $p=kb$, $\lambda=N^{-1/((k+1/2)b)}$ and exact $H=A$.

For an explicit coarse bound use $T(x,y)\in[e^{-12\beta V},1]$ by the $3V$ temporal faces and the two spatial halves. Thus $\|T\|\ge e^{-12\beta V}$ by the constant trial and $g(b)\le g(2)\le24\beta V$. For example when $\beta\asymp\log m$ and $s$ is polynomial, $k=\lceil m^J(1+\beta V)\rceil$ and sufficiently large fixed degree constant give additive $O(m^{-J})$ error in (3) without a separation of eigenvalues. On the even-cube inputs of [SH170i §4](heat170i.md) the stronger imported bound is $g(b)\le C V\log(1+\beta)\min(s,b)^{-\nu}$ with $\nu$ as in its (1). In (3) this bounds $-\log L_k$ by a subextensive quantity at $s=2b$, $b/m\to B>0$, $\beta\asymp\log m$. Even that bound grows at this aspect. The missing absolute constant is unchanged.

For the full block of PR318 let $w$ be its fixed window radius, $b>8w$ and take $p=kb+2w$. Keep the known Wilson weights of a width-$2w$ open slab with spatial halves at the two ends. Multiply its density by $H^{2k}(x_-,x_+)$ and normalize to get a probability $\widehat\mu$. With $A$ instead, the connector is proportional to $T^{kb}$ and gives exactly the ordinary marginal $\mu_p$. The connector ratio lies in $[e^{-2k\delta},e^{2k\delta}]$, hence the normalized density ratio has log magnitude at most $4k\delta$. Use two **independent** copies of $\widehat\mu$. Their product Gram lies between $e^{\pm8k\delta}$ times the true product Gram in quadratic-form order. The block objective is monotone and square-root homogeneous in the second Gram by block congruence, so
$$
  e^{-4k\delta}C_p\le C(\widehat\mu^{\otimes2})
           \le e^{4k\delta}C_p,\qquad
  C(\widehat\mu^{\otimes2})\le Z_b^{-1/2}.                               \tag{4}
$$
The last upper is exact by PR318 (2), which allows any product. This constructs [TR319](triangle319.md)'s long reference using only the period-$b$ population data and the known local weights. The direct tests (1)–(3) have no window shift. To use the windowed lower in TR319 still pay its shift. Neither constructing this reference nor raising a kernel to many powers creates new independent observations.

## 3. Why an empirical square root can fail

Take $N$ measured pairs. Project their empirical measure onto the same invariant Haar polynomial space used for $\widehat D$, with or without first averaging the exchange of the two rows. If
$$
               2N<(\lfloor d/2\rfloor+1)^{s\lfloor s/2\rfloor^2},        \tag{5}
$$
the resulting polynomial takes **strictly negative** values for every sample.

Indeed on one row choose the $1,2$ plaquettes based at even positions $0,2,\ldots,2\lfloor s/2\rfloor-2$ in these two directions and all third coordinates. They are link-disjoint. Their half traces under product Haar are independent with continuous densities on $[-1,1]$ positive in the interior. Products of powers from $0$ through $\lfloor d/2\rfloor$ give the indicated number of independent invariant readings. A nonzero linear combination $f$ vanishes at all $2N$ sampled rows by linear algebra. It is nonzero Haar-almost everywhere by the zero-set property of a nonzero polynomial, or by induction on the number of independent traces. The empirical projection integrates $f(x)^2$ to zero, since this test is still within the degree cap. It integrates one to one. A nonnegative density would contradict these two facts. Continuity gives a negative open set.

This is an obstruction for the **raw projected density** even beyond the range in [EP318](sample318.md), of log count proportional to $V\log\beta$ at $d\asymp\beta\to\infty$. It gives no such lower for a method changing the space or clipping with a proved error. Dropping negative values without an error estimate does not establish (1).

## 4. A different finite-data estimate at exponential cost

Assume $2\le\beta$, $\log\beta\le V$ as in [RC270 §§2–3](roots270.md). For any $D_*>0$ and fixed even $b\ge2$, at failure probability at most $\zeta\in(0,1)$, $N\ge \zeta^{-1}e^{C_{D_*} V}$ independent central pairs suffice for the following **different** matrix $M_N$,
$$
               \|M_N-A\|_a\le e^{-D_*V}\|A\|_a
        \quad(a=\infty,2,4,6,\ldots).                                  \tag{6}
$$
Here and below use the tree-reduced row Hilbert space, an isometric representation of the nonzero levels by RC270. The same event works for all these norms, with constants independent of $b$. There is no simultaneous sampling event over infinitely many different periods.

Independently put each row into the RC270 tree coordinates, retaining $q=2V+1$ group variables. Discard the tree variables only, leaving the residual common conjugation unquotiented. The pushforward of the pair law has the same density formula $D$ in reduced Haar coordinates by separate gauge invariance and the product Haar change of variables. Let $U$ be the union of root cells with center cost $S_i\le LV$, and $\mathcal U=U\times U$. With $L$ fixed, RC270 (3) gives
$$
 |\mathcal U|\le e^{C_L V}\beta^{-3q},
$$
where size means probability Haar mass. In particular the $\beta^9$ in the product of the two counts is absorbed using $\log\beta\le V$.

For $x,y$ in roots $i,j$ use the **same** complex disk parameter in both linear displacements from the root centers, and the bilinear squared chord of RC270 §3. On the disk of radius two,
$$
 |R^l(x(z),y(z))|
     \le e^{CV}\beta^{3q/2}\exp[-(S_i+S_j)/4].                           \tag{7}
$$
For $l=1$ this is RC270 (4). For $l\ge2$ leave the intervening $R^{l-2}$ unchanged and extend just the exterior arguments of the two end kernels. The squared second norm of one end column is at most
$$
 e^{CV}\beta^{3q}e^{-S_i/2}\sum_j p_j e^{-S_j/2}
       \le e^{C'V}\beta^{3q/2}e^{-S_i/2}
$$
by RC270 (3), where $p_j$ is the cell mass. Use contraction of the middle power and Cauchy, also for the identity power. The continuation is analytic by bounded integration at fixed parameters. Squaring (7) algebraically and dividing by $Z_b\ge1$ extends $D$. In particular $\sup_{\mathcal U}D\le e^{CV}\beta^{3q}$. Summing the real squared bound over all pairs touching a discarded cell gives $\int_{\mathcal U^c}D\le e^{CV-LV/4}$ by the RC270 tail. These estimates do not charge the time length.

Choose any desired $E>0$. First take $L$ large, then $J=\lceil C_E V\rceil$ large. Use $Q$ the row projection on polynomials of total ambient degree through $J$ separately on each retained cell, zero elsewhere. Let $\mathcal P=Q\otimes Q$. The dimension $h$ of its range is at most $e^{C_E' V}$ by the root count and $\binom{4q+J}{4q}$ per row cell. Cauchy's Taylor estimate on the disk gives an element of this tensor span with uniform error at most $2^{-J}e^{CV}\beta^{3q}$ on $\mathcal U$ for $D$. Indeed the coefficient at order $j$ is homogeneous of degree $j$ in the coordinate displacements. The squared-norm best approximation on the retained region followed by Cauchy gives
$$
 \|\mathcal P D-D\|_1
       \le \int_{\mathcal U^c}D+|\mathcal U|2^{-J}e^{CV}\beta^{3q}
       \le e^{-EV}.
$$
Increase the choices if necessary so $\|QAQ-A\|_{\rm HS}\le e^{-EV}$ as well, by RC270 (5) and $\|(I-Q)R^l\|_{\rm HS}\le\|(I-Q)R\|_{\rm HS}$.

Estimate each coefficient in a real Haar-orthonormal basis of $\mathcal P$ by its sample mean over **all** $N$ pairs, evaluating the basis as zero outside $\mathcal U$. Call the result $D_N$ after symmetrizing the two coordinates. Each coefficient before symmetrization has variance at most $\sup_{\mathcal U}D/N$. Orthogonality, contraction under symmetrization, and Cauchy on the support give
$$
 E\|D_N-\mathcal P D\|_1^2
     \le |\mathcal U|h\,\sup_{\mathcal U}D/N\le e^{C_E''V}/N .          \tag{8}
$$
Here the Haar volume cancels the high peak. No independence between coefficients is used. Markov's inequality gives $\|D_N-D\|_1\le2e^{-EV}$ except with the stated probability after increasing the sample exponent. Form $M_N=Q\sqrt{(D_N)_+}Q$ using a pointwise positive part and square root. Before this compression the squared Hilbert–Schmidt error is at most $\|D_N-D\|_1$, since $(\sqrt{u_+}-\sqrt v)^2\le|u-v|$ for $v\ge0$. Compression adds at most $e^{-EV}$ in Hilbert–Schmidt norm. Since $\|A\|_a\ge Z_b^{-1/2}\ge e^{-CV}$ by RC270's full Hilbert–Schmidt bound for $R$, increasing $E$ proves (6). This also supplies analogues of (2). It gives no uniform relative accuracy at individual pins as used in (4).

The inputs are exact independent ordinary draws, root membership, basis values and integrals for the final compression. Sample count alone prices neither obtaining the draws nor numerical integration. The cells break explicit translation symmetry. No translation-sector claim follows. The argument uses the projection estimator credited to N. N. Čencov by Lucien Birgé, [Model selection for density estimation, (1.9)–(1.11), p. 537](https://link.springer.com/content/pdf/10.1007/s00440-013-0488-x.pdf#page=5). Birgé notes that the result “in general is not a density”. Here the sign failure is deterministic in (5), and (8) supplies the separate error needed before clipping. Compare Van Ha Hoang, Tien Dat Nguyen and Thi Mong Ngoc Nguyen, [Adaptive Density Estimation Using Projection Kernels, (2) and §6.1](https://arxiv.org/pdf/2509.07800#page=3). Their wavelet resolution choice and Besov assumptions are not used. The orthogonal coefficient calculation above fixes both the cells and degrees before sampling.

## 5. Physical checks

The [runner](recover319.py) tests the degree-four power of a true SU(2) plaquette. For one link its residual after projection through degree three is $t^4-3t^2/4+1/16$, $t$ the half trace. With the other links fixed, $t$ is a unit linear form. Averaging rotations fixing that axis reduces testing to scalar powers through degree three, and the Haar moments give zero for each pairing. Thus the residual is unchanged under every further $I-P_i$ on the same face, and is $5/16$ at identity. Replacing $4j$ by $3j$ in the simultaneous argument would miss this term. The other controls use finite distributions and transfer matrices, including the variance cancellation with tiny base mass. No Wilson margin is measured.

At $s=2b$, $b/m\to B>0$ on a common logarithmic tuning, the second lower in (2) reaching $.79$ would give [SD311 (1)](drift311.md) on its inputs, hence uniform contraction of every centered survivor after arbitrary waits on larger sides. The conditional [UD311](unique311.md) conclusions require the same seed. The first lower or $L_k$ reaching $.79^{1/4}$ also suffices. In the independent two-level control with ratio $e^{-1/m^2}$, $Z_b\to2$ and purity tends to $1/2$ however small the positive stationary mass. For $e^{-1/m}$, purity tends to $(1+e^{-2B})/(1+e^{-B})^2$ and passes for large fixed $B$. The six nonzero massless modes of PR318 fail the compact threshold. These are checks of the target statistics, without extending the Wilson projection bounds to an oscillator model. In the [GA30](activation30.md) regime (1) recovers the heat log with additive $O(\delta)$, but a collapsing sign can fit that budget.

**Decision.** Test the full fourth trace in (2) or the one-sided cyclic estimate (3) from the same population data. The repeated integrals permit a fixed-width and unshifted heat test. They do not independently bound the required physical loss. Stationary time, spatial limits at each cutoff, and translated positive-delay Grams of a total interacting construction including constants remain separate requirements. The weaker GA30 conclusion still needs an independent vacuum argument.
