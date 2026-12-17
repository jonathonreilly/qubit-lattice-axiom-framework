# TR44. All successive returns of a Wilson center label

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, tensor44. Exploratory working argument on the ordinary Wilson transfer, using [ES36 §1](sector36.md), [AR38 §§2,2a](artin38.md), [AT43 (2)](thin43.md) and conditionally [TH44](theta44.md). No independent check. Neither the neutral heat bound nor continuum matching follows.

## 1. A dense record, including consecutive returns

Use ordinary isotropic four-dimensional pure Wilson SU(2), half trace, probability Haar, finite $\beta>0$, even periodic spatial side $n\ge4$, infinite time first. Work on gauge orbits with the stationary Perron law $\pi$ and actual one-step Markov transfer $R$. Let $\Gamma$ be its one-step loss above constants in the flat-neutral character. Choose any nontrivial subgroup $H$ of the three-bit character group. Write $1-d_\chi$ for the top in character $\chi$ and put
$$
 D=\max_H d_\chi,\qquad \varepsilon=D/\Gamma,\qquad
 j=\lceil1/\Gamma\rceil,\quad Q=R^j .
$$
Assume $0<\varepsilon$ sufficiently small. $Q$ is positive semidefinite, and its gap in the neutral sector is at least $g=1-e^{-1}$. For each nontrivial character in $H$ the top is simple and every remaining eigenvalue of $Q$ there is at most $e^{-1/4}$ by ES36 (1).

There is one flip-invariant set $A$ with $a=\pi(A)\ge1/2$ and one equivariant label $S$ in $\widehat H$. Start the $Q$ chain on $\mu=\pi(\cdot\mid A)$, use **all** successive visits $X_i$ to $A$ including immediate returns, and write $Y_i=S(X_{i+1})-S(X_i)$. With $p$ the one-return displacement law,
$$
 \boxed{\quad
 \left\|\mathcal L(S(X_0),Y_0,\ldots,Y_{N-1})
     -\mathrm{Unif}(\widehat H)\otimes p^{\otimes N}\right\|_{\rm TV}
     \le C N\varepsilon^2 .\quad}                                      \tag{1}
$$
For every nontrivial $\chi\in H$, $z_\chi=d_\chi/\Gamma$,
$$
 \frac a j\sum_y p(y)(1-\chi(y))=
 d_\chi\big[1+O(z_\chi\log(e/z_\chi))\big].                       \tag{2}
$$
The direct estimate (1) permits $N$ of order $1/\varepsilon$, and even $o(1/\varepsilon^2)$. [WD38 §3](wind38.md) controls observations of a different label at arbitrary deterministic times with an error charged for each reading. Here the label is read only upon visiting $A$. Formula (2) is the common return law of AR38 §2a. The new issue is to control how much **all previous displacements together** can bias its next reading. This requires more than stationarity or a comparison of individual rate eigenvalues.

## 2. A bound on the conditional probability of leaving a label

Here are the needed details of the AR38 construction. Use real unit top eigenfunctions $f_\chi$, and $e_\chi=1-(1-d_\chi)^j\le2z_\chi$. Positivity gives $\operatorname{Var}|f_\chi|\le z_\chi$ from $R$. Use the signs of basis eigenfunctions as label bits. At zeros take the sign of the corresponding product of straight winding traces, whose zero set is Haar null by conditioning on one link per loop, also null for $\pi$. The extension by products gives signs $s_\chi=\chi(S)$ exactly respecting the group almost surely. The basis signs have squared overlaps at least $1-\varepsilon$ with the corresponding eigenfunctions, hence loss at most $3\varepsilon$ under $Q$. A union bound on sign changes gives loss at most $9\varepsilon$ for every product. The spectral separation just stated allows orientations with $\|s_\chi-f_\chi\|_2^2\le C\varepsilon$. All flip actions here are simultaneous on a slice or trajectory, and induce all translations of $\widehat H$.

For $v=|f_\chi|$, $L=1-Q$, we have $Qv\ge(1-e_\chi)v$, so $\|Lv\|_1\le2e_\chi$. If $m_\chi$ is a median, $h=\min((\pm(v-m_\chi))_+,t)$ has support of mass at most one half. By the neutral gap and the nondecreasing unit-Lipschitz clipping in the Dirichlet form,
$$
 g\|h\|_2^2/2\le\langle h,Lh\rangle\le\pm\langle h,Lv\rangle\le2t e_\chi .
$$
Thus $\Pr(|v-m_\chi|\ge t)\le C e_\chi/t$. Since $e_\chi\asymp z_\chi$ and $\mathbb E(v-m_\chi)^2\le C z_\chi$ by the median and variance bounds, integration below and above one gives $m_\chi=1+O(z_\chi\log(e/z_\chi))$. Retain the common set $A$ where all sign agreements hold and $|v-m_\chi|\le K e_\chi$ for all tests, with $K$ an absolute large constant. Each sign exclusion costs $O(\varepsilon)$ by the squared norm bound. A union bound over at most seven tests gives the claimed mass. A different core for each character would not furnish (1).

Write $B=A^c$ and $T=Q_{AA}+Q_{AB}(1-Q_{BB})^{-1}Q_{BA}$ for the return transition, subscripts denoting restriction by indicators. For a function $w$ supported in $B$ in any one character, $|w|$ is neutral and
$$
 \langle w,Lw\rangle\ge\langle |w|,L|w|\rangle\ge ga\|w\|_2^2 .
$$
Decomposition into all characters extends the bound. Thus the inverse is a converging excursion series. $T$ is reversible for $\mu$, positive semidefinite by the displayed formula, Markov by constant extension, and has gap at least $g$ on the invariant functions above constants. Indeed the harmonic extension $u$ of an invariant function $h$ on $A$ solves $Lu=0$ on $B$ and is invariant. Its energy is $a\langle h,(1-T)h\rangle_\mu$ and its variance at least $a\operatorname{Var}_\mu h$.

For the harmonic extension $u_\chi$ of $s_\chi$, set $w=u_\chi-f_\chi/m_\chi$. On $A$, $|w|\le C e_\chi$. On $B$ we have $(1-Q_{BB})w_B=Q_{BA}w_A-e_\chi f_{\chi,B}/m_\chi$. Thus $\|w\|_2\le C e_\chi$ and
$$
 \begin{aligned}
 a\langle s_\chi,(1-T)s_\chi\rangle_\mu
     &= e_\chi/m_\chi^2+O(e_\chi^2),\\
 \|(1-T)s_\chi\|_{2,\mu}&\le C e_\chi .
 \end{aligned}                                                        \tag{3}
$$
The first follows by expanding the energy and using the eigenvector equation. The second restricts $Lu_\chi$ to $A$ using $\|L\|\le1$. The first gives (2) since $e_\chi=jd_\chi+O(j^2 d_\chi^2)$. For $p_y(x)=\Pr(Y_0=y\mid X_0=x)$ and $r(x)=1-p_0(x)$ the second gives
$$
 \left\|\sum_y (1-\chi(y))p_y\right\|_{2,\mu}\le C z_\chi,\qquad
 \|r\|_{2,\mu}\le C\varepsilon .                                  \tag{4}
$$
Indeed the sum is $s_\chi(1-T)s_\chi$, and every nonzero displacement changes some character.

## 3. The entire past and the physical clock

Use a stationary two-sided version of the return chain. For any statistic $|F|\le1$ of $k$ preceding displacements let $h_F(x)$ be its conditional mean at the current state. This function is invariant under every flip. Replace the most recent displacement by zero **only in the statistic** to obtain a shorter statistic $G$. By reversibility
$$
 |h_F-T h_G|\le 2r .
$$
Indeed the previous state given the present has kernel $T$, and the probability of an actual change on that edge is $r(x)$. Project off constants and iterate the invariant contraction. Uniformly in the length of the history,
$$
 \|h_F-\mu h_F\|_2\le 2\|r\|_2/g .
$$
By the Markov property the covariance of $F$ with $1_{Y_0=y}$ is therefore at most $C\varepsilon^2$ in absolute value, using (4) and $p_y\le r$ for nonzero $y$ and $1-p_0=r$. Taking the sign of each conditional deviation for $F$ and summing over the alphabet bounds the expected total variation of the next conditional law from $p$. The initial label is uniform and independent of the full displacement list by symmetry, so revealing it costs nothing. Telescope with the true past and an independent future to obtain (1). This comparison gives no uniform conditional error for a selected rare past.

**One core, including every slower clock.** For any nontrivial subgroup $J\subseteq H$, project $S$ to $\widehat J$ by restriction. Keep $A,j,T$ and every observation time unchanged. The probability of a nonzero projected displacement given $x$ is bounded by half the sum of the character tests in (4) over $J$. Its second norm is therefore at most $C D_J/\Gamma$, $D_J=\max_{\chi\in J}d_\chi$. The preceding proof gives (1) for each such projection with $\varepsilon_J=D_J/\Gamma$ in the error. The laws of the projected letters are the projections of the **same** $p$. This gives simultaneous marginal comparisons, with no claim that the errors of independent couplings on different clocks are jointly realizable.

For a path consequence let $\varepsilon\to0$ on any sequence and pass to a subsequence where $d_\chi/D\to b_\chi$ for all characters. Start as in §1, and at slow time $t$ display the label of the **last** visit to $A$ among grid times $0,j,2j,\ldots\le t/D$ in ordinary lattice steps. On every bounded interval this process converges in the Skorokhod $J_1$ topology to the stationary continuous-time walk with rates
$$
 \rho_y=-|H|^{-1}\sum_{\chi\in H} b_\chi\chi(y)
       =\lim\frac{a p(y)}{jD}\ge0\qquad(y\ne0).                   \tag{5}
$$
Indeed take $N=\lceil (T_0+2)/(jD)\rceil$ for a fixed horizon $T_0$. At deterministic return spacing $jD/a$, (1) couples the list to independent increments with probability of failure $O_{T_0}(\varepsilon)$. Equation (2) and Fourier inversion give (5). The independent waiting counts are geometric, converging after scaling to exponential waiting times, with independent marks proportional to $p(y)$ on nonzero $y$. At least one $b_\chi=1$. The expected jump count is bounded on fixed intervals, so truncating at a large fixed jump count proves the path claim for this deterministic spacing.

For the actual clock under stationary $Q$, the number of visits in $l$ grid steps has mean $la$ and variance at most $C l/g$ by the neutral gap on $1_A$. Starting from $\mu$ costs at most $1/a$ in probability comparisons. On multiplying counts by $jD$, Chebyshev first on a fixed fine mesh and then monotonicity between mesh points give uniform discrepancy $o_P(1)$ from the line of slope $a$ in slow time on $[0,2(T_0+3)]$. Since $a\ge1/2$, inversion gives $o_P(1)$ maximal timing error for the first $N$ returns, including rounding. No independence of times and marks is required. Piecewise linear alignment of the jump times now works, since the limiting finite jump set almost surely has distinct times and avoids fixed endpoints. This proves (5). The statement does not replace the displayed label by an unfiltered sign at every microscopic step. Excursions through $B$ can contain rapid reversals.

The same path conclusion holds on each projected clock $1/D_J$ along a subsequence giving all its normalized limits. It also holds from the stationary origin without rejection. In that case initialize by the first visit at or after zero, extending its displayed label back to time zero. The delay has tail at most $(1-ga)^{l-1}$ for a delay of at least $l\ge1$ grid steps, by the bound on $Q_{BB}$. Its product with $jD_J$ vanishes in probability. The hit location has invariant density
$$
 a[1_A+Q_{AB}(1-Q_{BB})^{-1}1_B]
$$
relative to $\mu$ on $A$, by summing reversed first-hit paths. Its second norm is bounded absolutely. The conditional-mean estimate for $h_F$ works forward by reversibility too. Pairing it with this density minus one shows that the **whole** displacement list, of any finite length, changes in variation by $O(\varepsilon_J)$. Its initial label is still independent and uniform. This adds a single boundary cost. The clock argument uses the original stationary counts, so needs no decoupling of the initial delay.

## 4. Test on the ordinary dynamics

* At $n=s$, $s/m\to r>0$, $\liminf\beta_m/m>0$ in [CS43 §2](seed43.md), take $H$ full, $\xi=2304D_*$ from AT43 (2), so $sD\le\xi=o(1)$. If $s\Gamma\le\sqrt\xi$, then $\delta_s\ge(1-\sqrt\xi/s)^{s/4}\ge1-\sqrt\xi/4$. Otherwise (1) holds with error $CN\xi$, and (5) applies subsequentially. The alternative is finite-cutoff and can hold in a gapless regime.
* If TH44 (1) holds at $s$, at every even $n\ge A_0^2s$ of TH44 one has $\Gamma\ge1-2^{-2/s}$ and $D\le s^{-1}e^{-c(n/s)^2}$. Thus the error in (1) is at most $CN e^{-2c(n/s)^2}$ with an absolute constant adjustment. The first $O(1/\varepsilon)$ consecutive returns can be compared at once. For slower characters project to the subgroup they generate, using its own $D_J$ on the same core. A single character always works as a separate test. A zero rate in (5) need not be zero on a longer clock.
* Every centered gauge-invariant neutral slice observable has ratio at most $(1-\Gamma)^k$ over $k$ steps after every wait by the spectral theorem. The same holds for predictions from contractible local marks. Conditioning the **stationary** neutral trajectory on the initial label leaves its law unchanged by the simultaneous flips. Conditioning also on $A$ changes it by the explicit restriction to that set. A charged top has ratio exactly $(1-d_\chi)^k$ at all waits. At lattice spacing $a_{\rm lat}$ with $a_{\rm lat}s\to r>0$ and $n/s\to\infty$, TH44 makes those ratios tend to one at any fixed physical increment. Local neutral matching does not include them automatically.
* An exact bounded read is $1_{\chi(Y_0)=-1}$ of mean $p_\chi\asymp jd_\chi$ by (2). For relative RMS $u$ take $\lceil1/(u^2p_\chi)\rceil$ independent excursions. Assuming exact stationary draws, acceptance costs $1/a$ draws per starting point on average. The mean return time is $1/a$ grid steps by summing the excursion series against $\mu$, using $(1-Q_{BB})1_B=Q_{BA}1_A$. Each step costs $j$ ordinary transitions. Simultaneous acceptance of $k$ independent starts costs $a^{-k}$ batches. One can also use consecutive returns at the slowest scale. With $b(x)=\Pr(\chi(Y_0)=-1\mid X_0=x)$, the lag-$k$ covariance of the read, $k\ge1$, equals $\langle b-p_\chi,T^{k-1}(b-p_\chi)\rangle_\mu$ by reversibility at both ends. Its absolute value is at most $C z_\chi^2(1-g)^{k-1}$ by (4) and invariance. Summing the diagonal Bernoulli variance and both lag tails gives relative mean square error at most $(1+C z_\chi)/(N p_\chi)$ in a record of length $N$ started at $\mu$. This uses actual visits and no independence across characters. No efficient eigenfunction evaluation or conditional sampler is asserted.

The independent-sign control of AR38 §3 with a neutral energy one or one tending to zero more slowly than $D$ passes the label test in both cases. A hidden neutral energy $o(D)$ defeats the separation hypothesis. A massless Bose gas with the zero mode omitted has the short-heat obstruction of [GA30](activation30.md). The finite example in [tensor44.py](tensor44.py) permits returns to depend on a common fluctuating environment. Omitting the square in (1)'s scale of two successive jump probabilities would lose the path test. Treating the displacements as exactly independent fails already at two returns.

## 5. Targeted readings and comparison

Reused [the OpenAI record](reading-openai.md), [TS43 §6](tensor43.md) and the round44 digest. Additional selected proof steps in OpenAI's math repository at revision d8a83e95 follow. These are method comparisons. No arithmetic or tensor-spectrum theorem is a premise.

* [Euclidean, ew.tex 203–244](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/ew.tex#L203-L244) adds opposite triangles to obtain an exact segment sum and then squeezes both endpoint rescalings. A shared return clock here has to work for the whole sum of displacements.
* [Arithmetic, main.tex 7603–7640](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L7603-L7640) resolves column degrees at logarithmic cost and uses saturation of the second summand in a shear. [Adelic 8356–8406](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L8356-L8406) tracks successive subquotients, then compatible averaging. The Wilson restriction to a common invariant $A$ preserves the neutral gap via harmonic extension, with the mass factor on both sides.
* [Simultaneous 8618–8675](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L8618-L8675) assumes independent fresh ring labels for its harmonic mean bound and balances the supply costs by a square. [Dedekind 7590–7653](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L7590-L7653) samples one share, fixes the other by exact subtraction and charges overlap and extra alphabet. Here replacing the nearest displacement in a test preserves the actual future conditional law. Charging its probability in second norm on both sides is what produces the square in (1).
* Targeted searches on near-invariant aggregates and multiscale Markov dynamics found Volker Betz and Stéphane Le Roux, [pp. 2, 21–22](https://arxiv.org/pdf/1412.6979), in particular the example of smaller transitions surviving projection before condition (5.8). Their comparison concerns perturbed chains. The Wilson proof uses the actual one-step spectrum and exact common return. My direct transverse powering of the magnetic twist at two short sides of order $s\log(n/s)$ lost a logarithm in the area exponent. TH44 §§2–3 avoids the loss by growing the incident lengths first on a quadratic scale.

The next discriminating step is to bound an actual neutral loss or violate (1) on every permitted core at the proposed separation, keeping the rare conditioning cost. A path-space statement for raw sign observations would separately require control inside the discarded excursions.
