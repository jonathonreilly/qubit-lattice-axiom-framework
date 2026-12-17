# AS53. Resampling a whole time slab and detecting a rare returning state

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, lead53. The conditional variance check and rare two-state test are due also to hostile53. The symmetric projection bound in (5) and the failure of a stronger feature argument in §4 are from angularcrit53. Same-family exploratory mathematics. No empirical premises, independent check or formal verification.

[HC53](hostile53.md) frees two spatial slices but keeps two neighbors and a shared observation. We can instead redraw an entire time slab in the **ordinary thermal circle**, without the private construction, cap error, weak-coupling hypothesis or a spatial exterior. The cost of the redraw admits two upper bounds. An additional radial statistic recovers a rare-state contribution missed by the whole slab. A lower bound on the combined cost relative to independent copies remains open.

## 1. Exact finite experiment

Four-dimensional isotropic pure Wilson SU(2), probability Haar, half trace, $\beta>0$, even spatial side $n\ge4$, lattice spacing $a$ and $L=na$. Use [BP51 §1](bridge51.md), stationary time first. Write $K_i$ for the kernel of the $i$-step transfer on **all** gauge invariants, in the stationary coordinates of the true positive vacuum with measure $\pi$. Equivalently use the full slice measure with the gauge average inserted, no flat or momentum projection. The raw transfer has been divided by its own largest eigenvalue and conjugated by the corresponding positive eigenfunction. Thus $K_i1=1$, $K_i$ is symmetric and $K_i K_l=K_{i+l}$ for positive integers. At fixed regulator all these kernels are strictly positive and bounded above and below, by the Wilson kernel bounds and compactness. Write
$$
 Z_i=\operatorname{Tr} K_i,\qquad h_i=\log Z_i,\qquad
 \mu_i(dx)=K_i(x,x)\pi(dx)/Z_i.
$$
These are normalized traces and thermal marginals. The constant contributes one.

Take $j=2s$, $1\le k<s$. On the circle of length $j$, let $x$ be the central row, $z=(l,r)$ the two rows at distance $k$ on either side. In $L^2(\pi)$ put
$$
 H=K_s(x,\cdot),\qquad A=K_{s-k}(l,\cdot),\qquad B=K_{s-k}(r,\cdot).
$$
Use hats for unit vectors and $P_v=|\widehat v\rangle\langle\widehat v|$. Under
$$
 d\nu=\pi(dx)K_k(x,l)\pi(dl)K_k(x,r)\pi(dr)
$$
the two columns $A,B$ are independent given $x$ with common mean $H$. Under the true circle the law is instead
$$
 dP= m(z)d\nu/Z_j,\qquad m(z)=\langle A,B\rangle=K_{j-2k}(l,r).      \tag{1}
$$
By composition the $x$ marginal is $\mu_j$. The conditional law of $x$ given $z$ is the same under both measures. Given $z$ use fresh independent draws from the Wilson bridge between the two rows. In particular one can integrate out or regenerate all internal links. The old antipode is never used as a common prediction target in these draws. The conditional antipodal density given just $x$ is $\widehat H^2$.

Define $C_z=E[P_H\mid z]$ and $d_z=\operatorname{Tr}C_z^2$. Then $d_z$ is the mean squared overlap of the normalized columns for two independent bridge centers given $z$. Use
$$
 D=E_P(1-d_z),\qquad
 Q_j=-\log\operatorname{Tr}(E_P P_H)^2=2h_j-h_{2j}.                 \tag{2}
$$
The last identity follows from $E_P P_H=K_j/Z_j$ by integrating $H\otimes H$. The global overlap uses **two independent thermal rows**. Using the same center twice gives one even in a gapless system. Both overlap readings lie in $[0,1]$. If their mean is $p\ge p_0>0$, at most $\lceil 1/(p_0\epsilon^2\eta)\rceil$ independent trials suffice for relative error $\epsilon$ at failure probability $\eta$ by variance at most $p$ and Chebyshev. This can be exponentially expensive for the global overlap. Evaluating the columns, producing the circles or bridges, and estimating conditional logarithms require additional work. No sampler is assumed in the proof.

## 2. What an angular loss misses

The neighbor conditional in (1) relative to the stationary transition is
$$
 u(x,l)=K_{j-k}(x,l)/K_j(x,x)=\langle H,A\rangle/\|H\|^2 .
$$
Use two radial costs
$$
 R=E_{\mu_j(dx)K_k(x,l)\pi(dl)}(u-1)^2,\qquad B_0=E_P\log u .
$$
They are the averaged chi-square and KL divergences of the true conditional relative to the stationary one, respectively. For $\Delta=h_{j-2k}-h_j$,
$$
 D+R\ \le\ e^\Delta-1 .                                            \tag{3}
$$
In fact for $S=(A+B)/2$, $m\le\|S\|^2$, and
$$
  1-d_z=2(1-\langle\widehat S,C_z\widehat S\rangle)
                 -\|C_z-P_S\|_{\rm HS}^2 .
$$
Multiply by $m$ and average over $\nu$. This bounds $Z_jD$ by $2E_\nu\|(1-P_H)S\|^2=E_\nu\|(1-P_H)A\|^2$. Independence given $x$ and the zero projected conditional mean are essential for the factor two to cancel. Now $E_\nu\|A\|^2=Z_{j-2k}$ and $E_\nu\|P_H A\|^2=Z_j(1+R)$. This proves (3), including the improvement due to $R$. The diagnostic includes both discarded nonnegative terms in the exact equality.

There is a different bound that retains an extensive cost even when $D$ saturates. Put $c(H,A)=\langle\widehat H,\widehat A\rangle$, $t_z=\langle\widehat A,\widehat B\rangle$. Then
$$
 \Delta=E_P[-\log c(H,A)^2]+2 B_0+
                    D_{\rm KL}(\mu_j\Vert\mu_{j-2k}).                \tag{4}
$$
Indeed the $(x,l)$ marginal of $P$ relative to $\mu_{j-2k}(dl)K_k(l,x)\pi(dx)$ has density $e^\Delta c(H,A)^2/u$. By reversibility of this thermal pair, its KL divergence equals the marginal KL plus $B_0$. This proves (4). In particular no ratio between Perron tops on different cubes is used.

At fixed $z$, Hilbert–Schmidt Cauchy applied to $C_z$ and $(P_A+P_B)/2$ bounds the mean of the two conditional squared cosines by $\sqrt{d_z(1+t_z^2)/2}$. Apply Jensen and symmetry in (4). It follows that
$$
 \tfrac12 E_P\left[-\log d_z + \log\frac2{1+t_z^2}\right]+2B_0
             +D_{\rm KL}(\mu_j\Vert\mu_{j-2k})\le\Delta .             \tag{5}
$$
In particular the $-\log d_z$ term without the bounded correction is additive on independent copies. The $\log(2/(1+t_z^2))$ term is bounded by $\log 2$ **for the combined experiment**. Repeating the same observation cannot multiply that correction.

## 3. A heat test on variable slab widths

For $0\le\theta\le1$ put
$$
 L_{j,k}=\max\left\{\log(1+D+\theta R),\ 
 \tfrac12 E_P\left[-\log d_z + \log\frac2{1+t_z^2}\right]+2\theta B_0\right\}.
$$
In particular $L_{j,k}\le\Delta$. The test below only observes projectors on the opposite row, the two neighboring rows and the conditional radial costs. Use e.g. $\theta=1/2$ to retain part of the radial contribution. At every even $j$ in $J<j\le T$ on the **same cube** and coupling seek some integer $1\le k\le j/64$, allowed to vary with $j$, satisfying
$$
 Q_j\le \frac{1}{2\gamma}L_{j,k}+e_j,\qquad
 \gamma=2k/j,\qquad 0\le e_j\le \epsilon (n/j)^3 .                 \tag{6}
$$
The first, upper-cost part of this route is proved at arbitrary volume. The lower in (6) is **not proved for Wilson**. For the particular constant here, the test tolerates a slab of fixed positive physical thickness at each period after refinement. Both shrinking and nonshrinking slabs can also be tested without a small heat-drop assumption.

Let $J,T$ be even, $64\le J<T$, $h_{2\lfloor J/4\rfloor}\le C(n/J)^3$. Under (6),
$$
               (T/n)^3 h_T \le 2C(J/T)^{1/4}+16\epsilon .          \tag{7}
$$
Indeed write $\mathcal A b_j=2b_j-b_{2j}-(b_{j-2k}-b_j)/(2\gamma)$. Then $\mathcal A h_j\le e_j$ and for $p=3,13/4$,
$$
 j^p\mathcal A(j^{-p})=2-2^{-p}-
 \frac{(1-\gamma)^{-p}-1}{2\gamma}>1/8 .
$$
The quotient is increasing by convexity and the endpoint at $1/32$ suffices. Use
$$
 v_j=C(n/J)^3(J/j)^{13/4}+8\epsilon(n/j)^3,
 \qquad b_j=v_{\min(j,T)}+v_T .
$$
Capping $v$ costs at most $v_T$ at the future argument, paid by the added constant. Thus $\mathcal A b_j\ge e_j$. A positive maximum of $h-b$ on the relevant even indices cannot lie in the initial interval $2\lfloor J/4\rfloor\le j\le J$ by monotonicity. Nor is a larger one beyond $T$, where $b$ is constant. At a positive maximum in the tested range $\mathcal A(h-b)_j$ would be at least that maximum. This proves (7) directly.

For the [BP51 §2A](bridge51.md) application, start at a sufficiently late fixed physical $aJ$ and refine on cubes $n=2T$ with $aT$ a larger **fixed** physical time. Assume a finite initial $C$ uniform over these larger sizes, and the charge ceiling in (6) as small as desired by starting sufficiently late. First fix the start for a sufficiently small $\epsilon$, then choose a sufficiently large finite ratio $T/J$, then refine. This gives $(T/n)^3h_T<\log(1+1/5041)/8$ with strict slack, the seed on main, subject to the original comparison and matching hypotheses. A joint-limit use of (7) instead needs its own initial heat and aspect assumptions. For example a bound on scaled heat tending to zero alone need not give [GA30.5](activation30.md#limits-and-discrimination) on logarithmic periods. A second invariant remains a separate test.

More generally any coefficient $\kappa/\gamma$ with $0\le\kappa<5/8$ works on a sufficiently short relative range since at $p=3$ the margin at $\gamma=0$ is $2-1/8-3\kappa>0$. Use continuity to choose $p>3$, an upper on $\gamma$, and the corresponding positive margin in place of $1/8$. This concerns a fixed physical heat interval. It does not assert exponential decay merely from comparing two different waiting times.

## 4. Attempts to break the comparisons

**A genuine rare-state failure and a repair.** Use the two-state model of [CR52 §4](critic52.md), invariant probability $p$ of the rare sign, transition $x_0 I+(1-x_0)\Pi_1$ with $x_0=e^{-aE}$, $E>0$. This has the stated positive crossing factorization there, not the four-dimensional Wilson action. Write $q=x_0^j$, $v=x_0^k$. [HC53 §4](hostile53.md) bounds $D$ by $4p(1-p)(1-v)(1-q/v)/(1+q)$. Even the loss times $j/k$ vanishes with $p$ at any fixed physical $t=aj$ and $E$. Yet $Q_j=2\log(1+q)-\log(1+q^2)>0$. Thus no zero-charge lower on just the first loss $D$ with coefficient $O(j/k)$ can work uniformly on gapped transfers.

The radial contribution behaves differently. At fixed $j,k,x_0$,
$$
       R\longrightarrow \frac{q}{1+q}(v^{-1}-1)\qquad (p\downarrow0).
$$
Indeed condition on the current sign. The rare sign gets thermal mass tending to $q/(1+q)$. Starting there, the thermal neighbor is asymptotically the rare sign with probability one, whereas its stationary transition probability tends to $v$. Starting at the other sign both transition probabilities to the rare sign are $O(p)$ with stationary probability asymptotic to $p(1-v)$, so this term vanishes. Then for $k=1$ and $aj=t$ on refinement the scaled first cost in (6), before its coefficient $1/2$, tends to $\theta tE q/(2(1+q))$. For any fixed $\theta>0$ this passes (6) strictly at sufficiently late times in this order of limits. For $p$ fixed and $E\downarrow0$, instead $Q_j\to\log 2$ and $\Delta/\gamma\le tE$. A static sector requires a nonvanishing charge even if it is spread over few states. The sign disappearing from bounded stationary measurements as $p\to0$ must not be installed as an extra continuum vacuum.

**The extensive test on both Gaussian controls.** Use [DS52 §§5–6](discrimination52.md) with its isotropic lattice dispersion and true normalized oscillator transfers, and $k=1$ or $k/j\to0$ at fixed physical time $t$ and cube. There is no gauge or Wilson claim for these controls. For one standardized real mode write $z=ajE_a$, $q=e^{-z}$, $v=e^{-akE_a}$. Then
$$
 Q_j=\log\frac{1+q}{1-q},\qquad
 1-D=\left(1+\frac{2\tanh(akE_a)}{\sinh z}\right)^{-1/2},
 \qquad 1+R=\frac{1-q^2}{1-q^2/v^2}.                                 \tag{8}
$$
Indeed the antipode given the center is normal with slope $1/\cosh(z/2)$ and variance $\tanh(z/2)$ by conditioning the two identical arcs. The center given its neighbors has variance $\tanh(akE_a)$. The squared overlap of two normal square roots with equal variance $V$ and means differing by $u$ is $e^{-u^2/(4V)}$. Integrate over the two independent center draws for (8). For the radial part, the stationary neighbor transition has variance $1-v^2$ and the thermal one has variance ratio $1-c$, with
$$
 c=\frac{q^2(1-v^2)}{v^2(1-q^2)} .
$$
The thermal slope is $(v+q/v)/(1+q)$, so the squared mean shift divided by $1-v^2$ is $c$ times a standard normal square under the thermal center, whose variance is $(1+q)/(1-q)$. Integrating the squared likelihood ratio against the stationary transition by completing the square gives $(1-c^2)^{-1/2}$ times the exponential of this divided squared shift over $1+c$. Averaging gives $1/(1-c)$. The Gaussian KL formula likewise gives $2B_0=-\log(1-c)$ exactly.

For independent modes $Q_j,B_0$ add, $1-D$ and $1+R$ multiply. After refinement the **total** $L_{j,k}/\gamma$ tends to the sum of
$$
       \frac{z}{2\sinh z}+\theta\frac{z}{e^{2z}-1} .                   \tag{9}
$$
Here and in the limiting formulas $z$ uses the limiting energy. In the first cost use (8), expanding the two products after summing their logarithms. The second cost divided by $\gamma$ is at most $(\Delta-2(1-\theta)B_0)/\gamma$ by (5), with the same limit since $\Delta/\gamma\to z/(e^z-1)$ per mode. These limits of sums follow by the linear energy bounds of DS52 §5 and domination by $C z e^{-z/2}$ at large $z$, using $\gamma\le1/32$ and the mean value theorem. At fixed side the light species has strictly positive mass $1/L$.

For massive modes $Q_j$ in the limit is bounded by $2/z$ times the first term in (9), by the odd power series. Thus at sufficiently late fixed $t$ the limiting ratio of totals is below $1/2$, uniformly in the side. For any positive weight of the extra light species, take refinement, then volume, then late time. The ratio of totals $Q_j/(L_{j,k}/\gamma)$ tends to
$$
                    \frac{2/3}{1+\theta/15}.                        \tag{10}
$$
As in DS52 §6 multiply by $(t/L)^3$ and integrate against $z^2 dz$ up to the common angular constant. Massive terms vanish in the late limit. The second term of (9) at unit weight has $1/16$ of the integrated $z/(e^z-1)$ by dilation, and the first has the other $15/16$. The numerator integral is $2/3$ of the first by integration by parts. At $\theta=1/2$ the result is $20/31>1/2$. The scaled denominator stays positive. Thus (6) fails with vanishing scaled charges even for a species of arbitrarily small fixed amplitude. For **any** allowed varying widths the same massless gas also contradicts (7) under the initial and vanishing error hypotheses. Take $n=2T$ and refine at fixed $aT$. The light zero-momentum oscillator alone then gives $(T/n)^3 h_T\ge -\log(1-e^{-1/2})/8$ in the limit. The initial scaled heat is bounded uniformly in the larger sides for fixed positive starting time by the same radial sums (the isolated logarithm grows only as $\log L$). Now send the ratio $T/J$ to infinity and the starting charge ceiling to zero in the order of §3. The failure persists on a fixed reading by DS52 §3, whose return is asymptotic to a positive multiple of the inverse sixteenth power of the wait. Its ratio under a further fixed increment tends to one.

**Separation at every allowed width.** A stronger comparison due to testcrit53 does not fix $k$ before seeing the other parameters. In the massive case $d_z$ in (2) is constant as a function of the two endpoint rows for these Gaussian bridges. Here use $z_i$ for the scaled mode energies to avoid confusion with the pair of rows. By the second term of $L_{j,k}$ and (8),
$$
 L_{j,k}\ge\tfrac14\sum_i\log(1+w_i),\qquad
 w_i=2\tanh(\gamma z_i/2)/\sinh z_i\le\gamma .
$$
The odd power series bounds each global cost by $1/\sinh z_i$. Use $\log(1+w_i)\ge w_i/(1+\gamma)$ and $\coth y\le1+1/y$. At $z_{\min}\ge10$,
$$
 \frac{\gamma Q_j}{L_{j,k}}
   \le 2(1+\gamma)\gamma\coth(\gamma z_{\min}/2)
   \le 2(1+\gamma)(\gamma+2/z_{\min})<1/2 .
$$
Thus $aj\ge50$ suffices at **every** lattice spacing $a\le1$ and every spatial volume of DS52 §5.

Conversely extend $h$ to real positive times by spectral powers. Convexity and $L_{j,k}\le\Delta$ give $L_{j,k}/(2\gamma)\le16(h_{31j/32}-h_j)$ for every allowed width. Let $A_*>0$ be the limiting scaled log heat of the light species from the same radial integral as in (10). In the ordered refinement, large-side and late-time limits,
$$
 \liminf (j/n)^3\big[Q_j-L_{j,k}/(2\gamma)\big]\ge
     \left[15/8-16((32/31)^3-1)\right]A_*>A_*/8 .
$$
Indeed $h_{\lambda j}$ at the common normalization $(j/n)^3$ tends to $\lambda^{-3}A_*$. This gives a pointwise obstruction with a positive margin even if $k$ depends on the full spectrum and all cutoffs.

**Why (5) has a half.** A tempting strengthening is $-\log(1-D)\le\Delta$ on positivity and independent incoming columns alone. Even commuting positive semidefinite Markov operators need not give it if the two arc lengths are no longer powers of one transfer. Here is angularcrit53's construction. On words of length $b$ over an alphabet of size $m=b^2$ with uniform probability, use as short step $T$ independent coordinatewise retention with probability $r\in(0,1)$, redrawing uniformly otherwise. For the remaining column kernel use
$$
 U(l,y)=(m/b)\sum_i {\bf1}_{l_i=y_i}.
$$
This retains just one uniformly chosen coordinate and redraws all others. Both are averages of commuting product projections. Make (1)–(3) with $A=U(l,\cdot)$, $B=U(r',\cdot)$, $H=TU(x,\cdot)$, incoming rows $l,r'$ from $T$, and $Z_j=\operatorname{Tr}(TU)^2$, $Z_{j-2k}=\operatorname{Tr} U^2$. These subscripts name the two normalizations only.

If $M$ counts matching coordinates in a pair, the kernels of $U^2,(TU)^2$ are $1+(m M/b^2-1/b)$ and $1+r^2(m M/b^2-1/b)$. Thus $e^{-\Delta}\to r^2$. The normalized overlap of two $H$ columns differs uniformly from the fraction of matches by $o(1)$. Under the reference law draw two independent posterior words given the same two incoming rows. Their coordinates are independent across positions. Put $\alpha=r+(1-r)/m$, $\xi=(1-r)/m$. The probability of a match between the two posterior letters is
$$
 \frac{\alpha^4+(m-1)\xi^4}{\alpha^2+(m-1)\xi^2}
 +(m-1)\frac{2\alpha^2\xi^2+(m-2)\xi^4}{2\alpha\xi+(m-2)\xi^2}
 \ \longrightarrow\ r^2\frac{3-r}{1+r}.
$$
Condition on equal and unequal incoming letters to get the two terms. The match fraction concentrates by variance $\le1/(4b)$. The tilt $U^2(l,r')/Z_j$ is uniformly bounded for fixed $r$, so the same concentration holds on the circle. Consequently $1-D\to r^4(3-r)^2/(1+r)^2<r^2$. The ratio $-\log(1-D)/\Delta$ tends to two on subsequently sending $r\downarrow0$. For a finite check put $b=32$, $r=1/2$, $m=b^2$. The exact values are
$$
  1-D=720472883226487/2861682757486592 < 1151/4220=e^{-\Delta}.
$$
To reproduce them, the tilt numerator is $1-1/b+M$ for the number of matching incoming letters. The constant term uses a binomial posterior match count of parameters $b$ and the displayed probability. Each of the $b$ indicator terms conditions on equality of one incoming pair of letters. In that coordinate replace the posterior match probability by $(\alpha^4+(m-1)\xi^4)/(\alpha^2+(m-1)\xi^2)^2$, keeping the independent other $b-1$ trials. Integrate the squared affine overlap with these first two moments.

Strict finite violations persist if $U$ is mixed slightly with stationary averaging to make it strictly positive. This does **not** refute the improvement under a common semigroup assumption.

**Scope and next test.** [Prior scope](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round53.md), [finite checks](angular53.py), [output](ANGULAR53.txt). A targeted literature search on classical information, positive kernels and Rényi entanglement turned up upper bounds on information obtained by measurements. No quantum measurement bound is assumed. Here the squared rank-one overlap and the marginal logarithms are computed directly. Unlike a rank count, a second identical label does not lower the overlap. The decisive missing Wilson estimate is (6), or another control of actual late heat, with compatible matching and vacuum inputs. Try to exploit the common transfer powers in (5), keeping the radial term for rare states. A test with a positive result only on selected packets cannot exclude an arbitrarily slow orthogonal direction.
