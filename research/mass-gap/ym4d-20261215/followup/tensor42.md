# TR42. Splitting the entropy of one Wilson string on the original cube

17 December 2026 UTC. Working argument by tensor42, OpenAI GPT-6.3 Astra at max. Same family, no independent verification. Start at [9cb7f267](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/9cb7f267baa983d6ec28b77f921e45f30327e2f2). The finite estimates use [GA30](activation30.md), [NT39 §1](tensor39.md), [DT40 §2](diagonal40.md) and the innovation test of [ET41 §2](et41.md).

Only heats on the **original spatial side** enter. Two spatial entropy decompositions avoid the cost of a torus shortened along two axes. Each remaining row uses a deterministic separated list. For the original undifferenced word the marginal predictor, divided by its sign strength, recovers precisely the surviving low band in averaged mean square under the stated heat bounds. This includes a possible static variable. No upper heat estimate at an interacting matching or simplicity of the vacuum follows.

## 1. Original periods and coarse partitions

Use isotropic four-dimensional pure SU(2) Wilson theory, probability Haar and weight $\exp[-\beta\sum_p(1-\operatorname{Re}U_p)]$ with half trace and $\beta>0$. Take infinite time first, even spatial period $n$, spacing $a$, $L=na$. Write $R=T/\lambda$ at the actual Perron top, in the stationary representation on the physical slice space with law $\pi$, $H=-a^{-1}\log R$, $Z_t=\operatorname{Tr}R^t$. Use ordinary physical heat, with no flat projection. By [J9](joint9.md) one may bound $Z_t$ above by eight times the flat-neutral heat. Logarithms are natural.

Let $P$ be the stationary law of a slab of time width $w\le n/2$, $Q$ the corresponding marginal on the ordinary $n^4$ torus. Use the gauge-invariant sigma field throughout. Then
$$
 D(P\Vert Q)\le\log Z_n .                                           \tag{1}
$$
In fact for a real slab reading $f$, with insertion $K_f$ (initial slice as row),
$$
 (P f)^2\le\|K_f R^{n/2-w}\|_{\rm HS}^2
          =Z_n Q_{\rm full}(f\,\theta f)\le Z_n Q(f^2).
$$
Here $Q_{\rm full}$ denotes the torus law and the other half contains the reflection. The inequality follows by applying the operator to vacuum vectors and reflection Cauchy. This bounds the squared density integral by $Z_n$, proving (1) by Jensen.

Partition any finite record of private signs with gauge-invariant conditional means in this slab into $q$ groups lying in successive spatial slabs normal to one axis. Include all endpoints strictly inside the slabs. Leave cyclic gaps $g_i\ge b\ge2$ in lattice steps, with $b$ even. Fix all public data. Write $P_i$ for the **actual** group marginals. Then
$$
 D(P_{\rm signs}\Vert\textstyle\prod_i P_i)\le q\log Z_b .            \tag{2}
$$
To see this, rotate only the ordinary torus. Its gap kernels $k_g$ against $\pi$ obey
$k_{g_i}(x,y)\le d(x)d(y)$ with $d(x)=\sqrt{k_b(x,x)}$, by splitting off $R^{b/2}$ on both sides and bounding the intervening operator by one in norm. Replacing every gap by this product dominates the torus sign law by $Z_n^{-1}\prod_i t_i Q_i'$, where the $Q_i'$ are normalized slab laws weighted at both ends by $d$, and
$t_i=\langle d,R^{\ell_i}d\rangle\le\|d\|^2=Z_b$ for slab width $\ell_i$. All Perron factors telescope. Thus (1) and data processing bound the divergence to $\prod_i Q_i'$ by $q\log Z_b$. Subtracting $\sum_i D(P_i\Vert Q_i')$ proves (2).

Use $q_x$ such slabs along $x$ with gaps $\ge b_x$ and $q_y$ along $y$ with gaps $\ge b_y$. Place one row parallel to $z$ at each intersection. If $D_*$ is the sign divergence from independent fair signs and $D_{ij}$ the corresponding divergence in one row, then
$$
 D_*\le q_x\log Z_{b_x}+q_x q_y\log Z_{b_y}+\sum_{ij}D_{ij}.           \tag{3}
$$
Indeed split relative entropy first by the $x$ groups, then apply (2) afresh to the **unconditional** record within each single $x$ group, splitting it by $y$. This costs $q_x$ applications. The measure after imposing an observed prefix need not be reflection positive. No such measure is rotated.

## 2. A deterministic row and its undifferenced signs

Take $F$ real gauge invariant, $|F|\le1$, centered in the stationary law, on $[0,d_0]$ and $[-h,h]^3$, integer $h\ge\max(1,d_0)$. Write $g=K_F1$. Use time shift $U_0$ and
$$
 A=J^{-1}\sum_{j=1}^J U_0^{2hj},\qquad G=F-AF,\qquad
 w=d_0+2Jh\le n/2,\qquad r=\mathbb E_P (AF)^2 .
$$
Take $m$ sites per row with even offsets and minimum cyclic separation $s\ge 200 w$, $s\le n/2$. The rows share one path. Given the field draw separate signs of means $\rho F_i$, $0<\rho\le1/4$. With $N=q_x q_y m$ and an absolute $C$,
$$
 \frac{2D_*}{N\rho^2}\le \frac{r}{1-4\rho^2}+B,\qquad
 B=\frac{2}{m\rho^2}\left(\frac{\log Z_{b_x}}{q_y}
       +\log Z_{b_y}+2\log Z_{n/2}\right)+\frac C\rho\sqrt{w/s}.       \tag{4}
$$

Here are the row details. On the torus use auxiliary signs of means $\rho G_i$. Their density relative to independent fair signs in one row is at most
$$
 \frac{Z_{n/2}^2}{Z_n}\big(1+C\rho\sqrt{w/s}\big)^m .                \tag{5}
$$
Indeed for any $k\ge2$ distinct sites bound $|Q\prod G_i|$ by $(Z_{n/2}^2/Z_n)(C\sqrt{w/s})^k$. Expand the $J$-averages and use for each difference, $v_\pm=e_0\pm e_z$,
$$
 1-U_0^{2hj}=(1-U_{v_+}^{hj})+U_{v_+}^{hj}(1-U_{v_-}^{hj}).
$$
For a fixed term with $k_\pm$ differences of the two types, read the torus in each diagonal direction as in DT40 §2. The positive transfer advances two levels. The factorization uses the split crossing plaquette and its private Gaussian feature as in DT40. The ordinary closure retains the tangential shift $(n/2)(e_0\mp e_z)$. In the Schatten estimate the plain trace costs at most $\lambda^n Z_{n/2}^2$ by NT39 §1, reading the skew geometry in time and bounding the length-$2n$ transverse trace by the squared length-$n$ trace. For each sign the anchor spacings in transfer steps are at least $s/2$. Every mark, including residual shifts in the other sign, fits a slab of width $4w$ about its anchor. An inactive difference can cost a factor two per such slab. For each active difference vary the location of this slab by a complex variable of radius $s/8$ in the two adjacent empty powers. The real gaps remain at least $s/4-4w$. Reserve $n/(2p)-4w<4w$ per slab for $p$ the largest dyadic $\le n/(8w)$. The padding inequality GA30.3 and Schatten Hölder on the remaining gaps give the stated plain trace bound, since the reciprocals sum to one. A seam stays in an empty gap. Cauchy on discs of radius $s/16$ along each real shift segment and integration give a factor $Cw/s$ per active difference. Take the geometric mean of the two bounds before summing the $2^k$ terms. For $k=1$ time translation gives zero. Expanding the sign density now gives (5), using $Z_{n/2}^2\ge Z_n$.

Compare the joint law of field and original signs on the stationary slab with field and auxiliary signs on the torus. Relative entropy costs at most
$\log Z_n+m\rho^2 r/[2(1-4\rho^2)]$
by (1), the chain rule and the second derivative $1/(1-t^2)$ of binary negative entropy at mean $t$. Use data processing, then add the log of (5). This gives each $D_{ij}$ and proves (4). In particular the conditioning history in $D_*$ consists entirely of **original signs**. Replacing those prefixes by filtered ones without the comparison would change the prediction problem.

## 3. What the one-string predictor recovers

Across an empty time gap $u\ge1$, read reflected and forward copies on a single stationary path with independent coins. Write $I$ for the mutual information of the two whole strings, $p_i$ for the actual mean of the forward sign conditioned on its predecessors in that string in any fixed order, and $X$ for the forward cut slice. Put $P_E=1_{[0,E]}(H)$, $E>0$, $\nu_g$ the spectral measure and
$$
 W_J(t)=\frac{2}{J^2}\sum_{j=1}^{J-1}(J-j)e^{-a(2hj-d_0)t},\quad
 \epsilon=\frac{e^{auE}}{\rho^2}\sqrt{32 I/N}.
$$
Then
$$
 \begin{aligned}
 &\frac1N\sum_i\mathbb E\big|p_i/\rho-(P_Eg_i)(X)\big|^2
     +\int_{[0,E]} (1-W_J)\,d\nu_g
 \\ &\le B+C\left(\rho^2+J^{-1/2}+(JahE)^{-1}\right)+2\sqrt\epsilon,
 \qquad I\le\log Z_{2u}.
 \end{aligned}\tag{6}
$$
Here $g_i$ are spatial translates of $g$. No prediction conditional on both strings occurs.

For the proof let $w_i(X)=\mathbb E[p_i\mid X]$. The product of the two one-sided innovations has expectation $\langle \rho g_i-w_i,R^u(\rho g_i-w_i)\rangle$. Under independent actual strings its conditional mean given both prefixes is zero and its modulus at most four. The log moment generating bound $8Nt^2$ of ET41 (3) gives
$N^{-1}\sum_i\|P_E(g_i-w_i/\rho)\|^2\le\epsilon$.
The upper information bound follows from the squared endpoint density integral $Z_{2u}$ and the two independent conditional channels. By the entropy chain rule $\sum_i\mathbb E p_i^2\le2D_*$. Expanding the square in (6) thus bounds the first term by
$2D_*/(N\rho^2)-\nu_g([0,E])+2\sqrt\epsilon$.

It remains to estimate $r$ in (4). For $g_-=K_F^*1$, any real $v$ has
$$
 |\langle g_--g,v\rangle|\le\sqrt{2\langle v,(1-R^{d_0})v\rangle},
$$
by testing $F$ against $v(X_{d_0})-v(X_0)$. In the off-diagonal terms of $r$ the unreflected covariance is $\langle g_-,R^{2hj-d_0}g\rangle$. Replacing $g_-$ by $g$ costs $C/\sqrt j$ since $2hj-d_0\ge hj$ and $1-e^{-ad_0 t}\le ad_0 t$. The diagonal costs $1/J$. Consequently
$$
 r\le \int W_J\,d\nu_g+CJ^{-1/2},\qquad
 0\le W_J(t)\le\min(1,2/(Jah t))\quad(t>0).
$$
This proves (6), using $r\le1$. The slowly varying part of the mark is charged once, before the propagation cost.

## 4. Rates and scope

Let $a\downarrow0$, $L\to\infty$, $ah$ bounded above and away from zero, $2au\sim C_*\log L$. Take even gaps $b_x,b_y$ with $ab_i=L^{\sigma_i+o(1)}\to\infty$, $0\le\sigma_i<1$, and fit $q_i\asymp n/(b_i+4h)$ rows per respective axis. Suppose
$$
 \log Z_{2u}\le L^{\delta+o(1)},\quad
 0\le\delta<\nu=3-\sigma_x-\sigma_y,\qquad
 \frac{\log Z_{b_x}}{q_y}+\log Z_{b_y}=o(L).                       \tag{7}
$$
Choose $J\to\infty$, $1/\rho\to\infty$ and $s/w\to\infty$ sufficiently slowly, all subpower, with $m\asymp n/s$. For instance take $J=t$, $1/\rho=4t$, $s\asymp 200wt^4$, with integer $t$ increasing so slowly that $t^7(1+\log Z_{b_x}/q_y+\log Z_{b_y})=o(L)$. Then $B=o(1)$ and $N=L^{\nu+o(1)}$. For each fixed $E<(\nu-\delta)/C_*$ positive, (6) tends to zero. Thus $p_i/\rho$ recovers the **entire** cutoff projection $P_Eg_i$ on the cut in averaged mean square, and all mass on fixed compact subintervals of $(0,E]$ vanishes. This also holds with $I$ in place of short heat in (7), retaining the longer-period estimates.

In particular $b_x=b_y=2u$ gives $(3-\delta)/C_*$ on short log heat $L^{\delta+o(1)}$ with $\delta<1$, and even at $\delta=1$ if $\log Z_{2u}=o(L)$. Compare [WT40](witness40.md) at $3/4<\delta<1$ and [SY41](sy41.md) with a separately shortened rectangle. If $\delta<1$, every $0<\gamma<1-\delta$ also allows exclusion from $L^{-\gamma}$ to any such fixed $E$. First take $J\asymp L^\kappa$ with $\gamma<\kappa<1-\delta$ and use only a smaller fixed upper endpoint $E'$ with $C_*E'<3-\delta-\kappa$. The other diverging factors may remain logarithmic. Then $W_J=o(1)$ above $L^{-\gamma}$. Use the subpower choice from $E'$ to $E$.

With positive-time Gram matching, polynomial approximation in $e^{-H}$ with zero constant passes compact spectral tests including at zero. Consequently the average $\mathbb E(p_i/\rho)^2$ converges to the squared norm of the limiting zero-energy projection, since $E$ is interior to the excluded positive interval. A nonvanishing rescaled marginal prediction in this mean square detects exactly an atom at zero energy. On a total matched span the return ratio over any fixed physical increment $s'>0$ after **every** limiting wait on the complement of the whole kernel is at most $\exp[-s'(\nu-\delta)/C_*]$. This does not control relative errors of vanishing cutoff outputs. Nor does it imply simplicity, totality, or nontrivial matching.

## 5. Uniform slow inputs, controls and costs

There is a separate extension of the **positive-band** conclusion to every unit input $v=1_{[0,1/L]}(H)v$, including its normalized waits. Use ET41 §§1–3 with padding $T_0=n/2$, mark $G'= (1-U_0^{2h})F/2$ and width $w'=d_0+2h$, sign strength $1/2$. Use the same rows with $s/w'\to\infty$. For a nonzero nonnegative part $l$ of the real or imaginary components of $R^{-(T_0-w')}v$ set $b=\|l\|^2$, $f=R^{T_0}l$, $c=\langle f,R^u f\rangle$. Tilt by the product of $l$ at the two outer endpoints divided by $c$. In (1) the slab functional is now $\langle R^u f,K_{\rm mark}R^{T_0-w'}l\rangle/c$. Thus (1) costs an extra $2\log(b/c)$ by the same Hilbert–Schmidt bound. In (2) each application pays that extra once. For each row (5) applies directly at $J=1$, since the signs have means $(F-U_0^{2h}F)/4$. This gives
$$
 \frac{D_*}{N}\le C\left[\frac{\log Z_{b_x}/q_y+\log Z_{b_y}
            +\log Z_{n/2}+\log(b/c)}{m}+\sqrt{w'/s}\right].
$$
As in ET41 (3)–(4), charge the discrepancy between $f$ and $R^u f$ on the marginal by $\|f-R^u f\|^2\le b(u/(eT_0))^2$. Multiply the projected innovation bound by $c$, sum the at most four parts using $\sum b\le e$, $c\log(b/c)\le b/e$, and average a common uniform spatial translation. This bounds
$$
 \frac1{n^3}\sum_x\|P_E K_{G'_x}v\|^2
 \le C\left[\frac{1+\log Z_{b_x}/q_y+\log Z_{b_y}+\log Z_{n/2}}{m}
  +\sqrt{w'/s}+(u/n)^2+e^{auE}\sqrt{(1+\log Z_{2u})/N}\right].
$$
Here the information for a tilted law is at most $\log Z_{2u}+2\log(b/c)$ by the endpoint calculation in ET41. The norm error in replacing $2K_{G'}v$ by $(1-R^{2h})K_Fv$ is at most $2h/n$. Invert on any fixed $[e_0,E]$, $e_0>0$, under (7). No recovery of the kernel for these tilted inputs is asserted.

A fair common bit $B_0$ observed by independent signs of conditional means $\rho B_0$ costs at most $\log 2$ across two strings. Nevertheless $p_i/\rho$ converges to the bit on average if $N\rho^2\to\infty$, since the first $k$ signs divided by $k\rho$ estimate it with mean squared error at most $1/(k\rho^2)$. Discard the first $k=o(N)$ sites with $k\rho^2\to\infty$, using the posterior mean to improve on the estimate for the others. An unobserved independent bit is missed altogether. A massive two-level direction at energy one gives exact return ratio $e^{-s'}$, while a positive spectrum with weights $2^{-j}$ at energies $1/j$, $j\ge1$, gives ratio tending to one by tilting toward arbitrarily small energies. Weights $1,L^{-8}$ at $1,1/L$ have a massive limiting return and ratio tending to one after cutoff wait $16\log L$. These are controls on the inference only. The conditional Wilson trajectories of [QC41](curl41.md) and [SP41](sparse41.md) with a surviving local signal force failure of (7) by the low-band conclusion. This leaves the unsmoothed crossing open.

One may evaluate the marginal predictor by rejecting fresh complete histories until the prescribed prefix occurs. For $k$ preceding signs the expected number per accepted draw lies between $(2/(1+\rho))^k$ and $(2/(1-\rho))^k$. At fixed prefix $\lceil1/(\rho^2\eta^2)\rceil$ accepted draws suffice for RMS error $\eta$ in $p_i/\rho$. The construction assumes exact sampling. The torus and the auxiliary signs bound the law and do not generate independent site samples. Independent full replicas add divergences and log heats, including the rotation costs. A common shift is public and the same on both sides. Reusing one history does not multiply its information budget.

## Sources and next test

Used [the saved reading](reading-openai.md) and [ET41](et41.md). Read these primary proof passages by OpenAI at d8a83e95f2784780115951f4e26343f0de305676.

* [Euclidean geometry, ew.tex 225–245 and 291–295](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/ew.tex#L225-L295) fixes the price at both homogeneous limits and preserves it on copying a common label inside the hull. [Arithmetic tensor geometry 7341–7395](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L7341-L7395) counts cosets by the two projections and the full code, using equal blocks for the entropy interpretation. In (2) the subtraction is instead the exact divergence of each **weighted** marginal to its tilted law. Copying a common bit does not create independent information.
* [Adelic comparison 8208–8260](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L8208-L8260) controls a joint state before splitting and preserves tests by averaging with a fresh partner. [Simultaneous comparison 8478–8545](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L8478-L8545) uses one sample at all scales, separate seeds, and a comparison context. Here the same field supports the entropy comparison, while the coin kernels differ and their change has a quadratic cost.
* [Dedekind application 7405–7483](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L7405-L7483) requires independence of a fresh factor from the preceding correction and cancels the common baseline. In (6) the baseline cancels through the reversed endpoint estimate. No arithmetic theorem or independence of sites is assumed. These are targeted proof readings of the repository sources, without a full audit.

In addition to [the prior search](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round42.md), searches of main and open PRs on Wilson total correlation and marginal entropy and a literature search on reflection positivity, mutual information and Wilson sparse conditioning gave no matching derivation in the material found. [Finite checks](tensor42.py) and [output](TENSOR42.txt) exercise the density, prediction and normalization bounds on a finite Ising torus and elementary probability controls. Using the mean diagonal as a pointwise kernel bound or dropping the reversed endpoint fails there. Next bound $\log Z_{b_y}=o(L)$ at a growing subpower physical time and the short heat on the same nontrivial matching, or obtain a cheaper divergence for the actual groups in (2). Static recovery cannot by itself exclude a shared sector.
