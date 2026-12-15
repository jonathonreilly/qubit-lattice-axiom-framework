# A polynomial threshold for a single spatial cube

**Conditional mathematical argument.** Use the same representative, axes, momentum comparisons and downstream implication as the [December notebook](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/db64d2c37fa8eccea74689296f248f39bc76d985/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-fresh-attack-astra63/build.md), §§226, 248–253, 415–417 (OpenAI gpt-6.3-astra). Theorem 479 already gives a qualitative one-cube criterion with an earlier heat count and one ordered energy. The new argument gives a polynomial cost in the number of allowed low levels in the ordered Wilson setting, and lets the earlier count enter **logarithmically**. The constants from Proposition 791 have not been evaluated. The physical estimate in the box remains open.

## Precise test

Choose one physical spatial side $s$, a fixed positive integer $r$, and $0<q<w<1$. Measure length in units of $s$ and energies in reciprocal units, writing $e_i=s E_i$ for excitation energies including $e_1=0$, and
$$
 M(v;L)=\sum_i \exp(-v e_i(L)),\qquad
 B=M(q;1^3),\quad \rho=w-q,\quad a=1-w.
$$
All data belong to one matched extraction, with the same tuning in every shape. Missing positions have infinite energy. Fix $R,J_0,p_*,C_1$ from §§415–417, with $C_1$ large enough to choose a prime $p_* \le p\le C_1r$ exceeding $128(r+1)$ by Bertrand's postulate. Allow any prime in this range, including choices below the automatic bound if $p\ge p_*$ and the following label test holds. In each direction require that the first $r$ positions with finite energy on the unit cube, together with zero, use a set $S_d$ of at most $p/128$ momentum residues modulo $p$. Use a joint eigenbasis inside ties. For $p>128(r+1)$ the test is automatic. Require $J_0 p w\ge1$. Write
$$
 A=R J_0 p w,\quad J=\left\lceil\log_2((A-w)/a)\right\rceil,\qquad
 L_*=\log(r+1).
$$
For a sufficiently large absolute $C$, the following single-cube estimate suffices for the gap conclusion **of Proposition 791, with all its hypotheses on construction and transfer to the continuum**:
$$
 \rho\,e_{r+1}(1^3)\ \ge\
 C\left[\log B+2^{3J}\left(r+\frac{L_*}{a}\right)\right]. \tag{P1}
$$
The proof gives (1675) as a separate conclusion before any continuum identification. In particular, taking $w=3/4,\ q=1/2$ and the automatic choice $p=O(r)$, the simpler condition is
$$
 s E_{r+1}(s^3)\ \ge\ C'\big[r^4+\log M_{\rm phys}(s/2;s^3)\big]. \tag{P2}
$$
Here $M_{\rm phys}$ uses unscaled physical time. When the momentum sets allow $p$ independent of $r$, the fourth power in (P2) can be replaced by the first power, with a constant depending on $p$. There is no estimate for the rank in terms of the gauge group, and the earlier heat count cannot be deleted from this argument.

## Inputs and proof

The ordered heat comparisons in (1017), Theorem 524 and (105) have the following consequences. At fixed spectators, for $v<x\le y$, let $g=\log M(v;x)$ and $R'=(y-v)/(x-v)$. Then
$$
 \log M(v;y)\le \frac{y}{x-v}g,\qquad
 e_i(y)\ge (R')^{-1}e_i(x)-\frac{g}{x-v}.                     \tag{P3}
$$
The second bound holds also for the first position in any fixed set of momentum labels, with the **whole** $g$. Indeed, the quantity compared multiplicatively is $e_i(x)+\kappa(v)-\kappa(x)$ with nonnegative decreasing correction $\kappa$. Crossing the two time readings gives $(x-v)\kappa(v)\le g$. The first bound follows by the power norm inequality for the crossed trace, removing the two-direction bulk and using $\kappa(x)\le\kappa(v)$. We use (P3) only at fixed lengths on the representative. Applying it to freely changing cutoff spectra would require another argument.

Track the minimum $E$ of four positions, the ordinary $(r+1)$-st and the lowest level outside $S_d$ for each $d$. Initially it is $e_{r+1}(1^3)$. In the case $E=\infty$ all four lists stay empty at those positions by the imported comparison and the conclusion is immediate. In any shape each of the four unwanted sums at a time increment $\Delta>0$ above $v$ is bounded by $M(v)\exp(-\Delta E)$. Heat the initial cube to $v_0=q+\rho/2$. By (P1) every unwanted sum is at most $\exp(-D)$ for $D=C_*r$, choosing $C_*$ large enough for (1675) and then $C$. In particular $\log M(v_0)\le L_*$.

Now target *any* spatial triple in $[J_0 p w,A]^3$. Change one side at a time, doubling $x-w$ or stopping at the target if closer. There are $N\le3J$ changes. At the $j$-th change increase the time after the move by
$$
                  \Delta_j=(\rho/4)2^{j-N},\qquad 1\le j\le N.
$$
All current times stay below $w$, so $R'\le2$, $x-v\ge a$ and $y/(x-v)\le 2+1/a$. As long as the previous log count is at most $L_*$, (P3) gives, with $E_j$ the new minimum and $E_0=e_{r+1}(1^3)$,
$$
 E_j\ge 2^{-j} E_0-2L_*/a,\qquad
 \log M(v;\text{new shape})\le(2+1/a)L_*.
$$
Consequently the logarithm of **each** unwanted sum at the new time is bounded above by
$$
 (2+1/a)L_*+2\Delta_j L_*/a-\rho\,2^{-N} E_0/4\ \le -D.
$$
This closes the induction because the ordinary tail bound leaves at most $r$ other positions, each with weight at most one. The increasing time increments are what avoid multiplying a large count at every change of side. At $w$ apply monotonicity. Taking $n=J_0 p w$ in the scaled units gives exactly the four bounds (1675) on $[n,Rn]^3$ at $n/(pJ_0)=w$. Proposition 791 applies. The number of steps is independent of the refinement and the same $S_d$ work throughout. As $2^J\le 2A/a$, (P2) follows.

## Attack on the input

For $q\le1/4$ take $w=\max(2q,1/(J_0p))$. Then $\rho\ge w/2$ and the threshold on $e_{r+1}$ is at most a constant times
$$
 \frac{\log B}{w} + r p^3 w^2 .
$$
For counts alone $e_{r+1}\ge q^{-1}\log((r+1)/B)$ by ordering. With $r$ of order $B$, and the automatic prime of order $r$, this recovers a sufficient aspect of order $B^2$ after taking a large constant in $1/q$, as in (1050). It does **not** improve that worst-case exponent. It is the separate energy measurement that can help. For example a list flat on $r$ positions with a higher shell of multiplicity $N$ and energy $H$ has $B=r+N e^{-H/2}$ at $q=1/2$. A count-only test at aspect two may fail by an arbitrary factor while (P2) passes for $H$ large enough at each fixed $N,r$. Letting $N$ be exponential in $H$ can defeat this comparison. This is a list control, not a model of all crossing laws.

A further attempt to reduce the prime cost by cancellation of inverse Fourier phases led to bilinear Kloosterman estimates. [Ping Xi, Theorem 1.2](https://arxiv.org/abs/2211.14702) uses a small sumset hypothesis. The momentum labels of a low-energy list have no such bound here. The phase multiplication in (1097) only handles multiples of one label. Combining two phases would need control of the overlap of their eigenfunction moduli. Disjoint support already defeats that inference for general positive semidefinite kernels with nonnegative entries. See the exact finite controls in [one_box.py](../tests/one_box.py). This leaves the intermediate-coupling distribution of the *whole* list unresolved.

## Three ordinary sums on one spatial cube

We can remove both the individual energy reading and the momentum reading. This is the main application of (P1). Keep the matched representative and add (1667) from Theorem 785 in §413. On one cube of spatial side $s$ use $Z_j=Z(js/4;s^3)$, $j=2,3,4$, with the same tuning, including the same layer normalization. Put
$$
 H=\frac{Z_2^2}{Z_4},\qquad
 D=H\left(1-\frac{Z_3^2}{Z_2 Z_4}\right).
$$
Both combinations cancel a common factor exponential in time. Multiplying all three by a common multiplicity does change $H$ and $D$ and is not allowed. A sufficient test for the same gap conclusion is
$$
                         D\le e^{-C_2 H} .                       \tag{P4}
$$
Here $C_2$ is an absolute, sufficiently large constant, still unevaluated. In particular it suffices to make $(-\log D)/H$ unbounded along a sequence of such tests on the same representative. A fixed box passing the threshold is enough. The sequence formulation is useful when the threshold is unknown. The convention at $D=0$ is $+\infty$.

**Proof.** Write $x_i=e^{-sE_i/4}$, $m_j=\sum_i x_i^j$, so $x_1=1$ and the ratios above hold with $Z$ replaced by $m$. With $b=m_3/m_4$,
$$
  1\le m_2\le H,\qquad
  \sum_i x_i^2(1-bx_i)^2=m_2-m_3^2/m_4\le D .
$$
In particular $1\le b\le1+\sqrt D$. For $D\le1/4$, let $r$ count the $x_i>1/2$. Then $1\le r\le4H$, and the tail obeys $\sum_{i>r} x_i^2\le16D$. Consequently $sE_{r+1}\ge 2\log(1/(16D))$, with an empty tail allowed.

Now average (1667) at $T=s$ over the spatial torus. The normalized heat character averages to the weight fraction at zero integer momentum. Hence
$$
             \sum_{k_i\ne 0} x_i^4
             \le K_0 m_4(1-m_3^2/(m_2m_4))\le K_0 D .
$$
For $K_0D<1/16$ every one of the $r$ leading positions therefore has zero momentum. Even a single moving position in that list would contribute more than $1/16$. The prime in (P1) may now be fixed once and for all, large enough to accommodate the singleton residue sets. With $q=1/2,w=3/4$, the right side in the resulting energy test is bounded by $C_p(r+\log m_2)\le 5C_p H$. Condition (P4) implies this test after choosing $C_2$ large enough, since $H\ge1$. This proves the assertion.

**What was gained.** The count and aspect bounds in (1687)–(1688) can lose force at a fixed aspect with many stationary levels. Here the price is a very small defect. Using (P2) alone gives the sufficient regime $D\le\exp(-C H^4)$. An arbitrary heat list can have multiple equal ground positions with different momenta. **Correction.** In the Wilson family (1667) can be dispensed with. See [phase doubling](../followup/phase.md) and the stronger [inverse polynomial criterion](../followup/polynomial.md). The defect in (P4) uses a different set of three times from (2567).

**Failure test.** Hold $s$ fixed. For a list with $r$ leading ones and one further $x=\epsilon$, $H\to r$ and $D$ is asymptotic to $\epsilon^2$ as $\epsilon\downarrow0$. Merely increasing $r$ at a fixed intermediate $x$ makes the relative defect small, while $D$ tends to $x^2(1-x)^2$ and (P4) can fail badly. The absolute factor in the test is material. Neither an upper bound on $D$ of the required strength nor a uniform bound on $H$ has been shown on the matched Wilson trajectory.

## A local correlation formula for both inputs

There is a way to attack (P4) using only connected correlations between separated layers. The normalization cancels **before** one estimates those correlations. The following identities hold at finite cutoff, irrespective of the validity of the continuum imports.

Put $n=4m$, with $m\ge4$, and use a spatial $n^3$ torus. A word of length $k$ denotes a time circle of $km$ lattice spacings, with one marked time step per $m$ steps. On each marked step the $3n^3$ temporal plaquettes have common coupling $a$ or $b$ according to the letter $A$ or $B$. All other plaquettes, including the spatial ones, have the original coupling $\beta$. A pair of words denotes two independent circles, and $F(W)$ is the log partition function, added across circles, with normalized Haar measure. Define
$$
 \begin{aligned}
 L_H(a,b)&=F(AB,AB)-F(ABAB),\\
 L_R(a,b)&=F(AB,AABB)-F(AAB,ABB).
 \end{aligned}                                                     \tag{P5}
$$
At $a=b=\beta$ these are $\log H$ and $-\log(1-D/H)$ respectively. Each expression vanishes identically on **both** axes $a=0$ and $b=0$. Indeed zeroing a temporal layer severs the circle at that layer. No remaining plaquette uses its time links. Cutting at all occurrences of one letter leaves independent open chains of the same lengths on the two sides of each subtraction. Measured in units of $m$, those lengths are $2,2$ in the first line and $1,2,3$ in the second, for either cut. Each surviving marked step has the coupling of the other letter.

For a configuration of circles $W$ write $S_A,S_B$ for sums of half-traces on the corresponding temporal plaquettes. Then, for $i=H,R$,
$$
 L_i(\beta,\beta)=\int_0^\beta\int_0^\beta
  \big[\operatorname{Cov}_{W_i^+;a,b}(S_A,S_B)
       -\operatorname{Cov}_{W_i^-;a,b}(S_A,S_B)\big]\,da\,db .      \tag{P6}
$$
Here $W_i^\pm$ are the positive and negative word collections in (P5). This follows by twice differentiating the finite integral and using the two zero boundary values. No derivative of a limit enters. The two observables always lie at least $m$ steps apart in their central times. By spatial translation invariance each covariance is $n^3$ times the sum over a single relative spatial displacement, the pair of marked layers and the two spatial directions of the plaquettes. Cross-circle pairs drop out. Each product uses connected local correlations only. The integrands need not have a fixed sign.

**What this proves on Wilson laws.** For fixed $0<\beta<\beta_*$ in the strong-coupling note, the same influence bound $h=T(\beta)$ holds on all these inhomogeneous circles. Only one staple changes per neighbor, with chord length at most $2\beta$. The argument in that note permits arbitrary transverse and central offsets. The link supports are separated in the link graph by at least $m-1$ steps. Each covariance of two half-traces is at most $8(18h)^{m-1}$ in absolute value by the pinned comparison. There are at most $9n^3$ plaquettes of each color per collection. Thus
$$
     |L_i(\beta,\beta)|\le1296\beta^2 n^6 (18h)^{m-1}.
$$
This supplies the two small ratios in this regime as the lattice size grows. It has no uniform decay when the bare coupling leaves this range.

**The outstanding calculation.** In (P6) call the integrated difference divided by $n^3$ the spatial sum per site. On the actual matched trajectory it would suffice for the $H$ spatial sum per site to be $O(n^{-3})$ with a common bound and the $R$ one to be $o(n^{-3})$ in the following ordered sense. First take the prescribed refinements and tuning limits at each fixed physical side for the integrals multiplied back by $n^3$. Then require that the resulting first quantity stays bounded and the second tends to zero along some sequence of growing physical sides. This gives bounded $H$ and $D\to0$ as required. Estimating the absolute value of each summand before subtraction could be far more expensive. The intermediate layers have modified actions and require their own control. Endpoint translation identities alone do not give such control.
