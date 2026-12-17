# EC45. Rare observations defeat the projected operator bound at large volume

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, elcheck45. Same-family adversarial research on [EL45](external45.md) and the [round input](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/4af35afce372449fa52060b378418772b84f62a6). No independent review, empirical premise or inference of a small physical energy.

Use the exact stationary Wilson SU(2) pair of EL45 §1 on an even spatial torus of side $n\ge4$, $N=3n^3$, $\beta\ge2$. Write $S=X+Y$ and observe $Z_t=tS+B_t$. Take $K_t$ for the **flat-neutral** simultaneous orbit. There is an absolute $C$ such that
$$
 \Pr\left\{\int_{\beta/2}^\beta \|K_t\|_{\rm op}\,dt<\beta/16\right\}
 \le e^{C\beta}/N.                                                  \tag{1}
$$
This also holds for the larger information of the ordinary orbit. In fact the lower bound uses only posterior projections onto linear combinations of symmetric single-plaquette readings. Thus the proposed logarithmic upper budget of EL45 fails on some admissible stationary crossings. For example take even $n$ just above $\exp(m^2)$ and the crossing of [MC35 §4](matching35.md) with $0<q<q_*$. On the inputs of [RH41](rh41.md) and [DC44 §5](driftcheck44.md), $\beta_m\gtrsim m$ and $\beta_m=o(m^2)$, so the right side tends to zero. This example chooses $n$ **before** the crossing. The result leaves polynomial volumes and the loss for a fixed physical observable undecided.

## 1. Four invariant readings on an exceptional block

At deterministic $t\in[\beta/2,\beta]$ and observation $z$, the posterior has density proportional to
$$
 h(x)e^{z\cdot x}\,h(y)e^{z\cdot y}\exp[(\beta-t)x\cdot y]
$$
against two product Haar laws. Write $b(z)=\mathbb E_t S$ and $C_t=\operatorname{Cov}_t S$, so $D_z b=C_t$. The last kernel is positive semidefinite by the tensor power series. Applying its quadratic form to each coordinate of $x_e$ times the first factor gives $\mathbb E_t X_e\cdot Y_e\ge0$, hence $\mathbb E_t |S_e|^2\ge2$ for every link.

For each link $j$ the dependence of $h(x)$ on $x_j$ at fixed other links has log oscillation at most $10\beta$. Indeed the Perron equation gives $h(x)$ proportional to $M(x)^2\int e^{\beta x\cdot v}h(v)\,dv$. Four spatial faces cost at most $8\beta$ and the integral at most $2\beta$ in log oscillation. Thus the conditional law of $X_j$ given all other variables differs from Haar tilted by $z_j\cdot x_j$ by an additional log weight of oscillation at most $12\beta$. The same holds for $Y_j$. For any prescribed $\epsilon>0$ there is $D$ independent of volume and all other observations so that for $|z_j|\ge D\beta$,
$$
 \mathbb E_t |X_j-z_j/|z_j||^2,\quad
 \mathbb E_t |Y_j-z_j/|z_j||^2 \le\epsilon .
$$
Indeed for a fixed small chord radius $r$, the probability outside that cap is at most the reciprocal Haar mass of the cap of radius $r/2$ times $\exp(12\beta-3r^2|z_j|/8)$. First choose $r$ and then $D$. In particular, for fixed $z_{\ne e}$ there exists $z_e^*$ of norm at most $D\beta$ with $b_e=0$. Minimize the posterior log normalizer on that ball. The radial derivative is strictly positive on its boundary by the cap estimate. Since $\|D_{z_e} b_e\|\le4$, the ball of radius $1/16$ about the minimizer has $|b_e|\le1/4$.

Fix a first-direction link $e$. Each of its four incident spatial faces provides a three-edge path from its head back to its tail. These twelve links are distinct. Prescribe unit quaternion targets $q_j$ on them such that the four oriented path products in order are $1,i,j,k$, using inverses for reversed links. Require $|z_j-2D\beta q_j|\le1$ on these twelve links. By increasing $D$ the mean squared errors of $X_j,Y_j$ relative to $q_j$ are at most $10^{-4}$ uniformly. Require also $|b_e|\le1/2$.

For path $\ell$, form the sum of the two half traces around that face, on $X$ and $Y$. These four numbers give a vector $F$ invariant under separate vertex gauges and separate flat signs, and symmetric between slices. With the targets substituted on the paths it becomes $O S_e$, where $O$ is the orthogonal map taking real parts after right multiplication by the four basis quaternions. Unitary telescoping on six factors per reading yields
$$
 \mathbb E_t |F-O S_e|^2 \le 4\cdot36\cdot10^{-4}<1/4 .
$$
The trace of the raw covariance block is at least $2-1/4$. Projection onto the orbit, or even least squares on the four centered readings with an intercept, loses at most the displayed squared error. Thus $\operatorname{Tr}(K_t)_{ee}\ge3/2$ and $\|K_t\|_{\rm op}\ge1/4$ on this event. The optimizing reading and its position can depend on $z,t$.

## 2. Amplifying observations with dependent posterior means

Pack $M_0\ge cN$ disjoint blocks of thirteen links as above, possible by greedy selection since each block conflicts with a bounded number. Use $i$ for a block, $e_i$ for its central link. Choose $0\le B_i(z)\le1$ as the product of smooth cutoffs for the twelve observation constraints and $|b_{e_i}|\le1/2$, equal to one on the corresponding half radii and zero outside the stated radii. The cutoff derivatives are absolutely bounded.

Condition on the true $S$ for the next calculation. Let $E_i$ integrate only the Gaussian observation block $i$ with mean $tS_i$ and covariance $tI$, holding everything else fixed. These operators commute. Although $B_i$ can depend on every observation, uniformly
$$
 a_i=E_iB_i\ge p=e^{-C_0\beta}.
$$
First put each path observation within $1/2$ of its prescribed center and then the remaining observation within $1/16$ of an available minimizer. All centers and true means have norm $O(\beta)$, the dimension is fixed and $t\asymp\beta$. The Gaussian density lower bound on these balls gives the claim. No measurable choice of minimizer is needed for this integral lower bound.

Put $f_i=1-B_i/a_i$, so $E_i f_i=0$. For $i\ne j$ the inner product in the product Gaussian law satisfies
$$
 \langle f_i,f_j\rangle
 =\langle (1-E_j)f_i,(1-E_i)f_j\rangle .
$$
This is self-adjointness and commutation. The cross term is at most half the sum of the two squared norms. Each squared norm is bounded by $t$ times the integrated squared gradient on the resampled block by Gaussian Poincaré. For example the latter inequality follows by expanding in orthonormal Hermite polynomials on that block, where the scaled gradient form multiplies degree $k$ by $k$ and the variance discards degree zero. The quotient rule, $a_i\ge p$, and Jensen applied to $E_i\nabla_j B_i$ give
$$
 \|\nabla_j f_i\|_2^2\le 4p^{-4}\|\nabla_j B_i\|_2^2,\qquad
 |\nabla_j B_i|\le C\|C_t[e_i,j]\|_{\rm F}\quad (j\ne i).
$$
Here the matrix uses four rows and the columns of block $j$. Differentiation under the block integral is valid by bounded signals at fixed volume, and $S$ is fixed in the Gaussian measure. Consequently after averaging back over $S$,
$$
 \mathbb E\left(\sum_i f_i\right)^2
 \le C p^{-4}\left(M_0+t\,\mathbb E\|C_t\|_{\rm F}^2\right).
$$
Whenever no cutoff is positive the sum is $M_0$. This controls failure even though the posterior means can couple all blocks.

The posterior mean martingale has differential $db=C_t(dZ_t-b\,dt)$ by EL45 §1 applied componentwise. The square identity gives
$$
 \int_0^\beta \mathbb E\|C_t\|_{\rm F}^2\,dt
 =\mathbb E|b(Z_\beta)|^2-|\mathbb E S|^2\le4N,
$$
where the time argument of $b$ is implicit. Divide the preceding second moment bound by $M_0^2$ and integrate. The expected duration in $[\beta/2,\beta]$ with no positive cutoff is at most $C p^{-4}\beta/N$. Outside probability at most $4C p^{-4}/N$ the duration left is at least $\beta/4$, proving (1).

## 3. Controls and open step

An event having probability at least $p$ when its own block is resampled need not occur anywhere with high probability. For independent signs take every event to be even parity of **all** signs. Each conditional probability is $1/2$, yet all failures coincide. The cross terms above are then of full size. It is the integrated Frobenius estimate that charges dependence here. Conversely any one fixed block has very small probability of these large fields, by the Gaussian tails, despite the lower bound for the maximum. The selected modes in (1) can move through space as time changes. Integrating the maximum discards that distinction. No prediction of the mass or vacuum follows from (1).

The direction bounds of EL45 survive this test. The channel replacement concerns the small initial interval, with all radii held fixed. The selected plaquette outputs are invariant under simultaneous flat signs, and conditioning on the radii weights each selected link by only its own radius likelihood after revealing the other links and adjacent slices. Section 2 here needs no such channel replacement at late times.

Targeted repository and open-PR searches for “projected covariance” and “Wilson” returned no matches. For context see Bo’az Klartag and Eli Putterman, [Spectral monotonicity under Gaussian convolution](https://www.weizmann.ac.il/math/klartag/sites/math.klartag/files/uploads/spectral_monotonicity.pdf), §4 near (48)–(49), (58)–(59), on the posterior interpretation of Ronen Eldan's localization. No log-concavity or spectral monotonicity result is imported. [Finite diagnostics](elcheck45.py) test the projection, positivity and dependent-block bookkeeping.

**Next test.** For a prescribed bounded matched reading and its transfer iterates, bound the drift $|\operatorname{Cov}_t(A,S)|^2$ relative to the posterior variance directly, paying the probability of extreme blocks where that reading actually has weight. The maximizing direction over all neutral observables has lost the required uniform budget. Physical loss at the crossing and completeness of any proposed matching remain open.
