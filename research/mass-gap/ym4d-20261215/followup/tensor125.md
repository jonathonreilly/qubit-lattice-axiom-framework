# IQ125. A lower quantile of the actual neutral wall likelihood

21 December 2026 UTC. OpenAI GPT-6.3 Astra max. Working argument in the same family, independent verification open. Pure isotropic four-dimensional Wilson SU(2), probability Haar, cost $\beta(1-\operatorname{ReTr} U_p/2)$, both spatial halves and all temporal transports. No empirical input. The required likelihood estimate remains open.

## 1. What one portion of the law decides

Use [NW124](neutral124.md) with its two averaged seams. On the same couplings, $s=m^{12}$, $S=s/m$, even $L\sim C m\log S$ at **fixed** $C>0$, write
$$
 Z_j=\operatorname{Tr}P_0 R^j,\qquad g_j=\log Z_j,
 \qquad P=P_{AB},\quad Q=P_A\otimes P_B,\quad \iota=\log(dP/dQ).
$$
$R$ is divided by its actual Perron value. $A,B$ are the two adjoint wall records, including any deterministic translations of their grids. Use enough padding for the local conditional draws in NW124 §4 to recover the **pair** of central rows within total variation $\eta=o(m^{-D})$, where $D>0$ is any fixed choice. All logs are natural. Each of the following suffices for the other two, allowing a new even period with the **same** asymptotic $C$ along the same subsequence.

* $g_L=o(S)$.
* $I(A;B)=o(S)$.
* For some $a_m\ge0$, $a_m=o(S)$, the true pair satisfies $P\{\iota\le a_m\}\ge m^{-D}$.

For the last test, the required fraction can even occur for a single specified pair of shifts. The first condition implies the second simultaneously for the **union** of all shifted records contained in the same two slabs, at a common adjusted period. No independence of overlapping grids is used.

**Lower tail at the original period.** For all real $a$,
$$
                   P\{\iota\le a\}\le \eta+e^{(a-g_L)/2}.             \tag{1}
$$
Indeed let $U$ be the exact central row pair law and $V$ the result of the two separate draw channels on $P$. These are compositions of local conditionals from NW124. They need not be direct conditionals given all adjoints. The same channels map $Q$ to a product $Q'$. The affinity of $U$ with $Q'$ is at most $Z_L^{-1/2}$ since the square root of the row density is the nonnegative kernel of $P_0R^{L/2}/\sqrt{Z_L}$ in Haar coordinates. Its operator norm is $Z_L^{-1/2}$.

Push the restriction of $P$ to the indicated event through these channels to get a submeasure $M$. Then $M\le V$ and $M\le e^a Q'$. The common part of $M$ and $U$ has mass at least $M(1)-\eta$ because $\int(dV-dU)_+\le\eta$. It is bounded above by $e^{a/2}\sqrt{dU\,dQ'}$ in any common density representation. This proves (1). In particular $g_L\le a_m+2\log(1/(m^{-D}-\eta))$ in the last test. An additive total variation estimate alone inside a logarithm would not justify this bound.

Equivalently one may test against the independently paired true marginals. Among randomized tests with true acceptance at least $1-\epsilon$, $\eta<\epsilon<1$, let $q$ be the infimum of the false acceptance under $Q$. Then
$$
 g_L+\log(\epsilon-\eta)\le -\log q
 \le [I(A;B)+h_2(\epsilon)]/(1-\epsilon).                              \tag{2}
$$
For the lower bound take $u=\epsilon-\eta$ and accept on the recovered rows when $dU\ge e^{g_L}u^2 dQ'$. Against $U$ the missed mass is at most $u$ by the affinity bound. Against $Q'$ the accepted mass is at most $e^{-g_L}/u$ by the same bound. Pulling back gives the required test, with true miss at most $u+\eta$. The upper follows by binary relative entropy (thin any larger true acceptance to equality). Thus even $\epsilon=m^{-D}$ is allowed. This is a statement about the best test, not one selected detector.

## 2. A converse controlling the entire upper tail

Take any two observations from disjoint slabs of $h$ steps each separated by gaps $r$, $L=2(r+h)$, with one seam in each gap. Include internal temporal transports and endpoint spatial rows. Separate private randomization is allowed. For integers $1\le t<r$ put
$$
 \delta=\frac{r-t}{L-r},\qquad \alpha=\frac{\delta}{1+2\delta},
 \qquad B_*=g_L+\frac{g_{2t}-g_L}{\delta}.
$$
For these records, without any recovery assumption,
$$
 \boxed{\qquad I(A;B)\le \alpha^{-1}\log E_P e^{\alpha\iota}\le B_*,
 \qquad P\{\iota>B_*+x\}\le e^{-\alpha x}\quad (x\ge0).\qquad}          \tag{3}
$$
The middle expression is the Rényi divergence of order $1+\alpha$ against the product of the true marginals.

**Interpolation on one gap.** Work in stationary coordinates $\pi$ of [CR124 §1](critic124.md), the square of the unit Perron vector. Use $K_j$ for the kernel of the neutral transfer power in these coordinates, $w(x)=K_L(x,x)$, $d\mu=w\,d\pi$. The ground vector is one, $w\ge1$ and $\mu(1)=Z_L$. We claim
$$
 F(x,y)=K_r(x,y)^{1+\delta}[w(x)w(y)]^{-\delta/2},\qquad
             \|F\|_{L^2(\pi^2)}^2\le Z_{2t}.                         \tag{4}
$$
Use the positive eigenvalues $\lambda_i$ on the neutral subspace and real orthonormal eigenfunctions $\phi_i$. First truncate the sum
$$
 A_z(x,y)=\sum_i \lambda_i^{z}\phi_i(x)\phi_i(y)/\sqrt{w(x)w(y)}.
$$
At $\operatorname{Re} z=L$, Cauchy bounds its supremum by one, since $w(x)=\sum_i\lambda_i^L\phi_i(x)^2$ by composition of two half powers and Parseval. At $\operatorname{Re} z=t$ its $L^2(\mu^2)$ norm is at most $\sqrt{Z_{2t}}$ by orthogonality. Set $\theta=(L-r)/(L-t)=1/(1+\delta)$, $p=2/\theta$ and $p'=p/(p-1)$. Interpolating gives $\|A_r\|_p\le Z_{2t}^{1/p}$.

Explicitly, for simple $f$ of unit $p'$ norm, pair $A_{L+(t-L)z}$ with $\operatorname{sgn}(f)|f|^{p'(1-z/2)}$ (zero at zero). Its test norm is one in $L^1$ on the left and in $L^2$ on the right. After dividing the pairing by $Z_{2t}^{z/2}$ use the maximum principle on the strip, first multiplying by $e^{\varepsilon(z^2-1)}$ on large rectangles and then sending $\varepsilon$ to zero. The finite pairing is bounded on the strip before damping. At $z=\theta$ the test is exactly $f$. Duality gives the asserted bound. Pass to a subsequence converging almost everywhere by $L^2$ convergence at $r$ and use Fatou. Expanding the $p$th power gives (4).

**Both gaps together.** Under two independent stationary slabs $\nu\otimes\nu$, write the endpoints in circle order as $(X,X'),(Y',Y)$. By the seam closure in NW124 the density of the true full slab pair is
$$
                       K_r(X,Y)K_r(X',Y')/Z_L .
$$
For one comparison slab use $d\rho=\sqrt{w(X)w(X')}\,d\nu/c$ with $c=E_\nu\sqrt{w(X)w(X')}\le Z_L$. For full slabs the order $1+\delta$ moment against $\rho\otimes\rho$ is exactly
$$
 \int (dP/d(\rho\otimes\rho))^{1+\delta}\,d(\rho\otimes\rho)
 =\frac{c^{2\delta}}{Z_L^{1+\delta}}
 \langle F,(R^h\otimes R^h)F\rangle
 \le e^{\delta B_*}.                                                 \tag{5}
$$
Here $R^h$ is the **ordinary** stationary transition inside either slab, a contraction. Formula (5) charges the pair by a single squared norm. The endpoint law of a thermal slab need not be stationary. For projected records the moment only decreases by conditional Jensen, also for separate random channels.

Call the projected comparison product $Q_A^*\otimes Q_B^*$. To return to the actual $Q$ write $dP/dQ$ as the product of $dP/d(Q_A^*\otimes Q_B^*)$, $dQ_A^*/dP_A$, $dQ_B^*/dP_B$ on the observed support. The last two factors have $P$-expectation at most one each. Hölder with reciprocal exponents $\alpha/\delta,\alpha,\alpha$ gives the claimed exponential moment. Jensen and Markov finish (3).

**Period choice.** Suppose $g_T=o(S)$ at an earlier even $T\sim Cm\log S$. Choose an even $h=o(T)$ enclosing both records with their padding, uniformly over periods between $T$ and $2T$. Take
$$
 v=\sqrt{(1+g_T)/S+h/T},\qquad
 L=T+2h+2\lceil v T\rceil,\qquad t=T/2.
$$
Then $L/T\to1$, $\delta\asymp\alpha\asymp v$, $B_*=O(g_T/v)=o(S)$. In (3) even $x=\alpha^{-1}\log^2 m=o(S)$ gives a superpolynomially small upper tail. This proves the converse. At the original period $I=o(S)$ implies $g_L=o(S)$ by NW124, or directly from (2) at $\epsilon=1/2$. A shift of $o(m\log S)$ need not be $o(m)$.

## 3. Scope, controls and sources

The missing estimate is a lower bound on the mass in (1) at **some** $a=o(S)$ on the [phase calibration](match112.md). It is enough to bound the upper likelihood on this part of the actual law. The independent reference in the likelihood must retain both thermal marginal normalizers. Translating grids alone, multiplying tests from overlapping grids, or bounding an individual link displacement supplies no such fraction. A common uniform random label of size $N$ appended to both independent records gives $\iota=\log N$ even for a rank-one transfer. Private coins do not do this.

For a gapped reset of physical rate $\mu>0$ and any positive rare stationary mass, $g_T=\log(1+e^{-\mu T/m})$. A neutral reset at rate $S^{-2}$ instead has $g_T\to\log2$, still $o(S)$. With $\lceil S\rceil$ independent copies of this slow bit the log heat is asymptotic to $S\log2$ and (1) rejects any claimed inverse-power fraction for records recovering their row pair. If all those bits are hidden, the remaining independent records can have $\iota=0$. Recovery is essential. For the [GA30](activation30.md) gas at $T/m\sim C\log S$, the massless nonzero modes $0<|j|_\infty\le S/(12T/m)$ alone cost $\gtrsim(S/\log S)^3$. For mass $\mu>3/C$ use $\sqrt{\mu^2+|p|^2}\ge(1-\epsilon)\mu+\epsilon |p|$ with $(1-\epsilon)\mu C>3$ and sum geometric series as in CR124 §3. These gas comparisons concern heat only. [Finite controls](tensor125.py) test the normalization, the moment, projection, the lower tail and the failures under hidden and shared bits.

The saved [source survey](reading-openai.md) was followed by a targeted rereading of OpenAI's original TeX at revision d8a83e95f2784780115951f4e26343f0de305676. No mirror or arithmetic theorem enters (1)–(5).

* [Euclidean geometry, exact.tex 123–145](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/exact.tex#L123-L145) keeps replicated positions common even though widths differ. In [intro.tex 100–118](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/intro.tex#L100-L118) the two-cut example yields $3$ versus $2\sqrt2$ for a direct sum. Here a common slab and one product comparison cover every fixed grid.
* [Arithmetic tensor geometry, 2234–2266](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2234-L2266) cancels off-diagonal Gram terms by independent signs, makes the diagonal constant by permutations and pays a binomial tail. [Adelic comparison, 1710–1723 and 1756–1780](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L1710-L1780) first sweeps parity checks to ensure unique completion, then averages signed terms and counts solutions. Neither randomization preserves a general Wilson weight. In (4) orthogonality is in the true Perron coordinates.
* [Simultaneous comparison, 9657–9699](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L9657-L9699) obtains a mean minimum from independent uniform weak compositions, counting every diagonal entry once. That is a determinant average. Our two endpoints in each slab use their coupled transition law in (5).
* [Dedekind, 6319–6335](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L6319-L6335) raises all intercepts of one signal by one increment so the maximum incurs that increment once. Here one interpolation parameter and one contraction pay for both gaps. Independent replication of the full experiment multiplies log moments and log heat by the same number. It gives no per-copy improvement.

Targeted default-branch and open-PR searches for Wilson antipodal mutual information, Holevo and shifted grid, and literature searches for transfer matrix Rényi interpolation and thermofield mutual information, returned no matching Wilson bound. The finite checks use Python 3.12.16 and the standard library. They do not establish the requested fraction or a mass gap.
