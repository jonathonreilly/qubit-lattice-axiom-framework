# SP132. One late period for every local raw second-norm unit

21 December 2026 UTC. Working implication for four-dimensional pure isotropic Wilson SU(2), probability Haar and plaquette cost $\beta(1-\operatorname{ReTr}U_p/2)$. Use the stationary translation-ergodic phases and reflection hypotheses of [MP112](match112.md), [MA63](match63.md), [PH70 §1](phase70.md), [AP80 (1), first line](adjacent80.md), the local two-slab propagation argument specified below and [TL124 (1)](lifts124.md) on their stated inputs. No empirical premise, independent verification or other-group assertion.

## 1. A sufficient upper with no later-period condition

Write $m\to\infty$ for inverse spacing, $\beta=\beta_m\ge1$, and
$$
 a_\beta(n)=\lim_{s\to\infty}s^{-3}\log\operatorname{Tr}(T_s/\|T_s\|)^n
$$
on the ordinary periodic spatial cube, retaining the full gauge projection, actual time integrals and both spatial half weights. Choose **one** even $n=n_m$ with $t=n/m\to\infty$. Suppose
$$
 (1+\beta)m^8\log^4(2+t)=o(t).
 \tag{1}
$$
On the centered bounded-raw-second-norm buffered local completion of [MA63 §4](match63.md), under common fixed-window refinement of those phases,
$$
 \boxed{\qquad H_{\rm centered}\ \ge\
       \liminf_{m\to\infty}\frac{-\log a_{\beta_m}(n_m)}{t} .\qquad}       \tag{2}
$$
Use extended values, with $-\log 0=+\infty$. A lower bound $g>0$ means that, for every additional physical time $u>0$, the norm of **every** centered survivor falls by at least a fraction $1-e^{-gu}$, including after any prior wait. The actual positive exponent is open. Compared with [YT131 (3)](tail131.md), this removes the entire dyadic tail and the extra rare-event estimate, at the price of a large minimum test period. It also does not demand an unbounded sequence of favorable periods at each fixed coupling. No rate on a predetermined logarithmic physical time scale is claimed.

## 2. The exterior of a thick patch

Here is the estimate that permits just one period. Take $Y_R$ to be all links except those internal to the four-cube of radius $R$ about zero. Let $F$ be a centered gauge-invariant real reading in $[0,w]\times[-w,w]^3$ of raw second norm at most one. For integer $w\ge2$, $M=\log R\to\infty$ and
$$
       (1+\beta) w^8\log^4(2+M)=o(M),
$$
one has, with an absolute $c>0$, eventually
$$
               \|E_\mu(F\mid Y_R)\|_2\le e^{-cM}.                  \tag{3}
$$
This is uniform over all such readings, even when their heights have no common bound. We propagate a **difference under reflection with the same exterior**. This avoids estimating the leakage of the entire entering plane. Compare the different joining used for [QJ78 (1)](join78.md) and the fixed-patch extension in [PW78](power78.md).

Fix a site plane at time $i$ with $|i|\le R/3$ and choose either side as positive. Compare the raw conditional law given $Y_R$ with its image under reflection about this plane. The record indexing both laws is the *same* $Y_R$. For width $j$ and spatial radius $r$, let $D_j(r)$ be the second norm of the difference of their densities on the internal links of $[0,j]\times[-r,r]^3$ in these coordinates, using product Haar times the actual probability of $Y_R$. Only patches strictly inside the common unconditioned region will occur.

**Start at width one.** Condition also on the entire entering plane $X_i$. Without $Y_R$ the two orientations have the same law given $X_i$ by conditional reflection. At either orientation AP80, with $\alpha=1/8$ and radius $\lfloor R/2\rfloor$ about the new center, bounds the conditional information of the additional one-step data with $Y_R$ by
$C e^{C\beta(1+r)^3} R^{-1/8}$. Indeed the translated exterior contains $Y_R$. Use Pinsker and the triangle inequality, then include the entering patch by mixing with the common law of $X_i$ given $Y_R$. Thus mean total variation of the one-step laws is at most $C e^{C\beta(1+r)^3}R^{-1/16}$. The finite Gibbs rule bounds both densities above by $e^{C\beta(1+r)^3}$, giving
$$
          D_1(r)\le C e^{C\beta(1+r)^3} R^{-1/32}.
$$
This argument would not justify adding the information of a finite entrance to that of the next patch conditional on the **whole** plane.

**Propagate the difference.** Use [the two-slab argument][two] (501)–(504), (509), (512)–(514). We give the dependencies to spell out the amount of uniformity being used. For target width $h=2w$, let
$$
 r_*=w+\lceil C_0 h^2\log(2+M)\rceil+4,\qquad
 B_*=(1+\beta)(1+r_*)^3,\qquad f_j(r)=\log\max(D_j(r),e^{-M}).
$$
Thus $h^2 B_*\log(2+M)=o(M)$. All strips with $1\le j\le2h$ and radius $\le r_*$ have the necessary room, including collars. In particular $f_j(r)\le C(j+1)B_*=o(M)$ by the Gibbs bound. The local comparison is
$$
  2 f_j(r)\le f_{j-1}(r+1)+f_{j+1}(r+1)
                +C\log(2+M)[B_*+ f_j(r+1)-f_j(r)]                 \tag{4}
$$
for $2\le j\le 2h-2$ and $w\le r<r_*$. Here the difference of the two logarithms is nonnegative by projection. Neither conditional law needs to be stationary. We explain why the use of the original local proof here allows the displayed little-oh in place of a fixed power margin.

Use $x$ for the spatial links in the last known plane at $j-1$ on the inner cube, $y$ for the matching links on plane $j$ transported back by the normal links, $z$ for the rest of the known strip enlarged by one tangential unit. Both conditional laws have the local Wilson rule and local gauge invariance at the new vertices. All incident links there are disjoint from the fixed exterior. The intervening normal links are independent Haar upon retaining the transported data, by these gauges. The signed marginal has form $A(x,z) C(x,y) p(z,y)$ where $C$ is the product of $\exp[-\beta(1-x_e\cdot y_e)]$ and $e^{-C' B_*}\le A\le1$. In the following norms the common exterior is just an extra integrated variable. Consequently
$$
 D_j(r)\le\|p\|_2,\quad
 \|Cp\|_2\le e^{C' B_*}D_{j-1}(r+1),
 \quad \|p\|_2^2\le\langle p,p/W\rangle ,
$$
where $W\le1$ is the internal spatial weight of $y$. In (513) write $p/W=\int W_b(y,v)\rho(y,v)\,dv$ suppressing $z$, with $\rho=CQ$ in the $y$ variable. The kernel here is the *next* crossing after transport. The log of $W_b$ is affine in the array with absolute value at most $C B_*$ because each noninternal spatial square meeting that array has just one active edge. Removing the displayed factors on the enlarged strip through $j+1$ gives $\|Q\|_2\le e^{C B_*}D_{j+1}(r+1)$. Integrating the next crossing first and removing the remaining factors through $j$ gives $\|\rho\|_2\le e^{C B_*}D_j(r+1)$. This second estimate needs only the extra **radius**. All changes of variables and projections in (501) and (513) act at fixed exterior, so the same estimates apply in the enlarged second norm.

When $D_j(r)>e^{-M}$ put $\sigma=f_j(r+1)-f_j(r)$ and approximate $W_b$ by its exponential Taylor polynomial of degree $\ell=\lceil C_1(B_*+\sigma)\rceil$. By the second bound just given, the error in $p/W$ is at most $D_j(r)/8$ for a sufficiently large absolute $C_1$. Separately the part of $p/W$ above total degree $\lceil M\rceil$ in $y$ has second norm at most
$$
       e^{C B_*}D_{j+1}(r+1)(C B_*/M)^{\lceil M\rceil}\le e^{-2M}
$$
eventually, by (503) and $B_*=o(M)$. Project the Taylor replacement onto that same low-degree space. The two operations give a polynomial approximation $p_*$ with error at most $D_j(r)/4$. By (509) applied to the Taylor polynomial between $C^{-1}\Pi_{\le\lceil M\rceil}$ and $C$,
$$
    \|C^{-1}p_*\|_2
       \le e^{C(B_*+\sigma)\log(2+M)}D_{j+1}(r+1).
$$
Indeed $\ell=O(M)$, and for $\beta\ge1$ consecutive sphere harmonic eigenvalue ratios in either direction through degree $O(M)$ are at most polynomial in $2+M$. This follows also from the positive Bessel series for $I_{k+1}(\beta)$, its upper ratio $I_{k+2}/I_{k+1}\le\beta/(2k+4)$ and the recurrence $I_{k+1}-I_{k+3}=2(k+2)I_{k+2}/\beta$. A degree-$\ell$ polynomial connects only multi-indices with sum of absolute degree changes $\le\ell$ by the sphere product decomposition, or orthogonality in each coordinate. The count of blocks costs $e^{C(1+r_*)^3\log(2+M)}$. Pair with $Cp$, absorb the quarter error and take logs. This proves (4), automatic at the floor. No bounded inverse on the full space is invoked.

As in (514), take $a=C\log(2+M)$, and assign probabilities $1/(2+a)$ to each of the two unit moves in $j$, the rest to staying there. Increase $r$ by one regardless. Each step costs at most $C B_*$. Start at $h,w$ and stop at $1,2h-1$ or after $\lceil2(2+a)h^2\rceil$ steps. The mean untruncated exit time is $(h-1)^2(2+a)/2$ by the squared displacement martingale, so by symmetry and Markov the lower exit has probability at least $1/4$ before truncation. Take $C_0$ large enough for this many steps. The total price is $o(M)$, and the lower exit gives $-M/32+o(M)$ as an upper. Thus $D_h(w)\le e^{-c_1M}$ for an absolute $c_1>0$.

**From reflections to prediction.** For $F$ translated to start at $i$, reflect at $i$ and then at $i+w$. The image starts at $i+2w$. Both comparisons are on a single side of the respective plane within width $2w$. The Haar second norm of the test costs at most $e^{C\beta w^4}$ by the lower Gibbs density, absorbed into $e^{o(M)}$. Hence the two conditional means at displacement $2w$ differ in second norm by at most $e^{-c_2M}$. Telescope over $T=\lfloor e^{c_3 M}\rfloor$ strides with $0<c_3<\min(c_2/2,1/2)$, all planes in range. The raw second norm of the average of the $T$ translates is at most $C/\sqrt T$ by [MA63 (1)](match63.md) with stride $2w$, since integration over three transverse angles leaves a bounded time density. Conditional projection is contractive. This proves (3).

[two]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/0b913bf9d5812230fbdd43f81f46ab9969deda5b/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-two-slab-astra63/solution.md

## 3. A band estimate without an amplitude cutoff

Set $d=n/2\ge 2w$. Work at a single cutoff with any radius $R\gg w$ in (3), and real $F$ as there. At large even auxiliary side $s$, place $N\ge c(s/R)^3$ translates $F_i$ in a spatial box of side at most $s/8$, with pitch $4R$. There is no independent sampling assumption. Define $Z_i=(F_k)_{k<i}$ in any order, $P_i=E(F_i\mid Z_i)$ and $U_i=F_i-P_i$. The predecessor links are in the translated exterior, so $\|P_i\|_2\le e^{-cM}$. Let $Y$ be the entire reflected **array of readings** across the empty time gap $d$. It determines the reflected $U_i'$ using the same predictors.

By TL124 and its pressure comparison,
$$
 I((F_i)_i;Y)\le \log\operatorname{Tr}(T_s/\|T_s\|)^{2d}
                  +(2d+w)d_s,\qquad d_s/s^3\longrightarrow0 .
$$
Use the opposite array as past or use symmetry. This is a bound on the same infinite-volume law as (3). The variance calculation below requires a little more than binary Pinsker. Both laws of $F_i$ given $(Z_i,Y)$ or $Z_i$ are dominated by $L$ times its marginal, $L=e^{C\beta w^4}$. Indeed, all conditioning data use disjoint links **from the current mark**, and the conditional density of its links given all others is between $e^{-C'\beta w^4}$ and $e^{C'\beta w^4}$ by bounded incidence, as is its marginal. For the two conditional distributions $P,Q$ in that order, write their densities against a common dominating measure as $p,q$. Then
$$
  |E_P x-E_Q x|^2
       \le \int x^2(\sqrt p+\sqrt q)^2\int(\sqrt p-\sqrt q)^2
       \le 4 L D(P\Vert Q)
$$
by the raw unit bound and the logarithmic inequality for affinity. Hence the sum of $E|E(U_i\mid Z_i,Y)|^2$ is at most $4L I((F_i)_i;Y)$ by the information chain. Pair with the opposite $U_i'$, of second norm at most one. With $H_m=-m\log R_\mu$ for the normalized phase transfer,
$$
 \sum_i \langle[U_i],e^{-dH_m/m}[U_i]\rangle
       \le 2\sqrt{N L I((F_i)_i;Y)}.
$$
The conditional expectation here precedes the pairing. Marginal decorrelation of individual marks would not suffice.

Restrict to $[0,E]$, use the triangle inequality on the normalized direct sum and raw contraction on $P_i$. Sending $s$ to infinity **first**, at fixed $R,d,m,\beta$, gives
$$
 \|1_{[0,E]}(H_m)[F]\|
 \le e^{-cM}+
       C\big[e^{C\beta w^4}R^3 e^{tE} a_\beta(n)\big]^{1/4}.      \tag{5}
$$
The theorem concerns $w=O(m)$ with fixed implicit constant. A positive time buffer can be restored by contraction. For $0<E$ below the right side of (2), take $R=\lfloor e^{\eta t}\rfloor$ with $3\eta$ strictly below the rate margin. Condition (1) ensures (3) and $\beta w^4=o(t)$. Both terms in (5) vanish. At every fixed future physical time $u$, the return of a centered generator is consequently bounded in the limit by $e^{-u E}$ times its own limiting squared reflected norm. Take common fixed-window limits, real and imaginary parts, then closed span and $E$ up to the threshold. Finite sums are again local with a common box and raw bound. This proves (2) and excludes any second invariant on that space when the threshold is positive. No division by the vanishing norm of a cutoff-dependent survivor is made.

## 4. Reverse test and choice

For the moving bounded witness in [MP112 §4](match112.md), let $M_0$ bound its reflected norm and $\Delta>0$ be a common lower on its time-four minus time-eight return. Define
$$
 E_+=-\tfrac14\log((1-\sqrt{1-4\Delta/M_0^2})/2).
$$
Then under (1)
$$
       \limsup_m\frac{-\log a_{\beta_m}(n_m)}{t}\le E_+.           \tag{6}
$$
Indeed for $E>E_+$ the function $e^{-4x}-e^{-8x}$ has supremum on $x>E$ strictly below $\Delta/M_0^2$. A positive squared mass below $E$ is required uniformly, contradicting (5) along any better subsequence. Use an interior lower $\Delta$ if needed. This constraint involves no later heat estimates.

For an explicit experiment take $t\sim (1+\beta_m)m^8\log^5(2+m+\beta_m)$ and round $n$ to even. Seek $a_{\beta_m}(n)\le e^{-gt+o(t)}$ for some $0<g\le E_+$. By [RMJ131 (1)](remote131.md) it suffices to bound its normalized remote scalar discrimination $T$ by $e^{-2gt+o(t)}$ here. The price of $\beta$ is subexponential by (1). A uniform massless lower $a(n)\ge c n^{-3}$ gives rate at most zero since $\log n=o(t)$, whereas a binary excitation per site of energy $g/m$ gives $\log(1+e^{-gt})$. An additional single zero or arbitrarily slow binary degree of freedom could still disappear from log heat per site. The spatial comparison, reflection estimates, phase selection and local completion are necessary for this implication. The identification of the completion with a nontrivial interacting theory remains open.

A family of spectra illustrates the distinction from an infinite tail. At each cutoff add a free massless branch with positive density $e^{-2gt}$ fixed at that cutoff to the binary model just described. For example take independent copies of a massless field on a coarser sublattice of stride $\lceil e^{2gt/3}\rceil$, with unit energy scale in its own lattice coordinates and zero mode removed. Its density contribution is of order $e^{-2gt}j^{-3}$ at period $j\gg1$. At $j=n$ it preserves the test, whereas the fixed-cutoff exponential rate is zero. Replacing the branch by one-dimensional massless chains of that same density even makes the quadratic dyadic sum diverge. These are spectral price comparisons only. An additional local normalized field violating (5) would fail the hypotheses. [Finite controls](single132.py) check the walk, the conditional second-moment step, a rare test and the competing rates.
