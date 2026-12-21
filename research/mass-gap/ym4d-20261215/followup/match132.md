# SC132. One Wilson observation on every nested surface and after arbitrary interior redraws

21 December 2026 UTC. Working argument on [MP112 §§1,4](match112.md), [MA53 (2)](match53.md), [PR127 §4](period127.md) and [VR127 (2)](visible127.md). Pure isotropic four-dimensional Wilson SU(2), probability Haar, cost $\beta_m(1-\operatorname{ReTr}U_p/2)$, spacing $1/m$, stationary selected phase at each cutoff, both spatial half weights, time transports integrated and actual Perron divisor in transfer notation. Use the same free refinement $\omega$ at fixed physical windows. No assumption on conditioning across infinite rows or thermal pressure here. Independent verification open.

## 1. What a small edge forces

Take either the entire centered buffered completion of MP112 or the rare space of [PM129 §1](match129.md) with any $0<P_m\le1$. Write $g$ for its lower energy, infinity on the zero space. All events below are gauge invariant. For fixed integer $T\ge1$, $0<\epsilon<1/8$ and any fixed physical visibility gap $h>0$, there is an absolute $c>0$ such that
$$
                    g<c\epsilon^2/T                                \tag{1}
$$
forces the following on an $\omega$-large set. The box bound is finite in physical units, possibly dependent on the test and trajectory.

* In a cube $Q$ take an interior event $B$ so all $B_z=\tau_z B$, $\|z\|_\infty\le Tm$ in **four** dimensions, are strictly inside. For each $r=0,\ldots,2Tm$ there is an event $A_r$ on just the links tangent to the boundary of $Q$ moved out by $r$ lattice steps on every face. Write $A=A_0$, $p=\mu(A)>0$. In the centered test $p\le1/2$. In the rare test $p=o_\omega(P_m)$.
* The normalized reflected pairing $r_h(A)$ of VR127 (1) has strictly positive $\omega$ limit. This lower bound need not be uniform. In the original field,
$$
 \begin{split}
 &\mu\{\text{the indicators of all }A_r,B_z\text{ are not all equal}\}\\
 &\qquad +Tm\sum_{j=0}^3\mu(B\mathbin{\triangle} B_{e_j})
                         \ \le\ \epsilon p .                       \tag{2}
 \end{split}
$$
The first term is a single union over all the microscopic shifts and radii. In particular no separate copy of the field is drawn at each radius.

The pins in [BR128 §1](bridge128.md) include $A_{2Tm}$ for large $m$ since $b+m\le 2Tm$. Thus for **any** stationary pair $X,Y$ preserving those pins, including any number of steps of that chain or full independent conditional refresh given the pins,
$$
               \Pr(A(Y)^c\mid A(X))\le \epsilon .                \tag{3}
$$
Indeed charging the two opposite errors against the common outer event costs $\mu(A\setminus A_{2Tm})+\mu(A_{2Tm}\setminus A)\le\epsilon p$. Even one redraw of the entire open cube inside the outermost surface has this obstruction.

Hence in BR128 one can test just visible $A$ admitting an interior $B$ with (2) for $A,B_z$ alone, and allow an **unlimited** number of redraws with the stated outer pins. A common exit lower above $\epsilon$ suffices for edge $c\epsilon^2/T$. The test may choose its own stationary pair for each event. Equivalently for a full independent refresh the price to lower bound is
$$
            E\operatorname{Var}(1_A\mid\text{outer pins})/p .
$$
Only visits in the original field enter (2). This separates the pin information from convergence of the auxiliary dynamics.

## 2. Producing a nearly preserved raw average

Use [BR128 §3](bridge128.md)'s cost $q(x)$, the infimum of limiting raw second norms of local representatives of $x$ with strictly positive buffer. Use real centered representatives in the first case and representatives supported on events of mass $o_\omega(P_m)$ in the second. Work in the real form, whose complexification gives the stated space. Represented vectors are dense there. We have $q(x)\ge\|x\|$. No equality or attainment is assumed.

Let $M$ average translations uniformly on $J=[8T,16T]\times[-4T,4T]^3$, using $e^{-tH}$ in time. Use the lattice points $v$ in $mJ$ and uniform weights $w_v$ at each cutoff. The identification follows by compact energy truncation on the original buffered vector, MA53's cone and Riemann approximation there, then the uniform buffer bound on the remainder. The same holds for a fixed smooth profile inside $J$ with normalized sampled weights. For rare inputs with bounded raw norm, any such averaged mark has first absolute moment $o_\omega(\sqrt{P_m})$ by contraction. Soft thresholding at $P_m^{-1/2}$ costs squared raw norm $o_\omega(1)$ and leaves support $o_\omega(P_m)$, by the first moment. Thus $M$ preserves the represented domain and contracts $q$.

Take a fixed nonnegative smooth probability bump scaled by $T$ about the center of $J$, supported in the concentric subbox of half the widths. Its normalized sampled weights $k_v$ satisfy $k_v\le w_v/\alpha$ for an absolute $0<\alpha<1$ at all sufficiently fine cutoffs. For small $0<\eta<1/10$, if $g<c_0\eta^2/T$ with sufficiently small absolute $c_0$, there exists a local raw family $u$ of limiting norm at most one whose unthresholded averages $d=\sum w_v\tau_v u$ and $f=\sum k_v\tau_v u$ satisfy
$$
               q([d])>1-\alpha\eta^2,\qquad q([f])>1-\eta^2 .      \tag{4}
$$
Indeed on $E<2c_0\eta^2/T$ the multiplier of $M$ differs from 1 by less than $\alpha\eta^2/4$ by $|p_j|\le E$. The low projection is nonzero on some represented vector by density. If $q(Mx)\le(1-\alpha\eta^2/2)q(x)$ throughout the domain, iteration contradicts the spectral lower on the Hilbert norm of its powers on that vector. Take a sufficiently close approximation to the infimum for a violating vector and normalize to obtain the first inequality. The second follows by subadditivity since $(d-\alpha f)/(1-\alpha)$ is also a probability average, hence has $q$ at most one after passing to reflected space. This uses no lower on the original Hilbert norm relative to raw norm. Each finite iteration is within a fixed physical window before the number of iterations increases.

Choose a cube enclosing all the translates of $f$ in (2), with lower time face at $6Tm$, extending the other faces as needed while keeping that lower face. For its nested exteriors $\mathcal E_r$ including tangential links put $f_r=E(f\mid\mathcal E_r)$. The Wilson finite Gibbs rule puts $f_r$ on that surface alone. The whole past is exterior, so $[f_r]=[f]$ by testing reflected pairings. The same rare soft threshold applies to each choice of $r$. With $N=2Tm$, (4) therefore gives
$$
 \lim_\omega\|f-f_N\|_2^2\le2\eta^2,\qquad
 \lim_\omega\left\|\max_{0\le r\le N}|f_r-f|\right\|_2\le 3\sqrt2\,\eta .
$$
Indeed $f_r-f_N=E(f-f_N\mid\mathcal E_r)$ is a martingale in reverse order, and Doob's second-norm bound costs two. The surface count never enters.

For $f_z'=\tau_z f$ we have
$$
 \left\|\max_z|f_z'-f|\right\|_2+Tm\max_j\|f_{e_j}'-f\|_2
                     \le C\eta+o_\omega(1).                       \tag{5}
$$
Indeed, by (4) the Jensen deficit satisfies
$$
 \sum w_v E|\tau_v u-d|^2=\|u\|_2^2-\|d\|_2^2
                    \le 2\alpha\eta^2+o_\omega(1).
$$
All translated bumps still fit in $mJ$. Subtract $d$ from every input in the difference of the two averages. At each site the maximal weight change is at most $Cw_v$, or $Cw_v/(Tm)$ for one step by the smooth derivative bound. Sum against $|\tau_v u-d|$ before taking the norm and apply Jensen. This subtraction retains the square in (1).

## 3. One threshold works on all copies

Construct one nondecreasing 1-Lipschitz scalar map $\phi$ at each cutoff from $f_0$. In the rare case first soft threshold as above. Use the unsigned levels of its absolute value for VR127, retaining the sign of the transformed mark. In the centered case subtract a median of $f_0$ and apply VR127 separately on the positive and negative parts. In each case compress away levels with $r_h<\delta_m$ by integrating only the retained level indicators, for a positive sequence $\delta_m\to_\omega0$ to be specified. Use the same resulting map on every $f_r,f_z'$. On the anchor $f_0$ almost every new level is retained by the absolutely continuous level substitution in VR127.

The limiting raw norm of $\phi(f_0)$ is at least $1-\eta^2$. In fact the deleted levels have zero limiting reflected vector by VR127 (2) at an extra fixed forward shift if needed, hence also at the original placement by injectivity. In the centered case recenter the transformed anchor for (4), since the removed median is constant and the deleted means tend to zero. Recentering only decreases raw norm. The transformed anchor has bounded raw norm from above as well, at most $1+\sqrt2$ in the limit by the median bound, or one in the rare case.

Use the one unsigned part in the rare case and both disjoint signed parts separately in the centered case, taking their nonnegative magnitudes. For each part write $a_r,b_z$ for the transformed values on $f_r,f_z'$. Integrate the left of (2) for the events $\{a_r>t\},\{b_z>t\}$ against $d(t^2)$ on $t>0$. Its first integral is
$$
             E\big[\max(a_r,b_z)^2-\min(a_r,b_z)^2\big],
$$
where both extrema range over the entire list. Its other integrals are $Tm E|b_0^2-b_{e_j}^2|$. By Cauchy, the maximal estimates of §2 and the common Lipschitz maps, the total over the parts is at most $C\eta+o_\omega(1)$. The integral of $p$ over the parts tends to at least $(1-\eta^2)^2$. Choose $\eta=c_1\epsilon$ with a sufficiently small absolute constant, leaving strict slack in (2). This gives the exponent in (1).

For precision about visibility, fix the support bound and $u$ first. In the rare case cap the candidate anchor masses by the support probability after the preliminary soft threshold, which is $o_\omega(P_m)$. In the centered case use $1/2$. If no fixed lower visibility works on an $\omega$-large set, choose $\delta_m\downarrow_\omega0$ sufficiently slowly that no admissible pair of lists satisfying (2) at visibility $\delta_m$ exists there. This follows by diagonalizing the failure sets for $1/j$. The preceding integral proof at these thresholds gives a retained anchor level in the cap satisfying (2), a contradiction. This proves the fixed positive visibility assertion.

## 4. Testing the remaining information

Let $C=\bigcap_z B_z$, $U=\bigcup_z B_z$. Except on a set of probability at most $\epsilon p/\alpha$, simultaneously at every radius the forecasts of $C$ and $U$ given $\mathcal E_r$ differ from $1_{A_N}$ by at most $\alpha>0$. Indeed their errors are bounded by the conditional probability of the disagreement in (2) since $A_N$ is exterior throughout. Stop this nonnegative reverse martingale the first time it exceeds $\alpha$. Thus even under the rare conditioning one needs a typical loss on actual normalized Wilson predictions. The unresolved test is to bound the full refresh price in §1 below on the restricted events, or to preclude their simultaneous forecasts. With [OC128 (1)](octaves128.md) one can take $P_m=J_*^{-2}$ and combine with its complementary edge using PR127. The whole centered option needs no heat input. Neither test proves interacting field identification or controls extra sectors omitted from the completion.

**A necessary Wilson size.** If $B$ fits in a cube of even lattice width $w\ge2$, (2) forces $w/m\ge c' T/\epsilon$ with an absolute $c'>0$. Indeed $b=\mu(B)$ satisfies $(1-\epsilon)p\le b\le(1+\epsilon)p$ and $b\le9/16$ eventually. Center the indicator and translate the cube to $[0,w]^4$. Its raw covariance with the translate by $kw$ in time is at most $C b(1-b)/k^2$ for $k\ge2$. To see this, reflect the reversed and original readings at the separating plane and apply Cauchy to the pairing with $(k-1)w$ intervening transfer steps, using [MA63 (2)](match63.md) on both. At a sufficiently large absolute integer $k$ the symmetric difference therefore costs at least $b(1-b)$. The microscopic term in (2) and a telescoping union bound give at most $kw\epsilon p/(Tm)$. This rules out a fixed ratio of interior width to $T$ as $\epsilon$ decreases, including in the rare test. The construction above gives no upper on this width.

Two attempts to go further failed. A bound on the unconditioned chance that a rare event repeats does not control (3) after dividing by $p$. Also a pair of separated slab events does not supply the four-copy price of [MA62 §2](match62.md). Its §5 transition example has a positive relative pair and a vanishing four-copy ratio. In (2) the concentric copies are simultaneous but cannot be inserted as separate rectangular cells of that argument. The outer forecast may use the whole surface.

For a rare rate-$a$ stationary bit the conditional chance of no refresh through time $T$ is $e^{-aT}$, arbitrarily close to one for $a\downarrow0$. At fixed positive $a$ the independent refresh given both endpoints of an interval has nonzero limiting escape at its middle, even with vanishing bit mass. Specifically for persistence $r=e^{-aT}$ on either half, the limiting escape is $1-r^2-2r(1-r)r/(1+r)$ for $0<r<1$. Given a rare middle the two endpoints tend to independent Bernoulli draws of mean $r$. The posterior tends to one with two rare endpoints, to $r/(1+r)$ with one and to zero with neither by multiplying the two transition probabilities. A hidden independent slower bit changes neither observed quantity. These are controls without Wilson geometry. [Finite checks](match132.py) include the enlarged average, reverse martingale, coarea, a failed union of separate tests, all stationary pairs with two pins at small integer weights and the two-sided conditional refresh. An initial test used an incorrect lower of $2/3$ at $r=1/2$, corrected using the limit $7/12$ above. The static case required skipping impossible pin pairs before division.

**Reading.** Andrea Montanari and Guilhem Semerjian, [Theorem 1 (10), p. 5 and §5](https://arxiv.org/pdf/cond-mat/0603018#page=5), compare absolute single-site correlation times for local stochastic updates with a static length in finite spin systems. Here the spectral input concerns physical transfer and the price is relative to a possibly vanishing event mass. No finite-spin mixing theorem is used. Targeted main and open PR searches for Wilson reflection positivity with rare events, sigma-finite measures and Reeh–Schlieder ultraproducts yielded no matching estimate.
