# RO224. A projected covariance obstruction at logarithmic running

27 December 2026 UTC. Same-family working argument. [EL45](external45.md) and [EC45](elcheck45.md) test a maximum over readings along a Gaussian localization. Here a five-link fluctuation makes the obstruction exceed a specific logarithmic budget. It survives the **actual asymmetric pilot conditioning** in [GP223](pilot223.md) and [SP223](scalar223.md), using the vanishing heat density at fixed coupling in [DI222 (2b)](decrease222.md). This says nothing adverse about the loss of the one prescribed pilot.

## 1. The budget

Use the ordinary normalized isotropic Wilson circle of [CT222](cycle222.md), spatial volume $V=R^3$, period $N$, $\beta\ge2$. Use either pilot context $C$, $Y=Z_v$, $W=Z_{v+1}$ transported into its frame by the intervening temporal links, $v\ge3$, $N>v+3$. Introduce an independent standard Brownian motion and observe
$$
 S=Y+W,\qquad z_t=tS+B_t,\qquad 0\le t\le\beta.
$$
Write $E_t$ for the conditional expectation given $(C,z_t)$, equivalent to observing the path so far by Gaussian bridges. Let $\mathcal I$ be the gauge orbit of **$Y$ alone**, even modulo flat signs. Write
$$
 K_t^*=\operatorname{Cov}_t(E[S\mid\mathcal I,C,z_t]).
$$
Any larger orbit information increases this matrix in positive order. For every $\epsilon>0$,
$$
 \lim_{\beta\to\infty}\liminf_{v\to\infty}
 \liminf_{R,N\to\infty}
 \Pr\left\{\int_0^\beta\|K_t^*\|_{\rm op}\,dt
                      \ge (25/9-\epsilon)\beta\right\}=1.          \tag{1}
$$
Only $V^{-1}\log\operatorname{Tr}K^j\to0$ in upper limit as $R\to\infty$ then $j\to\infty$ is needed from the fixed-coupling heat estimate for the normalized transfer $K$. The same assertion for the unconditioned stationary pair needs no heat estimate.

For a bounded prediction $F=F(C,Y)$ measurable on the indicated orbit or a larger one, the negative drift of $\operatorname{Var}_t F$ is $|\operatorname{Cov}_t(F,S)|^2\le\operatorname{Var}_t F\,\|K_t^*\|_{\rm op}$ using the corresponding projection. This follows from the likelihood differential in EL45 §1. The scalar pilot may use the ordinary gauge orbit. At fixed $C$ the starting pin $D$ below is known. Integrating the intermediate pin $A$ changes only the incoming factor of the two-row density. The terminal Gaussian likelihood cancels its crossing interaction. Hence the two rows are independent given the display and $C$. For invariant predictions the argument in [MX224 §1](mixed224.md) permits the transported $W$ in place of the raw terminal row. Thus $E\operatorname{Var}_\beta F$ lower bounds the loss upon predicting $F$ from $(C,W)$. A bound on the accumulated operator norm by $\log m+O(1)$ with high probability fails whenever $\liminf\beta_m/\log m>9/25$, in particular at $11/(3\pi^2)$. The strict inequality needed here is $25/9>3\pi^2/11$. The maximizing position and reading may depend on the observations and time. No conclusion follows for the covariance with a fixed $F$.

## 2. A symmetric trial for any set of patches

Put $A=X_2,\ D=X_0,\ l=v-1,\ k=N-v-2$. The early pilot is screened by $(A,D)$. With these two rows fixed the pair law has density proportional to
$$
 f(Y)e^{\beta Y\cdot W}g(W),\qquad
 f(y)\propto K^l(A,y)b(y),\quad g(w)\propto b(w)K^k(w,D),
$$
where $b$ is the spatial half weight. The temporal gauge substitution is valid by the separate end invariances. Normalize both functions to self-pairing one under the exponential kernel. Their pairing is
$$
 r=\frac{K^{l+k+1}(A,D)}
          {\sqrt{K^{2l+1}(A,A)K^{2k+1}(D,D)}} .
$$
All one-step scalar constants cancel. The symmetric trial replacing both functions by $f+g$ dominates the actual density up to $4/r$ by kernel positivity and Cauchy. Give the trial the true $(A,D,C)$ distribution and the identical observation channel. By the KL chain rule the mean conditional divergence of the pair given $(A,D,C,z_t)$ is bounded by
$$
 E\log(4/r)\le \log4+\tfrac12(G_{2l+1}+G_{2k+1}),
 \qquad G_j=\log\operatorname{Tr}K^j.                              \tag{2}
$$
Indeed $E\log K^{l+k+1}(A,D)=h_{N-2}\ge h_N$ by [CT222 §3](cycle222.md). The true row density is $e^{-G_N}K^N(x,x)$, giving $E\log K^j(A,A)\le h_N+G_j-G_N$ by Jensen, also for $D$. The right side of (2) divided by $V$ vanishes in the inner two limits of (1) by monotonicity of $G_j$ and the heat input. One can marginalize $(A,D)$ in the posterior comparison, or keep them and average as below.

Under the symmetric trial given $(A,D,C,z_t)$ the density is proportional to
$\mu(dy)\mu(dw)\exp((\beta-t)y\cdot w)$ for the same finite positive measure on each side. For **every** set $J$ of disjoint five-link patches, put $\Delta_j=\sum_{e\in j}|Y_e-W_e|^2$. Then
$$
 E_{\rm trial}\exp\left(\tfrac{\beta-t}{2}
                  \sum_{j\in J}\Delta_j\right)
                   \le (C_0\beta)^{C_0|J|}.                       \tag{3}
$$
Factor out the constant in the kernel on those links to leave the damping $\exp(-(\beta-t)\sum\Delta_j/2)$. On the remaining links the exponential is positive semidefinite by its tensor series. Partition each selected sphere into at most $(C_0\beta)^2$ cells of chord diameter $\beta^{-1/2}$ by an ambient grid. Without damping the integral is at most the number of product cells times the sum over coincident cells, by Gram Cauchy. On coincident cells damping is at least $e^{-5|J|/2}$. This proves (3) without a charge for the remaining volume.

In particular let $J=J(C,z_t)$ be any such list and $p>0$. By the entropy inequality applied to (3), on $|J|\ge pV$, the average of $E_t\Delta_j$ over $J$ is at most
$$
 \frac{C_1\log(C_1\beta)}{\beta-t}
    +\frac{2\,E[\mathcal D_t\mid C,z_t]}{(\beta-t)pV},             \tag{4}
$$
where $\mathcal D_t$ is the posterior KL with $(A,D)$ still given in (2). Apply the inequality before averaging those pins. The set can depend on the true posterior, held fixed in this comparison. For the unconditioned symmetric stationary pair use itself as trial.

## 3. The local fluctuation

Orient the six edges at a vertex outwards, conjugating quaternions and observation coordinates on reversed edges. Fix one edge $e_0$ and keep the other five free in both rows, denoted $x_i,y_i$. The twelve spatial faces through the vertex join nonopposite pairs, giving the octahedron. Require large observations on $e_0$ and the two outer links of each face with target identity. For each free edge include four fixed return paths to the vertex through $e_0$ with target products $1,\mathrm i,\mathrm j,\mathrm k$. This is possible in a fixed box. Connect each free endpoint to the endpoint of $e_0$ in the punctured box with identity targets. From the latter endpoint take an identity path to one of three distant disjoint plaquettes, go around it and retrace that path, or use no detour. Assign one link on each such plaquette its prescribed quaternion, keeping it off all connecting paths. All loops are contractible in the ambient torus. Repeated path links are allowed.

Fix a small $\eta>0$. Require all these pinned observations within distance one of $H\beta$ times their respective targets, for a sufficiently large constant $H=H(\eta)$. The conditional mean squared error of each corresponding quaternion in either row is at most $\eta^2$. Indeed conditional on the rest the other log weight has oscillation at most $12\beta$ by the six incident faces, including the crossing with reduced coefficient $\beta-t$. Compare an exterior cap complement to a cap of half its radius as in EC45 §1. This applies with $C$ retained, since the pilot does not involve the two rows. On the five free links require the observation list within Euclidean distance one of
$$
 z_i=\beta(d-p_i),\qquad |d|\le D_0,\qquad
 p_i=\begin{cases}1&i\text{ adjacent to }e_0,\\0&\text{otherwise},\end{cases}
$$
where $1$ is the identity quaternion. Also require $|E_t m_*|\le\eta$ for $m_*=(\bar x+\bar y)/2$, bars denoting five-link averages. Call these requirements activation.

At any activation put $L=1-|m_*|^2$ and $\delta=1-(|\bar x|^2+|\bar y|^2)/2$, so $0\le L-\delta\le\Delta_j/20$. Then
$$
 3 E_t\delta\le 2\sqrt{E_t L}+O(\eta+\beta^{-1}\log\beta).          \tag{5}
$$
For the proof, condition on all remaining field links, with the crossing in temporal gauge. After division by $\beta$, replacing the pinned quaternions by their targets gives the following log weight up to a constant, with expected uniform error $O(\eta+\beta^{-1})$ by telescoping over the changed links.
$$
 \sum_{i\sim j}(x_i\cdot x_j+y_i\cdot y_j)
 +(1-t/\beta)\sum_i x_i\cdot y_i+
 \sum_i [(d+a_i)\cdot x_i+(d+b_i)\cdot y_i].
$$
The sum is over unordered surviving octahedron edges. The four interactions with the fixed edge cancel the $p_i$. The remaining temporal staples have unit forces $a_i,b_i$. The true scaled log weight on ten spheres has a uniform Lipschitz bound depending on $D_0$. Its expected shortfall from its maximum is $O(\log\beta/\beta)$ conditionally, by integrating the normalizer on a ball of radius $1/\beta$ about a maximizer and using nonnegative KL to probability Haar.

Compare with all ten quaternions equal to a common $q$ maximizing the total linear term. That value is at least its value at the ball point $m_*$. Hence the actual linear advantage is at most $10\sqrt L$ by Cauchy, with the common $d$ canceled. The crossing cannot improve. The spatial loss is at least $15\delta$ by the graph Laplacian gap three on $K_{1,2,2}$, whose nonzero eigenvalues are $3,3,5,5$. Average and divide by five to obtain (5). In particular
$$
 E_t L\le 4/9+O(\eta+\beta^{-1}\log\beta+E_t\Delta_j)
$$
by $2\sqrt s\le 3s/2+2/3$.

The four groups of five half traces on $Y$ with the chosen return paths recover $2\sqrt5\,\bar x$ up to mean squared error $O(\eta^2)$ after scaling. Indeed taking real parts after right multiplication by the four basis quaternions gives an orthogonal map, and each fixed product has bounded telescoping cost. These are gauge and flat invariant. Thus projection of $2\sqrt5\,m_*$ onto the observed orbit information has squared error $O(\eta^2+E_t\Delta_j)$. Its four rows as a linear map on $S$ are orthonormal, since $2\sqrt5\,m_*=\sum_i(x_i+y_i)/\sqrt5$. The trace divided by four gives
$$
 \|K_t^*\|_{\rm op}\ge 5(E_t|m_*|^2-|E_t m_*|^2)
                     -O(\eta^2+E_t\Delta_j)
 \ge 25/9-O(\eta+\beta^{-1}\log\beta+E_t\Delta_j).                \tag{6}
$$

## 4. Simultaneous activation

Pack $M\ge cV$ disjoint translated observation blocks including the pins. Work on $\eta\beta\le t\le(1-\eta)\beta$. Uniformly over all other observations each block can be activated with slack. First put the pins within half their tolerances. On the free links minimize the log posterior normalizer as a function of the common $d$ in the displayed ball, taking the reference measure independent of $d$ and retaining only the linear likelihood in $z_t$. Its derivative is $10\beta E_t m_*$. For sufficiently large absolute $D_0$ the radial derivative is strictly positive on the boundary by the one-link cap argument. At the interior minimum $E_t m_*=0$. Derivatives of this mean with respect to the twenty free coordinates are bounded uniformly by boundedness and the covariance formula, so a ball of radius $c_\eta>0$ about that list meets the half tolerances.

For clarity, here is the amplification from [EC45 §2](elcheck45.md) with the new constraints. Use Lipschitz cutoffs $0\le B_j\le1$ supported on activation and one on half tolerances, using distance to the compact set of allowed target lists on the free links, multiplying the local distance cutoffs and the cutoff on $|E_t m_*|$. Conditional on $(S,C)$ let $P_j$ average just the independent Gaussian observations of block $j$. The preceding balls give $a_j=P_jB_j\ge p_0=e^{-C_\eta\beta}$ for every choice of other observations by a Gaussian density lower bound. With $f_j=1-B_j/a_j$, $P_j f_j=0$. On distinct blocks the conditional inner product obeys
$$
 \langle f_i,f_j\rangle=
 \langle(1-P_j)f_i,(1-P_i)f_j\rangle
$$
by commutation and orthogonality. The conditional squared norm of $(1-P_j)f_i$ is at most $t\|\nabla_j f_i\|_2^2$ by Gaussian Poincaré (expand in Hermite polynomials). The quotient rule and Jensen give $\|\nabla_j f_i\|_2^2\le4p_0^{-4}\|\nabla_j B_i\|_2^2$. For $j\ne i$ this last derivative uses only the mean cutoff, bounded by $C_\eta$ times the Frobenius norm of the block of $C_t=\operatorname{Cov}_t S$ with free rows in $i$ and columns in $j$. These bounds hold for weak derivatives of the Lipschitz functions. Thus
$$
 E\left|\sum_j f_j\right|^2
 \le C_\eta p_0^{-4}(M+t E\|C_t\|_{\rm F}^2),
 \qquad
 \int_0^\beta E\|C_t\|_{\rm F}^2 dt\le E|S|^2\le12V.
$$
The second bound follows by the posterior mean martingale differential $d E_t S=C_t(dz_t-E_t S\,dt)$, applying the square formula given $C$. If fewer than $p_0 M/2$ blocks activate then $\sum f_j>M/2$. At an independent uniform time in the stated interval this failure therefore has probability tending to zero at fixed $\beta,\eta$ as $V\to\infty$.

Take $J$ the activated list. On success, average (6) over $J$ and use (4) at $p=cp_0/2$. The second term of (4) vanishes in probability by (2) in the inner two limits. The first is $O_\eta(\log\beta/\beta)$. Consequently on the indicated interior interval outside a set of time fraction tending to zero in probability in those limits, the operator norm is at least $25/9-O(\eta)-O_\eta(\log\beta/\beta)$ with any fixed additional slack. This follows by Fubini and Markov for the failure fraction. The omitted endpoints cost a further time fraction $2\eta$. Send $\beta$ to infinity and then $\eta$ to zero to prove (1). No uniform bound at a joint growth of volume, wait and coupling follows.

## 5. Sources and stress tests

Read Yuansi Chen and Ronen Eldan, [Localization schemes](https://arxiv.org/pdf/2203.04163), Claim 22, (13)–(15) and §3.1.1 through the drift inequality before (20). The variance cost of a projected direction is the issue here. Compare Pierre Bizeul, Boaz Klartag and Joseph Lehec, [Presenting a proof of the Kannan–Lovász–Simonovits conjecture](https://arxiv.org/pdf/2610.05474), §6 around (46). Their covariance-normalized evolution starts with a log-concave law. The observation here has identity driving matrix to cancel the actual Wilson crossing at the terminal time. We use the bounded Gaussian likelihood calculus directly. No KLS conclusion is imported. Targeted main and open PR searches for stochastic localization returned no matches. The relevant pushed-branch predecessors are EL45, EC45 and the different all-tilts obstruction [OL98](outside98.md).

The [finite check](rare224.py) tests the graph gap, concentration comparison and symmetric trial on small finite models. Comparing independent Gaussian modes with ratios $r=e^{-\omega}$ and variance $r/[\beta(1-r^2)]$ as in GP223, the stationary sum variance is $s_r=2r/[\beta(1-r)]$. The full posterior covariance of the sum is diagonal with entries $s_r/(1+t s_r)$. With a largest ratio $r_*$ its integrated operator norm is exactly $\log((1+r_*)/(1-r_*))$. This fits $\log m+O(1)$ for $r_*=e^{-M/m}$, $M>0$ fixed, and diverges in the massless spatial limit. Gaussian pilot conditioning only decreases the covariance upper, and can change the massless comparison at fixed wait. The obstruction (1) uses compact Wilson links and rare forcing of bounded blocks. A high cost in the operator estimate does not determine whether the selected pilot decays. The relative loss after arbitrary late waits, total match, vacuum and physical edge remain open.

## 6. One distinction for a prescribed signal

The forcing used in (6) is cheap to find by maximizing after observation. It can be very expensive for a direction selected without the decisive pin. To quantify this, take any fixed bounded scalar $F(C,Y)$ as in §1. Let $U_j=\operatorname{Cov}_t(F,S_{j,\mathrm{free}})$ on the five free links of patch $j$. Choose nonnegative weights $w_j$ summing to at most one, each measurable from $C$ and all observations except its own $e_0$ at this fixed time. Then
$$
 E\sum_j w_j\mathbf1_{\{j\ {\rm activated}\}}|U_j|^2
       \le 20 e^{-c_H\beta} E\operatorname{Var}(F\mid C).
$$
Indeed Cauchy gives $|U_j|^2\le20 E_t[(F-E[F\mid C])^2]$ since $|S_{j,\mathrm{free}}|^2\le20$. Pull the observable factors inside that expectation. For each $j$ separately condition on $C,Y,W$ and the other noises. The $e_0$ pin requires a Gaussian of variance $t\le\beta$ in its target direction and mean at most $2\beta$ to reach $H\beta-1$. This costs at most $\exp[-(H-3)^2\beta/2]$ for $H>4$. The weight is unchanged. Sum and use the weight bound. Integration in time costs at most another factor $\beta$. This stays relative even on very small signals. Unweighted summation over the spatial volume or weights chosen after seeing each pin would lose the proof.

**Decision.** Retire the all-orbit integral budget in the range of (1). Keep the fixed prediction, and test a conditional channel bound on the moving row in MX224 that charges exceptional contexts by their actual contribution to the score.
