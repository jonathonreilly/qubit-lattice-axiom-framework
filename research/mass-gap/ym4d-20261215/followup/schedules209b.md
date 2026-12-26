# SD209b. Relative loss under prescribed sequences of Wilson redraws

26 December 2026 UTC. Working proof on [SE209b](seams209b.md), with [IC106 §2](tensor106.md) for the separate whole-column estimate. Use the ordinary isotropic four-dimensional pure SU(2) Wilson model and stationary law in SE209b. In particular $P$ is the **actual** positive row transfer after ground state conjugation. All norms are in that law. This strengthens [WP208b (2)](propagation208b.md) on the stationary cylinder. We use only the two-ended estimate on separated functions, without an arbitrary-pin comparison or an iteration of spatial support approximations.

## 1. Statement

For any unit row function $v$, write $v_t=v(X_t)$ and $\epsilon_b=1-\langle v,P^b v\rangle$, $b\ge1$ an integer. Use a finite list of orthogonal conditional expectations $D_1,\ldots,D_L$ on the **same** stationary path law at a fixed finite spatial side. An operation keeps its specified observations and redraws the rest from their true joint conditional law. The choices below can be mixed in any order.

* Keep the raw grid walls through all times for any grid translate and admissible spacing $r+1$ of SE209b. The cost parameter is the integer
$$
                  \ell=\lceil C_0(\beta r+e^{C_0r^5})\rceil,
$$
or $\lceil C_0(\beta+e^{C_0r^6})\rceil$ without WS208b. No private records are required.
* Redraw whole columns at any set of spatial links no two on one spatial plaquette, holding the rest fixed, including all temporal links. For sufficiently large $\beta$ and sides at least eight use $\ell=\lceil C_0\log(2+\beta)\rceil$. The number of columns does not enter.
* Redraw any set of spacetime links, no two on a plaquette, with $\ell=1$. Redrawing any subset of temporal links only has zero cost.

All these choices also allow a finer conditioning. Take $C_0$ sufficiently large and absolute. For $Q=D_L\cdots D_1$ the following holds, with no additive remainder:
$$
       1-\operatorname{Re}\langle v_0,Qv_0\rangle
        \ \le\ \left(\sqrt8+
            {C\sqrt{\sum_j\ell_j^2}\over b}\right)^2\epsilon_b .   \tag{1}
$$
The list can depend on the input vector, with no dependence on sampled paths required. Independent random choices of a list work by averaging. An arbitrary change of the choice based on the current sample need not preserve the law. No iteration is counted as an independent stationary sample.

At $b=\lceil hm\rceil$ the left side is half the expected squared change along the conditional draws in the order corresponding to the product. Reversing the order gives the same real part. A uniform lower $\eta>0$ on this change divided by two, with $\sum_j\ell_j^2\le A b^2$ for fixed $A$, implies a physical loss $\epsilon_b\ge\eta/(\sqrt8+C\sqrt A)^2$. There is no need to beat a propagation error by adjusting $A$. The quantifier is **for every centered unit**, including one normalized after an arbitrarily long wait, there is such a list. There need not be one list working best for all vectors. No such $\eta$ has been obtained.

## 2. Exponential pairing of residuals on two time intervals

For a raw wall projection $D$ and arbitrary square integrable $F,H$ on two disjoint finite time intervals at distance $d$,
$$
       |\langle(1-D)F,H\rangle|
                 \le C e^{-cd/\ell}\|F\|_2\|H\|_2 .                \tag{2}
$$
Here and below a time layer includes all spatial links at that time and the outgoing temporal links. In SE209b enlarge each tested private row to the entire interval. Given everything else the two private intervals are separately filled, independently over tubes. In the comparison with any other choice of exterior at the same wall, every internal factor cancels, leaving at most $C r^3$ plaquettes at the two cuts per interval. This proves the same density bound against the local kernels as in SE209b (5), regardless of interval lengths. Their conditional norms depend only on the intervals enlarged by one layer, still separated from the middle strip. The signed expansion, tilted-transfer bound and the good-cell sign proof are unchanged. Integrating over the outer halves of each tube first also gives the one-cell bound for interval readings. This proves (2) at $d\ge\ell$. Use contraction otherwise. This argument for (2) is for $D$ itself, before passing to finer observations.

For a whole-column projection the conditional law across the selected columns is a product of chains at the fixed exterior. Use IC106 §2, which gives a centered norm at most $2/5$ across a coherent central bond in a block of $a=2\lceil2\log(5\beta)/\log(5/4)\rceil+2$ consecutive sites, uniformly over the continuations. In the middle half of the gap take $k=\lfloor d/(3a)\rfloor$ disjoint such blocks. Call a column bad if fewer than $k/2$ blocks are coherent. This is known from the held exterior. Otherwise conditional chain composition across all good bonds gives centered norm at most $(2/5)^{k/2}$ between the intervals, by the Markov property. The same proof for a single link kernel at each interval endpoint charges $e^{C\beta |S|}$ in the signed expansion (3) of SE209b. Only the two temporal cuts per column matter even when a whole interval is tested.

For a specified set $S$ of bad columns choose $\lceil k/2\rceil$ failed blocks per column (for odd $k$ the failure count suffices). Each failure forces one of at most $5a$ actual plaquettes to have cost at least $\beta/1250$ as in IC106 §3. Indeed if every incident spatial chord and internal time chord is at most $1/25$, the four staples have resultant at least $96/25$ in length and its direction is within $2/25$ of the spin. Successive directions in the transported frame then differ by at most $1/5$. The chosen witnesses are distinct by the geometry. For $p=|S|\lceil k/2\rceil$ prescribed witnesses, the indicator is bounded by
$$
     \exp\left(-\beta p/5000+\tfrac14\sum_{j=1}^p\beta h_j\right).
$$
To bound the weighted pairing of the two local component norms use the actual transfer, weakening a temporal witness on its step and a spatial witness on both neighboring steps, with both spatial halves. On each step repeat the pattern of that step alone in the even-trace argument of SE209b §4. Each reduced location costs at most $\log 2$ in log norm by TM138 (1), and there are at most $2p$ such charges. Kernel domination and submultiplicativity therefore bound the pairing by $e^{-\beta p/5000+2p\log 2}$ times the product of the two component norms. The count of lists is at most $2^{k|S|}(5a)^p$. At large $\beta$ the combined bound after $e^{C\beta|S|}$ is $e^{-c\beta k|S|}$ for $k$ greater than an absolute constant. Apply (4) of SE209b to this sum. This gives (2) for the entire set of columns, even when its cardinality exceeds the reciprocal of any single-column failure probability.

## 3. Apply (2) to differences, then sum twice

Set $u=P^b v$ and $g=b^{-1}\sum_{t=0}^{b-1}u(X_t)$. By stationarity and positivity, $\langle v_0,g\rangle\ge\langle v,P^{2b}v\rangle\ge1-2\epsilon_b$, so $\|v_0-g\|^2\le4\epsilon_b$. Also
$$
  E|u(X_t)-u(X_{t+j})|^2\le 2j\epsilon_b/b                      \tag{3}
$$
by $x^{2b}(1-x)\le (1-x^b)/b$ on $[0,1]$.

Let $D$ be either of the first two projections in §1 before any extra conditioning. It commutes with time shift because all times are included. Put $R_t=(1-D)u(X_t)$, $C_t=\langle R_0,R_t\rangle$. For $t=k\ell+q$ with $0\le q<\ell$ and $k\ge2$,
$$
 \begin{split}
  |2C_t-C_{t-\ell}-C_{t+\ell}|
  &=|\langle (1-D)(u(X_\ell)-u(X_0)), u(X_{t+\ell})-u(X_t)\rangle|\\
  &\le C e^{-c(k-1)}\ell\epsilon_b/b .                            \tag{4}
 \end{split}
$$
The small factor follows from the **raw** difference norms in (3) in the interval version of (2). By the row version of (2), $C_t$ itself tends exponentially to zero. For each residue $q$, sum the negative of the second difference in (4) at indices $k>j$ with weights $k-j$. The sum equals $C_{j\ell+q}$ for $j\ge1$ by telescoping from infinity. Thus $|C_{j\ell+q}|\le C e^{-cj}\ell\epsilon_b/b$. Finally
$C_0=\operatorname{Re} C_\ell+\tfrac12\|R_\ell-R_0\|^2\le C\ell\epsilon_b/b$
(where the subscript zero here denotes the covariance), and Cauchy bounds all the first $\ell$ lags by this value. Therefore
$$
      \|(1-D)g\|^2\le b^{-1}\sum_{t\in\mathbb Z}|C_t|
                        \le C\ell^2\epsilon_b/b^2 .                 \tag{5}
$$
The same bound holds with any extra observations by monotonicity of squared prediction error. Summing a minimum of (2) and the difference bound instead would typically lose a factor depending on the unknown $\epsilon_b$.

For a simultaneous redraw of links no two on a plaquette, the resampled coordinates are conditionally independent. Conditional on the complement, the row readings are independent across different times. For time $t$ the mean conditional variance is bounded by $E|u(X_t)-u(X_{t+1})|^2$, since one can additionally condition on the other times' resampled links without changing this conditional variance. This proves (5) with constant two and $\ell=1$. When only temporal links change, $g$ is fixed.

## 4. One common test throughout the sequence

For $Q_j=D_j\cdots D_1$, $Q_0=I$, write $q_Q(z)=\|z\|^2-\operatorname{Re}\langle z,Qz\rangle$. The positive quadratic form gives a seminorm after taking the square root. The elementary comparison is
$$
 \begin{split}
 q_Q(g)&=\sum_j\operatorname{Re}\langle (1-D_j)g,(1-D_j)Q_{j-1}g\rangle\\
 &\le\left(\sum_j\|(1-D_j)g\|^2\right)^{1/2}
                  (\|g\|^2-\|Qg\|^2)^{1/2}.
 \end{split}
$$
The last difference is at most $2q_Q(g)$ by expanding $\|g-Qg\|^2$. Apply the seminorm triangle inequality with $q_Q(v_0-g)\le2\|v_0-g\|^2$ and (5) to get (1). The sum of squared increments is the projection identity used by Jason Gaitonde and Elchanan Mossel in [Theorem 3.1, proof and (8)](https://arxiv.org/pdf/2410.11136#page=18). Their theorem assumes a norm bound for the mean of the projections and a covering order for the product. We use neither hypothesis in this vector comparison, whose direction is different.

## 5. Test the artificial time scale

In a product of independent stationary symmetric binary chains with correlation $\lambda^{|t|}$, redraw even times and odd times alternately, starting on the even sites acting on the time-zero sign. This is the analogous independent-site update on a nearest-neighbor chain. By the two-sided conditional probabilities its first image is $(q/2)(X_{-1}+X_1)$ with $q=2\lambda/(1+\lambda^2)$. Induction gives return after $L$ operations
$$
                r_L=q^L E\lambda^{|S_L|},
$$
where $S_L$ is the sum of $L$ independent fair signs. Row Walsh products of degree $k$ give $r_L^k$ by independence. At $\lambda=e^{-\mu/m}, L=\lfloor\alpha m^2\rfloor$, fixed $\mu,\alpha>0$, the limit is
$e^{-\alpha\mu^2/2} E e^{-\mu\sqrt\alpha|Z|}=\operatorname{erfc}(\mu\sqrt{\alpha/2})<1$
by the central limit theorem and completing the square for a standard normal $Z$. At $\lambda=e^{-m^{-3/2}}$ the limit is one, although $L$ times the one-step quadratic loss under the random parity average is asymptotic to $\alpha\sqrt m/2$. A fast sector can pass while a hidden slower chain defeats every uniform deficit. A copied static bit defeats the test too.

For any comparison carrying centered units with $\epsilon_{\lceil hm\rceil}\to0$, every schedule satisfying (1) with bounded relative cost has deficit tending to zero. In particular this applies to the independent-link test on a matched massless Wilson sequence **if** it supplies such units on the stated stationary tori, by fixed-time convergence and a diagonal choice of near-zero spectral packets. No sparse-wall claim at power running is needed. On the intended logarithmic calibration we seek a positive deficit from several placements, with complete conditional laws, uniformly as volume grows and then cutoff is removed. It would pass to a total matched completion by convergence of the centered fixed-time Gram functions. Nontriviality, totality and an actual deficit remain open. [Finite controls](schedules209b.py) test the summation, order and false first-order criterion. No independent or formal verification.
