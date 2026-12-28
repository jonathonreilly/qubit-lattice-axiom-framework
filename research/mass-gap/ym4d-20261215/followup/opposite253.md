# OD253. Conditional densities from opposite Wilson links and the remaining rare pair

28 December 2026 UTC. Same-family working argument for isotropic pure SU(2) in four dimensions. No framework or empirical input. Sections 1–2 use only the local Gibbs specification. Sections 3–4 import the stated volume-first results. Section 5 gives an adverse control.

## 1. Exact conditional density bound

Use probability Haar on each link, $H_p=\beta(1-\operatorname{Tr}U_p/2)$ once per positive square, $\beta\ge1$, and $W=wH$ for a finite real array with $ww^t=I_k$. An arbitrary fixed translation of the output is allowed. Use ordinary lattice boxes with the required links interior, tori with periods at least five, or the infinite Gibbs specification. Keep all links on the supporting faces free. Given **any** values of the remaining links, there are absolute $c>0$, $a_0>0$, $C\ge1$ such that
$$
 \left|E(e^{i\xi\cdot W}\mid{\rm exterior})\right|
     \le\prod_{p}(1+|\xi\cdot w_p|^2)^{-c},\qquad
 \left\|\frac{d\mathcal L(W\mid{\rm exterior})}{dy}\right\|_\infty
     \le C^k\quad\text{if }\max_p |w_p|\le a_0.                     \tag{1}
$$
Here $w_p$ is the column at $p$. There is no column restriction in the first bound and no rank restriction in either. Use the conditional Gibbs kernel for the pointwise assertion. The estimates also hold given a smaller exterior record or under any probability reweighting on that exterior, including a square of a single remote end. They do not require slowly varying weights, a covariance approximation or a lower on the weight of an event. Under the column cap $\max_p|w_p|\le a_0$, every output set $A$ of finite Lebesgue measure, every raw second-norm unit $g(W)$ and every exterior second-norm unit $h$ satisfy
$$
       |E[h g(W)\mathbf1_A(W)]|\le (C^k|A|)^{1/2}.                 \tag{2}
$$
Use Cauchy with the indicator on $h$. This concerns the original, untilted second norm of $g$. A rare mark can be one of only **two** readings.

**Why the density hypothesis matters.** If the column cap is dropped altogether, take $w=I$ on the $6N$ positive faces of a fixed periodic four-torus of $N$ sites and $\beta=1$. After fixing a single spanning tree on the four-torus, $3N+1$ links remain free. Keeping all within chord distance $d$ of identity has probability at least $c_N d^{9N+3}$ for small $d$, by the bounded strictly positive Gibbs density in this fixed system. Then $W\in[0,8d^2]^{6N}$ of volume $O_N(d^{12N})$. This contradicts a bounded density, and also (2) with $h=1$ and the normalized indicator of the output box. The first bound in (1) need not be integrable in this case.

### The conditional two-link integral

Fix opposite links of $p$ and every other link. The two variables $x,y$ can be written in unit quaternion coordinates on $S^3$, absorbing the two frozen factors into an orthogonal change of coordinates. Their only common action is $H_p$. All other incident traces are linear separately. Thus with respect to product probability Haar the conditional density and the Fourier phase, up to an additive phase constant, have the form
$$
 R(x,y)=Z^{-1}\exp\{\beta(x\cdot y+A\cdot x+B\cdot y)\},\qquad
 F(x,y)=\beta(t x\cdot y+D\cdot x+G\cdot y),                       \tag{3}
$$
where $|A|,|B|\le5$, $D,G$ are arbitrary, and $|t|=|\xi\cdot w_p|$. We prove $|\int R e^{iF}|\le(1+t^2)^{-\gamma}$ for an absolute $\gamma>0$.

Write $\lambda=\sqrt\beta$, $L=|\nabla\log R|/\lambda$ on the product of unit spheres. For each fixed $s>0$,
$$
                         \int R e^{sL}\le C_s .                    \tag{4}
$$
Indeed take the six orthonormal left-invariant unit fields $X_j$ on the two factors. For any one field, $|X_j^2\log R|\le C\beta$. Translate along its measure-preserving flow for signed time $u/\lambda$ and use the lower Taylor bound on the translated log density. Integration yields $E_R e^{u X_j\log R/\lambda}\le e^{Cu^2}$ for either sign. Use $L\le\sqrt6\max_j|X_j\log R|/\lambda$.

Localize around centers $X,Y$ on the spheres. For $x$ use a radial smooth nonnegative bump of $\lambda\,{\rm dist}(X,x)$ supported below a small fixed $h$, bounded below on $[0,h/2]$ and constant near zero. Normalize it to integrate to one against Haar. It also integrates to one in $X$. Use the same kernel for $y,Y$. Thus the original integral is exactly the average of localized integrals over Haar centers. In geodesic coordinates $x=\exp_X(u/\lambda)$, $y=\exp_Y(v/\lambda)$ with arbitrary orthonormal tangent bases, the normalized bumps including Haar Jacobians are bounded in first derivatives uniformly, supported in the two radius $h$ balls, and bounded below on the half balls. This follows from the spherical volume factor $(\sin r/r)^2$ and cancellation of $\lambda^{-3}$ in each normalization. With $L_0=L(X,Y)$, $R_0=R(X,Y)$, the full localized amplitude $a$ satisfies
$$
  |a|+|\nabla a|\le C R_0(1+L_0)e^{C(1+L_0)},\qquad
  a\ge cR_0 e^{-C(1+L_0)}\ \text{on the half balls}.
$$
Use the uniform spherical Hessian bound $C\beta$ on $\log R$ from (3) along these geodesics.

Choose the same first tangent unit for both bases, possible since $X^\perp\cap Y^\perp$ has dimension at least two in $\mathbb R^4$. Write $s=u_1,z=v_1$. For $\Phi=\beta x\cdot y$ the mixed derivative $\Phi_{sz}$ equals one at the centers. It stays between $1/2$ and $2$ and $|\Phi_{ssz}|\le C$ on the coordinate boxes of side $2h$ about zero for sufficiently small absolute $h$. Indeed each differentiation costs $\lambda^{-1}$ on a smooth sphere exponential at bounded argument. The unmixed terms of $F$ may be arbitrarily large.

For $|t|\ge2$ hold the other four coordinates fixed. The squared modulus of the two-variable integral is at most $2h$ times
$$
 \int dz\,dz'\left|\int ds\,a(s,z)\overline{a(s,z')}
              e^{it(\Phi(s,z)-\Phi(s,z'))}\right|.
$$
Apply Cauchy in $s$ and expand, dropping the unmixed $z$ phases after taking absolute values. The derivative in $s$ of the phase difference before multiplication by $t$ is at least $|z-z'|/2$ in modulus, the next derivative at most $C|z-z'|$. One integration by parts or the trivial bound gives the inner modulus at most
$C\|a\|_{C^1}^2\min(1,1/(|t||z-z'|))$.
After integration and square root the localized bound is $C\|a\|_{C^1}\sqrt{\log(2+|t|)/|t|}$. Integrating the remaining coordinates and centers and applying (4) gives the same estimate with an absolute constant in place of the amplitude norm.

For any fixed $T\ge2$ and $|t|\le T$, at least half the $R_0$ mass has $L_0\le C_0$ by (4). Inside both half balls use a fixed small coordinate cube of half side $d=d(T)>0$ about zero. For fixed other coordinates take $s,z$ in $[d/2,d]$ and $s',z'$ in $[-d,-d/2]$. The rectangular alternating difference of $F$ has modulus between $|t|d^2/2$ and $8|t|d^2\le\pi$. Thus the alternating product of the four phases $e^{iF}$, conjugating the negative positions, differs from one by at least $c_T|t|$. Its distance to one is at most the sum of distances of the four phases to any common unit $\zeta$, by telescoping. Square and integrate the rectangle variables and the other coordinates. The amplitude lower gives
$\int a |e^{iF}-\zeta|^2\ge c_T R_0 t^2$ on these centers. Average in the centers and minimize in $\zeta$ to get $1-|\int R e^{iF}|\ge c_T t^2$. Choose $T$ large enough that the preceding large-frequency bound is at most $(1+t^2)^{-1/8}$ above $T$, then choose $\gamma$ sufficiently small using the bounded interval. This proves the pair bound.

## 2. From the pair to all output coordinates

For each supporting face choose one opposite pair deterministically. Color the faces so no action touches links of two chosen pairs of the same color and these pairs are disjoint. The conflict graph has absolute bounded degree by bounded face-link incidence, so greedy coloring uses at most an absolute $d_0$ colors. Conditional on every other link, the pairs of one color are independent and their phases add. Taking absolute values gives the product of the corresponding pair bounds. This holds separately for each color given the original exterior. Taking the geometric mean gives the first assertion in (1) with $c=\gamma/d_0$. Multiplying the color estimates without this root would require a different argument.

Discard zero columns and put $b_p=|w_p|^2$, $v_p=w_p/\sqrt{b_p}$. Then $\sum b_p v_pv_p^t=I_k$ and $\sum b_p=k$. The geometric Brascamp–Lieb inequality gives
$$
 \int_{\mathbb R^k}\prod_p (1+b_p|v_p\cdot\xi|^2)^{-c}\,d\xi
 \le \prod_p\left(\int_{\mathbb R}(1+b_p u^2)^{-c/b_p}\,du\right)^{b_p}
 \le C_1^k .
$$
Take $a_0^2\le c$ so $(1+b_p u^2)^{c/b_p}\ge 1+c u^2$ by Bernoulli. Fourier inversion proves (1).

For completeness, for nonnegative compactly supported continuous functions $f_p$ of positive integral evolve each by the one-dimensional heat equation, writing the positive solution as $u_p$. For $B=\prod u_p(v_p\cdot\xi)^{b_p}$ and $l_p=(\log u_p)'(v_p\cdot\xi)$,
$$
 (\partial_t-\Delta)B
     = B\left(\sum b_p l_p^2-\left|\sum b_p l_p v_p\right|^2\right)\ge0 .
$$
The matrix of columns $\sqrt{b_p}v_p$ has orthonormal rows. Integrating at positive time gives monotonicity since the kernels have Gaussian tails and log gradients grow at most linearly by compact support. At infinity substitute $\xi=\sqrt t\,y$ and use the frame identity and dominated convergence on Gaussian bounds to get the product of the integrals raised to $b_p$. Fatou at zero and increasing continuous cutoffs give the required bound. This is the rank-one heat proof of Ball's inequality, as in Bennett, Carbery, Christ and Tao, [§2, Proposition 2.8, (15)–(18)](https://www.pure.ed.ac.uk/ws/portalfiles/portal/11768532/The_Brascamp_Lieb_inequalities_Finiteness_structure_and_extremals.pdf#page=15).

Under the column cap $\max_p|w_p|\le a_0$, there is also a Hilbert–Schmidt bound on any finite-volume output set $D$. Let $Y$ be any exterior record, $p_Y(y)$ the conditional density and $p(y)$ its marginal. Prediction onto $Y$ on raw $L^2(W)$ after restriction to $W\in D$ has squared Hilbert–Schmidt norm
$$
 \int_{D\cap\{p>0\}}\frac{E p_Y(y)^2}{p(y)}\,dy\le C^k|D| .
$$
The kernel relative to the marginal is $\mathbf1_D p_Y/p$. This bound is insensitive to small values of $p$.

## 3. Removing the bounded part of the last two marks

Use the unselected stationary cylinders of [RA252 §1](rare252.md) with periodic spatial sides divisible by eight, both spatial half weights, integrated temporal links and division by the actual Perron value, followed by a local spatial limit at each fixed $\beta$. Then $\beta\asymp\log m$ as the inverse spacing $m\to\infty$. Use the Gibbs, moment, reflection, cone and compact-curl inputs of [CC247 §§1–2](critic247.md), [CC248 §§1–2](crit248.md) and [AT251](alt251.md). Let $w$ be actual orthonormal face rows of traceless four-cell sums in AT251 §2, with
$$
       \max_p |w_p|\le\beta^{-\delta},\qquad
       1\le k\le\kappa\log\beta                                      \tag{5}
$$
for fixed $\delta>0$ and a sufficiently small constant $\kappa>0$ below. Use $W=wH$ and any measurable $g(W)$ with $Eg=0$, $E|g|^2\le1$. For $Y$ the entire exterior at distance at least $\lceil\beta\rceil$, some constants $r,\sigma>0$ independent of $k$ give
$$
  \left\| E[g\mathbf1_{|W|\le r\sqrt{\log\beta}}\mid Y]
                      -E[g\mathbf1_{|W|\le r\sqrt{\log\beta}}]\right\|_2
          \le C'\beta^{-\sigma}.                                    \tag{6}
$$
Thus an order-one separated pairing of two such raw units must arise from the region where **both** output vectors escape. In particular a normalized reading of an arbitrarily rare set inside the ball, centered after restriction, loses every fixed physical band. For the latter statement, its indicator divided by the square root of its probability has raw norm one before centering. For probabilities tending to zero centering and renormalizing cost a factor tending to one. Use (6) on the uncentered mark, which needs only the norm bound. Pair with its translate reflected in time at a fixed positive physical separation and use the spectral lower there on each bounded band. The estimate permits finite supports of arbitrary thickness for this assertion.

Here are details. Set $\eta=\min(1/400,\delta/2)$. The joint law of $W,Y$ is within $O(\beta^{-\eta})$ in variation of $N(0,\Sigma)$ times the exterior law, $c_*I\le\Sigma\le C_*I$. Use CC247 (1), (3) with $b=\lfloor\beta^{1/10}\rfloor$, smoothing $\beta^{-1}$ and the CC248 §2 trace excess $O(k\beta^{-1/180})$ as in [RA252b §2](rare252b.md). These powers still absorb every fixed power of $\log\beta$. The orientation means cancel. Choose $r^2/(2c_*)\le\eta/16$ and then $\kappa$ so small that
$$
 (2\pi C_*\vee1)^{k/2}\le\beta^{\eta/16},\qquad
 C^k\le\beta^{\eta/8},\qquad
 5^k\le\beta^{r^2/(32C_1)}
$$
with $C$ from (1) and $C_1\ge1$ the AT251 (2) constant for unit rows. On the ball of radius $r\sqrt{\log\beta}$, the normal density is at least $\beta^{-\eta/8}$. The set in that ball where $|g|>\beta^{\eta/4}$ has probability at most $\beta^{-\eta/2}$ and therefore volume $O(\beta^{-3\eta/8})$. By (2) its contribution to prediction in second norm is $O(\beta^{-\eta/8})$, also after centering. On the rest of the ball the joint comparison gives first norm of the centered prediction at most $C'\beta^{-3\eta/4}$ by duality against unit-bounded exterior tests. Its supremum is at most $2\beta^{\eta/4}$. This proves (6) with $\sigma=\eta/8$.

## 4. A power of the coupling for all the ranks in (5)

Write $A=\{|W|>r\sqrt{\log\beta}\}$, $\alpha=r^2/(32C_1)$. Between **two** separated ends of raw second norm at most one on opposite sides of the support along any axis, with $\lceil\beta\rceil$ padding each way,
$$
                         E|f h|\mathbf1_A\le\beta^{-\alpha}.          \tag{7}
$$
Indeed use the common coordinate symmetries, then predict on the two rows in the gaps as in RA252 §2. Under the unnormalized end weight AT251 (2) bounds the integral of $e^{t v\cdot W}$ by $e^{C_1t^2}$ for each unit direction $v$ at $t=r\sqrt{\log\beta}/(4C_1)$ by (5). A half-net of at most $5^k$ unit vectors by disjoint quarter-balls has some projection at least $|W|/2$. Markov's inequality gives (7) by the last constraint on $\kappa$. Make this argument for finitely many directions at each cutoff, using spatial upper limits before varying the cutoff. The rows used for prediction leave room for the fixed padding in AT251. Local measurable products pass by the fixed-cutoff compact Gibbs density argument of RA252 §2. In particular $P(A)\le\beta^{-\alpha}$. This calculation does not apply to $|f|^2$ supported on one side.

Use the fixed physical box and stride of RA252, namely future time length $T$, spatial lengths $B_j$, with $T/m\to\tau>0$, $B_j/m\to b_j>0$, and strides $d_i$ equal to the respective lengths plus $2\lceil\beta\rceil+2$. Write $d x=(d_jx_j)_{j=1}^3$, $\tau_m=d_0/m$. Use the reflected vector $Vg$ and its energy measure $\mu_m$ for $E=-m\log R$ with $R$ the positive time transfer and null transfer at infinity. Put $\epsilon=\min(\sigma,\alpha)$ and $J=\lfloor\beta^{\epsilon/10}\rfloor$. Then
$$
 \int_{[0,1/\tau_m]}\min(E^{-4},J^4)\,d\mu_m(E)\le C',\qquad
 \|R^{\lceil sm\rceil}Vg\|^2\le C'(1+s)^{-4}\quad(0\le s\le J).      \tag{8}
$$
All powers here are independent of $k$ in (5). In [RA252b (1)](rare252b.md) the exponent on $\beta$ decreases as $1/k$, with $k=o(\log\beta/\log\log\beta)$.

For a separated pair of readings, (6) and Cauchy against the other reading give the uncentered pairing of $g\mathbf1_A$ on both copies up to $O(\beta^{-\epsilon})$. Indeed the two tail means have product at most $\beta^{-\alpha}$. Use two grids of translated readings as in RA252 §3, one of the original and one of its time reflection, each indexed by $\{1,\ldots,n\}^4$, $n=\lfloor\beta^{\epsilon/5}\rfloor$, $N=n^4$. On either grid put $v_z=|g_z|\mathbf1_{A_z}$, $S=\sum_z v_z$. On each realization order the occupied coordinate values on each axis. Pairs of occupied labels differing by at most one position on all four lists contribute at most $81\sum_z v_z^2$ to $S^2$ by $2ab\le a^2+b^2$. Every other occupied pair straddles some occupied label on some axis. Group all such terms by the middle label $z$ and axis $i$. With $S_-,S_+$ the sums over all labels strictly to the two sides along $i$, (7) gives
$$
 E[S_-\mathbf1_{A_z} S_+]\le\beta^{-\alpha}\|S_-\|_2\|S_+\|_2
                       \le\beta^{-\alpha} E S^2 .
$$
These sums are deterministic functions of the respective half spaces, with no selection by the middle. Consequently $ES^2\le81N+8N\beta^{-\alpha}ES^2\le81N+o(1)ES^2$. Cauchy between grids bounds their product by $O(N)$ in expectation. For $1\le l\le n/2$, $|x|_\infty\le n/2$, at least $N/16$ pairs have difference $(l,x)$. The forward and reflected supports separate for all those differences. Thus
$$
   \sum_{1\le l\le n/2,\, |x|_\infty\le n/2}
         |\langle Vg,R^{ld_0}U_{d x} Vg\rangle|
        \le C'(1+N\beta^{-\epsilon})\le C'',
$$
where $U$ denotes spatial translations. This groups witnesses before applying the end bound.

For clarity, at $1\le l\le J$ weight the spatial coefficients by the three triangular weights $(1-|x_j|/K_j)_+$ with $K_j=1+\lfloor l\tau_m m/(2d_j)\rfloor$. Their frequencies fit in the sum for large $m$. The product of the three Fejér kernels is nonnegative. At $E\le1/(l\tau_m)$ the lattice cone of [MT200](match200.md) gives $|\sin(q_j/2)|\le\sinh(E/(2m))$ and hence $m|q_j|\le2E$ for principal spatial angles. For $K_j\ge2$, $K_j d_j|q_j|\le2$, so the kernel is at least $4K_j/\pi^2$ by its sine formula. For $K_j=1$ it is one. With the time factor at least $e^{-1}$ this bounds $\sum_{l=1}^J l^3\mu_m([0,1/(l\tau_m)])$ by a constant. Summing cubes proves the first bound in (8), including zero. Split the return at $1/J$ and $1/\tau_m$. Use mass $O(J^{-4})$ below the first, $e^{-2sE}\le C s^{-4}E^{-4}$ between them and exponential damping above the second, with contraction for $s\le1$.

For any waits $l_m\ge0$, $p_m=\|R^{l_m}Vg\|^2>0$, the normalized squared mass through energy $C_0/J$ is at most $C'(1+C_0^4)/(J^4p_m)$. Thus $J^4p_m\to\infty$ suffices. The bound leaves open smaller overlaps.

## 5. A surviving pair even with bounded conditional densities

A reversible control shows why (1), ordinary comparison to a normal and the two-end pressure do not dispose of the escaping output. It concerns one physical transition, without any Wilson locality or four-dimensional cone claim. Let $L\to\infty$, $p=e^{-L^2/4}$ and take a stationary bit with law $(1-p,p)$. Independently redraw with probability $q\in(0,1)$ at every step, else retain it. Let $F$ indicate a change, $u=EF=2qp(1-p)$. With an independent standard normal $Z$ on the transition use
$$
                         W=Z+L(F-u).
$$
Given even the entire bit path, the density is bounded by $(2\pi)^{-1/2}$ and the modulus of its characteristic function is $e^{-t^2/2}$. The joint variation error from an independent standard normal and any exterior record not using this $Z$ is $O(Lp)$ by averaging the translation cost.

In the orthonormal state basis the transition marked by $e^{tW}$ has operator norm
$$
 e^{t^2/2-tuL}
 \left(1-\frac q2+\frac q2
 \sqrt{(1-2p)^2+4p(1-p)e^{2tL}}\right).
$$
The two diagonal entries before the common factor are $1-qp,1-q(1-p)$, the off-diagonal is $q\sqrt{p(1-p)}e^{tL}$ and the trace is positive. The log of the parenthesis has derivative $uL$ at zero and second derivative bounded in modulus by $C L^2 p e^{2|t|L}$ for $|t|\le L/16$ and sufficiently large $L$, by differentiation. This is uniformly bounded there. Outside, domination by the unmarked transition times $e^{|t|L+t^2/2}$ suffices. Hence the two-end norm is at most $e^{Ct^2}$ uniformly in $q$.

For fixed $q$ let $A=\{W>0.9L\}$, $a=P(A)$ and use the centered raw unit of $\mathbf1_A$. Put $B_i=P(Z>0.9L-L(i-u))$. Then $B_0=o(p)$ by the normal tail and $B_1\to1$, so $a\sim 2qp$. The two initial states have flip probabilities $qp$ and $q(1-p)$. Thus the squared norm of the initial prediction is
$$
             \frac{p(1-p)q^2(1-2p)^2(B_1-B_0)^2}{a(1-a)}
                    \ \longrightarrow\ q/2 .                     \tag{9}
$$
It is entirely at energy $-\log(1-q)$. The normalized pair at any fixed number of empty steps therefore survives. With threshold $L+B$ for fixed $B$ the limit becomes $qP(Z>B)/2$, positive and arbitrarily small. With threshold $2L$ it tends to zero and remains positive at every sufficiently large cutoff. The surviving normalized vector is still the same nonconstant bit direction.

Taking $q=1-e^{-1}$ gives a gapped control. Tensor independently with fair signs refreshed with probabilities $1-e^{-1/j}$, $j\ge1$, to get a simple vacuum and energies accumulating at zero, or with a frozen fair sign for an extra invariant. The finite sign products are a complete basis on the sign factors, and all observed laws above are unchanged. These are hidden-sector controls. For a **visible** no-edge control of (8) use the [RA252b §5](rare252b.md) relativistic tower with masses $M_j=2^{-j}$ and weights $M_j^3$. Its fourth inverse moment is bounded since each mass costs at most a constant times $M_j^3\int_{\mathbb R^3}(M_j^2+|p|^2)^{-5/2}d^3p=O(M_j)$. A single retained mass is gapped. Finally, weight $J^{-4}$ at $J^{-2}$ and the rest at one pass (8), yet after $\lceil 4m\log J\rceil$ steps the lower level dominates. This last control tests the denominator in (8) alone.

## 6. Method comparisons and decision

[Boaz Klartag and Joseph Lehec, A note on slicing, v1](https://arxiv.org/abs/2611.32328), 24 November 2026, [text read via PDF mirror](https://arxiv.cnoctave.top/pdf/2611.32328#page=6). Theorem 1, p. 2 gives $L_K\le\sqrt{5/\pi}$ for convex bodies. Theorem 2, p. 3 bounds the contracted third cumulant of an isotropic log-concave vector by applying the quadratic variance input (3) to the contraction itself. In §3, pp. 6–8, (7) changes variables from a Gaussian observation to its posterior mean. In the log-determinant drift the standardized third tensor costs at most four times the covariance trace, giving (8) with total coefficient five. The displayed square-integrability bound makes the local martingale centered. Integrating and taking time $1/10$ gives Theorem 1. This is a comparison with the dimension cost in (1). The Wilson pushforward with a fixed exterior has no established log-concavity here. The conditional Fourier proof uses the actual independent pairs after freezing and the geometric frame identity. It imports no slicing or cumulant theorem.

Main and open PR searches for “Wilson opposite links conditional variance”, “Wilson traceless Lindeberg”, “Wilson geometric Brascamp Lieb”, “Wilson plaquette oscillatory integral” and “Wilson opposite links characteristic function” returned no matches. Compared CC247 §2 on opposite entries of the additive curl matrix, [CC249](crit249.md) on small singular values, AT251, RA252 and RA252b. The [finite checks](opposite253.py) test mixed phases, genuine action incidence, the frame step, grid counting and adverse controls. No independent verification or formal audit.

**Decision.** Retire the part of the raw pair supported inside the growing ball under (5). Keep simultaneous escapes. The control (9) defeats the inference from the two-end pressure to one-sided tightness. A sufficient next estimate is
$$
 E\,|h|^2\mathbf1_{\{|W|>r\sqrt{\log\beta}\}}=o(1)
$$
for unit $h$ on the past row after a fixed positive physical separation, or only for the relevant predicted low-energy ends. It needs more Wilson input. Together with (6) and Cauchy this would exclude a nonzero raw return in this class, and would still permit amplification by vanishing denominators. A total interacting match, uniqueness of the unselected vacuum, GA30.5 and a physical edge remain open.

